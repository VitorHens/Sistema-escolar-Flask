from api.model.professor import Professor

"""
Classe responsável por gerenciar operações CRUD e autenticação
para a entidade Professor no banco de dados.

Esta classe utiliza injeção de dependência para receber a instância
de MysqlDatabase, que fornece conexões do pool.
"""

class ProfessorDAO:
    def __init__(self, database_dependency):
        print("⬆️  ProfessorDAO.__init__()")
        self.__database = database_dependency

    def create(self, objProfessor: Professor) -> int:
        print("🟢 ProfessorDAO.create()")

        SQL = """
            INSERT INTO professor 
            (prof_nome) 
            VALUES (%s);
        """
        params = (
            objProfessor.prof_nome,
        )

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                insert_id = cursor.lastrowid

        if not insert_id:
            raise Exception("Falha ao inserir funcionário")
        return insert_id

    def delete(self, prof_id: int) -> bool:
        print("🟢 ProfessorDAO.delete()")
        SQL = "DELETE FROM professor WHERE prof_id = %s;"

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, (prof_id,))
                conn.commit()
                affected = cursor.rowcount

        return affected > 0

    def update(self, objProfessor: Professor) -> bool:
        print("🟢 ProfessorDAO.update()")
        SQL = """
            UPDATE professor 
            SET prof_nome=%s
            WHERE prof_id=%s;
        """
        params = (
            objProfessor.prof_nome,
            objProfessor.prof_id
        )

        with self.__database.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(SQL, params)
                conn.commit()
                affected = cursor.rowcount

        return affected > 0

    def findAll(self) -> list[dict]:
        print("🟢 ProfessorDAO.findAll()")
        SQL = """
            SELECT prof_id,prof_nome
            FROM professor;
        """

        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL)
                rows = cursor.fetchall()

        Professors = [
            {
                "prof_id": row["prof_id"],
                "prof_nome": row["prof_nome"]
            }
            for row in rows
        ]
        return Professors

    def findById(self, prof_id: int) -> dict | None:
        ProfessorsRaw = self.findByField("prof_id", prof_id)
        print("✅ ProfessorDAO.findById()")
        return ProfessorsRaw[0] if ProfessorsRaw else None

    def findByField(self, campo: str, valor) -> list[dict]:
        print(f"🟢 ProfessorDAO.findByField() - Campo: {campo}, Valor: {valor}")
        allowedFields = ["prof_id", "prof_nome"]
        if campo not in allowedFields:
            raise ValueError("Campo inválido para busca")

        SQL = f"SELECT * FROM professor WHERE {campo} = %s;"
        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL, (valor,))
                resultados = cursor.fetchall()

        return resultados

    def login(self, objProfessor: Professor) -> Professor | None:
        print("🟢 ProfessorDAO.login()")
        SQL = """
            SELECT 
                prof_id, 
                prof_nome
            FROM professor
            WHERE prof_nome=%s AND prof_id=%s LIMIT 1;
        """

        with self.__database.get_connection() as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(SQL, (objProfessor.prof_nome, objProfessor.prof_id))
                rows = cursor.fetchall()

        if len(rows) != 1:
            print("Funcionário não encontrado")
            return None

        ProfessorDB = rows[0]

        registro = Professor()
        registro.prof_id = ProfessorDB["prof_id"]
        registro.prof_nome = ProfessorDB["prof_nome"]

        print("✅ ProfessorDAO.login() -> sucesso")
        return registro
