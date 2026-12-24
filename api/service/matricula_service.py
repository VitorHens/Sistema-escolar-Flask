# -*- coding: utf-8 -*-
from api.dao.matricula_dao import MatriculaDAO
from api.dao.turma_dao import TurmaDAO
from api.dao.aluno_dao import AlunoDAO

from api.model.matricula import Matricula
from api.model.turma import Turma
from api.model.aluno import Aluno
from api.model.nota import Nota
from api.utils.error_response import ErrorResponse


"""
Classe responsável pela camada de serviço para a entidade Matricula.

Observações sobre injeção de dependência:
- O MatriculaService recebe instâncias de MatriculaDAO e TurmaDAO via construtor.
- Isso desacopla o serviço das implementações concretas dos DAOs.
- Facilita testes unitários e uso de mocks.
"""
class MatriculaService:
    def __init__(self, matricula_dao_dependency: MatriculaDAO, turma_dao_dependency: TurmaDAO, aluno_dao_dependency: AlunoDAO):
        """
        Construtor da classe MatriculaService

        :param Matricula_dao_dependency: MatriculaDAO
        :param Turma_dao_dependency: TurmaDAO
        """
        print("⬆️  MatriculaService.__init__()")
        self.__MatriculaDAO = matricula_dao_dependency
        self.__TurmaDAO = turma_dao_dependency
        self.__AlunoDAO = aluno_dao_dependency

    def createMatricula(self, jsonMatricula: dict) -> Matricula:
        """
        Cria um novo matricula.

        :param jsonMatricula: dict contendo dados do matricula
        :return: Matricula com ID atribuído
        :raises ErrorResponse: se email já existir ou Turma for inválido
        """
        print("🟣 MatriculaService.createMatricula()")

        objTurma = Turma()
        objTurma.tur_id = jsonMatricula["Turma"]["tur_id"]

        objAluno = Aluno()
        objAluno.alu_id = jsonMatricula["Aluno"]["alu_id"]

        objMatricula = Matricula()
        objMatricula.Turma = objTurma
        objMatricula.Aluno = objAluno

        # regra de negócio: validar Turma
        TurmaExiste =  self.__TurmaDAO.findByField("tur_id", objMatricula.Turma.tur_id)
        if not TurmaExiste:
            raise ErrorResponse(
                400,
                "O Turma informado não existe",
                {"message": f"O Turma {objMatricula.Turma.tur_id} não foi encontrado"}
            )

        AlunoExiste =  self.__AlunoDAO.findByField("alu_id", objMatricula.Aluno.alu_id)
        if not AlunoExiste:
            raise ErrorResponse(
                400,
                "O Aluno informado não existe",
                {"message": f"O Aluno {objMatricula.Aluno.alu_id} não foi encontrado"}
            )

        return self.__MatriculaDAO.create(objMatricula)
      

    def findAll(self) -> list[dict]:
        """
        Retorna todos os matriculas.
        """
        print("🟣 MatriculaService.findAll()")
        return  self.__MatriculaDAO.findAll()

    def findById(self, matr_id: int) -> dict:
        """
        Busca matricula por ID.

        :param matr_id: int
        :return: dict
        :raises ErrorResponse: se matricula não for encontrado
        """
        objMatricula = Matricula()
        objMatricula.matr_id = matr_id

        matricula =  self.__MatriculaDAO.findById(objMatricula.matr_id)
        if not matricula:
            raise ErrorResponse(
                404,
                "matricula não encontrado",
                {"message": f"Não existe matricula com id {matr_id}"}
            )
        return matricula

    def updateMatricula(self, matr_id: int, requestBody: dict) -> bool:
        """
        Atualiza dados de um matricula.

        :param matr_id: int
        :param requestBody: dict {"Matricula": {...}}
        :return: bool
        """
        print("🟣 MatriculaService.updateMatricula()")

        jsonMatricula = requestBody["Matricula"]

        objTurma = Turma()
        objTurma.tur_id = jsonMatricula["Turma"]["tur_id"]

        objAluno = Aluno()
        objAluno.alu_id = jsonMatricula["Aluno"]["alu_id"]

        objMatricula = Matricula()
        objMatricula.matr_id = matr_id
        objMatricula.Turma = objTurma
        objMatricula.Aluno = objAluno

        return  self.__MatriculaDAO.update(objMatricula)

    def deleteMatricula(self, matr_id: int) -> bool:
        """
        Remove matricula por ID.

        :param matr_id: int
        :return: bool
        """
        print("🟣 MatriculaService.deleteMatricula()")
        return  self.__MatriculaDAO.delete(matr_id)
