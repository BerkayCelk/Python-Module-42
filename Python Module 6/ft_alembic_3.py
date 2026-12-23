# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_alembic_3.py                                     :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/12 11:53:56 by berkceli           #+#    #+#             #
#   Updated: 2026/06/12 11:57:32 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

from alchemy.elements import create_air


def test3() -> None:
    print("Alembic_3.py")
    print("Accessing alchemy/elements.py using'from ... import ...' structure")
    result: str = create_air()
    print(f"Testing create_earth: {result}")


if __name__ == "__main__":
   test3()