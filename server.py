import os
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

import mysql.connector
from werkzeug.exceptions import HTTPException, NotFound

from api.database.mysql_database import MysqlDatabase
from api.utils.error_response import ErrorResponse


# Middlewares
from api.middleware.jwt_middleware import JwtMiddleware
from api.middleware.aluno_middleware import AlunoMiddleware
from api.middleware.disciplina_middleware import DisciplinaMiddleware
from api.middleware.matricula_middleware import MatriculaMiddleware
from api.middleware.nota_middleware import NotaMiddleware
from api.middleware.professor_middleware import ProfessorMiddleware
from api.middleware.turma_middleware import TurmaMiddleware

# Controls
from api.control.aluno_control import AlunoControl
from api.control.disciplina_control import DisciplinaControl
from api.control.matricula_control import MatriculaControl
from api.control.nota_control import NotaControl
from api.control.professor_control import ProfessorControl
from api.control.turma_control import TurmaControl

# Services
from api.service.aluno_service import AlunoService
from api.service.disciplina_service import DisciplinaService
from api.service.matricula_service import MatriculaService
from api.service.nota_service import NotaService
from api.service.professor_service import ProfessorService
from api.service.turma_service import TurmaService

# DAOs
from api.dao.aluno_dao import AlunoDAO
from api.dao.disciplina_dao import DisciplinaDAO
from api.dao.matricula_dao import MatriculaDAO
from api.dao.nota_dao import NotaDAO
from api.dao.professor_dao import ProfessorDAO
from api.dao.turma_dao import TurmaDAO

# Routers
from api.router.aluno_roteador import AlunoRoteador
from api.router.disciplina_roteador import DisciplinaRoteador
from api.router.matricula_roteador import MatriculaRoteador
from api.router.nota_roteador import NotaRoteador
from api.router.professor_roteador import ProfessorRoteador
from api.router.turma_roteador import TurmaRoteador




