#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_data_alchemist.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/05/08 22:49:31 by berkceli           #+#    #+#             #
#   Updated: 2026/05/09 23:08:16 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import random

def create_newlst1(players: list[str]) -> list[str]:
    new = []
    for i in players:
        i = i.capitalize()
        new.append(i)
    print(f"New list with all names capitalized: {new}\n")
    return new

def create_newlst2(players: list[str]) -> list[str]:
    new = [i for i in players if i == i.capitalize()]
    print(f"New list of capitalized names only: {new}\n")
    return new

def create_dict(newlist_1: list[str]) -> None:
    score_dict = {name: random.randint(0, 1000) for name in newlist_1 }
    sum_val = sum(score_dict.values())
    print(f"Score dict: {score_dict}")
    print(f"Score average is {sum_val}.")
    high_list = {}
    for i in score_dict:
        if score_dict[i] >= (sum_val/len(score_dict)):
            high_list.update({i: score_dict[i]})
    print(f"High Scores: {high_list}")
        

if __name__ == "__main__":
    players: list[str] = [
    'Alice', 'bob', 'Charlie', 'dylan', 'Emma', 
    'Gregory', 'john', 'kevin', 'Liam'
]
    print(f"Initial list of players: {players}\n")
    asd = create_newlst1(players)
    create_newlst2(players)
    create_dict(asd)