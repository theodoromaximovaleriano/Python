def somar2(a, b):
    print(a + b)

def subtracao(x, y):
    print(x - y)

def multiplicacao(x, y):
    print(x * y)

def divisao(x, y):
    print(x / y)


while True:
    print("===== CALCULADORA =====")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("0 - Sair")

    opcao = int(input("\nEscolha uma opção: "))

    if opcao == 0:
        print("\nCalculadora encerrada!")
        break

    elif opcao == 1:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        print("\nResultado:")
        somar2(num1, num2)

    elif opcao == 2:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        print("\nResultado:")
        subtracao(num1, num2)

    elif opcao == 3:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        print("\nResultado:")
        multiplicacao(num1, num2)

    elif opcao == 4:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        if num2 != 0:
            print("\nResultado:")
            divisao(num1, num2)
        else:
            print("\nNão é possível dividir por zero!")

    else:
        print("\nOpção inválida!")
