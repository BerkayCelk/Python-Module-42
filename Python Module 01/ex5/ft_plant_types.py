#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_plant_types.py                                   :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/25 01:45:59 by berkceli           #+#    #+#             #
#   Updated: 2026/05/13 11:26:10 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

class Plant():
    def __init__(self, name: str, age: int, height: float) -> None:
        self.name: str = name
        self.age: int = age
        self.height: float = height

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, "
              f"{self.age} days old")


class Flower(Plant):
    def __init__(self, name: str, age: int, height: float, color: str) -> None:
        super().__init__(name, age, height)
        self.color: str = color
        self.is_blooming: bool = False

    def bloom(self) -> None:
        self.is_blooming: bool = True
        print(f"{self.name} is blooming beautifully!\n")

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self.is_blooming:
            print(f"{self.name} is blooming beautifully!\n")
        else:
            print(f"{self.name} has not bloomed yet\n")


class Tree(Plant):
    def __init__(
            self,
            name: str,
            age: int,
            height: float,
            trunk_diameter: float
    ) -> None:
        super().__init__(self, name, age, height)
        self.trunk_diameter: float = trunk_diameter

    def produce_shade(self) -> None:
        lenght = self.height
        width = self.trunk_diameter
        print(f"Tree {self._name} now produces a shade of "
              f"{round(float(lenght), 1)}cm long and "
              f"{round(float(width), 1)}cm wide.")

    def show(self):
        super().show()
        print(f"{self.name}: {self.height}cm, "
              f"{self.age} days old")


class Vegetable(Plant):
    def __init__(
            self,
            name: str,
            age: int,
            height: float,
            harvest_season: str,
            nutritional_value: int
    ) -> None:
        super().__init__(self, name, age, height)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self):
        super().show()
        print(f"{self.name}: {self.height}cm, "
              f"{self.age} days old\n "
              f"Harvest _session: {self.harvest_season}"
              f"Nutritional value: {self.nutritional_value}")


if __name__ == "__main__":
    rose = Flower("Rose", 10, 15, "red")
    rose.show()
    rose.bloom()
    rose.show()
