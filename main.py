from datetime import date
from utilidades import formatar_data
from area_paciente import login_paciente, menu_paciente
from adm import login_adm, menu_adm


def menu_inicial():
    print("Hoje é", formatar_data(date.today()))
    modo = ""
    while modo != "0":
        print("\n===== CLÍNICA ODONTOLÓGICA =====")
        print("1 - Sou paciente")
        print("2 - Sou ADM")
        print("0 - Sair")
        modo = input("Escolha: ")

        if modo == "1":
            paciente = login_paciente()
            if paciente is not None:
                menu_paciente(paciente)
        elif modo == "2":
            if login_adm():
                menu_adm()
            else:
                print("Usuário ou senha incorretos.")
        elif modo != "0":
            print("Opção inválida.")

    print("Até logo!")

menu_inicial()