# -------- CODIGO ATUALIZADO --------



import json
import os
import shutil
from datetime import datetime

ARQUIVO = "estoque.json"

# -------- FUNÇÕES AUXILIARES --------
def ler_numero_inteiro(mensagem):
    while True:
        valor = input(mensagem)
        if valor.isdigit():
            return int(valor)
        else:
            print("⚠️ Digite apenas números positivos.")

def apenas_gerente():
    if usuario_logado != "gerente":
        print("⚠️ Acesso permitido apenas para gerente.")
        return False
    return True

# -------- PERSISTÊNCIA --------
def carregar_estoque():
    if os.path.exists(ARQUIVO):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("⚠️ Arquivo de estoque corrompido. Criando novo.")
            return {}
    return {}

def salvar_estoque():
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(estoque, f, indent=4, ensure_ascii=False)

estoque = carregar_estoque()

# -------- LOGIN --------
usuarios = {
    "gerente": "admin123",
    "operador": "1234"
}

usuario_logado = None

def login():
    global usuario_logado
    print("\n=== LOGIN ===")
    usuario = input("Usuário: ").lower()
    senha = input("Senha: ")

    if usuario in usuarios and usuarios[usuario] == senha:
        usuario_logado = usuario
        print(f"✅ Login realizado com sucesso. Bem-vindo, {usuario}.")
        return True
    else:
        print("❌ Usuário ou senha incorretos.")
        return False

# -------- FUNÇÕES DO SISTEMA --------
def cadastrar_produto():
    codigo = input("Código do produto: ")

    if codigo in estoque:
        print("⚠️ Produto já cadastrado.")
        return

    nome = input("Nome do produto: ")

    quantidade = ler_numero_inteiro("Quantidade inicial: ")

    unidade = input("Unidade (ex: kg, un, litros): ").strip()
    if not unidade.isalpha():
        print("⚠️ Unidade inválida.")
        return

    local = input("Localização (ex: Prateleira A1): ")

    estoque[codigo] = {
        "nome": nome,
        "quantidade": quantidade,
        "unidade": unidade,
        "local": local
    }

    salvar_estoque()
    print("✅ Produto cadastrado com sucesso.")

def registrar_entrada():
    codigo, produto = obter_produto_por_codigo()
    if not codigo:
        return

    qtd = ler_numero_inteiro("Quantidade de entrada: ")
    produto["quantidade"] += qtd
    salvar_estoque()
    print("✅ Entrada registrada.")


def registrar_saida():
    codigo, produto = obter_produto_por_codigo()
    if not codigo:
        return

    qtd = ler_numero_inteiro("Quantidade de saída: ")

    if produto["quantidade"] >= qtd:
        produto["quantidade"] -= qtd
        salvar_estoque()
        print("✅ Saída registrada.")
    else:
        print("⚠️ Estoque insuficiente.")

def consultar_estoque():
    if not estoque:
        print("📦 Estoque vazio.")
        return

    print("\n📋 ESTOQUE ATUAL")
    for cod, dados in estoque.items():
        print(f"Código: {cod} | Nome: {dados['nome']} | "
              f"Quantidade: {dados['quantidade']} {dados['unidade']} | Local: {dados['local']}")

def editar_produto():
    codigo, produto = obter_produto_por_codigo()
    if not codigo:
        return

    novo_nome = input(f"Novo nome ({produto['nome']}): ") or produto['nome']
    nova_qtd = input(f"Nova quantidade ({produto['quantidade']}): ")
    novo_local = input(f"Novo local ({produto['local']}): ") or produto['local']

    produto['nome'] = novo_nome

    if nova_qtd:
        if nova_qtd.isdigit():
            produto['quantidade'] = int(nova_qtd)
        else:
            print("⚠️ Quantidade inválida.")
            return

    produto['local'] = novo_local

    salvar_estoque()
    print("✅ Produto atualizado.")


def buscar_produto():
    termo = input("Nome ou parte do nome: ").lower()
    encontrados = [p for p in estoque.values() if termo in p['nome'].lower()]

    if not encontrados:
        print("⚠️ Nenhum produto encontrado.")
        return

    for p in encontrados:
        print(f"Nome: {p['nome']} | Quantidade: {p['quantidade']} {p['unidade']} | Local: {p['local']}")

def gerar_relatorio():
    with open("relatorio_estoque.txt", "w", encoding="utf-8") as f:
        f.write("RELATÓRIO DE ESTOQUE\n\n")
        for cod, dados in estoque.items():
            f.write(f"{cod} - {dados['nome']} - "
                    f"{dados['quantidade']} {dados['unidade']} - {dados['local']}\n")

    print("✅ Relatório gerado.")

def backup():
    if not apenas_gerente():
        return

    nome_backup = f"backup_estoque_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    shutil.copy(ARQUIVO, nome_backup)
    print(f"✅ Backup criado: {nome_backup}")

def obter_produto_por_codigo():
    codigo = input("Código do produto: ")

    if codigo not in estoque:
        print("⚠️ Produto não encontrado.")
        return None, None

    produto = estoque[codigo]
    print(f"Produto: {produto['nome']}")

    return codigo, produto


# -------- MENU --------
def menu():
    while True:
        print("\n===== CONTROLE DE ESTOQUE =====")
        print("1 - Cadastrar Produto")
        print("2 - Registrar Entrada")
        print("3 - Registrar Saída")
        print("4 - Consultar Estoque")
        print("5 - Editar Produto")
        print("6 - Buscar Produto")
        print("7 - Gerar Relatório")
        print("8 - Fazer Backup (Gerente)")
        print("0 - Sair")

        opcao = input("Opção: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            registrar_entrada()
        elif opcao == "3":
            registrar_saida()
        elif opcao == "4":
            consultar_estoque()
        elif opcao == "5":
            editar_produto()
        elif opcao == "6":
            buscar_produto()
        elif opcao == "7":
            gerar_relatorio()
        elif opcao == "8":
            backup()
        elif opcao == "0":
            print("👋 Sistema encerrado.")
            break
        else:
            print("⚠️ Opção inválida.")

        input("\nPressione ENTER para continuar...")

# -------- EXECUÇÃO --------
if login():
    menu()
