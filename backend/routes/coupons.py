from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.coupon import Coupon

coupon_bp = Blueprint('coupons', __name__)

@coupon_bp.route('/validate', methods=['POST'])
@jwt_required()
def validate_coupon():
    data = request.json
    code = data.get('code')
    
    coupon = Coupon.get_by_code(code)
    if not coupon:
        return jsonify({"msg": "Invalid coupon"}), 404
        
    # Check expiry and usage (simplified)
    return jsonify({
        "msg": "Coupon valid",
        "discount_type": coupon['discount_type'],
        "discount_value": coupon['discount_value']
    }), 200

@coupon_bp.route('/', methods=['POST'])
@jwt_required()
def create_coupon():
    # Admin only check should be here
    data = request.json
    code = data.get('code')
    discount_type = data.get('discount_type')
    discount_value = data.get('discount_value')
    expiry_date = data.get('expiry_date')
    max_uses = data.get('max_uses')
    
    coupon_id = Coupon.create_coupon(code, discount_type, discount_value, expiry_date, max_uses)
    return jsonify({"msg": "Coupon created", "coupon_id": coupon_id}), 201
