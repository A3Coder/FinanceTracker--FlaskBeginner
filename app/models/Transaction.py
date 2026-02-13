from app import db
import enum
from datetime import datetime

class TransactionType(str, enum.Enum):
    INCOME = 'income'
    EXPENSE = 'expense'

class Transaction(db.Model):
    __tablename__='transactions'
    id=db.Column(db.Integer, primary_key=True)
    amount=db.Column(db.Numeric(10,2), nullable=False)
    description=db.Column(db.String, nullable=False)
    type=db.Column(db.Enum(TransactionType), nullable=False)
    date=db.Column(db.DateTime(timezone=True), nullable=False, default=datetime.now())

    user_id=db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    category_id=db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=False)