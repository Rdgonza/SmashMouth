class Player:
    def __init__(self, playerName, playerPosition):
        self.playerName = playerName
        self.playerPosition = playerPosition

class NFLTeam:
    def __init__(self, teamName, players):
        self.teamName = teamName
        self.players = players

p1 = Player("Joe Montana", "QB")
p2 = Player("Barry Sanders", "RB")
p3 = Player("Jerry Rice", "WR")
p4 = Player("Graham Gano", "K")

playerList = [p1, p2, p3, p4]

team = NFLTeam("Smashmouth Grave Diggers", playerList)


print("Team:", team.teamName)
print("Players:")
for player in team.players:
    print(player.playerName, player.playerPosition)