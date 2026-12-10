class Game:
    def __init__(self, name="", yearLaunch=0, multiplayer=False, note=0):
        self.name = name
        self.yearLaunch = yearLaunch
        self.multiplayer = multiplayer
        self.note = note

    def __str__(self):
        return f"Game: {self.name}"
    

game1 = Game("Zelda",2017, False, 9.5)
game2 = Game("WoW",2004, True, 9.9)


print("##### Dados do Jogo #####")
print(f"\nNome do jogo: {game1.name}\nAno de Lançamento: {game1.yearLaunch}")
print(f"\nNome do jogo: {game2.name}\nAno de Lançamento: {game2.yearLaunch}")
