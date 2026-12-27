# -*- coding: utf-8 -*-
from api.model.aluno import Aluno

"""
Representa o DAO (Data Access Object) de Aluno.

Objetivo:
- Encapsular operações de acesso a dados relacionadas à entidade Aluno.
- Permitir injeção de dependência do MysqlDatabase (que fornece conexões do pool).
"""
class AlunoDAO:
    def __init__(self, database_dependency):
        """
        Construtor do DAO, recebe o Database (pool de conexões) por injeção de dependência.

        :param database_dependency: Instância de MysqlDatabase
        """
        print("⬆️  AlunoDAO.__init__()")
        self.__database = database_dependency  

    def create(self, objAluno: Aluno) -> int:
        SQL = "INSERT INTO aluno (alu_nome, alu_status) VALUES (%s, 'Ativo');"
        params = (objAluno.alu_nome,)

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                insert_id = cursor.lastrowid

        if not insert_id:
            raise Exception("Falha ao inserir Aluno")
        print("✅ AlunoDAO.create()")
        return insert_id

    def delete(self, Aluno: Aluno) -> bool:
        SQL = "DELETE FROM aluno WHERE alu_id = %s;"
        params = (Aluno.alu_id,)

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                affected = cursor.rowcount

        print("✅ AlunoDAO.delete()")
        return affected > 0

    def update(self, objAluno: Aluno) -> bool:
        SQL = "UPDATE aluno SET alu_nome = %s WHERE alu_id = %s;"
        params = (objAluno.alu_nome, objAluno.alu_id)

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                affected = cursor.rowcount

        print("✅ AlunoDAO.update()")
        return affected > 0

    def findAll(self) -> list[dict]:
        SQL = "SELECT * FROM aluno;"

        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL)
                resultados = cursor.fetchall()

        print(f"✅ AlunoDAO.findAll() -> {len(resultados)} registros encontrados")
        return resultados

    def findById(self, alu_id: int) -> dict | None:
        resultados = self.findByField("alu_id", alu_id)
        print("✅ AlunoDAO.findById()")
        return resultados[0] if resultados else None

    def findByField(self, field: str, value) -> list[dict]:
        allowed_fields = ["alu_id", "alu_nome"]
        if field not in allowed_fields:
            raise ValueError(f"Campo inválido para busca: {field}")

        SQL = f"SELECT * FROM aluno WHERE {field} = %s;"
        params = (value,)

        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL, params)
                resultados = cursor.fetchall()

        print("✅ AlunoDAO.findByField()")
        return resultados
