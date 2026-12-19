# -*- coding: utf-8 -*-
from flask import Blueprint, request
from api.middleware.jwt_middleware import JwtMiddleware
from api.middleware.disciplina_middleware import DisciplinaMiddleware
from api.control.disciplina_control import DisciplinaControl

class DisciplinaRoteador:
    """
    Classe responsável por configurar todas as rotas da entidade Disciplina no Flask.

    Objetivos:
    - Criar um Blueprint isolado para as rotas de Disciplina.
    - Receber middlewares e controlador via injeção de dependência.
    - Aplicar autenticação JWT e validações antes de chamar o controlador.
    """

    def __init__(self, jwt_middleware: JwtMiddleware, disciplina_middleware: DisciplinaMiddleware, disciplina_control: DisciplinaControl):
        """
        Construtor do roteador.

        :param jwt_middleware: Middleware responsável por validar token JWT.
        :param disciplina_middleware: Middleware com validações específicas para Disciplina (ex.: validação de corpo, id).
        :param disciplina_control: Controlador que implementa a lógica de negócio (store, index, update, delete, show).

        Observações:
        - Blueprint é criado para permitir o registro isolado de rotas.
        - Injeção de dependência garante desacoplamento: o roteador não precisa criar middlewares ou controlador.
        """
        print("⬆️  DisciplinaRoteador.__init__()")
        self.__jwt_middleware = jwt_middleware
        self.__disciplina_middleware = disciplina_middleware
        self.__disciplina_control = disciplina_control

        # Blueprint é a coleção de rotas da entidade Disciplina
        self.__blueprint = Blueprint('Disciplina', __name__)

    def create_routes(self):
        """
        Configura e retorna todas as rotas REST da entidade Disciplina.

        Rotas implementadas:
        - POST /        -> Cria um novo Disciplina
        - GET /         -> Lista todos os Disciplinas
        - GET /<id>     -> Retorna um Disciplina por ID
        - PUT /<id>     -> Atualiza um Disciplina por ID
        - DELETE /<id>  -> Remove um Disciplina por ID

        Observações:
        - Cada rota aplica autenticação JWT.
        - Middlewares de validação são aplicados diretamente.
        - Para rotas que precisam do dis_id, o parâmetro vem da URI.
        """

        # POST / -> cria um Disciplina
        @self.__blueprint.route('/', methods=['POST'])
        @self.__jwt_middleware.validate_token  # valida token JWT antes de executar
        @self.__disciplina_middleware.validate_body  # valida corpo da requisição
        def store():
            """
            Rota responsável por criar um novo Disciplina.
            O corpo da requisição deve conter os dados do Disciplina validados pelo middleware.
            """
            return self.__disciplina_control.store()

        # GET / -> lista todos os Disciplinas
        @self.__blueprint.route('/', methods=['GET'])
        @self.__jwt_middleware.validate_token  # valida token JWT
        def index():
            """
            Rota responsável por listar todos os Disciplinas cadastrados no sistema.
            """
            return self.__disciplina_control.index()

        # GET /<dis_id> -> retorna um Disciplina específico
        @self.__blueprint.route('/<int:dis_id>', methods=['GET'])
        @self.__jwt_middleware.validate_token
        @self.__disciplina_middleware.validate_id_param  # valida se o ID é válido
        def show(dis_id):
            """
            Rota que retorna um Disciplina específico pelo seu ID.

            :param dis_id: int - ID do Disciplina vindo da URI.
            """
            return self.__disciplina_control.show()

        # PUT /<dis_id> -> atualiza um Disciplina
        @self.__blueprint.route('/<int:dis_id>', methods=['PUT'])
        @self.__jwt_middleware.validate_token
        @self.__disciplina_middleware.validate_id_param
        @self.__disciplina_middleware.validate_body
        def update(dis_id):
            """
            Rota que atualiza um Disciplina existente.

            Observações:
            - dis_id vem da URI (request.view_args['dis_id']).
            - Corpo da requisição validado pelo middleware validate_body.
            """
            return self.__disciplina_control.update()

        # DELETE /<dis_id> -> remove um Disciplina
        @self.__blueprint.route('/<int:dis_id>', methods=['DELETE'])
        @self.__jwt_middleware.validate_token
        @self.__disciplina_middleware.validate_id_param
        def destroy(dis_id):
            """
            Rota que remove um Disciplina pelo seu ID.

            :param dis_id: int - ID do Disciplina a ser removido.
            """
            return self.__disciplina_control.destroy()

        # Retorna o Blueprint configurado para registro na aplicação Flask
        return self.__blueprint
