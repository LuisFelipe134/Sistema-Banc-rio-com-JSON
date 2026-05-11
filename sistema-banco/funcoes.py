import getpass
import json
from datetime import datetime

usuarios = {}


def salvar_dados():
    with open("dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(usuarios, arquivo, indent=4, ensure_ascii=False)
        
def carregar_dados():
    global usuarios
    
    try:
        with open("dados.json", "r", encoding="utf-8") as arquivo:
            usuarios = json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        usuarios = {}

def horario():
    return datetime.now().strftime("%d/%m/%Y %H:%M")


def criar_conta():
    nome = input("Digite o usuario: ")
    senha = getpass.getpass("Digite a senha: ")
    confirmar_senha = getpass.getpass("Confirme a senha: ")
    if senha != confirmar_senha:
        print("As senhas não coincidem.")
        return
    if senha == "":
        print("Senha não pode ser vazia.")
        return
    if nome == "":
        print("O nome de usuário não pode ser vazio.")
        return
    if nome in usuarios:
        print("Usuário já existe.")
        return
    
    contas = {
        'nome': nome,
        'senha': senha,
        'saldo': 0,
        'extrato': []
    }
    
    usuarios[nome] = contas
    
    salvar_dados()
    
    print("Usuário criado com sucesso!")
    
def fazer_login():
    nome = input("Digite o usuário: ")
    senha = input("Digite a senha: ")
    
    if nome in usuarios and usuarios[nome]['senha'] == senha:
        print(f"Login feito com sucesso, seja bem-vindo {nome}")
        usuario_logado = nome
        return nome
    else:
        print("Usuário ou senha incorretos.")
        
def depositar(usuario_logado):
    try: 
        valor = float(input("Digite o valor para depósito: R$"))
    except ValueError:
        print("Valor inválido.")
        return
    
    
    if valor <= 0:
        print("Valor inválido.")
        return
    
    usuarios[usuario_logado]['saldo'] += valor
    
    usuarios[usuario_logado]['extrato'].append(
        f"[{horario()}] Depósito: +R${valor:.2f}"
    )
    
    salvar_dados()
    
    print("Depósito realizado com sucesso!")
    print(f"Saldo atual: R${usuarios[usuario_logado]['saldo']:.2f}")
    
def sacar(usuario_logado):
    try:
        valor = float(input("Digite o valor: R$"))
    except ValueError:
        print("Valor inválido.")
        return
    
    if valor <= 0:
        print("Valor inválido.")
        return
    if usuarios[usuario_logado]['saldo'] < valor:
        print("Saldo insuficiente.")
        return
    
    usuarios[usuario_logado]['saldo'] -= valor
    
    usuarios[usuario_logado]['extrato'].append(
        f"[{horario()}] Saque: -R${valor:.2f}"
    )
    
    salvar_dados()
    
    print("Saque realizado com sucesso.")
    print(f"Saldo atual: R${usuarios[usuario_logado]['saldo']:.2f}")
    
def ver_saldo(usuario_logado):
    print(f"Seu saldo é: R${usuarios[usuario_logado]['saldo']:.2f}")
    
def ver_extrato(usuario_logado):
    if not usuario_logado:
        print("Você precisa estar logado.")
        return

    extrato = usuarios[usuario_logado]['extrato']
    
    if len(extrato) == 0:
        print("Nenhuma movimentação registrada.")
        return
    
    print("\n---EXTRATO---")
    for movimentacao in extrato:
        print(movimentacao)
    
def fazer_transferencia(usuario_logado):
    destino = input("Digite o nome de usuário que deseja fazer a tranferência: ")
    
    if not destino in usuarios:
        print("Usuário não encontrado.")
        return
    if destino == usuario_logado:
        print("Você não pode transferir pra si mesmo.")
        return
    try:
        valor = float(input("Digite o valor de tranferência: R$"))
    except ValueError:
        print("Valor inválido.")
        return
    if valor <= 0:
        print("Valor inválido.")
        return
    
    if usuarios[usuario_logado]['saldo'] < valor:
        print("Saldo insuficiente.")
        return
    
    usuarios[usuario_logado]['saldo'] -= valor
    usuarios[destino]['saldo'] += valor
    
    usuarios[usuario_logado]['extrato'].append(
        f"[{horario()}] Tranferência enviada para {destino}: -R${valor:.2f}"
    )
    
    usuarios[destino]['extrato'].append(
        f"[{horario()}] Tranferência recebida de {usuario_logado}: +R${valor:.2f}"
    )

    salvar_dados()
    
    
    print("\nTransação feita com sucesso!")
    print(f"Seu saldo atual é R${usuarios[usuario_logado]['saldo']:.2f}")
