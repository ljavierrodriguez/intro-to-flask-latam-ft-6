from flask import Blueprint, request, jsonify

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def main():
    return jsonify({
        "status": "Server running successfully",
    }), 200