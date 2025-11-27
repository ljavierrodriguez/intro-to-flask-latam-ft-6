from flask import Blueprint, jsonify, request

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    return jsonify({
        "mensaje": "Aqui va la logica del inicio de sesion"
    })
    
@auth_bp.route('/register', methods=['POST'])
def register():
    return jsonify({
        "mensaje": "Aqui va la logica del registro"
    })
    
