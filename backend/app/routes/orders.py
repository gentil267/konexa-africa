from flask import Blueprint, request, jsonify
from app.models import db, Order, Buyer, Product

orders_bp = Blueprint('orders', __name__)

@orders_bp.route('/create', methods=['POST'])
def create_order():
    try:
        data = request.get_json()
        print("Creating order:", data)
        
        buyer = Buyer.query.filter_by(phone=data['buyer_phone']).first()
        if not buyer:
            buyer = Buyer(
                name=data['buyer_name'],
                phone=data['buyer_phone'],
                location=data.get('buyer_location', 'Unknown'),
                buyer_type=data.get('buyer_type', 'individual')
            )
            db.session.add(buyer)
            db.session.commit()
        
        product = Product.query.get(data['product_id'])
        if not product:
            return jsonify({'error': 'Product not found'}), 404
            
        if product.quantity < data['quantity']:
            return jsonify({'error': f'Only {product.quantity} {product.unit} available'}), 400
            
        total_price = product.price * data['quantity']
        
        order = Order(
            buyer_id=buyer.id,
            product_id=product.id,
            quantity=data['quantity'],
            total_price=total_price
        )
        
        product.quantity -= data['quantity']
        if product.quantity == 0:
            product.available = False
            
        db.session.add(order)
        db.session.commit()
        
        return jsonify({
            'message': 'Order created successfully!',
            'order': order.to_dict(),
            'buyer': buyer.to_dict()
        }), 201
        
    except Exception as e:
        print("Error creating order:", str(e))
        return jsonify({'error': str(e)}), 500

@orders_bp.route('/test', methods=['GET'])
def test():
    return jsonify({'message': 'Orders API is working!'})
