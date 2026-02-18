from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from models.user import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    role = data.get('role', 'customer')

    if not username or not email or not password:
        return jsonify({"msg": "Missing fields"}), 400

    user_id = User.create_user(username, email, password, role)
    if not user_id:
        return jsonify({"msg": "User already exists"}), 409

    return jsonify({"msg": "User registered successfully", "user_id": user_id}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    user = User.find_by_email(email)
    if not user or not User.verify_password(user['password'], password):
        return jsonify({"msg": "Invalid credentials"}), 401

    access_token = create_access_token(identity=str(user['_id']), additional_claims={"role": user['role']})
    return jsonify({
        "access_token": access_token, 
        "user": {
            "id": str(user['_id']),
            "username": user['username'],
            "email": user['email'],
            "role": user['role']
        }
    }), 200

@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def me():
    current_user_id = get_jwt_identity()
    user = User.find_by_id(current_user_id)
    if not user:
        return jsonify({"msg": "User not found"}), 404
        
    return jsonify({
        "id": str(user['_id']),
        "username": user['username'],
        "email": user['email'],
        "role": user['role']
    }), 200
