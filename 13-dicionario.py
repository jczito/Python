filmInception = {
    "title": "Inception",
    "yearRelease": 2010,
    "imdbRating": 8.8,
    "genre": ["Sci-Fi", "Action", "Thriller"]
}

print(filmInception)
print(len(filmInception))  # 4
print(type(filmInception))  # <class 'dict'>

# 1 - Recuperar um elemento do dicionário
print(filmInception["genre"])  # Inception
print(filmInception.get("imdbRating"))  # 8.8

# 2 - Bucar apenas as chaves de um dicionário
print(filmInception.keys())  

# 3 - Buscar apenas os valores de um dicionário
print(filmInception.values())

# 4 - Buscar itens do dicionario com chaves e valores
print(filmInception.items())

# 5 - Adicionar um item no dicionário
filmInception["director"] = "Christopher Nolan"
print(filmInception)

# 6 - Atualizar um item do dicionário
filmInception.update({"yearRelease": 1979})
print(filmInception)

# 7 - Remover um item do dicionário
filmInception.pop("director")
print(filmInception)
