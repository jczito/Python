filmsTuple = ("Inception", "The Shawshank Redemption", "The Dark Knight", 
             "Pump Function" ,"Interstellar")
print(type(filmsTuple))  # <class 'tuple'>

# 1 - Buscar os dois primeiros filmes da tupla
print(filmsTuple[:2])  # ('Inception', 'The Shawshank Redemption')

# 2 - Buscar o último filme da tupla
print(filmsTuple[-1])  # Interstellar   

# 3 - Buscar filmes até uma determinada posição da tupla
print(filmsTuple[:3])  # ('Inception', 'The Shawshank Redemption', 'The Dark Knight')

# 4 - Buscar filmes a partir de uma determinada posição da tupla
print(filmsTuple[2:])  # ('The Shawshank Redemption', 'The Dark Knight')

# 5 - Recupera um item da tupla pelo índice e nome do item
print(filmsTuple.index("Pump Function")) 