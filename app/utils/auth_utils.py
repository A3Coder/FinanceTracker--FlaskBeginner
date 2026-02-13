import jwt
import datetime
from flask import current_app, request, jsonify
from functools import wraps
from app.models.User import User
from app.utils.response_obj import ResponseObj

def encode_auth_token(user_id):
    """Generates the Auth Token"""
    try:
        payload = {
            'exp': datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=1),
            'iat': datetime.datetime.now(datetime.timezone.utc),
            'sub': str(user_id)
        }
        return jwt.encode(
            payload,
            current_app.config.get('SECRET_KEY'),
            algorithm='HS256'
        )
    except Exception as e:
        return e

def token_required(f):
    """Decorator to protect routes"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        # Extract token from Authorization header (format: Bearer <token>)
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            token = auth_header.split(" ")[1] if " " in auth_header else None

        if not token:
            return jsonify(ResponseObj(False, 401, 'Token is missing!').to_dict()), 401

        try:
            # Decode the token
            data = jwt.decode(token, current_app.config.get('SECRET_KEY'), algorithms=["HS256"])
            current_user = User.query.get(data['sub'])
            if not current_user:
                raise Exception("User not found")
        except jwt.ExpiredSignatureError:
            return jsonify(ResponseObj(False, 401, 'Token has expired!').to_dict()), 401
        except Exception:
            return jsonify(ResponseObj(False, 401, 'Token is invalid!').to_dict()), 401

        return f(current_user, *args, **kwargs)

    return decorated