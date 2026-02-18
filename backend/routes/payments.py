from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.payment import Payment
from models.invoice import Invoice
from models.user import User

payments_bp = Blueprint('payments', __name__)

@payments_bp.route('/process', methods=['POST'])
@jwt_required()
def process_payment():
    user_id = get_jwt_identity()
    data = request.json
    amount = data.get('amount')
    currency = data.get('currency', 'usd')
    
    # Mock Payment Processing
    # In real app, stripe.PaymentIntent.create(...)
    
    payment_id = Payment.create_payment(user_id, amount, currency, status="succeeded", stripe_payment_id="mock_strip_id")
    
    # Generate Invoice
    invoice_id = Invoice.create_invoice(user_id, payment_id, amount, total=amount)
    
    return jsonify({
        "msg": "Payment successful", 
        "payment_id": payment_id, 
        "invoice_id": invoice_id
    }), 200

@payments_bp.route('/history', methods=['GET'])
@jwt_required()
def payment_history():
    user_id = get_jwt_identity()
    payments = Payment.get_by_user(user_id)
    for p in payments:
        p['_id'] = str(p['_id'])
    return jsonify(payments), 200
