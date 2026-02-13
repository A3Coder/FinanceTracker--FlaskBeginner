from flask import Blueprint, request, jsonify
from app.models.User import User
from app import db
from app.utils.auth_utils import encode_auth_token
from app.utils.response_obj import ResponseObj

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()

    for x in ['email', 'password']:
        if not x in data:
            return jsonify({"error": "Bad Request"}), 400
        
    if User.query.filter_by(email=data['email']).first():
        return jsonify({"msg": "User already exists"}), 400
    
    new_user = User(email=data['email'])
    new_user.set_password(data['password'])
    db.session.add(new_user)
    db.session.commit()
    return jsonify(ResponseObj(True, 201, "User created successfully").to_dict()), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    for x in ['email', 'password']:
        if not x in data:
            return jsonify(ResponseObj(False, 400, "Bad Request").to_dict()), 400
        
    user = User.query.filter_by(email=data.get('email')).first()
    
    if user and user.check_password(data.get('password')):
        auth_token = encode_auth_token(user.id)
        return jsonify({
            'status': 'success',
            'token': auth_token
        }), 200
    
    return jsonify(ResponseObj(False, 401, 'Invalid credentials').to_dict()), 401