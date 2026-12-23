# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_distillation_1.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli@student.42istanbul.com.tr          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/18 15:18:25 by berkceli           #+#    #+#             #
#   Updated: 2026/06/18 15:22:39 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import alchemy

def main() -> None:
    print("=== Distillation 1 ===")
    print("Using: 'import alchemy' structure to access potions")
    print(f"Testing strength_potion: {alchemy.strength_potion()}")
    print(f"Testing heal alias: {alchemy.heal()}")

if __name__ == "__main__":
    main()