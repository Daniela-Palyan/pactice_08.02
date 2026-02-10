# Ստեղծել CoffeeMachine class․
# attributes: water_ml (սկզբում 0), beans_g (սկզբում 0)
# operations:
# mutator: add_water(ml) (չընդունի ≤0)
# mutator: add_beans(g) (չընդունի ≤0)
# selector: can_make_cup() → True եթե water≥200 և beans≥15
# mutator: make_cup() → եթե չի կարելի՝ ոչինչ չփոխի, եթե կարելի է՝ water-ից հանի 200, beans-ից հանի 15

class CoffeeMachine:
    def __init__(self):
        self.__water_ml = 0
        self.__beans_g = 0
    
    def add_water(self, ml):
        if not (isinstance(ml, (int, float)) and ml > 0):
            print("Error")
            return "Error"
        self.__water_ml += ml
    
    def add_beans(self, g):
        if not (isinstance(g, int) and g > 0):
            print("Error")
            return "Error"
        self.__beans_g += g

    def can_make_cup(self):
        return self.__water_ml >= 200 and self.__beans_g >= 15
    
    def make_cup(self):
        if self.can_make_cup():
            self.__water_ml -= 200
            self.__beans_g -= 15