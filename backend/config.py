import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev_secret_key_12345")
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/payflow_db")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "jwt_super_secret_key_67890")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=1)
    STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY", "sk_test_mock")
    STRIPE_PUBLISHABLE_KEY = os.getenv("STRIPE_PUBLISHABLE_KEY", "pk_test_mock")
