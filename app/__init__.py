from flask import Flask
from flask_pymongo import PyMongo
from flask_login import LoginManager
from config import Config

mongo = PyMongo()
login_manager = LoginManager()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    mongo.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'web.index'

    @login_manager.unauthorized_handler
    def unauthorized():
        from flask import request, jsonify, redirect, url_for
        if request.path.startswith('/api/'):
            return jsonify({'error': 'Unauthorized'}), 401
        return redirect(url_for('web.index'))

    @login_manager.user_loader
    def load_user(user_id):
        from app.models.user import User
        return User.get(user_id)

    # Register blueprints (Task T014)
    from app.routes.learn_routes import bp as learn_bp
    app.register_blueprint(learn_bp, url_prefix='/api')

    from app.routes.web_routes import bp as web_bp
    app.register_blueprint(web_bp)

    from app.routes.auth_routes import bp as auth_bp
    app.register_blueprint(auth_bp)

    from app.routes.curriculum import bp as curriculum_bp
    app.register_blueprint(curriculum_bp)

    from app.routes.analytics import bp as analytics_bp
    app.register_blueprint(analytics_bp, url_prefix='/api')

    from app.routes.performance import bp as performance_bp
    app.register_blueprint(performance_bp)

    @app.route('/health')
    def health_check():
        return {'status': 'healthy'}

    return app