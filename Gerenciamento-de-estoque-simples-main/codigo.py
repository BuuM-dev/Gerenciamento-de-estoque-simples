#
# AREA DO GUUM
#
import sqlite3

# cria/conecta ao banco
conexao = sqlite3.connect("Catalogo/database.db")

print("Banco criado com sucesso!")
cursor = conexao.cursor()


###
###   FUNÇÕES BÁSICAS PARA MANIPULAÇÃO DE DADOS
###

def inserir_dados(nome: str, idade: int):
    cursor.execute("""
        INSERT INTO 
                   usuarios (nome, idade) 
        VALUES 
                   (?, ?)
        """, (nome, idade))
    conexao.commit()

def retirar_dados(nome: str):
    cursor.execute("""
        DELETE FROM 
                   usuarios 
        WHERE 
                   nome = ?
        """, (nome,))
    conexao.commit()

def criar_tabela(nome_tabela: str):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS 
                   ? 
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER NOT NULL
        )
    """, (nome_tabela,))
    conexao.commit()

escolha = int(input("1 - Inserir dados\n2 - Retirar dados\n3 - sair\nEscolha: "))
if escolha == 1:
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    inserir_dados(nome, idade)
elif escolha == 2:
    nome = input("Digite o nome: ")
    retirar_dados(nome)
elif escolha == 3:
    print("Saindo...")

print(cursor.execute("SELECT * FROM usuarios").fetchall())
conexao.close()


#
# AREA DO GUSSIAN
#