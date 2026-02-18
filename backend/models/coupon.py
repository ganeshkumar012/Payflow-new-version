from extensions import mongo
from datetime import datetime

class Coupon:
    @staticmethod
    def create_coupon(code, discount_type, discount_value, expiry_date, max_uses):
        coupons = mongo.db.coupons
        coupon_id = coupons.insert_one({
            "code": code,
            "discount_type": discount_type, # 'percentage' or 'flat'
            "discount_value": discount_value,
            "expiry_date": expiry_date,
            "max_uses": max_uses,
            "used_count": 0,
            "created_at": datetime.utcnow()
        }).inserted_id
        return str(coupon_id)

    @staticmethod
    def get_by_code(code):
        return mongo.db.coupons.find_one({"code": code})
