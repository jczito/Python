filmsSet = {"Inception", "The Shawshank Redemption", "The Dark Knight", 
             "Pump Function" ,"Interstellar"}

print(type(filmsSet))  # <class 'set'>

# 1 - Buscar o tamanho do set
print(len(filmsSet))  # 5

# 2 - True e 1 são considerados o mesmo valor
exampleSet = {"Inception", True, 1, 8.7}
print(exampleSet)  

# 3 - Adicionar item de outro set
filmsSet.update(exampleSet)
print(filmsSet)  # {'Inception', 'The Shawshank Redemption', 'The Dark Knight', 'Pump Function', 'Interstellar', True, 1, 8.7}

# 4 - Remover item do set
filmsSet.remove(True)
filmsSet.remove(8.7)
print(filmsSet)
