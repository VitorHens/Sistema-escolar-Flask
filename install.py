"""Instala as dependências e inicializa um banco novo."""
from pathlib import Path
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def setup_database():
    import mysql.connector

    sql = (ROOT / "docs" / "Banco.sql").read_text(encoding="utf-8-sig")
    with mysql.connector.connect(host="127.0.0.1", user="root",
                                 password=os.getenv("DB_PASSWORD", ""), port=3306) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SHOW DATABASES LIKE 'universidadeWeb'")
            if cursor.fetchall():
                print("Banco universidadeWeb já existente. Nenhuma tabela foi alterada.")
                return
            for command in sql.split(";"):
                if command.strip():
                    cursor.execute(command)
        conn.commit()
    print("Banco universidadeWeb criado.")


if __name__ == "__main__":
    subprocess.run([sys.executable, "-m", "pip", "install", "-r",
                    str(ROOT / "requirements.txt")], check=True)
    setup_database()
