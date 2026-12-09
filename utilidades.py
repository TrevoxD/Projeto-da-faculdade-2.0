# ============================================================
#   FUNÇÕES DE APOIO (usadas pelo sistema todo)
# ============================================================

from datetime import date   


def ler_inteiro(mensagem):
    """Pede um número e só aceita se o usuário digitar dígitos (não quebra com letras)."""
    texto = input(mensagem)
    while not texto.isdigit():
        print("Digite apenas números.")
        texto = input(mensagem)
    return int(texto)


def ler_data():
    """Pede dia, mês e ano. Devolve um objeto date ou None se a data não existir (ex: 31/02)."""
    dia = ler_inteiro("Dia: ")
    mes = ler_inteiro("Mês: ")
    ano = ler_inteiro("Ano: ")
    try:
        return date(ano, mes, dia)
    except ValueError:
        print("Data inválida.")
        return None


def formatar_data(data):
    """Transforma date(2026, 10, 30) em '30/10/2026'."""
    return data.strftime("%d/%m/%Y")


def escolher_numero(quantidade, mensagem):
    """Lê um número de 1 até 'quantidade' e devolve a posição na lista (começando em 0).
    Devolve -1 se o número for inválido."""
    num = ler_inteiro(mensagem)
    if num < 1 or num > quantidade:
        print("Opção inválida.")
        return -1
    return num - 1
