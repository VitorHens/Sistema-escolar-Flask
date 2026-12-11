# -*- coding: utf-8 -*-
from functools import wraps
from flask import request
from api.utils.error_response import ErrorResponse

class ProfessorMiddleware:
    """
    Middleware para validação de requisições relacionadas à entidade Professor.

    Objetivos:
    - Garantir que os dados obrigatórios estejam presentes antes de chamar
      os métodos do Controller ou Service.
    - Lançar erros padronizados usando ErrorResponse quando a validação falhar.
    """

    def validate_body(self, f):
        """
        Decorator para validar o corpo da requisição (JSON) para operações de Professor.

        Verifica apenas a existência:
        - O objeto 'Professor' existe
        - O campo obrigatório 'prof_nome' está presente
        """
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 ProfessorMiddleware.validate_body()")
            body = request.get_json()

            if not body or 'Professor' not in body:
                raise ErrorResponse(
                    400, "Erro na validação de dados",
                    {"message": "O campo 'Professor' é obrigatório!"}
                )

            Professor = body['Professor']
            if 'prof_nome' not in Professor:
                raise ErrorResponse(
                    400, "Erro na validação de dados",
                    {"message": "O campo 'prof_nome' é obrigatório!"}
                )

            return f(*args, **kwargs)
        return decorated_function

    def validate_login_body(self, f):
        """
        Decorator para validar o corpo da requisição para login de um funcionário.

        Verifica apenas a existência:
        - O objeto 'Professor' existe
        - Campos obrigatórios: email, senha
        """
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 ProfessorMiddleware.validate_login_body()")
            body = request.get_json()

            if not body or 'Professor' not in body:
                raise ErrorResponse(400, "Erro na validação de dados", {"message": "O campo 'Professor' é obrigatório!"})

            Professor = body['Professor']

            campos_obrigatorios = ["prof_nome", "prof_id"]
            for campo in campos_obrigatorios:
                if campo not in Professor:
                    raise ErrorResponse(400, "Erro na validação de dados", {"message": f"O campo '{campo}' é obrigatório!"})

            return f(*args, **kwargs)
        return decorated_function

    def validate_id_param(self, f):
        """
        Decorator para validar o parâmetro de rota 'prof_id'.

        Verifica apenas a existência do parâmetro.
        """
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 ProfessorMiddleware.validate_id_param()")
            if 'prof_id' not in kwargs:
                raise ErrorResponse(
                    400, "Erro na validação de dados",
                    {"message": "O parâmetro 'prof_id' é obrigatório!"}
                )
            return f(*args, **kwargs)
        return decorated_function
