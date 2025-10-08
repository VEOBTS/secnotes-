from flask import Blueprint, request, jsonify, current_app
from werkzeug.security import generate_password_hash, check_password_hash
from models.db import SessionLocal
from models.user_model import User
from encryption import generate_user_key, wrap_user_key
from utils.jwt_utils import create_token

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data.get("username")
    password = data.get("password")
    if not username or not password:
        return jsonify({"error": "username/password required"}), 400

    db = SessionLocal()
    existing = db.query(User).filter(User.username == username).first()
    if existing:
        db.close()
        return jsonify({"error": "User exists"}), 400

    # create per-user raw key and wrap it with server master key
    raw_user_key = generate_user_key()  # bytes
    enc_user_key = wrap_user_key(raw_user_key)  # bytes

    u = User(
        username=username,
        password_hash=generate_password_hash(password),
        enc_user_key=enc_user_key
    )
    db.add(u)
    db.commit()
    db.refresh(u)
    db.close()
    return jsonify({"message": "Registered successfully"}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")
    db = SessionLocal()
    u = db.query(User).filter(User.username == username).first()
    db.close()
    if not u or not check_password_hash(u.password_hash, password):
        return jsonify({"error": "Invalid credentials"}), 401
    token = create_token(u.id)
    return jsonify({"token": token})
