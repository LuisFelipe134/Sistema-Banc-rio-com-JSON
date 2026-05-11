from funcoes import *

def menu():
    usuario_atual = None
    
    while True:
        if usuario_atual:
            print(f"\nLogado como: {usuario_atual}")
        else:
            print("\nNenhum usuário logado.")

        print("\n---BANCO DO LUIS---")
        print("1 - Criar conta")
        print("2 - Fazer Login")
        print("3 - Depositar")
        print("4 - Sacar")
        print("5 - Ver Saldo")
        print("6 - Ver Extrato")
        print("7 - Fazer Transferência")
        print("8 - Logout")
        print("9 - Sair")

        op = input("Escolha: ")

        if op == "1":
            criar_conta()

        elif op == "2":
            login = fazer_login()

            if login:
                usuario_atual = login

        elif op == "3":
            if usuario_atual:
                depositar(usuario_atual)
            else:
                print("Faça login primeiro.")

        elif op == "4":
            if usuario_atual:
                sacar(usuario_atual)
            else:
                print("Faça login primeiro.")

        elif op == "5":
            if usuario_atual:
                ver_saldo(usuario_atual)
            else:
                print("Faça login primeiro.")

        elif op == "6":
            if usuario_atual:
                ver_extrato(usuario_atual)
            else:
                print("Faça login primeiro.")

        elif op == "7":
            if usuario_atual:
                fazer_transferencia(usuario_atual)
            else:
                print("Faça login primeiro.")

        elif op == "8":
            if usuario_atual:
                usuario_atual = None
                print("Logout realizado!")
            else:
                print("Nenhum login ativo.")

        elif op == "9":
            print("Saindo...")
            break

        else:
            print("Opção inválida.")

carregar_dados()
menu()
