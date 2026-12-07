"""Login VULNERÁVEL a SQL Injection, só para estudo em laboratório.

Não use este código em nenhum sistema real. A versão corrigida
(consulta parametrizada) está em agent/app.py.
"""
import sqlite3


def fazer_login(usuario, senha):
    conexao = sqlite3.connect("banco_de_dados.db")
    cursor = conexao.cursor()

    # FALHA: o SQL é montado juntando o texto digitado pela pessoa.
    query = (
        "SELECT * FROM usuarios WHERE username = '"
        + usuario
        + "' AND password = '"
        + senha
        + "'"
    )
    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."


if __name__ == "__main__":
    u = input("Usuário: ")
    s = input("Senha: ")
    print(fazer_login(u, s))
