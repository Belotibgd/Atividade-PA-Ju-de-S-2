import random

lista = [random.randint(1, 100) for _ in range(10)]

print("Lista original:", lista)
print("Ordem crescente:", sorted(lista))
print("Ordem decrescente:", sorted(lista, reverse=True))
