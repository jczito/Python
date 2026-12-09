import pprint

filmsDict = {
    "Inception": {
        "yearRelease": 2010,
        "imdbRating": 8.8,
        "genre": ["Sci-Fi", "Action", "Thriller"]
    },
    "Interstellar": {
        "yearRelease": 2014,
        "imdbRating": 8.6,
        "genre": ["Sci-Fi", "Drama"]
    },
    "The Dark Knight": {
        "yearRelease": 2008,
        "imdbRating": 9.0,
        "genre": ["Sci-Fi", "Drama", "Crime"]
    }
}

pp = pprint.PrettyPrinter(depth=4)
pp.pprint(filmsDict)

# 1 -Buscar uma informação dentro do dicionário aninhado
print(filmsDict["Interstellar"]["yearRelease"])  # 2014

# 2 - Adicionar um novo item no dicionário aninhado
filmsDict["Inception"]["director"] = "Christopher Nolan"
print(filmsDict["Inception"]["director"])  # Christopher Nolan

# 3 - Excluir um dicionario
del filmsDict["The Dark Knight"]
pp.pprint(filmsDict)

