from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    return "Inventory API Running"

# Create product
@app.route('/products', methods=['POST'])
def add_product():
    data = request.get_json()
    name = data['name']
    quantity = data['quantity']
    price = data['price']

    conn = get_db_connection()
    conn.execute('INSERT INTO products (name, quantity, price) VALUES (?, ?, ?)',
                 (name, quantity, price))
    conn.commit()
    conn.close()

    return jsonify({"message": "Product added successfully"})

# Read all products
@app.route('/products', methods=['GET'])
def get_products():
    conn = get_db_connection()
    products = conn.execute('SELECT * FROM products').fetchall()
    conn.close()

    return jsonify([dict(row) for row in products])

# Update product
@app.route('/products/<int:id>', methods=['PUT'])
def update_product(id):
    data = request.get_json()
    name = data['name']
    quantity = data['quantity']
    price = data['price']

    conn = get_db_connection()
    conn.execute('UPDATE products SET name=?, quantity=?, price=? WHERE id=?',
                 (name, quantity, price, id))
    conn.commit()
    conn.close()

    return jsonify({"message": "Product updated successfully"})

# Delete product
@app.route('/products/<int:id>', methods=['DELETE'])
def delete_product(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM products WHERE id=?', (id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Product deleted successfully"})

if __name__ == '__main__':
    app.run(debug=True)