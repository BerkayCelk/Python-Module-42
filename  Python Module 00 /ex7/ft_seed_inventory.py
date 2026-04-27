# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_seed_inventory.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/24 14:33:33 by berkceli           #+#    #+#             #
#   Updated: 2026/04/24 15:02:40 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed = seed_type.strip().lower().capitalize()
    units = unit.strip().lower()
    if (units == "packets"):
        print(f"{seed} seeds: {quantity} {units} available")
    if (units == "area"):
        print(f"{seed} seeds: {quantity} square meters")
    if (units == "grams"):
        print(f"{seed} seeds: {quantity} {units} total")


ft_seed_inventory(" tomato  ", 15, "PACkets")
