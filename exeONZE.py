num = [int(input("Digite um número: ")) for _ in range(10)]

maiores = [n for n in num if n > 10]

print("Todos os números:", num)
print("Maiores que 10:", maiores)
