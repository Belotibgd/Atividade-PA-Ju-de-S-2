nomes = ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo"]

nome = input("Digite um nome para buscar: ")

if nome in nomes:
    print(f"{nome} está na lista.")
else:
    print(f"{nome} não está na lista.")
