#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   capacitor.py                                        :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli@student.42istanbul.com.tr          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/12/23 21:30:00 by berkceli           #+#    #+#             #
#   Updated: 2026/12/23 21:30:00 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex1.capabilities import HealCapability, TransformCapability


def test_healing(factory: HealingCreatureFactory) -> None:
    print("Testing Creature with healing capability")
    for label, creature in [
        ("base:", factory.create_base()),
        ("evolved:", factory.create_evolved()),
    ]:
        print(label)
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, HealCapability):
            print(creature.heal())


def test_transform(factory: TransformCreatureFactory) -> None:
    print("Testing Creature with transform capability")
    for label, creature in [
        ("base:", factory.create_base()),
        ("evolved:", factory.create_evolved()),
    ]:
        print(label)
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())


def main() -> None:
    test_healing(HealingCreatureFactory())
    test_transform(TransformCreatureFactory())


if __name__ == "__main__":
    main()
