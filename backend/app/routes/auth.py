from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from app.models import db, Farmer

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/farmer/register', methods=['POST'])
def register_farmer():
    try:
        data = request.get_json()
        print("Received farmer data:", data)
        
        farmer = Farmer(
            name=data['name'],
            phone=data['phone'],
            location=data['location'],
            farm_type=data['farm_type'],
            username=data['phone']
        )
        farmer.set_password('123456')
        
        db.session.add(farmer)
        db.session.commit()
        
        return jsonify({
            'message': 'Farmer registered successfully!',
            'farmer': farmer.to_dict()
        }), 201
        
    except Exception as e:
        print("Error:", str(e))
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        phone = data.get('phone')
        password = data.get('password', '123456')
        
        farmer = Farmer.query.filter_by(phone=phone).first()
        
        if farmer and farmer.check_password(password):
            access_token = create_access_token(identity=str(farmer.id))
            return jsonify({
                'access_token': access_token,
                'user_type': 'farmer',
                'user': farmer.to_dict(),
                'message': 'Login successful!'
            }), 200
        
        return jsonify({'error': 'Invalid phone number or password'}), 401
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/test', methods=['GET'])
def test():
    return jsonify({'message': 'KoneXA Auth API is working!'})
