#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_first_exception.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/26 16:38:04 by berkceli           #+#    #+#             #
#   Updated: 2026/04/26 19:47:59 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def input_temperature(temp_str: str) -> int:
    temp_str: int = int(temp_str)
    return temp_str


def test_tempereture() -> None:
    for i in ['25', 'abc']:
        print(f"Input data is '{i}'")
        try:
            temp: int = input_temperature(i)
            print(f"Temperature is now {temp}°C\n")
        except Exception as error:
            print(f"Caught input_temperature error: {error}'\n")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===\n")
    test_tempreture()
