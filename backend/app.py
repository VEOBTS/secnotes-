from flask import Flask
from flask_cors import CORS
from routes.auth_routes import auth_bp
from routes.note_routes import note_bp
from models.db import init_db

app = Flask(__name__)
CORS(app)
app.config.from_object("config")
app.config["SECRET_KEY"] = app.config["SECRET_KEY"]

# Initialize DB (creates file and tables if not exists)
init_db(app)

app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(note_bp, url_prefix="/api/notes")

if __name__ == "__main__":
    app.run(debug=True)
