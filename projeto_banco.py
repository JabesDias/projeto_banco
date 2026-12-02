
menu = """
[d] = depositar
[s] = sacar
[e] = extrato
[q] sair

"""

saldo = 0
extrato = ""
limite_saque = 500
numero_saque = 0
LIMITE_SAQUE = 3

while True:
    opcao = input(menu).lower()

    if opcao == "d":
        valor = float(input("Informe o valor do deposito: "))

        if valor > 0:
            saldo += valor
            extrato += f"Deposito R$ {valor:.2f}\n"
            print(f"\nDeposito de R$ {valor:.2f} realizado com sucesso!")
        else:
            print(f"\nOperacao falhou! O valor informado eh invalido")

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))

        excedeu_saldo = valor > saldo
        excedeu_limite = valor > limite_saque
        excedeu_saque = numero_saque >= LIMITE_SAQUE

        if excedeu_saldo:
            print("Nao ha saldo suficiente")

        elif excedeu_limite:
            print("O valor do saldo excedeu o limite de 500")

        elif excedeu_saque:
            print("O limite de saques diario foi atingido")

        elif valor > 0:
            saldo -= valor
            extrato += f"saque: R${valor:.2f}\n"    
            numero_saque += 1
            print("Saque realizado")

        else:
            print("O valor informado eh invalido")

    elif opcao == "e":
        print("\n===============EXTRATO===============")    
        print("Nao foram reaizadas movimentacoes." if not extrato else extrato)
        print(f"Saldo: R${saldo:.2f}")
        print("=======================================")

    elif opcao == "q":
        break

    else:
        print("Operacao invalida! Selecione outra opcao desejada.")    
            



    

    






