while True:
    try:
        num1 = float(input("Digite o primeiro valor: "))
        num2 = float(input("Digite o segundo valor: "))

        op = input("Digite a operação desejada: ")

        if op == "+":
            resultado = num1+num2
        elif op == "-":
            resultado = num1-num2
        elif op == "*":
            resultado = num1*num2
        elif op == "/":
            if num2 == 0: 
                raise ZeroDivisionError("Divisão invalida!")
            resultado = num1/num2
        else:
            raise ValueError("Operação invalida")
        
        print(f"Resultado: {resultado}")
        break

    except ValueError as e:
        print("Erro", e)
        print("Tente novamente")
    except ZeroDivisionError as e:
        print("Erro", e)
        print("Tente novamente")