from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from dao.product import ProductDAO
from dao.order import OrderDao
from dao.auth import AuthDao
from dao.user import UserDao
from dao.customers import CustomersDao


app = Flask(__name__)

# Cấu hình MySQL
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '170305'
app.config['MYSQL_DB'] = 'quan_ly_ban_hang'
app.config['JWT_SECRET_KEY'] = 'your_secret_key'

# mysql = MySQL(app)
jwt = JWTManager(app)

product_dao = ProductDAO()
order_dao = OrderDao()
auth_dao = AuthDao()
user_dao = UserDao()
customer_dao = CustomersDao() 

# AUTH ROUTES

@app.route('/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    role = data.get('role', 'user')

    if not username or not password:
        return jsonify({'message': 'Missing username or password'}), 400

    try:
        auth_dao.register_user(username, password, role)
        return jsonify({'message': 'User registered successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user = auth_dao.check_credentials(username, password)
    if not user:
        return jsonify({'message': 'Invalid credentials'}), 401

    access_token = create_access_token(identity=user)
    return jsonify({'access_token': access_token})


@app.route('/users/my-profile', methods=['GET'])
@jwt_required()
def get_my_profile():
    current_user = get_jwt_identity()
    profile_data = user_dao.get_user_profile_by_id(current_user['id'])

    if profile_data:
        return jsonify({'message': 'User profile', 'user': profile_data})
    return jsonify({'message': 'User not found'}), 404


@app.route('/admin', methods=['GET'])
@jwt_required()
def admin_only():
    current_user = get_jwt_identity()
    if current_user['role'] != 'admin':
        return jsonify({'message': 'Access denied! Only admins allowed.'}), 403
    return jsonify({'message': 'Welcome Admin'})

# PRODUCT ROUTES
@app.route('/products', methods=['GET'])
def get_products():
    limit = request.args.get('limit', default=10, type=int)
    offset = request.args.get('offset', default=0, type=int)
    products = product_dao.get_all_products(limit, offset)
    return jsonify(products)

@app.route('/products', methods=['POST'])
def post_products():
    data = request.get_json()
    try:
        product_dao.post_product(data)
        return jsonify({"message": "Product added successfully"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/products/<int:id>', methods=['GET'])
def get_product_by_id(id):
    product = product_dao.get_product_by_id(id)
    if product:
        return jsonify(product)
    return jsonify({"message": "Product not found"}), 404

@app.route('/products/<int:id>', methods=['PUT'])
def update_product(id):
    data = request.get_json()
    try:
        product_dao.update_product(id, data)
        return jsonify({"message": "Product updated successfully"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/products/<int:id>', methods=['DELETE'])
def delete_product(id):
    try:
        product_dao.delete_product(id)
        return jsonify({"message": "Product deleted successfully"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ORDER ROUTES
@app.route('/orders', methods=['GET'])
@jwt_required()
def get_orders():
    current_user = get_jwt_identity()
    if current_user['role'] == 'admin':
        return jsonify(order_dao.get_all_orders())
    else:
        return jsonify(order_dao.get_orders_by_user_id(current_user['id']))

@app.route('/orders', methods=['POST'])
@jwt_required()
def post_order():
    current_user = get_jwt_identity()
    data = request.get_json()
    return jsonify(order_dao.create_order(data, current_user['id']))

@app.route('/orders/<int:id>', methods=['GET'])
@jwt_required()
def get_order_by_id(id):
    current_user = get_jwt_identity()
    order = order_dao.get_order_by_id(id)
    if current_user['role'] == 'admin' or (order and order['user_id'] == current_user['id']):
        return jsonify(order)
    return jsonify({"message": "Access denied"}), 403

@app.route('/orders/<int:id>', methods=['PUT'])
@jwt_required()
def update_order(id):
    current_user = get_jwt_identity()
    order = order_dao.get_order_by_id(id)
    if current_user['role'] == 'admin' or (order and order['user_id'] == current_user['id']):
        data = request.get_json()
        return jsonify(order_dao.update_order(id, data))
    return jsonify({"message": "Access denied"}), 403

@app.route('/orders/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_order(id):
    current_user = get_jwt_identity()
    order = order_dao.get_order_by_id(id)
    if current_user['role'] == 'admin' or (order and order['user_id'] == current_user['id']):
        return jsonify(order_dao.delete_order(id))
    return jsonify({"message": "Access denied"}), 403

#CUSTOMERS ROUTER

@app.route('/customers', methods=['GET'])
def get_all_customers():
    customers = customer_dao.get_all_customers()
    return jsonify(customers), 200

@app.route('/customers/<int:customer_id>', methods=['GET'])
def get_customer(customer_id):
    customer = customer_dao.get_customer_by_id(customer_id)
    if customer:
        return jsonify(customer), 200
    return jsonify({'message': 'Customer not found'}), 404
    


@app.route('/customers', methods=['POST'])
def create_customer():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    phone = data.get('phone')
    
    if not all([name, email, phone]):
        return jsonify({'message': 'Missing required fields'}), 400
    
    customer_dao.create_customer(name, email, phone)
    return jsonify({'message': 'Customer created successfully'}), 201

@app.route('/customers/<int:customer_id>', methods=['PUT'])
def update_customer(customer_id):
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    phone = data.get('phone')

    if not all([name, email, phone]):
        return jsonify({'message': 'Missing required fields'}), 400

    if not customer_dao.get_customer_by_id(customer_id):
        return jsonify({'message': 'Customer not found'}), 404

    customer_dao.update_customer(customer_id, name, email, phone)
    return jsonify({'message': 'Customer updated successfully'}), 200

@app.route('/customers/<int:customer_id>', methods=['DELETE'])
def delete_customer(customer_id):
    if not customer_dao.get_customer_by_id(customer_id):
        return jsonify({'message': 'Customer not found'}), 404

    customer_dao.delete_customer(customer_id)
    return jsonify({'message': 'Customer deleted successfully'}), 200


if __name__ == '__main__':
    app.run(debug=True)
