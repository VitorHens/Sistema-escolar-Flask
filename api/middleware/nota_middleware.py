# -*- coding: utf-8 -*-
from functools import wraps
from flask import request
from api.utils.error_response import ErrorResponse

class NotaMiddleware:
    """
    Middleware para validação de requisições relacionadas à entidade Nota.

    Objetivos:
    - Garantir que os campos obrigatórios existam antes de chamar os métodos do Controller ou Service.
    - Lançar erros padronizados usando ErrorResponse quando a validação falhar.
    """

    def validate_create_body(self, f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 NotaMiddleware.validate_create_body()")
            body = request.get_json()
            
            if not isinstance(body, dict) or not isinstance(body.get('Nota'), dict):
                raise ErrorResponse(400, "Erro na validação de dados", {"message": "O campo 'Nota' é obrigatório!"})

            Nota = body['Nota']

            # Apenas verificar existência dos campos obrigatórios
            campos_obrigatorios = ["nota", "frequencia"]
            for campo in campos_obrigatorios:
                if campo not in Nota:
                    raise ErrorResponse(400, "Erro na validação de dados", {"message": f"O campo '{campo}' é obrigatório!"})


            if not isinstance(Nota.get('Matricula'), dict) or 'matr_id' not in Nota['Matricula']:
                raise ErrorResponse(400, "Erro na validação de dados", {"message": "O campo 'Matricula.matr_id' é obrigatório!"})

            return f(*args, **kwargs)
        return decorated_function

    def validate_id_param(self, f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            print("🔷 NotaMiddleware.validate_id_param()")
            if 'fre_id' not in kwargs:
                raise ErrorResponse(400, "Erro na validação de dados", {"message": "O parâmetro 'fre_id' é obrigatório!"})
            return f(*args, **kwargs)
        return decorated_function
