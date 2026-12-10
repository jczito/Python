import math

# 1 - Acessar numero PI
print(math.pi)
print(f"{math.pi:.2f}")

# 2 - Acessar numero de Euler
print(math.e)
print(f"{math.e:.2f}")

# 3 - Arredondando números para cima e para baixo
num = 10.4
print(math.ceil(num)) # Pra cima 
print(math.floor(num)) # Pra Baixo

# 4 - Fatorial de um número
num2 = int(input("Digite um número:\n"))
print(math.factorial(num2))

# 5 - Potência de número
print(math.pow(5,5))

# 6 - Raiz quadrada de um número
print(math.sqrt(169))

# 7 - Maximo Divisor Comum - MDC
mdc = math.gcd(20,100)
print(mdc)

# 8 - Logaritmo
print(math.log(10))
