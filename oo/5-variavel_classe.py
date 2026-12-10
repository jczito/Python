class Game:
    total_games = 0 # Variavel de classe para contar o numero total de jogos
    def __init__(self, name="", yearLaunch=0, multiplayer=False, note=0):
        self.name = name
        self.yearLaunch = yearLaunch
        self.multiplayer = multiplayer
        self.note = note
        Game.total_games += 1
        self.totalEvaluation = 0
        self.evaluators = 0

    def __str__(self):
        return f"Game: {self.name}"

    def technical_sheet(self):
        print("#### Dados do Jogo ####")
        print(f"Nome do jogo: {self.name}")
        print(f"Ano de Lançamento: {self.yearLaunch}")
        print(f"Modo Multiplayer?: {self.multiplayer}")
        print(f"Avaliação do jogo: {self.note}\n")

    def evaluate(self, note):
        self.totalEvaluation +=note
        self.evaluators += 1

    def average(self):
        print(f"Média do jogo {self.name}: {self.totalEvaluation / self.evaluators}")

game1 = Game("Zelda",2017, False, 9.5)
game2 = Game("WoW",2004, True, 9.9)
game3 = Game("Tibia",2001, True, 7.9)

game1.technical_sheet()
game2.technical_sheet()
game3.technical_sheet()
game1.evaluate(9.0)
game1.evaluate(7.5)
game2.evaluate(6.5)
game2.evaluate(8.9)
game3.evaluate(2.0)
game3.evaluate(9.0)
game1.average()
game2.average()
game3.average()

# Exibindo o numero total de jogos criados
print(f"Total de jogos criados: {Game.total_games}")