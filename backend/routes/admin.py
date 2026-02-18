from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from extensions import mongo
# In a real app, ensure only admin can access these

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/stats', methods=['GET'])
@jwt_required()
def get_stats():
    # Mock stats
    total_revenue = 50000
    active_subscriptions = mongo.db.subscriptions.count_documents({"status": "active"})
    churn_rate = 5.2
    
    recent_transactions = list(mongo.db.payments.find().sort("created_at", -1).limit(5))
    for t in recent_transactions:
        t['_id'] = str(t['_id'])

    return jsonify({
        "total_revenue": total_revenue,
        "active_subscriptions": active_subscriptions,
        "churn_rate": churn_rate,
        "recent_transactions": recent_transactions
    }), 200
