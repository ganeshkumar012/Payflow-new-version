from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.subscription import Subscription, Plan
from models.user import User

subscription_bp = Blueprint('subscriptions', __name__)

@subscription_bp.route('/plans', methods=['GET'])
def get_plans():
    plans = Plan.get_all_plans()
    for plan in plans:
        plan['_id'] = str(plan['_id'])
    return jsonify(plans), 200

@subscription_bp.route('/subscribe', methods=['POST'])
@jwt_required()
def subscribe():
    user_id = get_jwt_identity()
    data = request.json
    plan_id = data.get('plan_id')
    
    # In a real app, verify plan existence
    
    # Mock subscription logic
    sub_id = Subscription.create_subscription(user_id, plan_id, status="active")
    
    # Update user with subscription
    from extensions import mongo
    from bson.objectid import ObjectId
    mongo.db.users.update_one({"_id": ObjectId(user_id)}, {"$set": {"subscription_id": sub_id}})
    
    return jsonify({"msg": "Subscribed successfully", "subscription_id": sub_id}), 200

@subscription_bp.route('/my-subscription', methods=['GET'])
@jwt_required()
def my_subscription():
    user_id = get_jwt_identity()
    sub = Subscription.get_by_user(user_id)
    if sub:
        sub['_id'] = str(sub['_id'])
        return jsonify(sub), 200
    return jsonify({"msg": "No active subscription"}), 404
