from app import create_app
from extensions import mongo
from models.subscription import Plan, Subscription
from models.user import User
from werkzeug.security import generate_password_hash

app = create_app()

def seed_data():
    with app.app_context():
        # Drop existing collections to start fresh
        mongo.db.plans.drop()
        mongo.db.users.drop()
        mongo.db.subscriptions.drop()
        mongo.db.payments.drop()
        mongo.db.invoices.drop()
        mongo.db.coupons.drop()

        print("Collections dropped.")

        # Create Plans
        basic_plan_id = Plan.create_plan(
            name="Basic",
            price=9.99,
            features=["1 User", "Basic Support", "Limited Access"]
        )
        
        pro_plan_id = Plan.create_plan(
            name="Pro",
            price=29.99,
            features=["5 Users", "Priority Support", "Full Access"]
        )

        enterprise_plan_id = Plan.create_plan(
            name="Enterprise",
            price=99.99,
            features=["Unlimited Users", "24/7 Support", "Custom Integrations"]
        )

        print(f"Plans created: Basic({basic_plan_id}), Pro({pro_plan_id}), Enterprise({enterprise_plan_id})")

        # Create Admin User
        admin_id = User.create_user(
            username="admin",
            email="admin@payflow.com",
            password="adminpassword",
            role="admin"
        )
        
        # Create Customer User
        customer_id = User.create_user(
            username="johndoe",
            email="john@example.com",
            password="password123",
            role="customer"
        )

        print(f"Users created: Admin({admin_id}), Customer({customer_id})")
        print("Database seeded successfully.")

if __name__ == "__main__":
    seed_data()
