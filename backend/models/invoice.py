from extensions import mongo
from datetime import datetime

class Invoice:
    @staticmethod
    def create_invoice(user_id, payment_id, amount, tax=0, total=0, pdf_url=None):
        invoices = mongo.db.invoices
        invoice_id = invoices.insert_one({
            "user_id": user_id,
            "payment_id": payment_id,
            "amount": amount,
            "tax": tax,
            "total": total,
            "pdf_url": pdf_url,
            "created_at": datetime.utcnow()
        }).inserted_id
        return str(invoice_id)

    @staticmethod
    def get_by_user(user_id):
        return list(mongo.db.invoices.find({"user_id": user_id}))
