from flask import Flask, jsonify
from config import Config
from extensions import mongo, jwt, cors
# Import routes (will be added later)
# from routes.auth import auth_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize Extensions
    mongo.init_app(app)
    jwt.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    # Register Blueprints
    from routes.auth import auth_bp
    from routes.subscriptions import subscription_bp
    from routes.payments import payments_bp
    from routes.coupons import coupon_bp
    from routes.invoices import invoices_bp
    from routes.admin import admin_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(subscription_bp, url_prefix='/api/subscriptions')
    app.register_blueprint(payments_bp, url_prefix='/api/payments')
    app.register_blueprint(coupon_bp, url_prefix='/api/coupons')
    app.register_blueprint(invoices_bp, url_prefix='/api/invoices')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')

    @app.route('/')
    def index():
        return jsonify({"message": "PayFlow AI Backend Running"})

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
