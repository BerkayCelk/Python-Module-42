#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_garden_analytics.py                              :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/26 14:25:16 by berkceli           #+#    #+#             #
#   Updated: 2026/04/26 15:09:01 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

class Plant():
    def __init__(self, name: str, age: int, height: float) -> None:
        self.name: str = name
        self.age: int = age
        self.height: float = height

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, "
              f"{self.age} days old")
        
	@classmethod
	def anonymous(cls,)