class Server:
    """
    Classe principal do servidor Flask.

    Responsável por inicializar middlewares, roteadores e gerenciar a aplicação.
    """

    def __init__(self, porta: int = 8080):
        # 🔹 Porta em que o servidor irá rodar
        self.__porta = porta

        # 🔹 Instância Flask, configurando pasta de arquivos estáticos
        self.__app = Flask(__name__, static_folder="public", static_url_path="")
        self.__app.url_map.strict_slashes = False

        @self.__app.before_request
        def adaptar_formulario():
            """Aceita os nomes de campos usados pela interface compartilhada com Node."""
            if not request.is_json or request.method not in ("POST", "PUT"):
                return
            body = request.get_json()
            if not isinstance(body, dict):
                return
            for entidade in ("Aluno", "Professor", "Disciplina", "Turma", "Matricula", "Nota"):
                if entidade.lower() in body and entidade not in body:
                    body[entidade] = body.pop(entidade.lower())
                registro = body.get(entidade)
                if not isinstance(registro, dict):
                    continue
                for chave in ("aluno", "turma", "professor", "disciplina"):
                    if chave in registro:
                        registro.setdefault(chave.capitalize(), registro.pop(chave))
                if entidade == "Nota":
                    if "fre" in registro:
                        registro.setdefault("frequencia", registro["fre"])
                    if "matr_id" in registro:
                        registro.setdefault("Matricula", {"matr_id": registro["matr_id"]})

        # 🔹 Configuração de CORS (Cross-Origin Resource Sharing)
        #    Permite que clientes de outros domínios/portas acessem sua API
        #    Exemplo: permitir todos os domínios (somente para desenvolvimento)
        CORS(self.__app, resources={r"/*": {"origins": "*"}})

        # 🔹 Middlewares
        self.__jwt_middleware = JwtMiddleware()
        self.__aluno_middleware = AlunoMiddleware()
        self.__matricula_middleware = MatriculaMiddleware()
        self.__disciplina_middleware = DisciplinaMiddleware()
        self.__nota_middleware = NotaMiddleware()
        self.__professor_middleware = ProfessorMiddleware()
        self.__turma_middleware = TurmaMiddleware()

        # 🔹 DAOs, Services e Controls serão inicializados após conexão com DB
        self.__aluno_dao = None
        self.__matricula_dao = None
        self.__disciplina_dao = None
        self.__nota_dao = None
        self.__professor_dao = None
        self.__turma_dao = None

        self.__aluno_service = None
        self.__matricula_service = None
        self.__disciplina_service = None
        self.__nota_service = None
        self.__professor_service = None
        self.__turma_service = None

        self.__aluno_control = None
        self.__matricula_control = None
        self.__disciplina_control = None
        self.__nota_control = None
        self.__professor_control = None
        self.__turma_control = None

        # 🔹 Conexão global com o banco
        self.__db_connection = None

    def init(self):
        """
        Inicializa a aplicação:
        - Conexão com o banco
        - Middlewares
        - Roteadores
        """
        # Middleware para parsing JSON já é nativo do Flask
        # Middleware para arquivos estáticos já configurado na criação do Flask

        # 🔹 Middleware de log antes das rotas
        self.__app.add_url_rule("/", "inicio", lambda: self.__app.send_static_file("Login.html"))

        # 🔹 Conexão global com MySQL (injeção de dependência)
        self.__db_connection = MysqlDatabase(
            pool_name="pool_rh",
            pool_size=10,
            host="127.0.0.1",
            user="root",
            password=os.environ.get("DB_PASSWORD"),
            database=os.getenv("DB_NAME", "universidadeWeb"),
            port=int(os.getenv("DB_PORT", "3306"))
        )

        self.__db_connection.connect()

        # 🔹 Configuração do módulo aluno
        self.__setup_aluno()

        # 🔹 Inicializa primeiro os módulos dos quais outros dependem
        self.__setup_disciplina()
        self.__setup_professor()
        self.__setup_turma()
        self.__setup_matricula()
        self.__setup_nota()

        # 🔹 Middleware global de tratamento de erros
        self.__error_middleware()

    def __setup_aluno(self):
        """Configura o módulo aluno (DAO, Service, Control, Router)"""
        print("⬆️  Setup aluno")

        # DAO recebe conexão global com o banco (injeção de dependência)
        self.__aluno_dao = AlunoDAO(self.__db_connection)

        # Service recebe DAO (injeção de dependência)
        self.__aluno_service = AlunoService(self.__aluno_dao)

        # Controller recebe Service (injeção de dependência)
        self.__aluno_control = AlunoControl(self.__aluno_service)

        # Router recebe Controller + Middlewares
        aluno_router = AlunoRoteador(
            self.__jwt_middleware,
            self.__aluno_middleware,
            self.__aluno_control
        )

        # Registra rotas da entidade aluno
        self.__app.register_blueprint(aluno_router.create_routes(), url_prefix="/api/v1/alunos")

    def __setup_matricula(self):
        """Configura o módulo Matricula (DAO, Service, Control, Router)"""
        print("⬆️  Setup Matricula")

        # DAO recebe conexão global com o banco (injeção de dependência)
        self.__matricula_dao = MatriculaDAO(self.__db_connection)

        # 🔹 Garante que AlunoDAO existe (dependência cruzada)
        if self.__aluno_dao is None:
            self.__aluno_dao = AlunoDAO(self.__db_connection)

        # Service recebe DAOs via injeção de dependência
        self.__matricula_service = MatriculaService(
            self.__matricula_dao,
            self.__turma_dao,
            self.__aluno_dao
        )

        # Controller recebe Service
        self.__matricula_control = MatriculaControl(self.__matricula_service)

        # Router recebe Controller + Middlewares
        matricula_router = MatriculaRoteador(
            self.__jwt_middleware,
            self.__matricula_middleware,
            self.__matricula_control
        )

        # Registra rotas da entidade Matricula
        self.__app.register_blueprint(matricula_router.create_routes(), url_prefix="/api/v1/matriculas")

    def __setup_disciplina(self):
        """Configura o módulo disciplina (DAO, Service, Control, Router)"""
        print("⬆️  Setup Disciplina")

        # DAO
        self.__disciplina_dao = DisciplinaDAO(self.__db_connection)

        # Service
        self.__disciplina_service = DisciplinaService(
            self.__disciplina_dao
        )

        # Control
        self.__disciplina_control = DisciplinaControl(
            self.__disciplina_service
        )

        # Router
        disciplina_router = DisciplinaRoteador(
            self.__jwt_middleware,
            self.__disciplina_middleware,
            self.__disciplina_control
        )

        # Registra as rotas
        self.__app.register_blueprint(
            disciplina_router.create_routes(),
            url_prefix="/api/v1/disciplinas"
        )

    def __setup_nota(self):
        """Configura o módulo nota (DAO, Service, Control, Router)"""
        print("⬆️  Setup Nota")

        # DAO
        self.__nota_dao = NotaDAO(self.__db_connection)

        # Service
        self.__nota_service = NotaService(
            self.__nota_dao,
            self.__matricula_dao
        )

        # Control
        self.__nota_control = NotaControl(
            self.__nota_service
        )

        # Router
        nota_router = NotaRoteador(
            self.__jwt_middleware,
            self.__nota_middleware,
            self.__nota_control
        )

        # Registra as rotas
        self.__app.register_blueprint(
            nota_router.create_routes(),
            url_prefix="/api/v1/notas"
        )

    def __setup_professor(self):
        """Configura o módulo professor (DAO, Service, Control, Router)"""
        print("⬆️  Setup Professor")

        # DAO
        self.__professor_dao = ProfessorDAO(
            self.__db_connection
        )

        # Service
        self.__professor_service = ProfessorService(
            self.__professor_dao
        )

        # Control
        self.__professor_control = ProfessorControl(
            self.__professor_service
        )

        # Router
        professor_router = ProfessorRoteador(
            self.__jwt_middleware,
            self.__professor_middleware,
            self.__professor_control
        )

        # Registra as rotas
        self.__app.register_blueprint(
            professor_router.create_routes(),
            url_prefix="/api/v1/professores"
        )

    def __setup_turma(self):
        """Configura o módulo turma (DAO, Service, Control, Router)"""
        print("⬆️  Setup Turma")

        # DAO
        self.__turma_dao = TurmaDAO(
            self.__db_connection
        )

        # Service
        self.__turma_service = TurmaService(
            self.__turma_dao,
            self.__disciplina_dao,
            self.__professor_dao
        )

        # Control
        self.__turma_control = TurmaControl(
            self.__turma_service
        )

        # Router
        turma_router = TurmaRoteador(
            self.__jwt_middleware,
            self.__turma_middleware,
            self.__turma_control
        )

        # Registra as rotas
        self.__app.register_blueprint(
            turma_router.create_routes(),
            url_prefix="/api/v1/turmas"
        )

    def __error_middleware(self):
        @self.__app.errorhandler(Exception)
        def handle_error(error):
            if isinstance(error, ErrorResponse):
                status = error.httpCode
                details = getattr(error, "error", None)
                message = (details.get("message") if isinstance(details, dict) else None) or str(error)
            elif isinstance(error, HTTPException):
                status, message = error.code, error.description
            elif isinstance(error, mysql.connector.IntegrityError):
                status = 409
                message = {1062: "Registro já cadastrado.", 1451: "Existem registros vinculados a este cadastro.",
                           1452: "O cadastro relacionado não existe."}.get(error.errno, "Conflito de dados.")
            elif isinstance(error, ValueError):
                status, message = 400, str(error)
            else:
                status, message = 500, "Erro interno no servidor."
            if status >= 500:
                self.__app.logger.exception("Erro interno")
                message = "Erro interno no servidor."
            return jsonify(success=False, message=message, error={"message": message, "code": status}), status

    def run(self):
        """Inicia o servidor Flask na porta configurada"""
        print(f"🚀 Servidor rodando em: http://localhost:{self.__porta}/Login.html")
        # ⚠️ debug=False é necessário para que o errorhandler global capture exceções
        self.__app.run(port=self.__porta, debug=False)
