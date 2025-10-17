nomes = [input("Digite um nome: ") for _ in range(5)]

nomes_inverso = sorted(nomes, reverse=True)

print("Lista original:", nomes)
print("Lista em ordem inversa:", nomes_inverso)
