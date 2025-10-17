nums = [int(input("Digite um número: ")) for _ in range(6)]

maior = max(nums)
nums.remove(maior)
print("Segundo maior número:", max(nums))
