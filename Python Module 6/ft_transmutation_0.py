#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_transmutation_0.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli@student.42istanbul.com.tr          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/18 15:37:23 by berkceli           #+#    #+#             #
#   Updated: 2026/12/23 21:30:00 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import alchemy.transmutation.recipes


def main() -> None:
    print("=== Transmutation 0 ===")
    print("Using file alchemy/transmutation/recipes.py directly")
    result: str = alchemy.transmutation.recipes.lead_to_gold()
    print(f"Testing lead to gold: {result}")


if __name__ == "__main__":
    main()
