#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_finally_block.py                                 :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/27 22:18:23 by berkceli           #+#    #+#             #
#   Updated: 2026/04/27 22:48:26 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

class GardenError(Exception):
    def __init__(self, msg: str = "Unkown garden Error"):
        super().__init__(msg)


class PlantError(GardenError):
    def __init__(self, msg: str = "Unkown plant Error"):
        super().__init__(msg)


def water_plant(plant_name: str):
    if (plant_name == plant_name.capitalize()):
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: {plant_name}")


def test_watering_system():
    print("=== Garden Watering System ===")
    print("Testing valid plants")

    plants1 = ['Tomato', 'Lettuce', 'Carrots']
    plants2 = ['Tomato', 'lettuce', 'Carrots']

    try:
        for i in plants1:
            water_plant(i)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    finally:
        print("Closing watering system\n")
    print("Testing invalid plants...")
    try:
        for i in plants2:
            water_plant(i)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print("...ending tests and returning to main")
        return
    finally:
        print("Closing watering system\n")


if __name__ == "__main__":
    test_watering_system()
    print("Cleanup always happens, even with errors!")
