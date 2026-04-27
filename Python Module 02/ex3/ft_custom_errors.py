#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_custom_errors.py                                 :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/26 20:57:28 by berkceli           #+#    #+#             #
#   Updated: 2026/04/27 22:36:53 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

class GardenError(Exception):
    def __init__(self, msg: str = "Unkown garden Error"):
        super().__init__(msg)


class PlantError(GardenError):
    def __init__(self, msg: str = "Unkown plant Error"):
        super().__init__(msg)


class WaterError(GardenError):
    def __init__(self, msg: str = "Unkown water error"):
        super().__init__(msg)


def test_error_types() -> None:
    print("=== Custom Garden Errors Demo ===")
    print("Testing PlantError...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except PlantError as e:
        print(f"Caught PlantError: {e}\n")
    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as e:
        print(f"Caught WaterError: {e}\n")
    print("Testing catching all garden errors...")
    for i in ['1', '2']:
        try:
            if i == '1':
                raise GardenError("The tomato plant is wilting!")
            if i == '2':
                raise GardenError("Not enough water in the tank!")
        except GardenError as e:
            print(f"Caught GardenError: {e}")


if __name__ == "__main__":
    test_error_types()
        
    
    
    
        