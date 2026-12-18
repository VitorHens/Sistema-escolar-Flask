# -*- coding: utf-8 -*-
from api.dao.disciplina_dao import DisciplinaDAO
from api.model.disciplina import Disciplina
from api.utils.error_response import ErrorResponse

"""
Classe responsável pela camada de serviço para a entidade Disciplina.

Observações sobre injeção de dependência:
- O DisciplinaService recebe uma instância de DisciplinaDAO via construtor.
- Isso segue o padrão de injeção de dependência, tornando o serviço desacoplado
  do DAO concreto, facilitando testes unitários e substituição por mocks.
"""
class DisciplinaService:
    def __init__(self, disciplina_dao_dependency: DisciplinaDAO):
        """
        Construtor da classe DisciplinaService

        :param Disciplina_dao_dependency: DisciplinaDAO - Instância de DisciplinaDAO
        """
        print("⬆️  DisciplinaService.__init__()")
        self.__DisciplinaDAO = disciplina_dao_dependency  # injeção de dependência

    def createDisciplina(self, disciplinaBodyRequest: dict) -> int:
        """
        Cria um novo Disciplina.

        :param DisciplinaBodyRequest: dict - Dados do Disciplina {"dis_nome"}
        :return: int - ID do novo Disciplina criado

        🔹 Validações:
        - dis_nome não pode estar vazio
        - Não pode existir outro Disciplina com mesmo nome
        """
        print("🟣 DisciplinaService.createDisciplina()")

        disciplina = Disciplina()
        disciplina.dis_nome = disciplinaBodyRequest.get("dis_nome")

        # valida regra de negócio: Disciplina duplicado
        resultado = self.__DisciplinaDAO.findByField("dis_nome", disciplina.dis_nome)
        if resultado and len(resultado) > 0:
            raise ErrorResponse(
                400,
                "Disciplina já existe",
                {"message": f"O Disciplina {disciplina.dis_nome} já existe"}
            )

        return  self.__DisciplinaDAO.create(disciplina)

    def findAll(self) -> list[dict]:
        """
        Retorna todos os Disciplinas
        :return: list[dict]
        """
        print("🟣 DisciplinaService.findAll()")
        return self.__DisciplinaDAO.findAll()

    def findById(self, dis_id: int) -> dict | None:
        """
        Retorna um Disciplina por ID.

        :param dis_id: int
        :return: dict | None
        """
        print("🟣 DisciplinaService.findById()")

        disciplina = Disciplina()
        disciplina.dis_id = dis_id  # passa pela validação de domínio

        return self.__DisciplinaDAO.findById(disciplina.dis_id)

    def updateDisciplina(self, dis_id: int, jsonDisciplina: dict) -> bool:
        print (jsonDisciplina)
        """
        Atualiza um Disciplina existente.

        🔹 Regra de domínio: o dis_id deve ser um número inteiro positivo.

        :param dis_id: int - Identificador do Disciplina a ser atualizado
        :param jsonDisciplina: dict - Dados do Disciplina {"dis_nome"}
        :return: bool - True se atualizado com sucesso
        :raises ValueError: se dis_id ou dis_nome não atenderem às regras de domínio
        """
        print("🟣 DisciplinaService.updateDisciplina()")

        disciplina = Disciplina()
        disciplina.dis_id = dis_id
        disciplina.dis_nome = jsonDisciplina.get("dis_nome")

        return self.__DisciplinaDAO.update(disciplina)

    def deleteDisciplina(self, dis_id: int) -> bool:
        """
        Deleta um Disciplina por ID.

        :param dis_id: int
        :return: bool
        """
        print("🟣 DisciplinaService.deleteDisciplina()")

        disciplina = Disciplina()
        disciplina.dis_id = dis_id  # validação de regra de domínio

        return self.__DisciplinaDAO.delete(disciplina)
