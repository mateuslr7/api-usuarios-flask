from flask import Blueprint, request, jsonify
from models import db, Usuario
from flask_jwt_extended import jwt_required
from sqlalchemy.exc import IntegrityError
from decorators.admin_required import admin_required
import re
import bcrypt
from services.usuario_service import listar_usuarios

usuarios_bp = Blueprint("usuarios", __name__, url_prefix="/usuarios")


@usuarios_bp.route("", methods=["POST"])
def criar_usuario():
    dados = request.get_json()

    # 🔎 Verifica se enviou JSON
    if not dados:
        return jsonify({"erro": "Dados não enviados"}), 400

    nome = dados.get("nome")
    email = dados.get("email")
    senha = dados.get("senha")

    # 🔎 Campos obrigatórios
    if not nome or not email:
        return jsonify({"erro": "Nome e email são obrigatórios"}), 400
    
    # 🔎 Validação simples de email  👈 COLOCA AQUI
    padrao_email = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not re.match(padrao_email, email):
        return jsonify({"erro": "Email inválido"}), 422
    
    # 🔐 Gerando hash da senha
    senha_hash = bcrypt.hashpw(senha.encode("utf-8"), bcrypt.gensalt())

    novo_usuario = Usuario(
        nome=nome,
        email=email,
        senha=senha_hash.decode("utf-8")
    )

    try:
        db.session.add(novo_usuario)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"erro": "Email já cadastrado"}), 400

    return jsonify({"message": "Usuário criado com sucesso!"}), 201


@usuarios_bp.route("", methods=["GET"])
@jwt_required()
def listar_usuarios_route():

    page = request.args.get("page", 1, type=int)
    limit = request.args.get("limit", 10, type=int)

    limit = max(1, min(limit, 100))

    nome = request.args.get("nome")
    email = request.args.get("email")

    usuarios = listar_usuarios(page, limit, nome, email)

    lista = []
    for usuario in usuarios.items:
        lista.append({
            "id": usuario.id,
            "nome": usuario.nome,
            "email": usuario.email
        })

    return jsonify({
        "page": page,
        "limit": limit,
        "total": usuarios.total,
        "pages": usuarios.pages,
        "usuarios": lista
    })

@usuarios_bp.route("/<int:id>", methods=["GET"])
@jwt_required()
def buscar_usuario(id):
    usuario = Usuario.query.get(id)

    if not usuario:
        return jsonify({"erro": "Usuário não encontrado"}), 404

    return jsonify({
        "id": usuario.id,
        "nome": usuario.nome,
        "email": usuario.email
    })

@usuarios_bp.route("/<int:id>", methods=["DELETE"])
@admin_required
def deletar_usuario(id):
    usuario = Usuario.query.get(id)

    if not usuario:
        return jsonify({"erro": "Usuário não encontrado"}), 404

    db.session.delete(usuario)
    db.session.commit()

    return jsonify({"message": "Usuário deletado com sucesso!"})

@usuarios_bp.route("/<int:id>", methods=["PUT"])
@jwt_required()
def atualizar_usuario(id):
    usuario = Usuario.query.get(id)

    if not usuario:
        return jsonify({"erro": "Usuário não encontrado"}), 404

    dados = request.get_json()

    if not dados:
        return jsonify({"erro": "Dados não enviados"}), 400

    nome = dados.get("nome")
    email = dados.get("email")

    # 🔎 Se enviou email, validar formato
    if email:
        padrao_email = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(padrao_email, email):
            return jsonify({"erro": "Email inválido"}), 422

    # 🔄 Atualização parcial
    if nome:
        usuario.nome = nome

    if email:
        usuario.email = email

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"erro": "Email já cadastrado"}), 400

    return jsonify({
        "message": "Usuário atualizado com sucesso!",
        "usuario": {
            "id": usuario.id,
            "nome": usuario.nome,
            "email": usuario.email
        }
    })