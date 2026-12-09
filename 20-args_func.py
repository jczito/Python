# Funções com argumentos (atributos)

# 1 - Função que imprime um nome completo
def full_name(firstName, secondName):
    print(f"Nome é: {firstName} {secondName}")

full_name("Julio", "Maure")

# 2 -  Função para somar dois numeros
def sum_numbers(a,b):
    return a + b

print(f"Soma é: {sum_numbers(40,20)}")

# 3 - Função com parametros default
# def address_padrao(country="Alemanha"):
#     if country == ("Alemanha"):
#         print(f"Pais não informado ou será: {country}")
#     else:
#         if (country.strip() == ''):
#             print(f"Pais não informado")
#         else:
#             print(f"O pais pode ser {country}")

# pais = input("Digite o pais: ")
# address_padrao(pais)
# address_padrao("")
# address_padrao("Russia")

def address(country="Brasil"):
    print(f"Eu moro em: {country}")

address()
address("Portugal")

# 4 - Função para avaliar filme
def rate_movie(num_ratings, movie_name):
    total = 0
    for i in range(num_ratings):
        note = float(input("Digite a nota para o filme: \n"))
        total += note
    
    if num_ratings > 0:
        average = total / num_ratings
    else:
        average = 0

    print(f"Média de avaliação do filme: {movie_name} é: {average:.2f}")

rate_movie(2, "Sonic")