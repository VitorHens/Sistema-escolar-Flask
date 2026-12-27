from flask import request, jsonify
from functools import wraps
from api.http.meu_token_jwt import MeuTokenJWT


class JwtMiddleware:
    """Middleware Flask para validação de tokens JWT"""

    def validate_token(self, f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 JwtMiddleware.validate_token()")
            authorization = request.headers.get("Authorization", None)
            jwt_instance = MeuTokenJWT()

            if jwt_instance.validarToken(authorization):
                return f(*args, **kwargs)
            else:
                return jsonify({"status": False, "msg": "token inválido"}), 401

        return decorated_function
