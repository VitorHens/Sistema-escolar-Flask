# -*- coding: utf-8 -*-
from api.model.disciplina import Disciplina

"""
Representa o DAO (Data Access Object) de Disciplina.

Objetivo:
- Encapsular operações de acesso a dados relacionadas à entidade Disciplina.
- Permitir injeção de dependência do MysqlDatabase (que fornece conexões do pool).
"""
class DisciplinaDAO:
    def __init__(self, database_dependency):
        """
        Construtor do DAO, recebe o Database (pool de conexões) por injeção de dependência.

        :param database_dependency: Instância de MysqlDatabase
        """
        print("⬆️  DisciplinaDAO.__init__()")
        self.__database = database_dependency  

    def create(self, objDisciplina: Disciplina) -> int:
        SQL = "INSERT INTO disciplina (dis_nome) VALUES (%s);"
        params = (objDisciplina.dis_nome,)

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                insert_id = cursor.lastrowid

        if not insert_id:
            raise Exception("Falha ao inserir Disciplina")
        print("✅ DisciplinaDAO.create()")
        return insert_id

    def delete(self, Disciplina: Disciplina) -> bool:
        SQL = "DELETE FROM disciplina WHERE dis_id = %s;"
        params = (Disciplina.dis_id,)

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                affected = cursor.rowcount

        print("✅ DisciplinaDAO.delete()")
        return affected > 0

    def update(self, objDisciplina: Disciplina) -> bool:
        SQL = "UPDATE disciplina SET dis_nome = %s WHERE dis_id = %s;"
        params = (objDisciplina.dis_nome, objDisciplina.dis_id)

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                affected = cursor.rowcount

        print("✅ DisciplinaDAO.update()")
        return affected > 0

    def findAll(self) -> list[dict]:
        SQL = "SELECT * FROM disciplina;"

        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL)
                resultados = cursor.fetchall()

        print(f"✅ DisciplinaDAO.findAll() -> {len(resultados)} registros encontrados")
        return resultados

    def findById(self, dis_id: int) -> dict | None:
        resultados = self.findByField("dis_id", dis_id)
        print("✅ DisciplinaDAO.findById()")
        return resultados[0] if resultados else None

    def findByField(self, field: str, value) -> list[dict]:
        allowed_fields = ["dis_id", "dis_nome"]
        if field not in allowed_fields:
            raise ValueError(f"Campo inválido para busca: {field}")

        SQL = f"SELECT * FROM disciplina WHERE {field} = %s;"
        params = (value,)

        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL, params)
                resultados = cursor.fetchall()

        print("✅ DisciplinaDAO.findByField()")
        return resultados
