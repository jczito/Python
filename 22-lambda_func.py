"""
    *args - Utilizamos ele quando não temos a certeza de quantos argumentos queremos ter numa função
    - Os argumentos são passados como uma tupla
    *kwargs - Além dos valores podemos passar também as respectivas chaves para cada argumento.
    - Os argumentos são passados como dictionario
"""

# 1 - Soma de números
def sum(*num):
    sum_total = 0
    for n in num:
        sum_total += n
    print(f"Soma é: {sum_total}")

sum(10,5,2)
sum(1,15,20)
sum(10,-17)

# 2 - apresentação de Cursos
print("==================================================")
def presentation(**data):
    for key, value in data.items():
        print(f"{key} - {value}")

print("Lista de Cursos:")

presentation(name=" Python", category="Backend", Level="Iniciante")
presentation(name=" Visão Computacional com Python", category="IA", Level="Avançado")
presentation(name=" Dashboards com Dash", category="Data Science", Level="Intermediario")
presentation(name=" Truco")
presentation(name=" Python pra NB", category="Total", Level="Super master", valor=0)

