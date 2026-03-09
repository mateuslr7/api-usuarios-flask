from flask import Flask
from config import Config
from models import db
from flask_jwt_extended import JWTManager
from auth.routes import auth_bp
from usuarios.routes import usuarios_bp
from admin.routes import admin_bp

app = Flask(__name__)
app.config.from_object(Config)

app.config["JWT_SECRET_KEY"] = "chave-super-ultra-segura-para-jwt-2026-projeto-api"

jwt = JWTManager(app)

db.init_app(app)

app.register_blueprint(auth_bp)
app.register_blueprint(usuarios_bp)
app.register_blueprint(admin_bp)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return {"message": "API conectada ao MySQL 🚀"}


if __name__ == "__main__":
    app.run(debug=True)

