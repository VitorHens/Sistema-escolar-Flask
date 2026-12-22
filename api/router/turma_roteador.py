# -*- coding: utf-8 -*-
from flask import Blueprint, request
from functools import wraps
from api.middleware.jwt_middleware import JwtMiddleware
from api.middleware.turma_middleware import TurmaMiddleware
from api.control.turma_control import TurmaControl

class TurmaRoteador:
    """
    Classe responsável por configurar as rotas da entidade Turma no Flask.
    Utiliza middlewares e controlador via injeção de dependência.
    """

    def __init__(self, jwt_middleware:JwtMiddleware, turma_middleware:TurmaMiddleware, turma_control:TurmaControl):
        """
        Construtor da classe.

        :param jwt_middleware: Middleware para validação de tokens JWT.
        :param turma_middleware: Middleware para validar parâmetros e corpo da requisição.
        :param turma_control: Controlador responsável pela lógica de negócio da entidade Turma.
        """
        print("⬆️  TurmaRoteador.__init__()")
        self.jwt_middleware = jwt_middleware
        self.turma_middleware = turma_middleware
        self.turma_control = turma_control
        # Cria um Blueprint específico para as rotas de funcionário
        self.blueprint = Blueprint('Turma', __name__)

    def create_routes(self):
        """
        Configura as rotas da API REST para a entidade Turma.
        Cada rota aplica middlewares e chama o método correspondente do controlador.
        """

        # Rota para criar um funcionário (requer JWT e validação do corpo)
        # POST / -> cria um funcionário
        @self.blueprint.route('/', methods=['POST'])
        @self.jwt_middleware.validate_token
        @self.turma_middleware.validate_create_body
        def store():
            # Delegamos a lógica de criação ao controlador
            return self.turma_control.store()

        # Rota para atualizar um funcionário específico (requer JWT, validação do ID e corpo)
        # PUT / -> Atualiza um funcionário
        @self.blueprint.route('/<int:tur_id>', methods=['PUT'])
        @self.jwt_middleware.validate_token
        @self.turma_middleware.validate_id_param
        @self.turma_middleware.validate_create_body
        def update(tur_id):
            # Passa o objeto request e o ID ao controlador
            return self.turma_control.update(tur_id)

        # Rota para excluir um funcionário pelo ID (requer JWT e validação do ID)
        # DELETE / -> exclui um funcionário
        @self.blueprint.route('/<int:tur_id>', methods=['DELETE'])
        @self.jwt_middleware.validate_token
        @self.turma_middleware.validate_id_param
        def destroy(tur_id):
            # Chama o controlador para deletar o funcionário
            return self.turma_control.destroy(tur_id)

        # Rota para listar todos os funcionários (requer JWT)
        # GET / -> Lista todos os funcionários
        @self.blueprint.route('/', methods=['GET'])
        @self.jwt_middleware.validate_token
        def index():
            # Retorna lista de funcionários
            return self.turma_control.index()

        # Rota para buscar um funcionário específico pelo ID (requer JWT e validação do ID)
        # GET /<tur_id> -> retorna um Turma específico
        @self.blueprint.route('/<int:tur_id>', methods=['GET'])
        @self.jwt_middleware.validate_token
        @self.turma_middleware.validate_id_param
        def show(tur_id):
            # Busca funcionário pelo ID
            return self.turma_control.show(tur_id)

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
