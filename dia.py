import datetime

def calcular_saldo(nome, saldo_inicial, gastos_fds):

    saldo_atual = saldo_inicial - gastos_fds

    return saldo_atual

def exibir_saldo(nome, saldo_atual):

    hoje = datetime.datetime.now()
    if hoje.weekday() == 4:
        if saldo_atual > 300:
            print(f"Parabéns, {nome}! Seu saldo é: R${saldo_atual:.2f}.sextouuu!")
        else:
            print(f"{nome}, sua sexta-feira começou com um saldo de R${saldo_atual:.2f}. Tente economizar!")
    else:
        print(f"Hoje não é sexta-feira, {nome}. Seu saldo atual é R${saldo_atual:.2f}. Tenha um ótimo dia!")

nome = input("Digite o nome da pessoa: ")
saldo_inicial = float(input("Digite o saldo inicial da semana (R$): "))
gastos_fds = float(input("Digite o valor dos gastos da semana (R$): "))

saldo_atual = calcular_saldo(nome, saldo_inicial, gastos_fds)

exibir_saldo(nome, saldo_atual)
