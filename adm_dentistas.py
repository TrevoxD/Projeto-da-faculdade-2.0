# ============================================================
#   ADM - GESTÃO DE DENTISTAS
# ============================================================

from tabulate import tabulate              
from dados import dentistas, consultas, salas
from busca import buscar_dentista, salas_do_dentista, escolher_dentista


def gerar_id_dentista():
    """O novo ID é o maior ID que existe + 1."""
    maior = 0
    for d in dentistas:
        if d["id"] > maior:
            maior = d["id"]
    return maior + 1


# ---------------- CADASTRAR ----------------

def cadastrar_dentista():
    nome = input("Nome: ")
    cro = input("CRO: ")
    especialidade = input("Especialidade: ")

    if buscar_dentista(cro) is not None:
        print("CRO já cadastrado!")
        return

    novo_id = gerar_id_dentista()
    dentistas.append({"id": novo_id, "nome": nome, "cro": cro, "especialidade": especialidade})
    print("Dentista cadastrado com ID", novo_id)


# ---------------- LISTAR E BUSCAR ----------------

def mostrar_dentistas(lista):
    """Mostra uma lista de dentistas em forma de tabela."""
    if len(lista) == 0:
        print("Nenhum dentista encontrado.")
        return
    linhas = []
    for d in lista:
        linhas.append([d["id"], d["nome"], d["cro"], d["especialidade"], salas_do_dentista(d["cro"])])
    print(tabulate(linhas, headers=["ID", "Nome", "CRO", "Especialidade", "Sala"],
                   tablefmt="grid", disable_numparse=True))


def buscar_dentista_por_nome():
    """Busca por parte do nome, sem diferenciar maiúscula de minúscula."""
    busca = input("Nome (ou parte do nome): ").lower()
    encontrados = []
    for d in dentistas:
        if busca in d["nome"].lower():
            encontrados.append(d)
    mostrar_dentistas(encontrados)


# ---------------- ATUALIZAR ----------------

def atualizar_dentista():
    dentista = escolher_dentista()
    if dentista is None:
        return
    
    novo = input("Novo nome (Enter para manter): ")
    if novo != "":
        dentista["nome"] = novo
    novo = input("Nova especialidade (Enter para manter): ")
    if novo != "":
        dentista["especialidade"] = novo
    print("Dentista atualizado!")


# ---------------- REMOVER ----------------

def remover_dentista():
    dentista = escolher_dentista()
    if dentista is None:
        return

    for c in consultas:
        if c["cro"] == dentista["cro"]:
            print("Esse dentista tem consultas marcadas. Cancele-as antes.")
            return

    dentistas.remove(dentista)
    for sala in salas:                       # pra tirar o dentista
        if dentista["cro"] in sala["dentistas"]:
            sala["dentistas"].remove(dentista["cro"])
    print("Dentista removido!")


# ---------------- MENU DOS DENTISTAS ----------------

def menu_dentistas():
    opcao = ""
    while opcao != "0":
        print("\n--- DENTISTAS ---")
        print("1 - Cadastrar dentista")
        print("2 - Listar dentistas")
        print("3 - Buscar dentista")
        print("4 - Atualizar dentista")
        print("5 - Remover dentista")
        print("0 - Voltar")
        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_dentista()
        elif opcao == "2":
            mostrar_dentistas(dentistas)
        elif opcao == "3":
            buscar_dentista_por_nome()
        elif opcao == "4":
            atualizar_dentista()
        elif opcao == "5":
            remover_dentista()
        elif opcao != "0":
            print("Opção inválida.")
