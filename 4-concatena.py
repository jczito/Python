
name = input("Digite o nome do filme: ")
yearLaunched = int(input("Digite o ano de lançamento do filme: "))
noteMovie = float(input("Digite a nota do filme: "))

print("\n\nDados do filme")
print("================================")

# Alternativa 1
# print("Nome do filme:",name)
# print("Ano de lançamento:", yearLaunched)
# print("Nota do filme:", noteMovie)

# Alternativa 2
#print("Nome do filme: ", name,  "\nAno de Lançamento: ", str(yearLaunched),  "\nNota do filme:", str(noteMovie))

print(f"Nome do filme: {name}\n"
      f"Ano de lançamento: {yearLaunched}\n"
      f"Nota do filme: {noteMovie}\n")