#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_score_analytics.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/04/28 00:19:30 by berkceli           #+#    #+#             #
#   Updated: 2026/05/04 21:42:19 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import sys


def test_arg() -> None:
    lst: list[int] = []
    if (len(sys.argv) < 2):
        print("No scores provided. Usage: python3 ft_score_analytics.py"
              "<score1> <score2>")
    else:
        i: int = 1
        while (i < len(sys.argv)):
            try:
                lst.append(int(sys.argv[i]))
            except ValueError:
                print(f"Invalid parameter {sys.argv[i]}")
                continue
            i += 1
        if (len(lst) == 0):
            print("No scores provided. Usage: python3 ft_score_analytics.py"
                  "<score1> <score2>")
            return
        print(f"Scores processed: {lst}")
        print(f"Total players: {len(lst)}")
        print(f"Total score: {sum(lst)}")
        print(f"Average score: {sum(lst) / len(lst)}")
        print(f"High score: {max(lst)}")
        print(f"Low score: {min(lst)}")
        print(f"Score range: {max(lst) - min(lst)}")


if __name__ == "__main__":
    test_arg()
