continuar = "s"
while continuar.lower() == "s":

    print("=== CALCULADORA ===")

    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")


    operacao = input("Escolha uma operação: ")

    if operacao == "1":
        primeiro_numero = float(input("Digite o primeiro número: "))
        segundo_numero = float(input("Digite o segundo número: "))
        adicao = primeiro_numero + segundo_numero
        print(f"Resultado: {adicao}")
    
    elif operacao == "2":
        primeiro_numero = float(input("Digite o primeiro número: "))
        segundo_numero = float(input("Digite o segundo número: "))
        subtracao = primeiro_numero - segundo_numero
        print(f"Resultado: {subtracao}")

    elif operacao == "3":
        primeiro_numero = float(input("Digite o primeiro número: "))
        segundo_numero = float(input("Digite o segundo número: "))
        multiplicacao = primeiro_numero * segundo_numero
        print(f"Resultado: {multiplicacao}")

    elif operacao == "4":
        primeiro_numero = float(input("Digite o primeiro número: "))
        segundo_numero = float(input("Digite o segundo número: "))
        if segundo_numero == 0:
            print("Não é possível dividir por zero.")
        else:
            divisao = primeiro_numero / segundo_numero
            print(f"Resultado: {divisao}")
    else:
        print("Operação inválida.")

    continuar = input("Deseja realizar outra operação? (s/n): ")
    if continuar.lower() != "s": 
        print("Calculadora encerrada.")
