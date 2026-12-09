# ============================================================
#   ADM - GESTÃO DE PACIENTES 
# ============================================================

from tabulate import tabulate              
from dados import pacientes, consultas
from busca import buscar_paciente
from area_paciente import cadastrar_paciente


# ---------------- CADASTRAR ----------------

def cadastrar_paciente_adm():
    """A secretaria também pode cadastrar paciente (reaproveita a função da área do paciente)."""
    cpf = input("CPF: ")
    if buscar_paciente(cpf) is not None:
        print("CPF já cadastrado!")
        return
    cadastrar_paciente(cpf)
    print("Paciente cadastrado!")


# ---------------- LISTAR E BUSCAR ----------------

def mostrar_pacientes(lista):
    """Mostra uma lista de pacientes em forma de tabela."""
    if len(lista) == 0:
        print("Nenhum paciente encontrado.")
        return
    linhas = []
    for p in lista:
        linhas.append([p["nome"], p["cpf"], p["telefone"], p["observacoes"]])
    print(tabulate(linhas, headers=["Nome", "CPF", "Telefone", "Observações"],
                   tablefmt="grid", disable_numparse=True))


def buscar_paciente_adm():
    """Busca por parte do nome ou pelo CPF completo."""
    busca = input("Nome ou CPF: ").lower()
    encontrados = []
    for p in pacientes:
        if busca in p["nome"].lower() or busca == p["cpf"]:
            encontrados.append(p)
    mostrar_pacientes(encontrados)


# ---------------- ATUALIZAR ----------------

def atualizar_paciente():
    paciente = buscar_paciente(input("CPF do paciente: "))
    if paciente is None:
        print("Paciente não encontrado.")
        return
    novo = input("Novo nome (Enter para manter): ")
    if novo != "":
        paciente["nome"] = novo
    novo = input("Nova senha (Enter para manter): ")
    if novo != "":
        paciente["senha"] = novo
    novo = input("Novo telefone (Enter para manter): ")
    if novo != "":
        paciente["telefone"] = novo
    print("Paciente atualizado!")


def adicionar_observacao():
    """Adiciona observação ou alergia. Se já tiver alguma, junta com '; '."""
    paciente = buscar_paciente(input("CPF do paciente: "))
    if paciente is None:
        print("Paciente não encontrado.")
        return
    obs = input("Observação/alergia: ")
    if paciente["observacoes"] == "":
        paciente["observacoes"] = obs
    else:
        paciente["observacoes"] = paciente["observacoes"] + "; " + obs
    print("Observação adicionada!")


# ---------------- REMOVER ----------------

def remover_paciente():
    paciente = buscar_paciente(input("CPF do paciente: "))
    if paciente is None:
        print("Paciente não encontrado.")
        return

    # vai continuar caso o paciente seja removido pra ficar otimizado
    for c in consultas[:]:            # isso aqui é pra enquanto remover continuar todando
        if c["cpf"] == paciente["cpf"]:
            consultas.remove(c)
    pacientes.remove(paciente)
    print("Paciente removido (e suas consultas canceladas).")


# ---------------- MENU DE PACIENTES ----------------

def menu_pacientes():
    opcao = ""
    while opcao != "0":
        print("\n--- PACIENTES ---")
        print("1 - Cadastrar paciente")
        print("2 - Listar pacientes")
        print("3 - Buscar paciente")
        print("4 - Atualizar paciente")
        print("5 - Adicionar observação/alergia")
        print("6 - Remover paciente")
        print("0 - Voltar")
        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_paciente_adm()
        elif opcao == "2":
            mostrar_pacientes(pacientes)
        elif opcao == "3":
            buscar_paciente_adm()
        elif opcao == "4":
            atualizar_paciente()
        elif opcao == "5":
            adicionar_observacao()
        elif opcao == "6":
            remover_paciente()
        elif opcao != "0":
            print("Opção inválida.")
