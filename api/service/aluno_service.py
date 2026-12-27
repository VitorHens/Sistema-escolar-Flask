# -*- coding: utf-8 -*-
from api.dao.aluno_dao import AlunoDAO
from api.model.aluno import Aluno as AlunoModel
from api.utils.error_response import ErrorResponse

"""
Classe responsável pela camada de serviço para a entidade Aluno.

Observações sobre injeção de dependência:
- O AlunoService recebe uma instância de AlunoDAO via construtor.
- Isso segue o padrão de injeção de dependência, tornando o serviço desacoplado
  do DAO concreto, facilitando testes unitários e substituição por mocks.
"""
class AlunoService:
    def __init__(self, aluno_dao_dependency: AlunoDAO):
        """
        Construtor da classe AlunoService

        :param Aluno_dao_dependency: AlunoDAO - Instância de AlunoDAO
        """
        print("⬆️  AlunoService.__init__()")
        self.__AlunoDAO = aluno_dao_dependency  # injeção de dependência

    def createAluno(self, alunoBodyRequest: dict) -> int:
        """
        Cria um novo Aluno.

        :param AlunoBodyRequest: dict - Dados do Aluno {"alu_nome"}
        :return: int - ID do novo Aluno criado

        🔹 Validações:
        - alu_nome não pode estar vazio
        - Não pode existir outro Aluno com mesmo nome
        """
        print("🟣 AlunoService.createAluno()")

        Aluno = AlunoModel()
        Aluno.alu_nome = alunoBodyRequest.get("alu_nome")

        # valida regra de negócio: Aluno duplicado
        resultado = self.__AlunoDAO.findByField("alu_nome", Aluno.alu_nome)
        if resultado and len(resultado) > 0:
            raise ErrorResponse(
                400,
                "Aluno já existe",
                {"message": f"O Aluno {Aluno.alu_nome} já existe"}
            )

        return  self.__AlunoDAO.create(Aluno)

    def findAll(self) -> list[dict]:
        """
        Retorna todos os Alunos
        :return: list[dict]
        """
        print("🟣 AlunoService.findAll()")
        return self.__AlunoDAO.findAll()

    def findById(self, alu_id: int) -> dict | None:
        """
        Retorna um Aluno por ID.

        :param alu_id: int
        :return: dict | None
        """
        print("🟣 AlunoService.findById()")

        Aluno = AlunoModel()
        Aluno.alu_id = alu_id  # passa pela validação de domínio

        return self.__AlunoDAO.findById(Aluno.alu_id)

    def updateAluno(self, alu_id: int, jsonAluno: dict) -> bool:
        print (jsonAluno)
        """
        Atualiza um Aluno existente.

        🔹 Regra de domínio: o alu_id deve ser um número inteiro positivo.

        :param alu_id: int - Identificador do Aluno a ser atualizado
        :param jsonAluno: dict - Dados do Aluno {"alu_nome"}
        :return: bool - True se atualizado com sucesso
        :raises ValueError: se alu_id ou alu_nome não atenderem às regras de domínio
        """
        print("🟣 AlunoService.updateAluno()")

        Aluno = AlunoModel()
        Aluno.alu_id = alu_id
        Aluno.alu_nome = jsonAluno.get("alu_nome")

        return self.__AlunoDAO.update(Aluno)

    def deleteAluno(self, alu_id: int) -> bool:
        """
        Deleta um Aluno por ID.

        :param alu_id: int
        :return: bool
        """
        print("🟣 AlunoService.deleteAluno()")

        Aluno = AlunoModel()
        Aluno.alu_id = alu_id  # validação de regra de domínio

        return self.__AlunoDAO.delete(Aluno)
