from app import create_app, db
from app.models.User import User
from app.models.Category import Category
from app.models.Transaction import Transaction
from datetime import datetime

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.drop_all() # Clear existing tables for development
        db.create_all()  # Simple way to create tables for development

        # Optional: Add a users for testing
        test_user1 = User(email="test1@testing.com")
        test_user1.set_password("1234")
        test_user2 = User(email="test2@testing.com")
        test_user2.set_password("1234")
        db.session.add_all([test_user1, test_user2])
        db.session.commit()

        # Optional: Add Categories for testing
        categ1 = Category(name="Salary", user_id=test_user1.id)
        categ2 = Category(name="Groceries", user_id=test_user2.id)
        categ3 = Category(name="Rent", user_id=test_user1.id)
        db.session.add_all([categ1, categ2, categ3])
        db.session.commit()

        # Optional: Add Transactions for testing
        # User 1 Transactions
        t1 = Transaction(amount=5000.00, description="Monthly Salary", type="income", date=datetime(2026, 2, 1), user_id=test_user1.id, category_id=categ1.id)
        t2 = Transaction(amount=1200.00, description="Apartment Rent", type="expense", date=datetime(2026, 2, 2), user_id=test_user1.id, category_id=categ3.id)
        t3 = Transaction(amount=85.50, description="Weekly Whole Foods run", type="expense", date=datetime(2026, 2, 4), user_id=test_user1.id, category_id=categ2.id)

        # User 2 Transactions
        t4 = Transaction(amount=1500.00, description="Web Design Project", type="income", date=datetime(2026, 2, 1), user_id=test_user2.id, category_id=categ1.id)
        t5 = Transaction(amount=45.00, description="Sushi Dinner", type="expense", date=datetime(2026, 2, 3), user_id=test_user2.id, category_id=categ3.id)
        t6 = Transaction(amount=30.00, description="Uber to Airport", type="expense", date=datetime(2026, 2, 5), user_id=test_user2.id, category_id=categ2.id)
        db.session.add_all([t1, t2, t3, t4, t5, t6])
        db.session.commit()

    app.run(debug=True)