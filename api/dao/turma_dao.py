
from api.model.turma import Turma
from api.model.disciplina import Disciplina
from api.model.professor import Professor

"""
Classe responsável por gerenciar operações CRUD e autenticação
para a entidade Turma no banco de dados.

Esta classe utiliza injeção de dependência para receber a instância
de MysqlDatabase, que fornece conexões do pool.
"""

class TurmaDAO:
    def __init__(self, database_dependency):
        print("⬆️  TurmaDAO.__init__()")
        self.__database = database_dependency

    def create(self, objTurma: Turma) -> int:
        print("🟢 TurmaDAO.create()")

        SQL = """
            INSERT INTO turma 
            (dis_id, prof_id) 
            VALUES (%s, %s);
        """
        params = (
            objTurma.dis_id,
            objTurma.prof_id
        )

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                insert_id = cursor.lastrowid

        if not insert_id:
            raise Exception("Falha ao inserir funcionário")
        return insert_id

    def delete(self, tur_id: int) -> bool:
        print("🟢 TurmaDAO.delete()")
        SQL = "DELETE FROM turma WHERE tur_id = %s;"

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, (tur_id,))
                conn.commit()
                affected = cursor.rowcount

        return affected > 0

    def update(self, objTurma: Turma) -> bool:
        print("🟢 TurmaDAO.update()")
        SQL = """
            UPDATE turma 
            SET dis_id=%s, prof_id=%s
            WHERE tur_id=%s;
        """
        params = (
            objTurma.dis_id,
            objTurma.prof_id,
            objTurma.tur_id
        )


        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                affected = cursor.rowcount

        return affected > 0

    def findAll(self) -> list[dict]:
        print("🟢 TurmaDAO.findAll()")
        SQL = """
            SELECT 
                turma.tur_id, 
                turma.dis_id, 
                disciplina.dis_nome,  
                turma.prof_id, 
                professor.prof_nome   
            FROM turma
            JOIN disciplina ON turma.dis_id = disciplina.dis_id
            JOIN professor ON turma.prof_id = professor.prof_id
            ORDER BY turma.tur_id ASC
        """

        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL)
                rows = cursor.fetchall()

        Turmas = [
            {
                "tur_id": row["tur_id"],
                "Disciplina":{
                    "dis_id": row["dis_id"],
                    "dis_nome": row["dis_nome"]
                },
                "Professor":{
                    "prof_id": row["prof_id"],
                    "prof_nome": row["prof_nome"]
                },
                
            }
            for row in rows
        ]
        return Turmas

    def findById(self, tur_id: int) -> dict | None:
        TurmasRaw = self.findByField("tur_id", tur_id)
        print("✅ TurmaDAO.findById()")
        return TurmasRaw[0] if TurmasRaw else None

    def findByField(self, campo: str, valor) -> list[dict]:
        print(f"🟢 TurmaDAO.findByField() - Campo: {campo}, Valor: {valor}")
        allowedFields = ["tur_id", "dis_id", "prof_id"]
        if campo not in allowedFields:
            raise ValueError("Campo inválido para busca")

        SQL = f"""SELECT 
                    turma.tur_id, 
                    turma.dis_id, 
                    disciplina.dis_nome, 
                    turma.prof_id, 
                    professor.prof_nome
                FROM turma
                JOIN disciplina ON turma.dis_id = disciplina.dis_id
                JOIN professor ON turma.prof_id = professor.prof_id WHERE turma.{campo} = %s
                ORDER BY turma.tur_id ASC
                """
        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL, (valor,))
                resultados = cursor.fetchall()

        return resultados

    
