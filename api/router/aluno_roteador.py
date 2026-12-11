# -*- coding: utf-8 -*-
from flask import Blueprint, request
from api.middleware.jwt_middleware import JwtMiddleware
from api.middleware.aluno_middleware import AlunoMiddleware
from api.control.aluno_control import AlunoControl

class AlunoRoteador:
    """
    Classe responsável por configurar todas as rotas da entidade Aluno no Flask.

    Objetivos:
    - Criar um Blueprint isolado para as rotas de Aluno.
    - Receber middlewares e controlador via injeção de dependência.
    - Aplicar autenticação JWT e validações antes de chamar o controlador.
    """

    def __init__(self, jwt_middleware: JwtMiddleware, aluno_middleware: AlunoMiddleware, aluno_control: AlunoControl):
        """
        Construtor do roteador.

        :param jwt_middleware: Middleware responsável por validar token JWT.
        :param aluno_middleware: Middleware com validações específicas para Aluno (ex.: validação de corpo, id).
        :param aluno_control: Controlador que implementa a lógica de negócio (store, index, update, delete, show).

        Observações:
        - Blueprint é criado para permitir o registro isolado de rotas.
        - Injeção de dependência garante desacoplamento: o roteador não precisa criar middlewares ou controlador.
        """
        print("⬆️  AlunoRoteador.__init__()")
        self.__jwt_middleware = jwt_middleware
        self.__aluno_middleware = aluno_middleware
        self.__aluno_control = aluno_control

        # Blueprint é a coleção de rotas da entidade Aluno
        self.__blueprint = Blueprint('Aluno', __name__)

    def create_routes(self):
        """
        Configura e retorna todas as rotas REST da entidade Aluno.

        Rotas implementadas:
        - POST /        -> Cria um novo Aluno
        - GET /         -> Lista todos os Alunos
        - GET /<id>     -> Retorna um Aluno por ID
        - PUT /<id>     -> Atualiza um Aluno por ID
        - DELETE /<id>  -> Remove um Aluno por ID

        Observações:
        - Cada rota aplica autenticação JWT.
        - Middlewares de validação são aplicados diretamente.
        - Para rotas que precisam do alu_id, o parâmetro vem da URI.
        """

        # POST / -> cria um Aluno
        @self.__blueprint.route('/', methods=['POST'])
        @self.__jwt_middleware.validate_token  # valida token JWT antes de executar
        @self.__aluno_middleware.validate_body  # valida corpo da requisição
        def store():
            """
            Rota responsável por criar um novo Aluno.
            O corpo da requisição deve conter os dados do Aluno validados pelo middleware.
            """
            return self.__aluno_control.store()

        # GET / -> lista todos os Alunos
        @self.__blueprint.route('/', methods=['GET'])
        @self.__jwt_middleware.validate_token  # valida token JWT
        def index():
            """
            Rota responsável por listar todos os Alunos cadastrados no sistema.
            """
            return self.__aluno_control.index()

        # GET /<alu_id> -> retorna um Aluno específico
        @self.__blueprint.route('/<int:alu_id>', methods=['GET'])
        @self.__jwt_middleware.validate_token
        @self.__aluno_middleware.validate_id_param  # valida se o ID é válido
        def show(alu_id):
            """
            Rota que retorna um Aluno específico pelo seu ID.

            :param alu_id: int - ID do Aluno vindo da URI.
            """
            return self.__aluno_control.show(alu_id)

        # PUT /<alu_id> -> atualiza um Aluno
        @self.__blueprint.route('/<int:alu_id>', methods=['PUT'])
        @self.__jwt_middleware.validate_token
        @self.__aluno_middleware.validate_id_param
        @self.__aluno_middleware.validate_body
        def update(alu_id):
            """
            Rota que atualiza um Aluno existente.

            Observações:
            - alu_id vem da URI (request.view_args['alu_id']).
            - Corpo da requisição validado pelo middleware validate_body.
            """
            return self.__aluno_control.update(alu_id)

        # DELETE /<alu_id> -> remove um Aluno
        @self.__blueprint.route('/<int:alu_id>', methods=['DELETE'])
        @self.__jwt_middleware.validate_token
        @self.__aluno_middleware.validate_id_param
        def destroy(alu_id):
            """
            Rota que remove um Aluno pelo seu ID.

            :param alu_id: int - ID do Aluno a ser removido.
            """
            return self.__aluno_control.destroy(alu_id)

        # Retorna o Blueprint configurado para registro na aplicação Flask
        return self.__blueprint
