import hashlib

# 1 - Verificar os algoritmos disponiveis
print(hashlib.algorithms_available)

# 2 - Verificar algoritmos de acordo com SO
print(hashlib.algorithms_guaranteed)

# 3 - Utilizando o sha256
algorithm = hashlib.sha256()
print(algorithm.digest)
message = "A melhor forma de prever o futuro é criá-lo".encode()
algorithm.update(message)
print(algorithm.hexdigest())

# 4 - Utilizando o MDS
md5 = hashlib.md5()
md5.update(message)
print(md5.hexdigest())