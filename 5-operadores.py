num1 = int(input("Digite o primeiro número:\n"))
num2 = int(input("Digite o segundo número:\n"))

# Aritméticos

sum = num1 + num2
sub = num1 - num2
div = num1 / num2
mult = num1 * num2
mod = num1 % num2
exp = num1 ** num2

print(f"Soma do número {num1} com {num2} é: {sum}")
print(f"Subtração do número {num1} com {num2} é: {sub}")
print(f"Divisão do número {num1} com {num2} é: {div}")
print(f"Multiplicação do número {num1} com {num2} é: {mult}")

print(f"Potência do número {num1} por {num2} é: {exp}")
print(f"Resto da divisão de {num1} por {num2} é: {mod}")

# Comparação
print("\n\nComparação entre os números")

bigger = num1 > num2
smaller = num1 < num2
equal = num1 == num2
different = num1 != num2
bigger_equal = num1 >= num2
smaller_equal = num1 <= num2

print(f"O número {num1} é maior que {num2}? {bigger}")
print(f"O número {num1} é menor que {num2}? {smaller}")
print(f"O número {num1} é igual a {num2}? {equal}")
print(f"O número {num1} é diferente de {num2}? {different}")
print(f"O número {num1} é maior ou igual a {num2}? {bigger_equal}")
print(f"O número {num1} é menor ou igual a {num2}? {smaller_equal}")

#Atribuição
num1 += 1 #num1 = num1 + 1
num1 -= 1 #num1 = num1 - 1
num1 *= 1 #num1 = num1 * 1
num1 /= 1 #num1 = num1 / 2
