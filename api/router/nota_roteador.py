# -*- coding: utf-8 -*-
from flask import Blueprint, request
from functools import wraps
from api.middleware.jwt_middleware import JwtMiddleware
from api.middleware.nota_middleware import NotaMiddleware
from api.control.nota_control import NotaControl

class NotaRoteador:
    """
    Classe responsável por configurar as rotas da entidade Nota no Flask.
    Utiliza middlewares e controlador via injeção de dependência.
    """

    def __init__(self, jwt_middleware:JwtMiddleware, nota_middleware:NotaMiddleware, nota_control:NotaControl):
        """
        Construtor da classe.

        :param jwt_middleware: Middleware para validação de tokens JWT.
        :param nota_middleware: Middleware para validar parâmetros e corpo da requisição.
        :param nota_control: Controlador responsável pela lógica de negócio da entidade Nota.
        """
        print("⬆️  NotaRoteador.__init__()")
        self.jwt_middleware = jwt_middleware
        self.nota_middleware = nota_middleware
        self.nota_control = nota_control
        # Cria um Blueprint específico para as rotas de funcionário
        self.blueprint = Blueprint('Nota', __name__)

    def create_routes(self):
        """
        Configura as rotas da API REST para a entidade Nota.
        Cada rota aplica middlewares e chama o método correspondente do controlador.
        """

        # Rota para criar um funcionário (requer JWT e validação do corpo)
        # POST / -> cria um funcionário
        @self.blueprint.route('/', methods=['POST'])
        @self.jwt_middleware.validate_token
        @self.nota_middleware.validate_create_body
        def store():
            # Delegamos a lógica de criação ao controlador
            return self.nota_control.store()

        # Rota para atualizar um funcionário específico (requer JWT, validação do ID e corpo)
        # PUT / -> Atualiza um funcionário
        @self.blueprint.route('/<int:fre_id>', methods=['PUT'])
        @self.jwt_middleware.validate_token
        @self.nota_middleware.validate_id_param
        @self.nota_middleware.validate_create_body
        def update(fre_id):
            # Passa o objeto request e o ID ao controlador
            return self.nota_control.update(fre_id)

        # Rota para excluir um funcionário pelo ID (requer JWT e validação do ID)
        # DELETE / -> exclui um funcionário
        @self.blueprint.route('/<int:fre_id>', methods=['DELETE'])
        @self.jwt_middleware.validate_token
        @self.nota_middleware.validate_id_param
        def destroy(fre_id):
            # Chama o controlador para deletar o funcionário
            return self.nota_control.destroy(fre_id)

        # Rota para listar todos os funcionários (requer JWT)
        # GET / -> Lista todos os funcionários
        @self.blueprint.route('/', methods=['GET'])
        @self.jwt_middleware.validate_token
        def index():
            # Retorna lista de funcionários
            return self.nota_control.index()

        # Rota para buscar um funcionário específico pelo ID (requer JWT e validação do ID)
        # GET /<fre_id> -> retorna um Nota específico
        @self.blueprint.route('/<int:fre_id>', methods=['GET'])
        @self.jwt_middleware.validate_token
        @self.nota_middleware.validate_id_param
        def show(fre_id):
            # Busca funcionário pelo ID
            return self.nota_control.show(fre_id)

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
