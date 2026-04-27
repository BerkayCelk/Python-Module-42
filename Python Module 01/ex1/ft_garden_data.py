#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_garden_data.py                                   :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/24 18:15:32 by berkceli           #+#    #+#             #
#   Updated: 2026/04/24 19:49:15 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

class Plant:
    def __init__(self):
        pass

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    rose = Plant()
    rose.name = "Rose"
    rose.age = 20
    rose.height = 15
    sunflower = Plant()
    sunflower.name = "Sunflower"
    sunflower.age = 20
    sunflower.height = 15
    cactus = Plant()
    cactus.name = "Cactus"
    cactus.age = 20
    cactus.height = 15
    rose.show()
    sunflower.show()
    cactus.show()