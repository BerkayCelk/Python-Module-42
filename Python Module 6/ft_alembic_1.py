#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_alembic_1.py                                     :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli@student.42istanbul.com.tr          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/12 11:43:44 by berkceli           #+#    #+#             #
#   Updated: 2026/06/18 14:13:39 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

from elements import create_water


def test_1() -> None:
	print("Alemic_1.py")
	print("Using: 'from ... import ...' structure to access elements.py")
	result: str = create_water()
	print(f"Testing create_water: {result}")


if __name__ == "__main__":
	test_1()