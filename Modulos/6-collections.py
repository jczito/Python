from collections import Counter, namedtuple, deque
from operator import itemgetter

# 1 - Lista de Frutas (Contagem)
print("\n1 - Lista de Frutas (Contagem)")
fruits = ['Maça','Banana','Uva', 'Pêra', 'Banana',
          'Uva', 'Maça', 'Laranja','Banana',
          'Abacaxi','Tangerina','Uva','Pêra','Banana']
print(fruits)
print(Counter(fruits))

# 2 - Utilizando uma tupla nomeada
print("\n2 - Utilizando uma tupla nomeada")
game = namedtuple("Game",["Name","Preço","Nota"])
g1 = game("Fifa 23", 90.50, 8.5)
g2 = game('Residente Evil 4 Remake', 300, 10.0)
print(g1)
print(g2)

# 3 - Ordenando dicionários
print("\n3 - Ordenando dicionários")
students = {"Pedro": 21, "Ana": 22, "Ronaldo": 26, "Janaína": 25}
a = sorted(students.items(), key = itemgetter(0))
print(a)

b = sorted(students.items(), key = itemgetter(1))
print(b)

# 4 - Utilizando uma fila em ambas extremidades
print("\n4 - Utilizando uma fila em ambas extremidades")
deq = deque([20,40,60,80])
print(deq)
deq.appendleft(10)
print(deq)
deq.append(90)
print(deq)
deq.popleft()
deq.pop
print(deq)


