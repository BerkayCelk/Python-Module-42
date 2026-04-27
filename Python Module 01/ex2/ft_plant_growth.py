#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_plant_growth.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/24 19:49:45 by berkceli           #+#    #+#             #
#   Updated: 2026/04/24 22:27:00 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

class Plant:
    def __init__(self) -> None:
        pass

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self) -> None:
        self.height += 0.8
        self.height = round(self.height, 1)

    def age_plant(self) -> None:
        self.age += 1


if __name__ == "__main__":
    rose = Plant()
    rose.name = "Rose"
    rose.age = 20
    rose.height = 15
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age_plant()
        rose.show()
        summ = round(i * 0.8, 1)
    print(f"Growth this week: {summ}")
