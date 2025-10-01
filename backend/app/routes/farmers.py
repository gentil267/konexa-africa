from flask import Blueprint, request, jsonify
from app.models import db, Product

farmers_bp = Blueprint('farmers', __name__)

@farmers_bp.route('/products', methods=['POST'])
def add_product():
    try:
        data = request.get_json()
        print("Adding product:", data)
        
        product = Product(
            name=data['name'],
            category=data['category'],
            price=float(data['price']),
            quantity=int(data['quantity']),
            unit=data.get('unit', 'kg'),
            description=data.get('description', ''),
            farmer_id=int(data['farmer_id'])
        )
        
        db.session.add(product)
        db.session.commit()
        
        return jsonify({
            'message': 'Product added successfully!',
            'product': product.to_dict()
        }), 201
        
    except Exception as e:
        print("Error adding product:", str(e))
        return jsonify({'error': str(e)}), 500

@farmers_bp.route('/products', methods=['GET'])
def get_products():
    try:
        products = Product.query.filter_by(available=True).all()
        return jsonify({
            'products': [product.to_dict() for product in products],
            'count': len(products)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@farmers_bp.route('/test', methods=['GET'])
def test():
    return jsonify({'message': 'Farmers API is working!'})
