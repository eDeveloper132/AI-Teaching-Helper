from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app import mongo
from bson import ObjectId
from datetime import datetime

class User(UserMixin):
    def __init__(self, user_data):
        self.id = str(user_data.get('_id'))
        self.email = user_data.get('email')
        self.password_hash = user_data.get('password_hash')
        self.topics_completed = user_data.get('topics_completed', 0)
        self.total_score = user_data.get('total_score', 0.0)
        self.streak = user_data.get('streak', 0)
        self.bookmarks = user_data.get('bookmarks', [])
        self.learning_history = user_data.get('learning_history', [])

    @staticmethod
    def get(user_id):
        from pymongo.errors import ServerSelectionTimeoutError, AutoReconnect
        import time
        for attempt in range(3):
            try:
                user_data = mongo.db.users.find_one({'_id': ObjectId(user_id)})
                if user_data:
                    return User(user_data)
                return None
            except (ServerSelectionTimeoutError, AutoReconnect) as e:
                if attempt == 2: raise
                time.sleep(1)
        return None

    @staticmethod
    def find_by_email(email):
        from pymongo.errors import ServerSelectionTimeoutError, AutoReconnect
        import time
        for attempt in range(3):
            try:
                user_data = mongo.db.users.find_one({'email': email})
                if user_data:
                    return User(user_data)
                return None
            except (ServerSelectionTimeoutError, AutoReconnect) as e:
                if attempt == 2: raise
                time.sleep(1)
        return None

    @staticmethod
    def create(email, password):
        password_hash = generate_password_hash(password)
        user_data = {
            'email': email,
            'password_hash': password_hash,
            'topics_completed': 0,
            'total_score': 0.0,
            'streak': 0,
            'bookmarks': [],
            'learning_history': []
        }
        result = mongo.db.users.insert_one(user_data)
        user_data['_id'] = result.inserted_id
        return User(user_data)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'topics_completed': self.topics_completed,
            'total_score': self.total_score,
            'streak': self.streak,
            'bookmarks': self.bookmarks,
            'learning_history': self.learning_history
        }

    @staticmethod
    def update_stats(user_id, passed, score, topic):
        query = {'_id': ObjectId(user_id)}
        
        history_entry = {
            'topic': topic,
            'score': score,
            'passed': passed,
            'date': datetime.utcnow().isoformat()
        }

        update = {
            '$inc': {
                'total_score': score,
                'topics_completed': 1 if passed else 0
            },
            '$push': {
                'learning_history': history_entry
            }
        }
        
        if passed:
            update['$inc']['streak'] = 1
        else:
            update['$set'] = {'streak': 0}

        mongo.db.users.update_one(query, update)

    @staticmethod
    def add_bookmark(user_id, topic):
        query = {'_id': ObjectId(user_id)}
        bookmark = {
            'topic': topic,
            'timestamp': datetime.utcnow().isoformat()
        }
        mongo.db.users.update_one(query, {'$push': {'bookmarks': bookmark}})