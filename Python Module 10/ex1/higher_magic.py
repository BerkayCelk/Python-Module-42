#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   higher_magic.py                                     :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli@student.42istanbul.com.tr          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/12/23 21:30:00 by berkceli           #+#    #+#             #
#   Updated: 2026/12/23 21:30:00 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

from collections.abc import Callable
from typing import Any


def spell_combiner(
    spell1: Callable[..., Any], spell2: Callable[..., Any]
) -> Callable[..., tuple[Any, Any]]:
    def combined(*args: Any, **kwargs: Any) -> tuple[Any, Any]:
        return (spell1(*args, **kwargs), spell2(*args, **kwargs))

    return combined


def power_amplifier(
    base_spell: Callable[..., Any], multiplier: int
) -> Callable[..., Any]:
    def amplified(target: str, power: int) -> Any:
        return base_spell(target, power * multiplier)

    return amplified


def conditional_caster(
    condition: Callable[..., bool], spell: Callable[..., Any]
) -> Callable[..., Any]:
    def cast(*args: Any, **kwargs: Any) -> Any:
        if condition(*args, **kwargs):
            return spell(*args, **kwargs)
        return "Spell fizzled"

    return cast


def spell_sequence(
    spells: list[Callable[..., Any]]
) -> Callable[..., list[Any]]:
    def cast_all(*args: Any, **kwargs: Any) -> list[Any]:
        return [spell(*args, **kwargs) for spell in spells]

    return cast_all


def main() -> None:
    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target} for {power} damage"

    def heal(target: str, power: int) -> str:
        return f"Heals {target} for {power} HP"

    def has_enough_power(target: str, power: int) -> bool:
        return bool(target) and power >= 15

    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    print(f"Is combined callable? {callable(combined)}")
    res1, res2 = combined("Dragon", 10)
    print(f"Combined spell result: {res1}, {res2}")

    print("Testing power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    print(f"Original: {fireball('Dragon', 10)}")
    print(f"Amplified: {mega_fireball('Dragon', 10)}")

    print("Testing conditional caster...")
    safe_fireball = conditional_caster(has_enough_power, fireball)
    print(safe_fireball("Dragon", 10))
    print(safe_fireball("Dragon", 20))

    print("Testing spell sequence...")
    sequence = spell_sequence([fireball, heal])
    print(sequence("Dragon", 12))


if __name__ == "__main__":
    main()
