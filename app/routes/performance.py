from flask import Blueprint, jsonify
from flask_login import login_required, current_user
from app.models.mongo import get_submission_collection, get_session_collection
from app.models.user import User
from bson import ObjectId

bp = Blueprint('performance', __name__, url_prefix='/api/performance')

@bp.route('/academic', methods=['GET'])
@login_required
def get_academic_performance():
    """
    Get comprehensive academic performance data for the current user
    """
    try:
        # Check if user is authenticated
        if not current_user.is_authenticated:
            return jsonify({'error': 'User not authenticated'}), 401

        user_id = current_user.id

        # Get user's learning stats from user collection
        user = User.get(user_id)
        if not user:
            return jsonify({'error': 'User not found'}), 404

        user_stats = user.to_dict()

        # Get all submissions for the user
        submissions = list(get_submission_collection().find({
            'user_id': user_id
        }))
        
        # Calculate additional performance metrics
        total_sessions = len(submissions)
        total_score = 0
        passed_count = 0
        failed_count = 0
        topics_covered = set()
        
        for submission in submissions:
            analysis_result = submission.get('analysis_result', {})
            score = analysis_result.get('score', 0)
            passed = analysis_result.get('passed', False)

            total_score += score
            # Get topic from the session associated with this submission
            session_id = submission.get('session_id', 'Unknown')

            # Try to get the session to extract the topic
            session_doc = get_session_collection().find_one({'session_id': session_id})
            if session_doc:
                topic = session_doc.get('topic', 'Unknown')
            else:
                # Fallback: try to get topic from the submission's quiz data
                quiz_data = submission.get('quiz', {})
                topic = quiz_data.get('topic', 'Unknown')

            topics_covered.add(topic)

            if passed:
                passed_count += 1
            else:
                failed_count += 1
        
        # Calculate averages and percentages
        avg_score = total_score / total_sessions if total_sessions > 0 else 0
        pass_rate = (passed_count / total_sessions * 100) if total_sessions > 0 else 0
        
        # Get recent activity
        recent_submissions = sorted(submissions,
                                   key=lambda x: x.get('timestamp', ''),
                                   reverse=True)[:5]

        performance_data = {
            'user_stats': user_stats,
            'total_sessions': total_sessions,
            'total_topics_covered': len(topics_covered),
            'avg_score': round(avg_score, 2),
            'pass_rate': round(pass_rate, 2),
            'passed_count': passed_count,
            'failed_count': failed_count,
            'recent_activity': []
        }

        # Process recent activity with proper topic extraction
        for sub in recent_submissions:
            # Get topic from the session associated with this submission
            session_id = sub.get('session_id', 'Unknown')

            # Try to get the session to extract the topic
            session_doc = get_session_collection().find_one({'session_id': session_id})
            if session_doc:
                topic = session_doc.get('topic', 'Unknown')
            else:
                # Fallback: try to get topic from the submission's quiz data
                quiz_data = sub.get('quiz', {})
                topic = quiz_data.get('topic', 'Unknown')

            activity_item = {
                'topic': topic,
                'score': sub.get('analysis_result', {}).get('score', 0),
                'passed': sub.get('analysis_result', {}).get('passed', False),
                'date': sub.get('timestamp', '')
            }
            performance_data['recent_activity'].append(activity_item)

        performance_data['mastery_breakdown'] = calculate_mastery_breakdown(submissions)
        
        return jsonify(performance_data)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


def calculate_mastery_breakdown(submissions):
    """
    Calculate mastery breakdown by topic/difficulty
    """
    mastery_data = {
        'by_difficulty': {},
        'by_subject': {}
    }

    for submission in submissions:
        analysis_result = submission.get('analysis_result', {})
        score = analysis_result.get('score', 0)

        # Try to get quiz data from the session first, then fallback to submission
        session_id = submission.get('session_id', None)
        if session_id:
            session_doc = get_session_collection().find_one({'session_id': session_id})
            if session_doc:
                quiz_data = session_doc.get('quiz', {})
                topic = session_doc.get('topic', 'Unknown')
                difficulty = quiz_data.get('difficulty', 'Unknown')
            else:
                # Fallback to quiz data in submission if session not found
                quiz_data = submission.get('quiz', {})
                topic = quiz_data.get('topic', 'Unknown')
                difficulty = quiz_data.get('difficulty', 'Unknown')
        else:
            # Fallback if no session_id
            quiz_data = submission.get('quiz', {})
            topic = quiz_data.get('topic', 'Unknown')
            difficulty = quiz_data.get('difficulty', 'Unknown')

        # By difficulty
        if difficulty not in mastery_data['by_difficulty']:
            mastery_data['by_difficulty'][difficulty] = {'count': 0, 'total_score': 0}
        mastery_data['by_difficulty'][difficulty]['count'] += 1
        mastery_data['by_difficulty'][difficulty]['total_score'] += score

        # By subject/topic
        if topic not in mastery_data['by_subject']:
            mastery_data['by_subject'][topic] = {'count': 0, 'total_score': 0}
        mastery_data['by_subject'][topic]['count'] += 1
        mastery_data['by_subject'][topic]['total_score'] += score

    # Calculate averages
    for diff in mastery_data['by_difficulty']:
        data = mastery_data['by_difficulty'][diff]
        data['avg_score'] = round(data['total_score'] / data['count'], 2) if data['count'] > 0 else 0

    for subj in mastery_data['by_subject']:
        data = mastery_data['by_subject'][subj]
        data['avg_score'] = round(data['total_score'] / data['count'], 2) if data['count'] > 0 else 0

    return mastery_data


@bp.route('/session/<session_id>', methods=['GET'])
@login_required
def get_session_details(session_id):
    """
    Get detailed information about a specific learning session
    """
    try:
        user_id = current_user.id
        
        # Find the session
        session = get_session_collection().find_one({
            'session_id': session_id,
            'user_id': user_id
        })
        
        if not session:
            return jsonify({'error': 'Session not found'}), 404
        
        # Find the corresponding submission
        submission = get_submission_collection().find_one({
            'session_id': session_id
        })
        
        session_details = {
            'session': session,
            'submission': submission
        }
        
        return jsonify(session_details)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500