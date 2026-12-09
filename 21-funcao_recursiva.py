"""
Fatorial de um numero:
1 -> 1 * 1      1
2 -> 2 * 1      2 * factorial(1) = 2
3 -> 3 * 2 * 1  3 * 2 = 6
"""
# 1 - Fatorial de um numero:
def factorial(num):
    if num == 1:
        return 1
    else:
        return(num * factorial(num - 1))
    
number = int(input("Digite o número para o fatorial: \n"))
print(f"O factorial de {number} é {factorial(number)}")

# 2 - Soma total de um número
def total_sum(num):
    if num == 1:
        return 1
    else:
        return(num + total_sum(num - 1))

num = int(input("Digite o número para a soma: \n"))
print(f"A soma total {num} é {total_sum(num)}")