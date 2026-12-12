saldo = 0.0
historico = []
while True:
    print('===== Banco =====')
    print('1- consultar saldo')
    print('2 - sacar')
    print('3 - depositar')
    print('4 - extrato')
    print('5 - sair')
    opcao = input('Escolha uma opção: ')
    if opcao == "1":
        print(f'seu saldo é: R${saldo:.2f}')
    elif opcao == "2":
        saque = float(input('Digite o valor a ser sacado:'))
        if saque > saldo:
            print('Saldo insuficiente')
        else:
            saldo -= saque
            historico.append(f'saque: R${saque:.2f}')
    elif opcao == "3":
        deposito = float(input('Digite o valor a ser depositado:'))
        saldo += deposito
        historico.append(f'deposito: R${deposito:.2f}')
    elif opcao == "4":
        print('===== EXTRATO =====')
        for item in historico:
            print(item)
    elif opcao == "5":
        print('Obrigado por usar nosso banco!')
        break
    else:
        print('Opção inválida. Por favor, escolha uma opção válida.')
