filmsList = ["Inception", "The Shawshank Redemption", "The Dark Knight", 
             "Pump Function" ,"Interstellar" ]

# 1 - Tamanho da lista
print(len(filmsList))  # 5

# 2 - Recuperar o índice de um elemento pelo nome
print(filmsList.index("Interstellar"))  # 4

# 3 - Adicionar um elemento no final da lista
filmsList.append("The Lord of the Rings")
print(filmsList)  # ['Inception', 'The Shawshank Redemption', 'The Dark Knight', 'Pump Function', 'Interstellar', 'The Lord of the Rings']

# 4 - Ordenar a lista em ordem alfabética
filmsList.sort()
print(filmsList)  # ['Inception', 'Interstellar', 'Pump Function', 'The Dark Knight', 'The Lord of the Rings', 'The Shawshank Redemption']

# 5 - Copiar os itens de uma lista para outra
filmsCopy = filmsList.copy()

# 6 - Remover um elemento da lista pelo nome
filmsCopy.remove("Pump Function")
print(filmsCopy)  # ['Inception', 'Interstellar', 'The Dark Knight', 'The Lord of the Rings', 'The Shawshank Redemption']

# 7 - Remover todos os elementos da lista
filmsCopy.clear()
print(filmsCopy)  # []
