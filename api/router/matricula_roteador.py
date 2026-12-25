# -*- coding: utf-8 -*-
from flask import Blueprint, request
from functools import wraps
from api.middleware.jwt_middleware import JwtMiddleware
from api.middleware.matricula_middleware import MatriculaMiddleware
from api.control.matricula_control import MatriculaControl

class MatriculaRoteador:
    """
    Classe responsável por configurar as rotas da entidade Matricula no Flask.
    Utiliza middlewares e controlador via injeção de dependência.
    """

    def __init__(self, jwt_middleware:JwtMiddleware, matricula_middleware:MatriculaMiddleware, matricula_control:MatriculaControl):
        """
        Construtor da classe.

        :param jwt_middleware: Middleware para validação de tokens JWT.
        :param matricula_middleware: Middleware para validar parâmetros e corpo da requisição.
        :param matricula_control: Controlador responsável pela lógica de negócio da entidade Matricula.
        """
        print("⬆️  MatriculaRoteador.__init__()")
        self.jwt_middleware = jwt_middleware
        self.matricula_middleware = matricula_middleware
        self.matricula_control = matricula_control
        # Cria um Blueprint específico para as rotas de funcionário
        self.blueprint = Blueprint('Matricula', __name__)

    def create_routes(self):
        """
        Configura as rotas da API REST para a entidade Matricula.
        Cada rota aplica middlewares e chama o método correspondente do controlador.
        """

        # Rota para criar um funcionário (requer JWT e validação do corpo)
        # POST / -> cria um funcionário
        @self.blueprint.route('/', methods=['POST'])
        @self.jwt_middleware.validate_token
        @self.matricula_middleware.validate_create_body
        def store():
            # Delegamos a lógica de criação ao controlador
            return self.matricula_control.store()

        # Rota para atualizar um funcionário específico (requer JWT, validação do ID e corpo)
        # PUT / -> Atualiza um funcionário
        @self.blueprint.route('/<int:matr_id>', methods=['PUT'])
        @self.jwt_middleware.validate_token
        @self.matricula_middleware.validate_id_param
        @self.matricula_middleware.validate_create_body
        def update(matr_id):
            # Passa o objeto request e o ID ao controlador
            return self.matricula_control.update(matr_id)

        # Rota para excluir um funcionário pelo ID (requer JWT e validação do ID)
        # DELETE / -> exclui um funcionário
        @self.blueprint.route('/<int:matr_id>', methods=['DELETE'])
        @self.jwt_middleware.validate_token
        @self.matricula_middleware.validate_id_param
        def destroy(matr_id):
            # Chama o controlador para deletar o funcionário
            return self.matricula_control.destroy(matr_id)

        # Rota para listar todos os funcionários (requer JWT)
        # GET / -> Lista todos os funcionários
        @self.blueprint.route('/', methods=['GET'])
        @self.jwt_middleware.validate_token
        def index():
            # Retorna lista de funcionários
            return self.matricula_control.index()

        # Rota para buscar um funcionário específico pelo ID (requer JWT e validação do ID)
        # GET /<matr_id> -> retorna um Matricula específico
        @self.blueprint.route('/<int:matr_id>', methods=['GET'])
        @self.jwt_middleware.validate_token
        @self.matricula_middleware.validate_id_param
        def show(matr_id):
            # Busca funcionário pelo ID
            return self.matricula_control.show(matr_id)

        # Retorna o blueprint configurado, para ser registrado no app Flask
        return self.blueprint

    def _flask_decorator(self, middleware_func):
        """
        Converte funções de middleware estilo Node.js em decorators Flask.
        Isso permite reaproveitar middlewares que recebem 'request' como parâmetro.
        
        :param middleware_func: Função middleware que recebe 'request'.
        :return: Decorator compatível com Flask.
        """
        def decorator(f):
            @wraps(f)
            def wrapper(*args, **kwargs):
                # Executa o middleware antes de chamar a função original
                middleware_func(request)
                return f(*args, **kwargs)
            return wrapper
        return decorator
