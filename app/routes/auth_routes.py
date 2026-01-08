from flask import Blueprint, request, jsonify
from app.models.user import User
from flask_login import login_user, logout_user, login_required

bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    if not data or 'email' not in data or 'password' not in data:
        return jsonify({'error': 'Missing email or password'}), 400

    email = data['email']
    password = data['password']

    if User.find_by_email(email):
        return jsonify({'error': 'Email already exists'}), 400

    user = User.create(email, password)
    login_user(user)
    
    return jsonify({
        'message': 'User created successfully',
        'user_id': user.id
    }), 201

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or 'email' not in data or 'password' not in data:
        return jsonify({'error': 'Missing email or password'}), 400

    email = data['email']
    password = data['password']

    user = User.find_by_email(email)
    if user and user.check_password(password):
        login_user(user)
        return jsonify({'message': 'Login successful'}), 200

    return jsonify({'error': 'Invalid email or password'}), 401

@bp.route('/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return jsonify({'message': 'Logged out'}), 200

@bp.route('/status', methods=['GET'])
def status():
    from flask_login import current_user
    if current_user.is_authenticated:
        return jsonify({
            'is_logged_in': True,
            'user': {
                'id': current_user.id,
                'email': current_user.email
            }
        }), 200
    return jsonify({'is_logged_in': False}), 200
