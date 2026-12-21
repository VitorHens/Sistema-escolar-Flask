# -*- coding: utf-8 -*-
from api.dao.turma_dao import TurmaDAO
from api.dao.disciplina_dao import DisciplinaDAO
from api.dao.professor_dao import ProfessorDAO

from api.model.turma import Turma
from api.model.disciplina import Disciplina
from api.model.professor import Professor
from api.utils.error_response import ErrorResponse


"""
Classe responsável pela camada de serviço para a entidade Turma.

Observações sobre injeção de dependência:
- O TurmaService recebe instâncias de TurmaDAO e DisciplinaDAO via construtor.
- Isso desacopla o serviço das implementações concretas dos DAOs.
- Facilita testes unitários e uso de mocks.
"""
class TurmaService:
    def __init__(self, turma_dao_dependency: TurmaDAO, disciplina_dao_dependency: DisciplinaDAO, professor_dao_dependency: ProfessorDAO):
        """
        Construtor da classe TurmaService

        :param Turma_dao_dependency: TurmaDAO
        :param Disciplina_dao_dependency: DisciplinaDAO
        """
        print("⬆️  TurmaService.__init__()")
        self.__TurmaDAO = turma_dao_dependency
        self.__DisciplinaDAO = disciplina_dao_dependency
        self.__ProfessorDAO = professor_dao_dependency

    def createTurma(self, jsonTurma: dict) -> Turma:
        """
        Cria um novo Turma.

        :param jsonTurma: dict contendo dados do Turma
        :return: Turma com ID atribuído
        :raises ErrorResponse: se email já existir ou Disciplina for inválido
        """
        print("🟣 TurmaService.createTurma()")

        objDisciplina = Disciplina()
        objDisciplina.dis_id = jsonTurma["Disciplina"]["dis_id"]

        objProfessor = Professor()
        objProfessor.prof_id = jsonTurma["Professor"]["prof_id"]

        objTurma = Turma()
        objTurma.Disciplina = objDisciplina
        objTurma.Professor = objProfessor

        # regra de negócio: validar Disciplina
        DisciplinaExiste =  self.__DisciplinaDAO.findByField("dis_id", objTurma.Disciplina.dis_id)
        if not DisciplinaExiste:
            raise ErrorResponse(
                400,
                "O Disciplina informado não existe",
                {"message": f"O Disciplina {objTurma.Disciplina.dis_id} não foi encontrado"}
            )

        ProfessorExiste =  self.__ProfessorDAO.findByField("prof_id", objTurma.Professor.prof_id)
        if not ProfessorExiste:
            raise ErrorResponse(
                400,
                "O Professor informado não existe",
                {"message": f"O Professor {objTurma.Professor.prof_id} não foi encontrado"}
            )
        
        return self.__TurmaDAO.create(objTurma)
      

    def findAll(self) -> list[dict]:
        """
        Retorna todos os Turmas.
        """
        print("🟣 TurmaService.findAll()")
        return  self.__TurmaDAO.findAll()

    def findById(self, tur_id: int) -> dict:
        """
        Busca Turma por ID.

        :param tur_id: int
        :return: dict
        :raises ErrorResponse: se Turma não for encontrado
        """
        objTurma = Turma()
        objTurma.tur_id = tur_id

        turma =  self.__TurmaDAO.findById(objTurma.tur_id)
        if not turma:
            raise ErrorResponse(
                404,
                "Turma não encontrado",
                {"message": f"Não existe Turma com id {tur_id}"}
            )
        return turma

    def updateTurma(self, tur_id: int, requestBody: dict) -> bool:
        """
        Atualiza dados de um Turma.

        :param tur_id: int
        :param requestBody: dict {"Turma": {...}}
        :return: bool
        """
        print("🟣 TurmaService.updateTurma()")

        jsonTurma = requestBody["Turma"]

        objDisciplina = Disciplina()
        objDisciplina.dis_id = jsonTurma["Disciplina"]["dis_id"]

        objProfessor = Professor()
        objProfessor.prof_id = jsonTurma["Professor"]["prof_id"]

        objTurma = Turma()
        objTurma.tur_id = tur_id
        objTurma.Disciplina = objDisciplina
        objTurma.Professor = objProfessor
        return  self.__TurmaDAO.update(objTurma)

    def deleteTurma(self, tur_id: int) -> bool:
        """
        Remove Turma por ID.

        :param tur_id: int
        :return: bool
        """
        print("🟣 TurmaService.deleteTurma()")
        return  self.__TurmaDAO.delete(tur_id)
