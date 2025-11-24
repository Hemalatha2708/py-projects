from flask import Flask,  jsonify,request,send_from_directory
from db import get_db_connection
from flask_cors import CORS 




app = Flask(__name__, static_folder="../frontend",static_url_path="")
CORS(app)
@app.route("/")
def home():
    return send_from_directory("../frontend", "index.html")

# ---------------- SIGN UP ----------------
@app.post("/signup")
def signup():
    data = request.json
    username = data['username'].strip()
    password = data['password'].strip()

    db = get_db_connection()
    cursor = db.cursor()
    # Check if username exists
    cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
    if cursor.fetchone():
        db.close()
        return jsonify({"message": "Username already exists"}), 400

    cursor.execute("INSERT INTO users (username, password) VALUES (%s,%s)", (username, password))
    db.commit()
    user_id = cursor.lastrowid  # Get inserted user id
    db.close()
    return jsonify({"message": "Signup successful", "user_id": user_id})


# ---------------- LOGIN ----------------
@app.post("/login")
def login():
    data = request.json
    username = data['username'].strip()
    password = data['password'].strip()

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM users WHERE username=%s AND password=%s",
        (username, password)
    )
    user = cursor.fetchone()
    db.close()
    if user:
        return jsonify({"message": "Login successful", "user_id": user['user_id']})
    return jsonify({"message": "Invalid credentials"}), 400

# ---------------- GET PRODUCTS ----------------
@app.route("/<path:page>")
def serve_page(page):
    return app.send_static_file(page)


# Get products from database
@app.get("/products")
def get_products():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT product_id, product_name, price, image_url FROM products")
    products = cursor.fetchall()
    db.close()

    # Prepend folder path for images
    for p in products:
        p["image_url"] = f"static/images/{p['image_url']}"
    return jsonify(products)

if __name__ == "__main__":
    app.run(debug=True)

