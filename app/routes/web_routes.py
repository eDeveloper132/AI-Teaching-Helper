from flask import Blueprint, send_from_directory, current_app
import os

bp = Blueprint('web', __name__)

@bp.route('/')
def index():
    return send_from_directory('static', 'index.html')

# Serve static files (CSS, JS, images)
@bp.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('static', filename)
