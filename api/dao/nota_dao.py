
from api.model.nota import Nota
from api.model.matricula import Matricula
from api.model.turma import Turma
from api.model.aluno import Aluno
from api.model.disciplina import Disciplina
from api.model.professor import Professor

"""
Classe responsável por gerenciar operações CRUD e autenticação
para a entidade Nota no banco de dados.

Esta classe utiliza injeção de dependência para receber a instância
de MysqlDatabase, que fornece conexões do pool.
"""

class NotaDAO:
    def __init__(self, database_dependency):
        print("⬆️  NotaDAO.__init__()")
        self.__database = database_dependency

    def create(self, objNota: Nota) -> int:
        print("🟢 NotaDAO.create()")

        SQL = """
            INSERT INTO notas_frequencia 
            (fre, nota, matr_id) 
            VALUES (%s, %s, %s);
        """
        params = (
            objNota.fre,
            objNota.nota,
            objNota.matr_id
        )

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                insert_id = cursor.lastrowid

        if not insert_id:
            raise Exception("Falha ao inserir funcionário")
        return insert_id

    def delete(self, fre_id: int) -> bool:
        print("🟢 NotaDAO.delete()")
        SQL = "DELETE FROM notas_frequencia WHERE fre_id = %s;"

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, (fre_id,))
                conn.commit()
                affected = cursor.rowcount

        return affected > 0

    def update(self, objNota: Nota) -> bool:
        print("🟢 NotaDAO.update()")
        SQL = """
            UPDATE notas_frequencia 
            SET fre=%s, nota=%s, matr_id=%s
            WHERE fre_id=%s;
        """
        params = (
            objNota.fre,
            objNota.nota,
            objNota.matr_id,
            objNota.fre_id
        )


        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                affected = cursor.rowcount

        return affected > 0

    def findAll(self) -> list[dict]:
        print("🟢 NotaDAO.findAll()")
        SQL = """
            SELECT 
                notas_frequencia.fre_id, 
                notas_frequencia.fre, 
                notas_frequencia.nota, 
                notas_frequencia.matr_id,
                matricula.tur_id,
                matricula.alu_id,
                turma.dis_id,
                turma.prof_id,
                disciplina.dis_nome,  
                aluno.alu_nome,
                professor.prof_id,
                professor.prof_nome
            FROM notas_frequencia 
            JOIN matricula ON notas_frequencia.matr_id = matricula.matr_id
            JOIN turma ON matricula.tur_id = turma.tur_id
            JOIN aluno ON matricula.alu_id = aluno.alu_id
            JOIN disciplina ON turma.dis_id = disciplina.dis_id
            JOIN professor ON turma.prof_id = professor.prof_id
            ORDER BY notas_frequencia.fre_id ASC
        """

        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL)
                rows = cursor.fetchall()

        Notas = [
            {
                "fre_id":row["fre_id"],
                "fre":row["fre"],
                "nota":row["nota"],
                "Matricula":{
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
                
            }
            for row in rows
        ]
        return Notas

    def findById(self, fre_id: int) -> dict | None:
        NotasRaw = self.findByField("fre_id", fre_id)
        print("✅ NotaDAO.findById()")
        return NotasRaw[0] if NotasRaw else None

    def findByField(self, campo: str, valor) -> list[dict]:
        print(f"🟢 NotaDAO.findByField() - Campo: {campo}, Valor: {valor}")
        allowedFields = ["matr_id", "fre", "nota", "fre_id"]
        if campo not in allowedFields:
            raise ValueError("Campo inválido para busca")

        SQL = f"""SELECT 
                    notas_frequencia.fre_id, 
                    notas_frequencia.fre, 
                    notas_frequencia.nota, 
                    notas_frequencia.matr_id,
                    matricula.tur_id,
                    matricula.alu_id,
                    turma.dis_id,
                    turma.prof_id,
                    disciplina.dis_nome,  
                    professor.prof_id,
                    professor.prof_nome,
                    aluno.alu_nome
                FROM notas_frequencia 
                JOIN matricula ON notas_frequencia.matr_id = matricula.matr_id
                JOIN turma ON matricula.tur_id = turma.tur_id
                JOIN aluno ON matricula.alu_id = aluno.alu_id
                JOIN professor ON turma.prof_id = professor.prof_id
                JOIN disciplina ON turma.dis_id = disciplina.dis_id WHERE notas_frequencia.{campo} = %s
                ORDER BY notas_frequencia.fre_id ASC
                """
        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL, (valor,))
                resultados = cursor.fetchall()

        return resultados

    
