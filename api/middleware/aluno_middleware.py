# -*- coding: utf-8 -*-
from functools import wraps
from flask import request
from api.utils.error_response import ErrorResponse

class AlunoMiddleware:
    """
    Middleware para validação de requisições relacionadas à entidade Aluno.

    Objetivos:
    - Garantir que os dados obrigatórios estejam presentes antes de chamar
      os métodos do Controller ou Service.
    - Lançar erros padronizados usando ErrorResponse quando a validação falhar.
    """

    def validate_body(self, f):
        """
        Decorator para validar o corpo da requisição (JSON) para operações de Aluno.

        Verifica apenas a existência:
        - O objeto 'Aluno' existe
        - O campo obrigatório 'alu_nome' está presente
        """
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 AlunoMiddleware.validate_body()")
            body = request.get_json()

            if not body or 'Aluno' not in body:
                raise ErrorResponse(
                    400, "Erro na validação de dados",
                    {"message": "O campo 'Aluno' é obrigatório!"}
                )

            Aluno = body['Aluno']
            if 'alu_nome' not in Aluno:
                raise ErrorResponse(
                    400, "Erro na validação de dados",
                    {"message": "O campo 'alu_nome' é obrigatório!"}
                )

            return f(*args, **kwargs)
        return decorated_function

    def validate_id_param(self, f):
        """
        Decorator para validar o parâmetro de rota 'alu_id'.

        Verifica apenas a existência do parâmetro.
        """
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 AlunoMiddleware.validate_id_param()")
            if 'alu_id' not in kwargs:
                raise ErrorResponse(
                    400, "Erro na validação de dados",
                    {"message": "O parâmetro 'alu_id' é obrigatório!"}
                )
            return f(*args, **kwargs)
        return decorated_function
