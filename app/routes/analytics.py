from flask import Blueprint, jsonify
from app.utils.token_tracker import token_tracker

bp = Blueprint('analytics', __name__)

@bp.route('/tokens', methods=['GET'])
def get_token_usage():
    """Get token usage statistics"""
    stats = token_tracker.get_usage_stats()
    return jsonify(stats)

@bp.route('/cache', methods=['GET'])
def get_cache_info():
    """Get cache statistics"""
    # This would require access to the cache instance
    # For now, return a simple response
    return jsonify({"message": "Cache info endpoint"})