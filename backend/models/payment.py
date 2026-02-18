from extensions import mongo
from datetime import datetime

class Payment:
    @staticmethod
    def create_payment(user_id, amount, currency, status="pending", stripe_payment_id=None):
        payments = mongo.db.payments
        payment_id = payments.insert_one({
            "user_id": user_id,
            "amount": amount,
            "currency": currency,
            "status": status,
            "stripe_payment_id": stripe_payment_id,
            "created_at": datetime.utcnow()
        }).inserted_id
        return str(payment_id)

    @staticmethod
    def get_by_user(user_id):
        return list(mongo.db.payments.find({"user_id": user_id}))
