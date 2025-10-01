from app import create_app, db

app = create_app()

@app.route('/')
def home():
    return {
        'message': 'KoneXA Africa API is running!',
        'version': '1.0',
        'endpoints': {
            'auth': '/api/auth',
            'farmers': '/api/farmers', 
            'orders': '/api/orders'
        }
    }

with app.app_context():
    db.create_all()
    print("SUCCESS: Database tables created successfully!")
    print("KoneXA Africa Backend is ready!")
    print("API Server: http://localhost:5000")
    print("API Docs: http://localhost:5000/")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
