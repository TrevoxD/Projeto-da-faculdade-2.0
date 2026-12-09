# ============================================================
#   FUNÇÕES DE BUSCA
# ============================================================

from dados import pacientes, dentistas, salas
from utilidades import escolher_numero


def buscar_paciente(cpf):
    """Procura o paciente pelo CPF. Devolve o dicionário dele ou None se não achar."""
    for paciente in pacientes:
        if paciente["cpf"] == cpf:
            return paciente
    return None


def buscar_dentista(cro):
    """Procura o dentista pelo CRO. Devolve o dicionário dele ou None se não achar."""
    for dentista in dentistas:
        if dentista["cro"] == cro:
            return dentista
    return None


def nome_do_paciente(cpf):
    paciente = buscar_paciente(cpf)
    if paciente is None:
        return "(não encontrado)"
    return paciente["nome"]


def nome_do_dentista(cro):
    dentista = buscar_dentista(cro)
    if dentista is None:
        return "(não encontrado)"
    return dentista["nome"]


def salas_do_dentista(cro):
    """Devolve um texto com as salas onde o dentista atende, ex: 'Sala 1, Sala 3'."""
    nomes = []
    for sala in salas:
        if cro in sala["dentistas"]:
            nomes.append(sala["nome"])
    if len(nomes) == 0:
        return "-"
    return ", ".join(nomes)


def escolher_dentista():
    """Mostra os dentistas numerados e devolve o dicionário do escolhido (ou None)."""
    if len(dentistas) == 0:
        print("Nenhum dentista cadastrado.")
        return None
    for i in range(len(dentistas)):
        print(i + 1, "-", dentistas[i]["nome"], "|", dentistas[i]["especialidade"])
    pos = escolher_numero(len(dentistas), "Número do dentista: ")
    if pos == -1:
        return None
    return dentistas[pos]


def escolher_sala():
    """Mostra as salas numeradas e devolve o dicionário da escolhida (ou None)."""
    if len(salas) == 0:
        print("Nenhuma sala cadastrada.")
        return None
    for i in range(len(salas)):
        print(i + 1, "-", salas[i]["nome"])
    pos = escolher_numero(len(salas), "Número da sala: ")
    if pos == -1:
        return None
    return salas[pos]