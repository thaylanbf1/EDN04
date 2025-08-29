print("Digite uma senha forte (minimo de 8 caracteres e pelo menos 1 número)")
print("Digite sair para encerrar")

while True:
    senha = input("Senha: ")

    if senha.lower() == "sair":
        print("Programa encerrado")
        break

    if len(senha) >= 8 and any(char.isdigit() for char in senha):
        print("Senha forte!")
        break
    else:
        print("Senha fraca. Deve ter pelo menos 8 caracteres e conter um número")