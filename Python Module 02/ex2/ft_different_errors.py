#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_different_errors.py                              :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/26 17:42:14 by berkceli           #+#    #+#             #
#   Updated: 2026/05/10 00:06:59 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def garden_operations(operation_number: int) -> None:
    if (operation_number == 0):
        int("berkay")
    elif (operation_number == 1):
        return (42 / 0)
    elif (operation_number == 2):
        open("berkay.txt", "r")
    elif (operation_number == 3):
        print("berkay" + 42)
    else:
        print("Operation completed successfully\n")


def test_error_types() -> None:
    for i in [0, 1, 2, 3, 4]:
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
        except (ValueError,
                ZeroDivisionError,
                FileNotFoundError,
                TypeError) as error:
            hata_adi = error.__class__.__name__
            print(f"{hata_adi}: {error}\n")
    print("All error types tested successfully!")

if __name__ == "__main__":
    test_error_types()
