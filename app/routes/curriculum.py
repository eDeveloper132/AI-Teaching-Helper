from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from openai import APITimeoutError, APIConnectionError
from app.agents.designer import DesignerAgent
from app.models.mongo import get_curriculum_collection
from app.schemas.curriculum import CurriculumSchema, ModuleSchema
import uuid
import logging
from datetime import datetime

bp = Blueprint('curriculum', __name__, url_prefix='/api/curriculum')
designer_agent = DesignerAgent()

@bp.route('/generate', methods=['POST'])
@login_required
def generate():
    data = request.get_json()
    if not data or 'topic' not in data:
        return jsonify({'error': 'Missing topic'}), 400

    topic = data['topic']
    difficulty = data.get('difficulty', 'Beginner')

    # 1. Generate curriculum outline via AI
    try:
        outline = designer_agent.generate(topic, difficulty)
    except (APITimeoutError, APIConnectionError) as e:
        logging.error(f"AI Service timeout during curriculum generation: {e}")
        return jsonify({'error': 'AI service is currently slow or unreachable. Please try again in a moment.'}), 504
    except Exception as e:
        logging.error(f"Unexpected error in curriculum generation: {e}")
        return jsonify({'error': 'An unexpected error occurred while designing the curriculum.'}), 500

    # 2. Map to internal schema
    modules = []
    for i, mod in enumerate(outline.modules):
        # Unlock the first module by default, others locked
        status = 'unlocked' if i == 0 else 'locked'
        modules.append(ModuleSchema(
            id=mod.id or str(uuid.uuid4()),
            title=mod.title,
            description=mod.description,
            status=status
        ))

    curriculum = CurriculumSchema(
        user_id=current_user.id,
        topic=topic,
        difficulty=difficulty,
        modules=modules,
        created_at=datetime.utcnow()
    )

    # 3. Persist to MongoDB
    doc = curriculum.model_dump(by_alias=True)
    
    # Remove _id if it's None to let MongoDB generate a new one
    if doc.get('_id') is None:
        doc.pop('_id', None)
        
    from app.models.mongo import insert_curriculum
    result = insert_curriculum(doc)
    doc['_id'] = str(result.inserted_id)

    return jsonify(doc), 201

@bp.route('/<id>', methods=['GET'])
@login_required
def get_curriculum(id):
    from app.models.mongo import find_curriculum_by_id
    doc = find_curriculum_by_id(id)
    if not doc:
        return jsonify({'error': 'Curriculum not found'}), 404
    
    if doc['user_id'] != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    doc['_id'] = str(doc['_id'])
    return jsonify(doc), 200

@bp.route('/latest', methods=['GET'])
@login_required
def get_latest():
    from app.models.mongo import get_latest_curriculum
    doc = get_latest_curriculum(current_user.id)
    
    user_data = current_user.to_dict()
    
    if not doc:
        return jsonify({
            'is_logged_in': True, 
            'user': user_data,
            'curriculum': None
        }), 200
    
    doc['_id'] = str(doc['_id'])
    return jsonify({
        'is_logged_in': True, 
        'user': user_data,
        'curriculum': doc
    }), 200
