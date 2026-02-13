from flask import Blueprint, request, jsonify
from app.models.Category import Category
from app import db
from app.utils.auth_utils import token_required
from app.utils.response_obj import ResponseObj

categ_bp = Blueprint('categories', __name__)

#Get All Categories for Logged In User
@categ_bp.route('/', methods=['GET', 'POST'])
@token_required
def get_categories(current_user):
    if request.method == 'GET':
        categories = Category.query.filter_by(user_id=current_user.id).all()
        response = ResponseObj(True, 200, "Categories retrieved successsfully", data=[{"id": c.id, "name": c.name, "user_id": c.user_id} for c in categories])
        return jsonify(response.to_dict()), 200

    elif request.method == 'POST':
        data = request.get_json()
        if not 'name' in data:
            response = ResponseObj(False, 400, "Bad Request")
            return jsonify(response.to_dict()), 400
        
        new_category = Category(name=data['name'], user_id=current_user.id)
        db.session.add(new_category)
        db.session.commit()
        response = ResponseObj(True, 201, "Category created successfully")
        return jsonify(response.to_dict()), 201
