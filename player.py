from spells import *

class Player:
    def __init__(self, name, health, mana, armor, spells: list, items: list):
        self.name = name
        self.health = health
        self.mana = mana
        self.armor = armor
        self.spells = spells
        self.items = items

    # Needs things a Player can do


