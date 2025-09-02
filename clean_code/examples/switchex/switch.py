class Switch:
    power_to_hero_map = {
        "wind": "Storm",
        "laser": "Cyclops",
        "DEFAULT": "Aquaman"
    }

    def get_hero(self, power: str) -> str:
        return self.power_to_hero_map.get(power, self.power_to_hero_map["DEFAULT"])
