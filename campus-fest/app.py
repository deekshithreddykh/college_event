from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
from dotenv import load_dotenv
import os

# Load .env
load_dotenv()

app = Flask(__name__)

# ==============================
# MONGODB CONNECTION
# ==============================

MONGO_URI = os.getenv("MONGO_URI")

try:
    client = MongoClient(MONGO_URI)

    # Test MongoDB connection
    client.admin.command("ping")

    print("MongoDB connected successfully!")

    # Database
    db = client["campus-fest"]

    # Collection
    registrations = db["Registration"]

except Exception as e:
    print("MongoDB connection failed!")
    print(e)


# ==============================
# HOME PAGE
# ==============================

@app.route("/")
def home():
    return render_template("index.html")


# ==============================
# REGISTER
# ==============================

@app.route("/register", methods=["POST"])
def register():

    try:

        data = request.get_json()

        registration = {
            "name": data.get("name"),
            "email": data.get("email"),
            "phone": data.get("phone"),
            "college": data.get("college"),
            "usn": data.get("usn"),
            "department": data.get("department"),
            "year": data.get("year"),
            "event": data.get("event"),
            "team": data.get("team"),
            "message": data.get("message")
        }

        # Insert into MongoDB
        result = registrations.insert_one(registration)

        print("Registration saved!")
        print("MongoDB ID:", result.inserted_id)

        return jsonify({
            "success": True,
            "message": "Registration submitted successfully!"
        })

    except Exception as e:

        print("Error:", e)

        return jsonify({
            "success": False,
            "message": "Registration failed!"
        }), 500


# ==============================
# RUN SERVER
# ==============================

if __name__ == "__main__":
    app.run(debug=True)