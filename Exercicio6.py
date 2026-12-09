numero = [1, 2, 3]

while len(numero) < 3:
    numero.append(int(input("Digite um número: "))) # [1, 2, 3]

print(numero)
print(numero[0])
print(sum(numero[:]))
