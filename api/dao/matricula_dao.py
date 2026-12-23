
from api.model.matricula import Matricula
from api.model.turma import Turma
from api.model.aluno import Aluno
from api.model.disciplina import Disciplina
from api.model.professor import Professor

"""
Classe responsável por gerenciar operações CRUD e autenticação
para a entidade Matricula no banco de dados.

Esta classe utiliza injeção de dependência para receber a instância
de MysqlDatabase, que fornece conexões do pool.
"""

class MatriculaDAO:
    def __init__(self, database_dependency):
        print("⬆️  MatriculaDAO.__init__()")
        self.__database = database_dependency

    def create(self, objMatricula: Matricula) -> int:
        print("🟢 MatriculaDAO.create()")

        SQL = """
            INSERT INTO matricula 
            (tur_id, alu_id) 
            VALUES (%s, %s);
        """
        params = (
            objMatricula.tur_id,
            objMatricula.alu_id
        )

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                insert_id = cursor.lastrowid

        if not insert_id:
            raise Exception("Falha ao inserir funcionário")
        return insert_id

    def delete(self, matr_id: int) -> bool:
        print("🟢 MatriculaDAO.delete()")
        SQL = "DELETE FROM matricula WHERE matr_id = %s;"

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, (matr_id,))
                conn.commit()
                affected = cursor.rowcount

        return affected > 0

    def update(self, objMatricula: Matricula) -> bool:
        print("🟢 MatriculaDAO.update()")
        SQL = """
            UPDATE Matricula 
            SET tur_id=%s, alu_id=%s
            WHERE matr_id=%s;
        """
        params = (
            objMatricula.tur_id,
            objMatricula.alu_id,
            objMatricula.matr_id
        )


        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                affected = cursor.rowcount

        return affected > 0

    def findAll(self) -> list[dict]:
        print("🟢 MatriculaDAO.findAll()")
        SQL = """
            SELECT 
                matricula.matr_id, 
                matricula.tur_id, 
                turma.dis_id,
                disciplina.dis_nome, 
                matricula.alu_id, 
                aluno.alu_nome,
                professor.prof_id,
                professor.prof_nome   
            FROM matricula
            JOIN turma ON matricula.tur_id = turma.tur_id
            JOIN aluno ON matricula.alu_id = aluno.alu_id
            JOIN disciplina ON turma.dis_id = disciplina.dis_id
            JOIN professor ON turma.prof_id = professor.prof_id
            ORDER BY matricula.matr_id ASC
        """

        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL)
                rows = cursor.fetchall()

        Matriculas = [
            {
                "matr_id": row["matr_id"],
                "Turma": {
                    "tur_id": row["tur_id"],
                    "Disciplina":{
                        "dis_id": row["dis_id"],
                        "dis_nome": row["dis_nome"]
                    },
                    "Professor":{
                        "prof_id": row["prof_id"],
                        "prof_nome": row["prof_nome"]
                    },
                },
                "Aluno": {
                    "alu_id": row["alu_id"],
                    "alu_nome": row["alu_nome"]
                }
            }
            for row in rows
        ]
        return Matriculas

    def findById(self, matr_id: int) -> dict | None:
        MatriculasRaw = self.findByField("matr_id", matr_id)
        print("✅ MatriculaDAO.findById()")
        return MatriculasRaw[0] if MatriculasRaw else None

    def findByField(self, campo: str, valor) -> list[dict]:
        print(f"🟢 MatriculaDAO.findByField() - Campo: {campo}, Valor: {valor}")
        allowedFields = ["matr_id", "tur_id", "alu_id"]
        if campo not in allowedFields:
            raise ValueError("Campo inválido para busca")

        SQL = f"""SELECT 
                            matricula.matr_id, 
                            matricula.tur_id,  
                            turma.dis_id,
                            disciplina.dis_nome,
                            matricula.alu_id, 
                            aluno.alu_nome,
                            professor.prof_id,
                            professor.prof_nome
                        FROM matricula
                        JOIN turma ON matricula.tur_id = turma.tur_id
                        JOIN disciplina ON turma.dis_id = disciplina.dis_id
                        JOIN professor ON turma.prof_id = professor.prof_id
                        JOIN aluno ON matricula.alu_id = aluno.alu_id WHERE matricula.{campo} = %s
                        ORDER BY matricula.matr_id ASC
                """
        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL, (valor,))
                resultados = cursor.fetchall()

        return resultados

    
