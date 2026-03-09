from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

@admin_bp.route("")
@jwt_required()
def painel_admin():
    claims = get_jwt()

    if claims.get("role") != "admin":
        return jsonify({"erro": "Acesso negado"}), 403

    return jsonify({"mensagem": "Bem-vindo, admin 👑"})