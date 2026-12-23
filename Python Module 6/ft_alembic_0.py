#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_alembic_0.py                                     :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli@student.42istanbul.com.tr          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/12 11:25:17 by berkceli           #+#    #+#             #
#   Updated: 2026/06/18 14:13:22 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import elements


def test_0() -> None:
    print("=== Alembic 0 ===")
    print("Using: import... structure to access elements.py")

    result: str = elements.create_fire()

    print(f"Testing create_fire: {result}")


if __name__ == "__main__":
    test_0()
