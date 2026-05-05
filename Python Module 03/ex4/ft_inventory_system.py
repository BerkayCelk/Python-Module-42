#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_inventory_system.py                              :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/05/04 21:39:39 by berkceli           #+#    #+#             #
#   Updated: 2026/05/06 00:16:44 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import sys


def calc(inventory: dict[str, int]) -> None:
    max_val = -1
    max_key = ""
    for i in inventory.keys():
        quant = inventory[i]
        if quant > max_val:
            max_val = quant
            max_key = i
    print(f"Item most abundant: {max_key} with quantity {max_val}")
    min_val = max_val
    min_key = ""
    for t in inventory.keys():
        quant = inventory[i]
        if quant < min_val:
            min_val = quant
            min_key = i
    print(f"Item least abundant: {min_key} with quantity {min_val}")


def add_inventory_sys() -> dict[str, int]:
    data = sys.argv
    inventory: dict[str, int] = {}
    for i in data[1:]:
        try:
            if ":" not in i:
                raise ValueError
            new = i.split(":")
            if len(new) != 2:
                raise ValueError
            try:
                val = int(new[1])
            except ValueError as e:
                print(f"Quantity error for '{new[0]}': {e}")
                continue
            try:
                for t in inventory.keys():
                    if new[0] == t:
                        raise ValueError
            except ValueError:
                print(f"Redundant item '{t}' - discarding")
            inventory.update({new[0]: val})
        except ValueError:
            print(f"Error - invalid parameter: {i}")
            continue
    print(f"Got inventory: {inventory}\n")

    return inventory


def display_stats(inventory: dict[str, int]) -> None:
    quantity = sum(inventory.values())
    items = list(inventory.keys())
    items_num = 0
    for i in inventory.keys():
        items_num += 1
    print(f"Item list: {items}")
    print(f"Total quantity of the {items_num} items: {quantity}")
    for x in inventory:
        val = round((inventory[x] * 100 / quantity), 1)
        print(f"Item {x} represents {val}%")
    calc(inventory)


if __name__ == "__main__":
    inventory = add_inventory_sys()
    display_stats(inventory)
