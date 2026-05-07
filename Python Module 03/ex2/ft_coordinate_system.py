#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_coordinate_system.py                             :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/29 11:46:03 by berkceli           #+#    #+#             #
#   Updated: 2026/05/04 21:42:55 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import math


def lenght_word(word_lst: list[str]) -> int:
    t = 0
    for i in word_lst:
        t += 1
    return t


def get_player_pos() -> tuple[float, float, float]:
    while True:
        try:
            us_cord = input("Enter new coordinates as floats in "
                            "format 'x,y,z': ")
            data = us_cord.split(',')
            if (lenght_word(data) != 3):
                print("Invalid syntax")
                continue
            tpl_data = []
            for i in data:
                try:
                    i = i.strip()
                    tpl_data += [float(i)]
                except ValueError as e:
                    print(f"{i} : {e}")
                    raise
            return tpl_data
        except ValueError:
            continue


def calc_cord():
    print("Get a first set of coordinates")
    cord1 = get_player_pos()
    x1, y1, z1 = cord1
    print(f"Got a first tuple {x1, y1, z1}")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    dst_cent = math.sqrt(x1**2 + y1**2 + z1**2)
    print(f"Distance to center: {round(float(dst_cent), 4)}\n")

    print("Get a second set of coordinates")
    cord2 = get_player_pos()
    x2, y2, z2 = cord2
    dst_two_points = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    print(f"Distance between the 2 sets of coordinates: {dst_two_points}")


if __name__ == "__main__":
    calc_cord()
