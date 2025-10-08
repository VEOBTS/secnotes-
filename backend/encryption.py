import os, base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.fernet import Fernet
from config import FERNET

# Per-user key: 32 bytes (AES-256)
def generate_user_key():
    return os.urandom(32)

# Wrap (encrypt) the raw user key using the server master key (Fernet)
def wrap_user_key(raw_key: bytes) -> bytes:
    return FERNET.encrypt(raw_key)

def unwrap_user_key(enc_blob: bytes) -> bytes:
    return FERNET.decrypt(enc_blob)

# AES-GCM encrypt a plaintext using raw_key (32 bytes)
# returns base64 nonce + ciphertext + tag (we'll store as base64)
def encrypt_note_with_raw_key(raw_key: bytes, plaintext: str) -> str:
    aesgcm = AESGCM(raw_key)
    nonce = os.urandom(12)  # 96-bit nonce common for AESGCM
    data = plaintext.encode()
    ct = aesgcm.encrypt(nonce, data, None)  # ct = ciphertext || tag
    blob = nonce + ct
    return base64.b64encode(blob).decode()

def decrypt_note_with_raw_key(raw_key: bytes, b64_blob: str) -> str:
    aesgcm = AESGCM(raw_key)
    blob = base64.b64decode(b64_blob)
    nonce = blob[:12]
    ct = blob[12:]
    pt = aesgcm.decrypt(nonce, ct, None)
    return pt.decode()
