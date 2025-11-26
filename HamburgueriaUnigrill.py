import mysql.connector

# conexão
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="hamburgueria"
)

cursor = con.cursor()

ADMIN_USER = "admin"
ADMIN_PASS = "1234"

#  AUTENTICAÇÃO DO ADMINISTRADOR 
def autenticar_admin():
    print("\n Acesso Restrito - Administrador")
    user = input("Usuário: ")
    senha = input("Senha: ")

    if user == ADMIN_USER and senha == ADMIN_PASS:
        print(" Acesso autorizado!")
        return True
    else:
        print(" Usuário ou senha incorretos!")
        return False

#  LISTAR 
def listar_lanches():
    cursor.execute("SELECT * FROM tbl_lanches")
    dados = cursor.fetchall()
    print("\n=== LANCHES ===")
    for linha in dados:
        print(linha)

def listar_bebidas():
    cursor.execute("SELECT * FROM tbl_bebidas")
    dados = cursor.fetchall()
    print("\n=== BEBIDAS ===")
    for linha in dados:
        print(linha)

def listar_setores():
    cursor.execute("SELECT * FROM tbl_setores")
    dados = cursor.fetchall()
    print("\n=== SETORES ===")
    for linha in dados:
        print(linha)

# ADICIONAR 
def adicionar_lanche():
    nome = input("Nome do lanche: ")
    preco = float(input("Preço: "))
    setor = int(input("ID do setor: "))
    cursor.execute("INSERT INTO tbl_lanches (nome, preco, id_setor) VALUES (%s,%s,%s)",
                   (nome, preco, setor))
    con.commit()
    print("✔ Lanche adicionado!")

def adicionar_bebida():
    nome = input("Nome da bebida: ")
    preco = float(input("Preço: "))
    setor = int(input("ID do setor: "))
    cursor.execute("INSERT INTO tbl_bebidas (nome, preco, id_setor) VALUES (%s,%s,%s)",
                   (nome, preco, setor))
    con.commit()
    print("✔ Bebida adicionada!")

# EXCLUIR
def excluir_lanche():
    listar_lanches()
    idl = int(input("ID do lanche para excluir: "))
    cursor.execute("DELETE FROM tbl_lanches WHERE id_lanche = %s", (idl,))
    con.commit()
    print("✔ Lanche excluído!")

def excluir_bebida():
    listar_bebidas()
    idb = int(input("ID da bebida para excluir: "))
    cursor.execute("DELETE FROM tbl_bebidas WHERE id_bebida = %s", (idb,))
    con.commit()
    print("✔ Bebida excluída!")

# ============================================================
#              FUNÇÕES DE ALTERAR
# ============================================================

def alterar_lanche():
    listar_lanches()
    idl = int(input("\nID do lanche que deseja alterar: "))

    novo_nome = input("Novo nome: ")
    novo_preco = float(input("Novo preço: "))
    novo_setor = int(input("Novo ID do setor: "))

    cursor.execute("""
        UPDATE tbl_lanches 
        SET nome = %s, preco = %s, id_setor = %s
        WHERE id_lanche = %s
    """, (novo_nome, novo_preco, novo_setor, idl))

    con.commit()
    print("✔ Lanche alterado com sucesso!")


def alterar_bebida():
    listar_bebidas()
    idb = int(input("\nID da bebida que deseja alterar: "))

    novo_nome = input("Novo nome: ")
    novo_preco = float(input("Novo preço: "))
    novo_setor = int(input("Novo ID do setor: "))

    cursor.execute("""
        UPDATE tbl_bebidas 
        SET nome = %s, preco = %s, id_setor = %s
        WHERE id_bebida = %s
    """, (novo_nome, novo_preco, novo_setor, idb))

    con.commit()
    print("✔ Bebida alterada com sucesso!")

# ============================================================
#              MENU ADMIN
# ============================================================

def menu_admin():
    while True:
        print("\n=== MENU ADMINISTRADOR ===")
        print("1 - Adicionar Lanche")
        print("2 - Excluir Lanche")
        print("3 - Adicionar Bebida")
        print("4 - Excluir Bebida")
        print("5 - Alterar Lanche")
        print("6 - Alterar Bebida")
        print("7 - Listar Lanches")
        print("8 - Listar Bebidas")
        print("9 - Listar Setores")
        print("0 - Voltar")
        opc = input("Escolha: ")

        if opc == "1":
            adicionar_lanche()
        elif opc == "2":
            excluir_lanche()
        elif opc == "3":
            adicionar_bebida()
        elif opc == "4":
            excluir_bebida()
        elif opc == "5":
            alterar_lanche()
        elif opc == "6":
            alterar_bebida()
        elif opc == "7":
            listar_lanches()
        elif opc == "8":
            listar_bebidas()
        elif opc == "9":
            listar_setores()
        elif opc == "0":
            break
        else:
            print("Opção inválida!")

#  MENU PRINCIPAL
def menu_principal():
    while True:
        print("\n===== CARDAPIO HAMBURGUERIA =====")
        print("1 - Listar Lanches")
        print("2 - Listar Bebidas")
        print("3 - Área Administrativa")
        print("0 - Sair")
        opc = input("Escolha: ")

        if opc == "1":
            listar_lanches()
        elif opc == "2":
            listar_bebidas()
        elif opc == "3":
            if autenticar_admin():
                menu_admin()
        elif opc == "0":
            print("Encerrando...")
            break
        else:
            print("Opção inválida!")

menu_principal()
cursor.close()
con.close()