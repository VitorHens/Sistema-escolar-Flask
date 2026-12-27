# -*- coding: utf-8 -*-
from flask import Blueprint, request
from api.middleware.jwt_middleware import JwtMiddleware
from api.middleware.professor_middleware import ProfessorMiddleware
from api.control.professor_control import ProfessorControl

class ProfessorRoteador:
    """
    Classe responsável por configurar todas as rotas da entidade Professor no Flask.

    Objetivos:
    - Criar um Blueprint isolado para as rotas de Professor.
    - Receber middlewares e controlador via injeção de dependência.
    - Aplicar autenticação JWT e validações antes de chamar o controlador.
    """

    def __init__(self, jwt_middleware: JwtMiddleware, professor_middleware: ProfessorMiddleware, professor_control: ProfessorControl):
        """
        Construtor do roteador.

        :param jwt_middleware: Middleware responsável por validar token JWT.
        :param professor_middleware: Middleware com validações específicas para Professor (ex.: validação de corpo, id).
        :param professor_control: Controlador que implementa a lógica de negócio (store, index, update, delete, show).

        Observações:
        - Blueprint é criado para permitir o registro isolado de rotas.
        - Injeção de dependência garante desacoplamento: o roteador não precisa criar middlewares ou controlador.
        """
        print("⬆️  ProfessorRoteador.__init__()")
        self.__jwt_middleware = jwt_middleware
        self.__professor_middleware = professor_middleware
        self.__professor_control = professor_control

        # Blueprint é a coleção de rotas da entidade Professor
        self.__blueprint = Blueprint('Professor', __name__)

    def create_routes(self):
        """
        Configura e retorna todas as rotas REST da entidade Professor.

        Rotas implementadas:
        - POST /        -> Cria um novo Professor
        - GET /         -> Lista todos os Professors
        - GET /<id>     -> Retorna um Professor por ID
        - PUT /<id>     -> Atualiza um Professor por ID
        - DELETE /<id>  -> Remove um Professor por ID

        Observações:
        - Cada rota aplica autenticação JWT.
        - Middlewares de validação são aplicados diretamente.
        - Para rotas que precisam do prof_id, o parâmetro vem da URI.
        """
        
        # Rota de login (não requer JWT, apenas validação do corpo da requisição)
        @self.__blueprint.route('/login', methods=['POST'])
        @self.__professor_middleware.validate_login_body
        def login():
            print("ProfessorRoteador.login()")
            # Chama o controlador para autenticar o usuário
            return self.__professor_control.login()

        # POST / -> cria um Professor
        @self.__blueprint.route('/', methods=['POST'])
        @self.__jwt_middleware.validate_token  # valida token JWT antes de executar
        @self.__professor_middleware.validate_body  # valida corpo da requisição
        def store():
            """
            Rota responsável por criar um novo Professor.
            O corpo da requisição deve conter os dados do Professor validados pelo middleware.
            """
            return self.__professor_control.store()

        # GET / -> lista todos os Professors
        @self.__blueprint.route('/', methods=['GET'])
        @self.__jwt_middleware.validate_token  # valida token JWT
        def index():
            """
            Rota responsável por listar todos os Professors cadastrados no sistema.
            """
            return self.__professor_control.index()

        # GET /<prof_id> -> retorna um Professor específico
        @self.__blueprint.route('/<int:prof_id>', methods=['GET'])
        @self.__jwt_middleware.validate_token
        @self.__professor_middleware.validate_id_param  # valida se o ID é válido
        def show(prof_id):
            """
            Rota que retorna um Professor específico pelo seu ID.

            :param prof_id: int - ID do Professor vindo da URI.
            """
            return self.__professor_control.show(prof_id)

        # PUT /<prof_id> -> atualiza um Professor
        @self.__blueprint.route('/<int:prof_id>', methods=['PUT'])
        @self.__jwt_middleware.validate_token
        @self.__professor_middleware.validate_id_param
        @self.__professor_middleware.validate_body
        def update(prof_id):
            """
            Rota que atualiza um Professor existente.

            Observações:
            - prof_id vem da URI (request.view_args['prof_id']).
            - Corpo da requisição validado pelo middleware validate_body.
            """
            return self.__professor_control.update(prof_id)

        # DELETE /<prof_id> -> remove um Professor
        @self.__blueprint.route('/<int:prof_id>', methods=['DELETE'])
        @self.__jwt_middleware.validate_token
        @self.__professor_middleware.validate_id_param
        def destroy(prof_id):
            """
            Rota que remove um Professor pelo seu ID.

            :param prof_id: int - ID do Professor a ser removido.
            """
            return self.__professor_control.destroy(prof_id)

        # Retorna o Blueprint configurado para registro na aplicação Flask
        return self.__blueprint
