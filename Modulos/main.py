#Programa principal
#Pra usar outro modulos precisa importar

#Podemos importar métodos especidicos e chama-los diretamente
#Podemos chamar os métodos chamando o módulo diretamente e seu método
import math_operations
from math_operations import multiply, divide

import string_utils

Valor1 = int(input("Valor x: "))
Valor2 = int(input("Valor y: "))

# Usando o módulo math (operações matemáticas)
print (f"A soma do Valor x: {Valor1} pelo valor y: {Valor2} é = {math_operations.sum(Valor1,Valor2)}")
print(f"A multiplicação do Valor x: {Valor1} pelo valor y: {Valor2} é = {multiply(Valor1,Valor2)}")
print(f"A divisão do Valor x: {Valor1} pelo valor y: {Valor2} é = {divide(Valor1,Valor2)}")

# Usando o módulo strings_utils
print(string_utils.capitalize("hello"))
print(string_utils.reverse_string("python"))
print(string_utils.count("apple"))
