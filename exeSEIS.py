notas = [float(input("Digite uma nota: ")) for _ in range(5)]

media = sum(notas) / len(notas)
acima_media = [i for i in notas if i > media]

print("Média das notas:", media)
print("Quantidade acima da média:", len(acima_media))
