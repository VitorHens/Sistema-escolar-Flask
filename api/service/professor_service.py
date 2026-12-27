# -*- coding: utf-8 -*-
from api.dao.professor_dao import ProfessorDAO
from api.model.professor import Professor as ProfessorModel
from api.utils.error_response import ErrorResponse
from api.http.meu_token_jwt import MeuTokenJWT

"""
Classe responsável pela camada de serviço para a entidade Professor.

Observações sobre injeção de dependência:
- O ProfessorService recebe uma instância de ProfessorDAO via construtor.
- Isso segue o padrão de injeção de dependência, tornando o serviço desacoplado
  do DAO concreto, facilitando testes unitários e substituição por mocks.
"""
class ProfessorService:
    def __init__(self, professor_dao_dependency: ProfessorDAO):
        """
        Construtor da classe ProfessorService

        :param Professor_dao_dependency: ProfessorDAO - Instância de ProfessorDAO
        """
        print("⬆️  ProfessorService.__init__()")
        self.__ProfessorDAO = professor_dao_dependency  # injeção de dependência

    def createProfessor(self, professorBodyRequest: dict) -> int:
        """
        Cria um novo Professor.

        :param ProfessorBodyRequest: dict - Dados do Professor {"prof_nome"}
        :return: int - ID do novo Professor criado

        🔹 Validações:
        - prof_nome não pode estar vazio
        - Não pode existir outro Professor com mesmo nome
        """
        print("🟣 ProfessorService.createProfessor()")

        Professor = ProfessorModel()
        Professor.prof_nome = professorBodyRequest.get("prof_nome")

        # valida regra de negócio: Professor duplicado
        resultado = self.__ProfessorDAO.findByField("prof_nome", Professor.prof_nome)
        if resultado and len(resultado) > 0:
            raise ErrorResponse(
                400,
                "Professor já existe",
                {"message": f"O Professor {Professor.prof_nome} já existe"}
            )

        return  self.__ProfessorDAO.create(Professor)

    def loginProfessor(self, jsonProfessor: dict) -> dict:
        """
        Realiza login de um funcionário e retorna token JWT.

        :param jsonProfessor: dict {"prof_nome", "prof_id"}
        :return: dict {user, token}
        :raises ErrorResponse: se login falhar
        """
        # Print do JSON recebido, antes de qualquer lógica
        print("🟣 ProfessorService.loginProfessor()")

        objProfessor = ProfessorModel()
        objProfessor.prof_nome = jsonProfessor["prof_nome"]
        objProfessor.prof_id = jsonProfessor["prof_id"]
      
        encontrado = self.__ProfessorDAO.login(objProfessor)

        if not encontrado:
            raise ErrorResponse(
                401,
                "Usuário ou prof_id inválidos",
                {"message": "Não foi possível realizar autenticação"}
            )

        jwt = MeuTokenJWT()
        user = {
            "Professor": {
                "prof_nome": encontrado.prof_nome,
                "prof_id": encontrado.prof_id
            }
        }
        return {"user": user, "token": jwt.gerarToken(user["Professor"])}
    

    def findAll(self) -> list[dict]:
        """
        Retorna todos os Professors
        :return: list[dict]
        """
        print("🟣 ProfessorService.findAll()")
        return self.__ProfessorDAO.findAll()

    def findById(self, prof_id: int) -> dict | None:
        """
        Retorna um Professor por ID.

        :param prof_id: int
        :return: dict | None
        """
        print("🟣 ProfessorService.findById()")

        Professor = ProfessorModel()
        Professor.prof_id = prof_id  # passa pela validação de domínio

        return self.__ProfessorDAO.findById(Professor.prof_id)

    def updateProfessor(self, prof_id: int, jsonProfessor: dict) -> bool:
        print (jsonProfessor)
        """
        Atualiza um Professor existente.

        🔹 Regra de domínio: o prof_id deve ser um número inteiro positivo.

        :param prof_id: int - Identificador do Professor a ser atualizado
        :param jsonProfessor: dict - Dados do Professor {"prof_nome"}
        :return: bool - True se atualizado com sucesso
        :raises ValueError: se prof_id ou prof_nome não atenderem às regras de domínio
        """
        print("🟣 ProfessorService.updateProfessor()")

        Professor = ProfessorModel()
        Professor.prof_id = prof_id
        Professor.prof_nome = jsonProfessor.get("prof_nome")

        return self.__ProfessorDAO.update(Professor)

    def deleteProfessor(self, prof_id: int) -> bool:
        """
        Deleta um Professor por ID.

        :param prof_id: int
        :return: bool
        """
        print("🟣 ProfessorService.deleteProfessor()")

        Professor = ProfessorModel()
        Professor.prof_id = prof_id  # validação de regra de domínio

        return self.__ProfessorDAO.delete(Professor.prof_id)
