# ============================================================
#   ADM - LOGIN, MENU PRINCIPAL DO ADM E RELATÓRIO
# ============================================================

from tabulate import tabulate
from dados import pacientes, dentistas, consultas, ADM
from agenda import menu_agenda
from adm_dentistas import menu_dentistas
from adm_pacientes import menu_pacientes
from adm_salas import menu_salas


def login_adm():
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    return usuario == ADM["usuario"] and senha == ADM["senha"]


def relatorio():
    print("\nTotal de pacientes:", len(pacientes))
    print("Total de dentistas:", len(dentistas))
    print("Total de consultas:", len(consultas))

    #pra contar ccom o dicionario
    contagem = {}
    for d in dentistas:
        contagem[d["cro"]] = 0
    for c in consultas:
        if c["cro"] in contagem:
            contagem[c["cro"]] = contagem[c["cro"]] + 1

    linhas = []
    for d in dentistas:
        linhas.append([d["nome"], d["especialidade"], contagem[d["cro"]]])
    print(tabulate(linhas, headers=["Dentista", "Especialidade", "Consultas"],
                   tablefmt="grid", disable_numparse=True))


def menu_adm():
    print("Bem-vindo(a), administrador!")
    opcao = ""
    while opcao != "0":
        print("\n--- MENU DO ADM ---")
        print("1 - Agenda")
        print("2 - Dentistas")
        print("3 - Pacientes")
        print("4 - Consultórios")
        print("5 - Relatório da clínica")
        print("0 - Voltar")
        opcao = input("Escolha: ")

        if opcao == "1":
            menu_agenda()
        elif opcao == "2":
            menu_dentistas()
        elif opcao == "3":
            menu_pacientes()
        elif opcao == "4":
            menu_salas()
        elif opcao == "5":
            relatorio()
        elif opcao != "0":
            print("Opção inválida.")
