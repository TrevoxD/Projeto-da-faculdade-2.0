# ============================================================
#   ADM - GESTÃO DE CONSULTÓRIOS (SALAS)
# ============================================================

from tabulate import tabulate             
from dados import salas
from busca import nome_do_dentista, escolher_dentista, escolher_sala


def cadastrar_sala():
    nome = input("Nome da sala (ex: Sala 1): ")
    for sala in salas:
        if sala["nome"] == nome:
            print("Sala já cadastrada!")
            return
    salas.append({"nome": nome, "dentistas": []})
    print("Sala cadastrada!")


def vincular_dentista_sala():
    """Coloca o CRO do dentista dentro da lista 'dentistas' da sala escolhida."""
    sala = escolher_sala()
    if sala is None:
        return
    dentista = escolher_dentista()
    if dentista is None:
        return
    if dentista["cro"] in sala["dentistas"]:
        print("Esse dentista já está nessa sala.")
    else:
        sala["dentistas"].append(dentista["cro"])
        print(dentista["nome"], "vinculado(a) à", sala["nome"])


def ver_salas():
    """Mostra cada sala e os dentistas que atendem nela."""
    if len(salas) == 0:
        print("Nenhuma sala cadastrada.")
        return
    linhas = []
    for sala in salas:
        nomes = []
        for cro in sala["dentistas"]:
            nomes.append(nome_do_dentista(cro))
        if len(nomes) == 0:
            linhas.append([sala["nome"], "-"])
        else:
            linhas.append([sala["nome"], ", ".join(nomes)])
    print(tabulate(linhas, headers=["Sala", "Dentistas"],
                   tablefmt="grid", disable_numparse=True))


def menu_salas():
    opcao = ""
    while opcao != "0":
        print("\n--- CONSULTÓRIOS ---")
        print("1 - Cadastrar sala")
        print("2 - Vincular dentista a sala")
        print("3 - Ver salas")
        print("0 - Voltar")
        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_sala()
        elif opcao == "2":
            vincular_dentista_sala()
        elif opcao == "3":
            ver_salas()
        elif opcao != "0":
            print("Opção inválida.")
