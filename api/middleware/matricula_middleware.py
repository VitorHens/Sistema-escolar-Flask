# -*- coding: utf-8 -*-
from functools import wraps
from flask import request
from api.utils.error_response import ErrorResponse

class MatriculaMiddleware:
    """
    Middleware para validação de requisições relacionadas à entidade Matricula.

    Objetivos:
    - Garantir que os campos obrigatórios existam antes de chamar os métodos do Controller ou Service.
    - Lançar erros padronizados usando ErrorResponse quando a validação falhar.
    """

    def validate_create_body(self, f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 MatriculaMiddleware.validate_create_body()")
            body = request.get_json()
            
            if not isinstance(body, dict) or not isinstance(body.get('Matricula'), dict):
                raise ErrorResponse(400, "Erro na validação de dados", {"message": "O campo 'Matricula' é obrigatório!"})

            Matricula = body['Matricula']

            if not isinstance(Matricula.get('Turma'), dict) or 'tur_id' not in Matricula['Turma']:
                raise ErrorResponse(400, "Erro na validação de dados", {"message": "O campo 'Turma.tur_id' é obrigatório!"})

            if not isinstance(Matricula.get('Aluno'), dict) or 'alu_id' not in Matricula['Aluno']:
                raise ErrorResponse(400, "Erro na validação de dados", {"message": "O campo 'Aluno.alu_id' é obrigatório!"})

            return f(*args, **kwargs)
        return decorated_function

    def validate_id_param(self, f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 MatriculaMiddleware.validate_id_param()")
            if 'matr_id' not in kwargs:
                raise ErrorResponse(400, "Erro na validação de dados", {"message": "O parâmetro 'matr_id' é obrigatório!"})
            return f(*args, **kwargs)
        return decorated_function
