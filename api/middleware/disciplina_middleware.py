# -*- coding: utf-8 -*-
from functools import wraps
from flask import request
from api.utils.error_response import ErrorResponse

class DisciplinaMiddleware:
    """
    Middleware para validação de requisições relacionadas à entidade Disciplina.

    Objetivos:
    - Garantir que os dados obrigatórios estejam presentes antes de chamar
      os métodos do Controller ou Service.
    - Lançar erros padronizados usando ErrorResponse quando a validação falhar.
    """

    def validate_body(self, f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 DisciplinaMiddleware.validate_body()")
            body = request.get_json()

            if not isinstance(body, dict) or not isinstance(body.get('Disciplina'), dict):
                raise ErrorResponse(
                    400, "Erro na validação de dados",
                    {"message": "O campo 'Disciplina' é obrigatório!"}
                )

            Disciplina = body['Disciplina']
            if 'dis_nome' not in Disciplina:
                raise ErrorResponse(
                    400, "Erro na validação de dados",
                    {"message": "O campo 'dis_nome' é obrigatório!"}
                )

            return f(*args, **kwargs)
        return decorated_function

    def validate_id_param(self, f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 DisciplinaMiddleware.validate_id_param()")
            if 'dis_id' not in kwargs:
                raise ErrorResponse(
                    400, "Erro na validação de dados",
                    {"message": "O parâmetro 'dis_id' é obrigatório!"}
                )
            return f(*args, **kwargs)
        return decorated_function
