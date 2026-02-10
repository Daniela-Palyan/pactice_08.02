# Խնդիր 2 — Thermostat 
# Ստեղծել Thermostat class․
# attributes: temperature (default 20)


# operations:
# mutator: increase(step=1)
# mutator: decrease(step=1)
# selector: get_temperature()
# Պահանջներ
# temperature-ը միշտ լինի 10-ից 30 միջակայքում (չանցնի սահմանները)

class Thermostat:
    def __init__(self):
        self.__temperature = 20
    
    def increase(self):
        if self.__temperature != 30:
            self.__temperature += 1
    
    def decrease(self):
        if self.__temperature != 10:
            self.__temperature -= 1

    def get_temperature(self):
        return self.__temperature