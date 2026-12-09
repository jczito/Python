movieName = "Top Gun"

# String[inicio:fim] - indice começa em 0 e vai até o indice fim -1

print(movieName[0:3])  # Top
print(movieName[4:7])  # Gun

# Buscar toda string a partir da primeira letra até o final
print(movieName[0:])  # Top Gun

# Buscar toda string a partir do inicio até a última posição
print(movieName[:7])  # Top Gun

# Buscar toda string da terceira posição até a última posição
print(movieName[2:])  # Gun

"""
string[inicio:fim:passo] - indice começa em 0 e vai até o indice fim -1, pulando de acordo com o passo
  
"""
print(f"===================================================")

# 4 - Buscar toda string de 2 em 2 posições
print(movieName[::2])

# 5 - Buscar toda string ímpares
print(movieName[1::2])  # 

# 6 - Inverter a string
print(movieName[::-1])  # nuG poT