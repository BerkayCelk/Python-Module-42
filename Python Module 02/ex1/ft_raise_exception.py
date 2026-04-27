#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_raise_exception.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/26 17:16:14 by berkceli           #+#    #+#             #
#   Updated: 2026/04/26 17:35:07 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def input_temperature(temp_str: str) -> int:
    temp_str: int = int(temp_str)
    if (temp_str < 0):
        raise Exception(f"{temp_str}°C is too cold for plants (min 0°C)")
    if (temp_str > 40):
        raise Exception(f"{temp_str}°C is too hot for plants (max 40°C)")
    return (temp_str)


def test_temperature() -> None:
    for i in ['25', 'abc', '-50', '100']:
        print(f"Input data is '{i}'")
        try:
            temp: int = input_temperature(i)
            print(f"Temperature is now {temp}°C\n")
        except Exception as e:
            print(f"Caught input_temperature error: {e}\n")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    test_temperature()
