from flask import Blueprint, request, jsonify
from models import Usuario
from flask_jwt_extended import create_access_token
import bcrypt

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    dados = request.get_json()

    email = dados.get("email")
    senha = dados.get("senha")

    if not email or not senha:
        return jsonify({"erro": "Email e senha são obrigatórios"}), 400

    usuario = Usuario.query.filter_by(email=email).first()

    if not usuario:
        return jsonify({"erro": "Usuário não encontrado"}), 404

    if not bcrypt.checkpw(
        senha.encode("utf-8"),
        usuario.senha.encode("utf-8")
    ):
        return jsonify({"erro": "Senha incorreta"}), 401

    access_token = create_access_token(
        identity=str(usuario.id),
        additional_claims={"role": usuario.role}
    )

    return jsonify({"access_token": access_token})