# Խնդիր 6 — Aggregation
# Ստեղծել Player և Team class-եր։
# Պահանջներ․
# Player-ը ունի name
# Team-ը ունի name և players ցուցակ
# Team.add_player(player) մեթոդը ավելացնում է խաղացող
# Ստեղծել խաղացողներ առանձին, հետո ավելացնել տարբեր թիմերի մեջ
class Player:
    def __init__(self, name):
        self.name = name

class Team:
    def __init__(self, name, players):
        self.name = name
        self.players = players
    
    def add_player(self, player):
        self.players.append(player)

p1 = Player("Katrin")
p2 = Player("Dany")
p3 = Player("Arevik")
p4 = Player("Nare")
t1 = Team("TelecomArmenia", [p1, p2])
t1.add_player(p3)
t1.add_player(p4)

print(t1.players)
