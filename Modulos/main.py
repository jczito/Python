#Programa principal
#Pra usar outro modulos precisa importar

import math_operations
from math_operations import multiply, divide

import string_utils

Valor1 = int(input("Valor x: "))
Valor2 = int(input("Valor y: "))
print (f"Soma de {Valor1} + {Valor2} = {math_operations.sum(Valor1,Valor2)}")

print(multiply(5,3))
print(divide(5, 3 ))

print(string_utils.capitalize("Hello"))
print(string_utils.reverse_string("python"))
print(string_utils.count("apple"))
