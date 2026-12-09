#   ÁREA DO PACIENTE

from datetime import date
from tabulate import tabulate
from dados import pacientes, dentistas, consultas, HORARIOS
from utilidades import ler_data, formatar_data, escolher_numero
from busca import buscar_paciente, salas_do_dentista, escolher_dentista
from agenda import dentista_ocupado, paciente_ocupado, horario_ja_passou, chave_ordenacao, mostrar_consultas, cancelar_da_lista


# ---------------- CADASTRO E LOGIN ----------------

def cadastrar_paciente(cpf):
    nome = input("Nome: ")
    senha = input("Senha: ")
    telefone = input("Telefone: ")
    paciente = {"nome": nome, "cpf": cpf, "senha": senha, "telefone": telefone, "observacoes": ""}
    pacientes.append(paciente)
    return paciente


def login_paciente():
    cpf = input("Digite seu CPF: ")
    paciente = buscar_paciente(cpf)

    if paciente is None:
        print("CPF não encontrado. Vamos fazer seu cadastro.")
        paciente = cadastrar_paciente(cpf)
        print("Cadastro feito!")
        return paciente

    senha = input("Senha: ")
    if senha != paciente["senha"]:
        print("Senha incorreta.")
        return None
    return paciente


# ---------------- OPÇÕES DO PACIENTE ----------------

def ver_corpo_clinico():
    linhas = []
    for d in dentistas:
        linhas.append([d["nome"], d["especialidade"], salas_do_dentista(d["cro"])])
    print(tabulate(linhas, headers=["Dentista", "Especialidade", "Sala"],
                   tablefmt="grid", disable_numparse=True))


def agendar_consulta(paciente):
    dentista = escolher_dentista()
    if dentista is None:
        return

    print("Data da consulta")
    data = ler_data()
    if data is None:
        return
    if data < date.today():
        print("Não é possível marcar em data passada.")
        return
    if data.weekday() == 6:  #pq começa a contar do 0 aí tem que ser 6 o domingo
        print("A clínica não abre aos domingos.")
        return

    # mostra os horários livres e ocupados daquele dentista naquele dia
    for i in range(len(HORARIOS)):
        h = HORARIOS[i]
        if dentista_ocupado(dentista["cro"], data, h):
            print(i + 1, "-", h, "(ocupado)")
        elif horario_ja_passou(data, h):
            print(i + 1, "-", h, "(já passou)")
        else:
            print(i + 1, "-", h)

    pos = escolher_numero(len(HORARIOS), "Número do horário: ")
    if pos == -1:
        return
    horario = HORARIOS[pos]

    # Regra de Renê do primeiro código: bloqueia se o dentista ou o paciente já tiver consulta nesse horário
    if dentista_ocupado(dentista["cro"], data, horario):
        print("O dentista já tem consulta nesse horário.")
    elif paciente_ocupado(paciente["cpf"], data, horario):
        print("Você já tem outra consulta nesse horário.")
    elif horario_ja_passou(data, horario):
        print("Esse horário já passou.")
    else:
        consultas.append({"cpf": paciente["cpf"], "cro": dentista["cro"], "data": data, "horario": horario})
        print("Consulta marcada para", formatar_data(data), "às", horario, "com", dentista["nome"])


def consultas_futuras_do_paciente(paciente):
    lista = []
    for c in consultas:
        if c["cpf"] == paciente["cpf"] and c["data"] >= date.today():
            lista.append(c)
    return sorted(lista, key=chave_ordenacao)


def minhas_consultas(paciente):
    lista = consultas_futuras_do_paciente(paciente)
    if len(lista) == 0:
        print("Você não tem consultas futuras.")
    else:
        mostrar_consultas(lista)


def cancelar_minha_consulta(paciente):
    cancelar_da_lista(consultas_futuras_do_paciente(paciente))


def meus_dados(paciente):
    tabela = [["Nome", paciente["nome"]],
              ["CPF", paciente["cpf"]],
              ["Telefone", paciente["telefone"]],
              ["Observações", paciente["observacoes"]]]
    print(tabulate(tabela, tablefmt="grid", disable_numparse=True))


def alterar_meus_dados(paciente):
    novo = input("Novo telefone (Enter para manter): ")
    if novo != "":
        paciente["telefone"] = novo
    novo = input("Nova senha (Enter para manter): ")
    if novo != "":
        paciente["senha"] = novo
    print("Dados atualizados!")


# ---------------- MENU DO PACIENTE ----------------

def menu_paciente(paciente):
    print("Bem-vindo(a),", paciente["nome"])
    opcao = ""
    while opcao != "0":
        print("\n--- MENU DO PACIENTE ---")
        print("1 - Ver corpo clínico")
        print("2 - Agendar consulta")
        print("3 - Minhas consultas")
        print("4 - Cancelar consulta")
        print("5 - Meus dados")
        print("6 - Alterar telefone/senha")
        print("0 - Voltar")
        opcao = input("Escolha: ")

        if opcao == "1":
            ver_corpo_clinico()
        elif opcao == "2":
            agendar_consulta(paciente)
        elif opcao == "3":
            minhas_consultas(paciente)
        elif opcao == "4":
            cancelar_minha_consulta(paciente)
        elif opcao == "5":
            meus_dados(paciente)
        elif opcao == "6":
            alterar_meus_dados(paciente)
        elif opcao != "0":
            print("Opção inválida.")