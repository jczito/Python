movieName = "The Matrix"
movieName2 = 'the Matrix'

print(movieName == movieName2)  # False

movieDescription = """                 
                The Matrix is a 1999 science fiction action film 
                    written and directed by the Wachowskis. 
                    It depicts a dystopian future in which humanity is unknowingly 
                    trapped inside a simulated reality, the Matrix, created by intelligent 
                    machines to distract humans while using their bodies as an energy source. 
                When computer programmer Thomas Anderson, under the hacker alias "Neo", 
                    uncovers the truth, he joins a rebellion against the machines along with other 
                    people who have been freed from the Matrix."""

print(movieName)
# 1 - Multiplicação de strings
line = "=" 
print(line * 50)

print(movieDescription)

# 2 - Procurar uma palavra dentro do texto
print("Matrix" in movieDescription)  # True
print("Matrix" not in movieDescription)  # False
print("JULIO" in movieDescription)  # False
