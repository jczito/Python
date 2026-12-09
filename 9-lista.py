filmMatrix = ["Matrix", 1999, 8.7, True]
print(type(filmMatrix))  # <class 'list'>

filmsList = ["Inception", "The Shawshank Redemption", "The Dark Knight", 
             "Pump Function" ,"Interstellar" ]

# 1 - Buscar os dois primeiros filmes da lista
print(filmsList[:2])  # ['Inception', 'The Shawshank Redemption"

# 2 - Buscar o último filme da lista
print(filmsList[-1])  # Interstellar

# 3 - Buscar filmes até uma determinada posição da lista
print(filmsList[:3])  # ['Inception', 'The Shawshank

# 4 - Buscar filmes a partir de uma determinada posição da lista
print(filmsList[1:4])  # ['The Shawshank Redemption', 'The Dark Knight', 'Pump Function']