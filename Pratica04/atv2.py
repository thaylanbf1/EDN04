notas = []

print("Digite 4 notas da turma (valores entre 0 e 10).")

for i in range(4):
    while True:
        try:
            nota = float(input(f"Digite a {i+1}ª nota: "))
            if 0 <= nota <= 10:
                notas.append(nota)
                break
            else:
                print("Nota inválida! Digite um valor entre 0 e 10.")
        except ValueError:
            print("Entrada inválida! Digite apenas números.")

media = sum(notas) / len(notas)
print(f"\nNotas registradas: {notas}")
print(f"Média da turma: {media:.2f}")