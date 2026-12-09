# ============================================================
#   AGENDA: regras de horário + agenda geral do ADM (desgraça de horario)
# ============================================================

from datetime import date, datetime       
from tabulate import tabulate              
from dados import consultas
from utilidades import ler_data, formatar_data, escolher_numero
from busca import nome_do_paciente, nome_do_dentista, escolher_dentista


# ---------------- REGRAS DE NEGÓCIO ----------------

def dentista_ocupado(cro, data, horario):
    """REGRA DE NEGÓCIO: o dentista não pode ter duas consultas no mesmo dia e horário."""
    for consulta in consultas:
        if consulta["cro"] == cro and consulta["data"] == data and consulta["horario"] == horario:
            return True
    return False


def paciente_ocupado(cpf, data, horario):
    """O paciente também não pode estar em duas consultas ao mesmo tempo."""
    for consulta in consultas:
        if consulta["cpf"] == cpf and consulta["data"] == data and consulta["horario"] == horario:
            return True
    return False


def horario_ja_passou(data, horario):
    """Se a consulta for hoje, não deixa marcar num horário que já passou."""
    agora = datetime.now().strftime("%H:%M")
    return data == date.today() and horario <= agora


# ---------------- FUNÇÕES DE APOIO DA AGENDA ----------------

def chave_ordenacao(consulta):
    """Usada pelo sorted() para ordenar as consultas por data e depois por horário."""
    return (consulta["data"], consulta["horario"])


def mostrar_consultas(lista):
    """Mostra uma lista de consultas em forma de tabela (usando o tabulate)."""
    if len(lista) == 0:
        print("Nenhuma consulta encontrada.")
        return
    linhas = []
    for i in range(len(lista)):
        c = lista[i]
        linhas.append([i + 1, formatar_data(c["data"]), c["horario"],
                       nome_do_paciente(c["cpf"]), nome_do_dentista(c["cro"])])
    print(tabulate(linhas, headers=["Nº", "Data", "Horário", "Paciente", "Dentista"],
                   tablefmt="grid", disable_numparse=True))


def cancelar_da_lista(lista):
    """Mostra a lista, pergunta qual cancelar e remove da lista geral de consultas."""
    if len(lista) == 0:
        print("Nenhuma consulta para cancelar.")
        return
    mostrar_consultas(lista)
    pos = escolher_numero(len(lista), "Número da consulta para cancelar: ")
    if pos != -1:
        consultas.remove(lista[pos])
        print("Consulta cancelada!")


# ---------------- AGENDA GERAL (ADM) ----------------

def ver_todas_consultas():
    mostrar_consultas(sorted(consultas, key=chave_ordenacao))


def filtrar_por_dentista():
    dentista = escolher_dentista()
    if dentista is None:
        return
    lista = []
    for c in consultas:
        if c["cro"] == dentista["cro"]:
            lista.append(c)
    mostrar_consultas(sorted(lista, key=chave_ordenacao))


def filtrar_por_data(data):
    lista = []
    for c in consultas:
        if c["data"] == data:
            lista.append(c)
    mostrar_consultas(sorted(lista, key=chave_ordenacao))


def cancelar_qualquer_consulta():
    cancelar_da_lista(sorted(consultas, key=chave_ordenacao))


def menu_agenda():
    opcao = ""
    while opcao != "0":
        print("\n--- AGENDA ---")
        print("1 - Ver todas as consultas")
        print("2 - Filtrar por dentista")
        print("3 - Filtrar por data")
        print("4 - Consultas de hoje")
        print("5 - Cancelar consulta")
        print("0 - Voltar")
        opcao = input("Escolha: ")

        if opcao == "1":
            ver_todas_consultas()
        elif opcao == "2":
            filtrar_por_dentista()
        elif opcao == "3":
            data = ler_data()
            if data is not None:
                filtrar_por_data(data)
        elif opcao == "4":
            filtrar_por_data(date.today())   # NOVA FUNCIONALIDADE
        elif opcao == "5":
            cancelar_qualquer_consulta()
        elif opcao != "0":
            print("Opção inválida.")
