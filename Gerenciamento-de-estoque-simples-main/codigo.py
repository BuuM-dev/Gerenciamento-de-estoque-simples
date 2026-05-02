#
# AREA DO GUUM
#
import sqlite3

# conecta ao banco
conexao = sqlite3.connect("Gerenciamento-de-estoque-simples-main/database.db")
cursor = conexao.cursor()


###
###   FUNÇÕES BÁSICAS PARA MANIPULAÇÃO DE DADOS
###

def inserir_dados(nome_tabela: str, item: str, quantidade: int, caixa: str, lugar:str):
    cursor.execute(f"""
        INSERT INTO 
                   {nome_tabela} (item, quantidade, caixa, lugar) 
        VALUES 
                   (?, ?, ?, ?)
        """, (item, quantidade, caixa, lugar))
    conexao.commit()

def retirar_dados(nome_tabela: str, nome: str):
    cursor.execute(f"""
        DELETE FROM 
                   {nome_tabela} 
        WHERE 
                   item = ?
        """, (nome,))
    conexao.commit()

def criar_tabela(nome_tabela: str):
    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS 
                   {nome_tabela} 
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item TEXT NOT NULL,
            quantidade INTEGER NOT NULL,
            caixa TEXT NOT NULL,
            lugar TEXT NOT NULL 
        )
    """, )

def excluir_tabela(nome_tabela: str):
    cursor.execute(f"""
        DROP TABLE
                   {nome_tabela}
    """, )

def buscar_item(nome: str):
    dados = (cursor.execute("""
        SELECT 
                quantidade,
                caixa,
                lugar
        FROM 
                dados 
        WHERE
                item = ?
    """,(nome,)).fetchall())
    print(
            f"Quantidade = {dados[0][0]}\n" \
            f"Caixa = {dados[0][1]}\n" \
            f"Lugar = {dados[0][2]}\n" \
          )

def buscar_caixa(caixa: str, lugar: str):
    dados = (cursor.execute("""
        SELECT
                item,
                quantidade
        FROM
                dados
        WHERE
                caixa = ?
        AND
                lugar = ?                            

    """,(caixa, lugar)).fetchall())
    #linhas
    for i in range(len(dados)):
        print(
            f"Item = {dados[i][0]}\n" \
            f"Quantidade = {dados[i][1]}\n" \
        )

def adicionar_itens(item: str, quantidade: int, caixa: str):
    quantidade_atual_lista = (cursor.execute("""
            SELECT
                    quantidade
            FROM
                    dados
            WHERE
                    item = ?
            AND
                    caixa = ?
    """,(item, caixa)).fetchall())
    quantidade_atual = quantidade_atual_lista[0][0]
    if quantidade_atual + quantidade >= 0:
        cursor.execute("""
              UPDATE
                     dados
                SET
                   quantidade = quantidade + ?
             WHERE
                     item = ?
            AND
                     caixa = ?
         """,(quantidade, item, caixa))
        conexao.commit()
    else:
        print("Voce esta tentando retirar mais itens do que tem")

###
###   "INTERFACE" (temporario)
###

escolha = int(input(
    "--= STORAGE SYSTEM =--\n" \
    "1 - Inserir dados\n" \
    "2 - Retirar dados\n" \
    "3 - Adicionar tabelas\n" \
    "4 - Retirar tabelas\n" \
    "5 - Buscar item\n" \
    "6 - Buscar caixa\n" \
    "7 - adicionar itens\n" \
    "10 - sair\n" \
    "Escolha: "))

if escolha == 1:
    nome = input("Digite o nome da tabela: ")
    item = input("Digite o nome do item: ")
    quantidade = int(input("Digite a quantidade: "))
    caixa = input("Digite o nome da caixa: ")
    lugar = input("Digite o lugar onde a caixa se encontra: ")
    inserir_dados(nome, item, quantidade, caixa, lugar)
elif escolha == 2:
    item = input("Digite o nome do item: ")
    retirar_dados(item)
elif escolha == 3:
    nome = input("Digite o nome: ")
    criar_tabela(nome)
elif escolha == 4:
    nome = input("Digite o nome da tabela que voce quer retirar: ")
    excluir_tabela(nome)
elif escolha == 5:
    nome = input("Digite o nome do item: ")
    buscar_item(nome)
elif escolha == 6:
    caixa = input("digite o nome da caixa: ")
    lugar = input("digite o lugar da caixa: ")
    buscar_caixa(caixa, lugar)
elif escolha == 7:
    item = input("Digite o nome do item: ")
    quantidade = int(input("Digite a quantidade: "))
    caixa = input("digite o nome da caixa: ")
    adicionar_itens(item, quantidade, caixa)
elif escolha == 10:
    print("Saindo...")

# print(cursor.execute("SELECT * FROM usuarios").fetchall())
conexao.close()


#
# AREA DE TESTES
#

#   tabelas = (
#       cursor.execute(
#            """
#        SELECT
#            name
#        FROM
#            sqlite_master
#        WHERE
#            type ='table';
#"""
#        ).fetchall())