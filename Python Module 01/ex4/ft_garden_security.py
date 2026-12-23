#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_garden_security(BITMEDI).py                      :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/24 22:49:21 by berkceli           #+#    #+#             #
#   Updated: 2026/04/26 00:15:35 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self._height: float = float(height)
        self._age: int = age

    def show(self) -> None:
        print(f"Current state: {self.name}: {self._height}cm, "
              f"{self._age} days old")

    def set_height(self, new_height: float) -> None:
        if (0 <= new_height):
            self._height = round(float(new_height), 1)
            print(f"Height updated: {self._height}")
        else:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")

    def get_height(self) -> float:
        return self._height

    def set_age(self, new_age):
        if (0 <= new_age):
            self._age = round(new_age, 1)
            print(f"Age updated: {self._age}")
        else:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")

    def get_age(self) -> int:
        return self._age


if __name__ == "__main__":
    rose = Plant("Rose", 15.5, 10)
    rose.show()
    print("\n")
    rose.set_height(25)
    rose.set_age(30)
    print("\n")
    rose.show()
    print("\n")
    rose.set_height(-25)
    rose.set_age(-30)
    rose.set_height(25)
    rose.get_age()
