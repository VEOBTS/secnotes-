import os
from cryptography.fernet import Fernet

# Generate once and set as env var in production. For dev we generate here.
MASTER_KEY = os.environ.get("SECNOTES_MASTER_KEY")
if not MASTER_KEY:
    # Warning: for production, set SECNOTES_MASTER_KEY env var instead of generating each run
    MASTER_KEY = Fernet.generate_key().decode()

FERNET = Fernet(MASTER_KEY.encode())

DATABASE_URL = "sqlite:///secnotes.db"
SECRET_KEY = os.environ.get("SECNOTES_FLASK_SECRET", "dev_secret_key_change_me")
