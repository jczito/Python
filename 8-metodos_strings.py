movieName = "The matrix"

movieDescription = """                 
                The Matrix is a 1999 science fiction action film 
                    written and directed by the Wachowskis. 
                    It depicts a dystopian future in which humanity is unknowingly 
                    trapped inside a simulated reality, the Matrix, created by intelligent 
                    machines to distract humans while using their bodies as an energy source. 
                When computer programmer Thomas Anderson, under the hacker alias "Neo", 
                    uncovers the truth, he joins a rebellion against the machines along with other 
                    people who have been freed from the Matrix."""

print(movieName.upper())  # THE MATRIX - Tudo em maiúsculo
print(movieName.lower())  # the matrix - tudo em minúsculo
print(movieName.capitalize())  # The matrix - primeira letra maiúscula e o resto minúsculo
print(movieName.title())  # The Matrix - primeira letra de cada palavra maiúscula
print(movieName.center(10, "-"))  # --The matrix-- Retorna a string centralizada com o tamanho de 10 e preenchendo com o caractere "-"
print(movieName.find("i"))  # 6
print(movieName.find("ma"))  # 4 - Retorna o índice da primeira ocorrência da palavra "ma"
print(movieName.find("tri"))  # 12 - Retorna o índice da primeira ocorrência da palavra "tri"
print(movieName.replace("The","Os"))  # Os matrix - Substitui a palavra The por Os
print(movieDescription.split(','))  # Retorna uma lista com todas as palavras do texto