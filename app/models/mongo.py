from app import mongo
import time
from functools import wraps
from pymongo.errors import ServerSelectionTimeoutError, AutoReconnect

def with_retry(max_retries=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except (ServerSelectionTimeoutError, AutoReconnect) as e:
                    if attempt == max_retries - 1:
                        raise
                    time.sleep(delay)
            return None
        return wrapper
    return decorator

@with_retry()
def get_session_collection():
    return mongo.db.sessions

@with_retry()
def get_quiz_collection():
    return mongo.db.quizzes

@with_retry()
def get_submission_collection():
    return mongo.db.submissions

@with_retry()
def get_curriculum_collection():
    return mongo.db.curriculums

@with_retry()
def insert_curriculum(doc):
    return mongo.db.curriculums.insert_one(doc)

@with_retry()
def get_latest_curriculum(user_id):
    from pymongo import DESCENDING
    return mongo.db.curriculums.find_one(
        {'user_id': user_id},
        sort=[('created_at', DESCENDING)]
    )

@with_retry()
def find_curriculum_by_id(curriculum_id):
    from bson import ObjectId
    from bson.errors import InvalidId
    try:
        return mongo.db.curriculums.find_one({'_id': ObjectId(curriculum_id)})
    except (InvalidId, TypeError):
        return None

@with_retry()
def update_module_status(curriculum_id, module_id, status, score=None, session_id=None):
    from bson import ObjectId
    from bson.errors import InvalidId
    try:
        # Try matching as string first, then as integer if it's numeric
        module_id_variants = [str(module_id)]
        try:
            module_id_variants.append(int(module_id))
        except (ValueError, TypeError):
            pass

        query = {
            '_id': ObjectId(curriculum_id), 
            'modules.id': {'$in': module_id_variants}
        }
        update = {'$set': {'modules.$.status': status}}
        if score is not None:
            update['$set']['modules.$.score'] = score
        if session_id is not None:
            update['$set']['modules.$.session_id'] = session_id
        
        return mongo.db.curriculums.update_one(query, update)
    except (InvalidId, TypeError):
        return None

@with_retry()
def insert_session(doc):
    return mongo.db.sessions.insert_one(doc)

@with_retry()
def find_session(session_id, user_id):
    return mongo.db.sessions.find_one({
        'session_id': session_id,
        'user_id': user_id
    })

@with_retry()
def insert_submission(doc):
    return mongo.db.submissions.insert_one(doc)
