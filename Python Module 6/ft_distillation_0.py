# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_distillation_0.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli@student.42istanbul.com.tr          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/18 14:31:31 by berkceli           #+#    #+#             #
#   Updated: 2026/06/18 15:17:43 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

from alchemy.potions import strength_potion, healing_potion


def main() -> None:
    print("=== Distillation 0 ===")
    print("Direct access to alchemy/potions.py")
    
    print(f"Testing strength_potion: {strength_potion()}")
    print(f"Testing healing_potion: {healing_potion()}")

if __name__ == "__main__":
    main()