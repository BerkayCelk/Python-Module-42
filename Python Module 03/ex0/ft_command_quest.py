#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_command_quest.py                                 :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/25 23:40:12 by berkceli           #+#    #+#             #
#   Updated: 2026/05/04 21:27:28 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import sys


def test_arg():
    sum_arg = len(sys.argv)
    print("=== Command Quest ===")
    print("Program name: ft_command_quest.py")
    if (sum_arg < 2):
        print("No arguments provided!")
    else:
        print(f"Arguments received: {sum_arg - 1}")
        i = 1
        while (i < sum_arg):
            print(f"Arguments {i}: {sys.argv[i]}")
            i += 1
    print(f"Total arguments: {sum_arg}")


if __name__ == "__main__":
    test_arg()
