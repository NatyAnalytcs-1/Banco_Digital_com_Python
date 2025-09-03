def main():
    saldo = 0
    limite = 500
    extrato = []
    numero_saques = 0
    LIMITE_SAQUES = 3

    while True:
        print("\n=== MENU ===")
        print("1. Depósito")
        print("2. Saque")
        print("3. Extrato")
        print("4. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            valor = float(input("Informe o valor do depósito: "))
            if valor > 0:
                saldo += valor
                extrato.append(f"Depósito: R$ {valor:.2f}")
                print("Depósito realizado com sucesso!")
            else:
                print("Valor inválido. Tente novamente.")
            print(f"Saldo atual: R$ {saldo:.2f}")

        elif opcao == "2":
            if numero_saques >= LIMITE_SAQUES:
                print("Limite diário de saques atingido.")
            else:
                valor = float(input("Informe o valor do saque: "))
                if valor > saldo:
                    print("Saldo insuficiente.")
                elif valor > limite:
                    print("O valor do saque excede o limite permitido.")
                elif valor > 0:
                    saldo -= valor
                    extrato.append(f"Saque: R$ {valor:.2f}")
                    numero_saques += 1
                    print("Saque realizado com sucesso!")
                else:
                    print("Valor inválido. Tente novamente.")
            
            print(f"Saldo atual: R$ {saldo:.2f}")

        elif opcao == "3":
            print("\n=== EXTRATO ===")
            if not extrato:
                print("Não foram realizadas movimentações.")
            else:
                for movimento in extrato:
                    print(movimento)
            print(f"Saldo atual: R$ {saldo:.2f}")

        elif opcao == "4":
            print("Obrigado por utilizar o sistema bancário. Até logo!")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
