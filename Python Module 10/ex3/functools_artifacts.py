#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   functools_artifacts.py                              :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli@student.42istanbul.com.tr          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/12/23 21:30:00 by berkceli           #+#    #+#             #
#   Updated: 2026/12/23 21:30:00 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

from collections.abc import Callable
from functools import lru_cache, partial, reduce, singledispatch
import operator
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    operations: dict[str, Callable[[int, int], int]] = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min,
    }
    if operation not in operations:
        raise ValueError(f"Unknown operation: {operation}")
    return reduce(operations[operation], spells)


def partial_enchanter(
    base_enchantment: Callable[..., str]
) -> dict[str, Callable[..., str]]:
    return {
        "fire_enchant": partial(base_enchantment, power=50, element="fire"),
        "ice_enchant": partial(base_enchantment, power=50, element="ice"),
        "lightning_enchant": partial(
            base_enchantment, power=50, element="lightning"
        ),
    }


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def dispatch(spell: Any) -> str:
        return "Unknown spell type"

    @dispatch.register(int)
    def _damage_spell(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @dispatch.register(str)
    def _enchantment_spell(spell: str) -> str:
        return f"Enchantment: {spell}"

    @dispatch.register(list)
    def _multi_cast(spell: list[Any]) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return dispatch


def main() -> None:
    print("Testing spell reducer...")
    powers = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(powers, 'add')}")
    print(f"Product: {spell_reducer(powers, 'multiply')}")
    print(f"Max: {spell_reducer(powers, 'max')}")
    print(f"Min: {spell_reducer(powers, 'min')}")

    print("Testing partial enchanter...")

    def base_enchant(power: int, element: str, target: str) -> str:
        return f"{element.capitalize()} enchantment ({power}) on {target}"

    enchanters = partial_enchanter(base_enchant)
    print(enchanters["fire_enchant"](target="Sword"))
    print(enchanters["ice_enchant"](target="Shield"))
    print(enchanters["lightning_enchant"](target="Staff"))

    print("Testing memoized fibonacci...")
    for num in (0, 1, 10, 15):
        print(f"Fib({num}): {memoized_fibonacci(num)}")
    print(f"Cache info: {memoized_fibonacci.cache_info()}")

    print("Testing spell dispatcher...")
    dispatch = spell_dispatcher()
    print(dispatch(42))
    print(dispatch("fireball"))
    print(dispatch(["fireball", "heal", "shield"]))
    print(dispatch(3.14))


if __name__ == "__main__":
    main()
