from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt
from functools import wraps

def admin_required(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        claims = get_jwt()

        if claims.get("role") != "admin":
            return jsonify({"erro": "Acesso negado"}), 403

        return fn(*args, **kwargs)

    return wrapper