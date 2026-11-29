
import sqlite3


def criar_banco():
    # Banco temporário: existe apenas durante a execução
    conn = sqlite3.connect(":memory:")

    conn.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT
        )
    """)

    conn.execute("""
        INSERT INTO users (username, password)
        VALUES ('admin', 'senha123')
    """)

    return conn


def login(conn, username, password):
    # VULNERÁVEL: concatenação direta de dados na consulta SQL
    query = f"""
        SELECT * FROM users
        WHERE username = '{username}'
        AND password = '{password}'
    """

    print("\nConsulta SQL executada:")
    print(query)

    resultado = conn.execute(query).fetchone()

    if resultado:
        print("\nLogin realizado com sucesso!")
    else:
        print("\nUsuário ou senha incorretos.")


def main():
    conn = criar_banco()

    print("=== LABORATÓRIO SQL INJECTION ===")

    username = input("Usuário: ")
    password = input("Senha: ")

    login(conn, username, password)

    conn.close()


if __name__ == "__main__":
    main()
