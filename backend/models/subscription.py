from extensions import mongo
from datetime import datetime

class Plan:
    @staticmethod
    def create_plan(name, price, currency="usd", interval="month", features=[]):
        plans = mongo.db.plans
        plan_id = plans.insert_one({
            "name": name,
            "price": price,
            "currency": currency,
            "interval": interval,
            "features": features,
            "created_at": datetime.utcnow()
        }).inserted_id
        return str(plan_id)

    @staticmethod
    def get_all_plans():
        return list(mongo.db.plans.find())

class Subscription:
    @staticmethod
    def create_subscription(user_id, plan_id, status="active", start_date=None, end_date=None):
        subscriptions = mongo.db.subscriptions
        if not start_date:
            start_date = datetime.utcnow()
        
        sub_id = subscriptions.insert_one({
            "user_id": user_id,
            "plan_id": plan_id,
            "status": status,
            "start_date": start_date,
            "end_date": end_date,
            "created_at": datetime.utcnow()
        }).inserted_id
        return str(sub_id)

    @staticmethod
    def get_by_user(user_id):
        return mongo.db.subscriptions.find_one({"user_id": user_id, "status": "active"})
