##Exemplo
# for i in range(10):
#     if i < 4:
#         print(i)
moviesList = ["Titanic","Titaball","The Godfather","Inception","Jurassic Park"]

# 1 - Listando valores de 0 a 10 que sejam menores que 4
print("1 - Listando valores de 0 a 10 que sejam menores que 4")
listNumbers = [i for i in range(10) if i < 4]
print(listNumbers)
print('\n')

# 2 = Filmes que possuem a Letra 'e' no título
print("2 = Filmes que possuem a Letra escolhida no título")
letra = (input("Digite a Letra pra Buscar:"))
moviWith = [movie for movie in moviesList if letra.lower() in movie.lower()]
print(moviWith)
print('\n')

# 3 = Filmes que eu assisti
print("3 = Filmes que eu assisti")

moviesWatched = [movie for movie in moviesList if movie != "Inception"]
print(moviesWatched)
print('\n')

# 4 - encontrando um filme pelo nome
while True:
    searchName = input("Digite o nome do filme para buscar na lista (ou sair para encerrar):\n")

    if searchName.lower() == "sair":
        print("Programa Encerrado")
        break

    foundMovies = [movie for movie in moviesList if searchName.lower() in movie.lower()]
    if foundMovies:
        print(f"Filme(s) encontrado(s) com o nome: {searchName}:")
        for foundMovie in foundMovies:
            print(foundMovie)
    else:
        print(f"Nenhum filme foi encontrado com o nome {searchName}: Tente Novamente")

