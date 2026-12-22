# -*- coding: utf-8 -*-
from functools import wraps
from flask import request
from api.utils.error_response import ErrorResponse

class TurmaMiddleware:
    """
    Middleware para validação de requisições relacionadas à entidade Turma.

    Objetivos:
    - Garantir que os campos obrigatórios existam antes de chamar os métodos do Controller ou Service.
    - Lançar erros padronizados usando ErrorResponse quando a validação falhar.
    """

    def validate_create_body(self, f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 TurmaMiddleware.validate_create_body()")
            body = request.get_json()
            
            if not isinstance(body, dict) or not isinstance(body.get('Turma'), dict):
                raise ErrorResponse(400, "Erro na validação de dados", {"message": "O campo 'Turma' é obrigatório!"})

            Turma = body['Turma']

            if not isinstance(Turma.get('Disciplina'), dict) or 'dis_id' not in Turma['Disciplina']:
                raise ErrorResponse(400, "Erro na validação de dados", {"message": "O campo 'Disciplina.dis_id' é obrigatório!"})

            if not isinstance(Turma.get('Professor'), dict) or 'prof_id' not in Turma['Professor']:
                raise ErrorResponse(400, "Erro na validação de dados", {"message": "O campo 'Professor.prof_id' é obrigatório!"})

            return f(*args, **kwargs)
        return decorated_function

    def validate_id_param(self, f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 TurmaMiddleware.validate_id_param()")
            if 'tur_id' not in kwargs:
                raise ErrorResponse(400, "Erro na validação de dados", {"message": "O parâmetro 'tur_id' é obrigatório!"})
            return f(*args, **kwargs)
        return decorated_function
