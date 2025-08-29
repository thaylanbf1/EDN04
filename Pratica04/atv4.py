pares = 0
impar = 0


print("Digite números inteiros. Digite 'fim' para encerrar.")

while True:
    entrada = input("Número: ")

    if entrada.lower() == "fim":
        break

    try:
        numero = int(entrada)
        if numero % 2 == 0:
            print(f"{numero} é PAR")
            pares += 1
        else:
            print(f"{numero} é ÍMPAR")
            impar += 1
    except ValueError:
        print("Entrada inválida! Digite apenas números inteiros ou 'fim'.")

print(f"\nQuantidade de pares: {pares}")
print(f"Quantidade de ímpares: {impar}")
