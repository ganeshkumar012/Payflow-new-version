from extensions import mongo
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

class User:
    @staticmethod
    def create_user(username, email, password, role="customer"):
        users = mongo.db.users
        if users.find_one({"email": email}):
            return None  # User already exists
        
        hashed_password = generate_password_hash(password)
        user_id = users.insert_one({
            "username": username,
            "email": email,
            "password": hashed_password,
            "role": role,
            "created_at": datetime.utcnow(),
            "subscription_id": None,
            "customer_id": None # Stripe Customer ID
        }).inserted_id
        
        return str(user_id)

    @staticmethod
    def find_by_email(email):
        return mongo.db.users.find_one({"email": email})

    @staticmethod
    def verify_password(stored_password, provided_password):
        return check_password_hash(stored_password, provided_password)
    
    @staticmethod
    def find_by_id(user_id):
        from bson.objectid import ObjectId
        return mongo.db.users.find_one({"_id": ObjectId(user_id)})
