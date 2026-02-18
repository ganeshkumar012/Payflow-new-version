from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.invoice import Invoice

invoices_bp = Blueprint('invoices', __name__)

@invoices_bp.route('/', methods=['GET'])
@jwt_required()
def get_invoices():
    user_id = get_jwt_identity()
    invoices = Invoice.get_by_user(user_id)
    for invoice in invoices:
        invoice['_id'] = str(invoice['_id'])
        invoice['payment_id'] = str(invoice['payment_id'])
    return jsonify(invoices), 200
