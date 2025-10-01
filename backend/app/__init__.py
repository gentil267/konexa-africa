from flask import Flask
from flask_cors import CORS
from .models import db
from flask_jwt_extended import JWTManager

db = db
jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    
    # Simple configuration
    app.config['SECRET_KEY'] = 'konexa-super-secret-2024'
    app.config['JWT_SECRET_KEY'] = 'konexa-jwt-secret-2024'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///konexa.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    CORS(app)
    
    # Import and register blueprints - FIXED IMPORTS
    from app.routes.auth import auth_bp
    from app.routes.farmers import farmers_bp
    from app.routes.orders import orders_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(farmers_bp, url_prefix='/api/farmers')
    app.register_blueprint(orders_bp, url_prefix='/api/orders')
    
    return app
