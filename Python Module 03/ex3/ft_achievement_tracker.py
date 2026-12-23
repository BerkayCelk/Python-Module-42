#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_achievement_tracker.py                           :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli <berkceli@student.42istanbul.com.tr+#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/05/04 10:15:40 by berkceli           #+#    #+#             #
#   Updated: 2026/05/04 21:24:28 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import random

achivements = [
    "First Steps", "Master Explorer", "World Savior", "Boss Slayer",
    "Collector Supreme", "Untouchable", "Strategist", "Unstoppable",
    "Speed Runner", "Survivor", "Treasure Hunter", "Sharp Mind",
    "Hidden Path Finder", "Crafting Genius", "Legendary Warrior",
    "Peace Keeper", "Shadow Ninja", "Dragon Tamer", "Alchemist",
    "Time Traveler"
]

players = ["Alice", "Bob", "Charlie", "Dylan"]


def gen_player_achivements() -> set[str]:
    cnt = random.randint(7, 10)
    return set(random.sample(achivements, cnt))


def inventory_sys() -> None:
    player_ach = {}
    for name in players:
        player_ach[name] = gen_player_achivements()
        print(f"Player {name}: {player_ach[name]}")
    all_distinct = set().union(*player_ach.values())
    print(f"All distinct achivements: {all_distinct}\n")
    common = set.intersection(*player_ach.values())
    print(f"Common achievements: {common}\n")
    others_union = set().union(*(player_ach[p] for p in players if p != "Alice"))
    only_alice = player_ach["Alice"].difference(others_union)
    print(f"{only_alice}")
    only_bob = player_ach["Bob"].difference(others_union)
    print(f"{only_bob}")
    only_Charlie = player_ach["Charlie"].difference(others_union)
    print(f"{only_Charlie}")
    only_Dylan = player_ach["Dylan"].difference(others_union)
    print(f"{only_Dylan}")


if __name__ == "__main__":
    inventory_sys()
