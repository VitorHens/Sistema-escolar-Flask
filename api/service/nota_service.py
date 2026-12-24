# -*- coding: utf-8 -*-
from api.dao.nota_dao import NotaDAO
from api.dao.matricula_dao import MatriculaDAO

from api.model.nota import Nota
from api.model.matricula import Matricula
from api.utils.error_response import ErrorResponse


"""
Classe responsável pela camada de serviço para a entidade Nota.

Observações sobre injeção de dependência:
- O NotaService recebe instâncias de NotaDAO e MatriculaDAO via construtor.
- Isso desacopla o serviço das implementações concretas dos DAOs.
- Facilita testes unitários e uso de mocks.
"""
class NotaService:
    def __init__(self, nota_dao_dependency: NotaDAO,matricula_dao_dependency: MatriculaDAO):
        """
        Construtor da classe NotaService

        :param Nota_dao_dependency: NotaDAO
        :param Matricula_dao_dependency: MatriculaDAO
        """
        print("⬆️  NotaService.__init__()")
        self.__NotaDAO = nota_dao_dependency
        self.__MatriculaDAO = matricula_dao_dependency

    def createNota(self, jsonNota: dict) -> Nota:
        """
        Cria um novo Nota.

        :param jsonNota: dict contendo dados do Nota
        :return: Nota com ID atribuído
        :raises ErrorResponse: se email já existir ou Matricula for inválido
        """
        print("🟣 NotaService.createNota()")

        objMatricula = Matricula()
        objMatricula.matr_id = jsonNota["Matricula"]["matr_id"]

        objNota = Nota()
        objNota.fre = jsonNota.get("frequencia", jsonNota.get("fre"))
        objNota.nota = jsonNota["nota"]
        objNota.Matricula = objMatricula

        # regra de negócio: validar Matricula
        MatriculaExiste =  self.__MatriculaDAO.findByField("matr_id", objNota.Matricula.matr_id)
        if not MatriculaExiste:
            raise ErrorResponse(
                400,
                "O Matricula informado não existe",
                {"message": f"O Matricula {objNota.Matricula.matr_id} não foi encontrado"}
            )
        
        return self.__NotaDAO.create(objNota)
      

    def findAll(self) -> list[dict]:
        """
        Retorna todos os Notas.
        """
        print("🟣 NotaService.findAll()")
        return  self.__NotaDAO.findAll()

    def findById(self, fre_id: int) -> dict:
        """
        Busca Nota por ID.

        :param fre_id: int
        :return: dict
        :raises ErrorResponse: se Nota não for encontrado
        """
        objNota = Nota()
        objNota.fre_id = fre_id

        nota =  self.__NotaDAO.findById(objNota.fre_id)
        if not nota:
            raise ErrorResponse(
                404,
                "Nota não encontrado",
                {"message": f"Não existe Nota com id {fre_id}"}
            )
        return nota

    def updateNota(self, fre_id: int, requestBody: dict) -> bool:
        """
        Atualiza dados de um Nota.

        :param fre_id: int
        :param requestBody: dict {"Nota": {...}}
        :return: bool
        """
        print("🟣 NotaService.updateNota()")

        jsonNota = requestBody["Nota"]

        objMatricula = Matricula()
        objMatricula.matr_id = jsonNota["Matricula"]["matr_id"]

        objNota = Nota()
        objNota.fre_id = fre_id
        objNota.fre = jsonNota.get("frequencia", jsonNota.get("fre"))
        objNota.nota = jsonNota["nota"]
        objNota.Matricula = objMatricula

        return  self.__NotaDAO.update(objNota)

    def deleteNota(self, fre_id: int) -> bool:
        """
        Remove Nota por ID.

        :param fre_id: int
        :return: bool
        """
        print("🟣 NotaService.deleteNota()")
        return  self.__NotaDAO.delete(fre_id)
