class Biblioteca:
    nome = ""
    ativo = False

biblioteca_cidade = Biblioteca()
print(biblioteca_cidade)
biblioteca_cidade.nome = "Biblioteca da Cidade"
biblioteca_cidade.ativo = True

biblioteca_shopping = Biblioteca()

bibliotecas = [biblioteca_shopping, biblioteca_cidade]
print(vars(biblioteca_cidade))
print(vars(biblioteca_shopping))

for biblioteca in bibliotecas:
    print(vars(biblioteca))