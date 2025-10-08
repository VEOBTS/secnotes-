from flask import Blueprint, request, jsonify
from utils.jwt_utils import verify_token
from models.db import SessionLocal
from models.user_model import User, Note
from encryption import unwrap_user_key, encrypt_note_with_raw_key, decrypt_note_with_raw_key

note_bp = Blueprint("note_bp", __name__)

@note_bp.route("/", methods=["POST"])
def save_note():
    token = request.headers.get("Authorization", "")
    data = verify_token(token)
    if not data:
        return jsonify({"error": "Invalid token"}), 403

    user_id = data["user_id"]
    content = request.json.get("content", "")
    if content is None:
        return jsonify({"error": "content required"}), 400

    db = SessionLocal()
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        db.close()
        return jsonify({"error": "user not found"}), 404

    raw_user_key = unwrap_user_key(user.enc_user_key)  # bytes
    ct_b64 = encrypt_note_with_raw_key(raw_user_key, content)

    # If user already had a note, replace it (simple single note design)
    existing = db.query(Note).filter(Note.owner_id == user_id).first()
    if existing:
        existing.ciphertext = ct_b64
    else:
        n = Note(owner_id=user_id, ciphertext=ct_b64)
        db.add(n)

    db.commit()
    db.close()
    return jsonify({"message": "Note saved", "encrypted": ct_b64})

@note_bp.route("/", methods=["GET"])
def get_note():
    token = request.headers.get("Authorization", "")
    data = verify_token(token)
    if not data:
        return jsonify({"error": "Invalid token"}), 403

    user_id = data["user_id"]
    db = SessionLocal()
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        db.close()
        return jsonify({"error": "user not found"}), 404

    note = db.query(Note).filter(Note.owner_id == user_id).first()
    db.close()
    if not note:
        return jsonify({"error": "No note found"}), 404

    raw_user_key = unwrap_user_key(user.enc_user_key)
    plaintext = decrypt_note_with_raw_key(raw_user_key, note.ciphertext)
    return jsonify({"note": plaintext})
