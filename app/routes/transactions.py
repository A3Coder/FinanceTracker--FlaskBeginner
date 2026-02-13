from flask import Blueprint, request, jsonify
from app.models.Transaction import Transaction
from app import db
from app.utils.auth_utils import token_required
from app.utils.response_obj import ResponseObj

trans_bp = Blueprint('transactions', __name__)

#Get All Transactions for Logged In User
@trans_bp.route('/', methods=['GET'])
@token_required
def get_transactions(current_user):
    transactions = Transaction.query.filter_by(user_id=current_user.id).all()
    return jsonify(ResponseObj(True, 200, "Transactions retrieved successfully", data=[
        {
            "id": t.id,
            "amount": t.amount,
            "description": t.description,
            "type": t.type,
            "date": t.date,
            "user_id": t.user_id,
            "category_id": t.category_id
        } for t in transactions
    ]).to_dict()), 200

#Create a New Transaction
@trans_bp.route('/', methods=['POST'])
@token_required
def create_transaction(current_user):
    data = request.get_json()
    for x in ['amount', 'description', 'type', 'category_id']:
        if not x in data:
            return jsonify({"error": "Bad Request"}), 400

    new_transaction = Transaction(amount=data['amount'], description=data['description'], type=data['type'], user_id=current_user.id, category_id=data['category_id'])
    db.session.add(new_transaction)
    db.session.commit()

    return jsonify(ResponseObj(True, 201, "Transaction created successfully").to_dict()), 201

#Get, Update, or Delete a Specific Transaction
@trans_bp.route('/<int:transaction_id>', methods=['GET', 'PUT', 'DELETE'])
@token_required
def manage_transaction(current_user, transaction_id):
    transaction = Transaction.query.filter_by(id=transaction_id).first()

    if not transaction or transaction.user_id != current_user.id:
        return jsonify(ResponseObj(False, 404, "Transaction not found").to_dict()), 404
    
    if request.method == 'GET':
        return jsonify(ResponseObj(True, 200, "Transaction retrieved successfully", data={
            "id": transaction.id,
            "amount": transaction.amount,
            "description": transaction.description,
            "type": transaction.type,
            "date": transaction.date,
            "user_id": transaction.user_id,
            "category_id": transaction.category_id
        }).to_dict()), 200
    
    elif request.method == 'PUT':
        data = request.get_json()
        for x in ['amount', 'description', 'type', 'category_id']:
            if not x in data:
                return jsonify(ResponseObj(False, 400, "Bad Request")), 400
            
        transaction.amount = data['amount']
        transaction.description = data['description']
        transaction.type = data['type']
        transaction.category_id = data['category_id']
        db.session.commit()
        return jsonify(ResponseObj(True, 200, "Transaction updated successfully").to_dict()), 200
    
    elif request.method == 'DELETE':
        db.session.delete(transaction)
        db.session.commit()
        return jsonify(ResponseObj(True, 200, "Transaction deleted successfully").to_dict()), 200