from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from pydantic import ValidationError
from openai import APITimeoutError, APIConnectionError
from app.agents.teacher import TeacherAgent
from app.agents.examiner import ExaminerAgent
from app.agents.analyst import AnalystAgent
from app.schemas.adaptive import QuizSubmission
from app.models.mongo import (
    get_session_collection, 
    get_quiz_collection, 
    get_submission_collection,
    update_module_status,
    find_curriculum_by_id,
    insert_session,
    find_session,
    insert_submission
)
import uuid
import logging

bp = Blueprint('learn', __name__)

tutor_agent = TeacherAgent()
examiner_agent = ExaminerAgent()
analyst_agent = AnalystAgent()

@bp.route('/learn', methods=['POST'])
@login_required
def learn():
    data = request.get_json()
    if not data or 'topic' not in data:
        return jsonify({'error': 'Missing topic'}), 400

    topic = data['topic']
    curriculum_id = data.get('curriculum_id')
    module_id = data.get('module_id')
    
    try:
        # 1. Teach
        explanation = tutor_agent.generate(topic)
        
        # 2. Test
        quiz = examiner_agent.generate(topic, explanation.content)
    except (APITimeoutError, APIConnectionError) as e:
        logging.error(f"AI Service timeout or connection issue: {e}")
        return jsonify({'error': 'AI service is currently slow or unreachable. Please try again in a moment.'}), 504
    except Exception as e:
        logging.error(f"Unexpected error in learn route: {e}")
        return jsonify({'error': 'An unexpected error occurred while generating learning content.'}), 500
    
    # Store session state in MongoDB
    session_id = str(uuid.uuid4())
    
    session_doc = {
        'session_id': session_id,
        'user_id': current_user.id,
        'curriculum_id': curriculum_id,
        'module_id': module_id,
        'topic': topic,
        'explanation': explanation.model_dump(),
        'quiz': quiz.model_dump()
    }
    
    # Save to MongoDB
    insert_session(session_doc)
    
    return jsonify({
        'session_id': session_id,
        'explanation': explanation.model_dump(),
        'quiz': quiz.model_dump()
    })

@bp.route('/submit', methods=['POST'])
@login_required
def submit():
    try:
        # Validate input with Pydantic
        submission = QuizSubmission.model_validate(request.get_json())
    except ValidationError as e:
        return jsonify({'error': e.errors()}), 400

    session_id = submission.session_id
    
    # Retrieve from MongoDB
    session_doc = find_session(session_id, current_user.id)
    
    if not session_doc:
        return jsonify({'error': 'Invalid session_id or unauthorized'}), 404
        
    try:
        # Reconstruct Quiz object from stored dict
        from app.schemas.adaptive import Quiz
        quiz = Quiz.model_validate(session_doc['quiz'])
    except Exception as e:
        logging.error(f"Failed to validate quiz from session: {e}")
        return jsonify({'error': 'Internal data consistency error'}), 500
    
    # 3. Analyze
    try:
        result = analyst_agent.generate(quiz, submission)
    except (APITimeoutError, APIConnectionError) as e:
        logging.error(f"AI Service timeout during analysis: {e}")
        return jsonify({'error': 'AI analysis service is currently slow or unreachable. Please try again.'}), 504
    except Exception as e:
        logging.error(f"AnalystAgent failed: {e}")
        return jsonify({'error': 'AI Analysis failed'}), 500
    
    # 4. Reteach (Remedial Loop)
    if not result.passed and result.remedial_plan:
        try:
            remedial_exp_obj = tutor_agent.generate(
                topic=session_doc['topic'], 
                style=result.remedial_plan.suggested_style
            )
            result.remedial_plan.remedial_explanation = remedial_exp_obj.content
        except Exception as e:
            logging.warning(f"Remedial explanation generation failed: {e}")

    # Add timestamp to submission document
    from datetime import datetime
    submission_doc = {
        'session_id': session_id,
        'user_id': current_user.id,  # Ensure user_id is stored with submission
        'submission': submission.model_dump(),
        'analysis_result': result.model_dump(),
        'timestamp': datetime.utcnow().isoformat()
    }

    # Save Submission and Result to MongoDB
    try:
        insert_submission(submission_doc)
    except Exception as e:
        logging.error(f"Failed to save submission: {e}")

    # Update user stats in MongoDB
    try:
        from app.models.user import User
        User.update_stats(
            user_id=current_user.id,
            passed=result.passed,
            score=result.score,
            topic=session_doc['topic']
        )
    except Exception as e:
        logging.error(f"Failed to update user stats: {e}")

    # 5. Handle Curriculum Progress (Optional, don't block result)
    try:
        curr_id = session_doc.get('curriculum_id')
        mod_id = session_doc.get('module_id')
        
        if curr_id and mod_id:
            logging.info(f"Processing curriculum progress: curr={curr_id}, mod={mod_id}, passed={result.passed}")
            
            # Mark current module as completed if passed
            if result.passed:
                update_result = update_module_status(curr_id, mod_id, 'completed', score=result.score, session_id=session_id)
                if update_result and update_result.modified_count > 0:
                    logging.info(f"Successfully marked module {mod_id} as completed")
                else:
                    logging.warning(f"Failed to mark module {mod_id} as completed (no docs modified). Check if ID matches.")
                
                # Unlock next module
                curr = find_curriculum_by_id(curr_id)
                if curr:
                    modules = curr.get('modules', [])
                    logging.info(f"Checking {len(modules)} modules for unlocking next step")
                    for i, m in enumerate(modules):
                        # Use string comparison for robustness
                        if str(m.get('id')) == str(mod_id):
                            logging.info(f"Matched current module {mod_id} at index {i}")
                            if i + 1 < len(modules):
                                next_mod = modules[i+1]
                                if next_mod.get('status') == 'locked':
                                    logging.info(f"Attempting to unlock next module: {next_mod.get('id')}")
                                    update_next_result = update_module_status(curr_id, next_mod.get('id'), 'unlocked')
                                    if update_next_result and update_next_result.modified_count > 0:
                                        logging.info(f"Successfully unlocked module {next_mod.get('id')}")
                                    else:
                                        logging.warning(f"Failed to unlock next module {next_mod.get('id')} (no docs modified)")
                            else:
                                logging.info("No more modules to unlock (current is last)")
                            break
                    else:
                        logging.warning(f"Could not find module {mod_id} in curriculum module list")
                else:
                    logging.warning(f"Curriculum {curr_id} not found after completion update")
            else:
                logging.info(f"User did not pass (score={result.score}), skipping module unlock")
    except Exception as e:
        logging.error(f"Curriculum progress update failed: {e}", exc_info=True)

    return jsonify(result.model_dump())

@bp.route('/bookmark', methods=['POST'])
@login_required
def bookmark():
    data = request.get_json()
    if not data or 'topic' not in data:
        return jsonify({'error': 'Missing topic'}), 400
    
    try:
        from app.models.user import User
        User.add_bookmark(current_user.id, data['topic'])
        return jsonify({'message': 'Bookmark added successfully'}), 200
    except Exception as e:
        logging.error(f"Failed to add bookmark: {e}")
        return jsonify({'error': 'Failed to add bookmark'}), 500
