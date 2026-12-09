# # Exercício 1 - Formatação de Strings
# primeiNome = input("Digite seu primeiro nome: ")
# sobrenome = input("Digite seu sobrenome: ")
# nomeFormatado = f"{sobrenome} {primeiNome}"

# print(nomeFormatado)

# # Exercício 2 - inverter texto
# texto = "Python é muito interessante"
# palavras = texto.split()
# textoInvertido = " ".join(palavras[::-1])
# print(textoInvertido)

# Ex3 - Validação de palindromo (texto lido da ida a volta igual)
texto1 = 'arara'
texto2 = 'Chuva'

texto1_format = texto1.lower().replace(" ", "")
texto2_format = texto2.lower().replace(" ", "")

#Verifica se o texto1 é igual ao texto1 invertido
palindromo1 = texto1_format == texto1_format[::-1]
palindromo2 = texto2_format == texto2_format[::-1]

print("====================================================")
print(f"Valor do texto1: {texto1}")
print(f"O texto {texto1} é palíndromo? {palindromo1}")

print(f"Valor do texto2: {texto2}")
print(f"O texto {texto2} é palíndromo? {palindromo2}")

print(palindromo1)
print(palindromo2)
