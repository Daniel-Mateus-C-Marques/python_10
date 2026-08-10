#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   higher_magic.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/08/07 11:16:08 by danicamp            #+#    #+#            #
#   Updated: 2026/08/07 12:35:03 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from typing import Callable


def condition(target: str, power: int) -> bool:
    if power > 9 and target:
        return True
    return False


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def fireball(target: str, power: int) -> str:
    return f"{target} attacks with fireball for {power} of power"


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def call_both(tar: str, pw: int):
        return (spell1(tar, pw), spell2(tar, pw))
    return call_both


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def spell_amplified(tar: str, pw: int):
        return base_spell(tar, pw * multiplier)
    return spell_amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def is_authorized(tar: str, pw: int):
        if (condition(tar, pw)):
            return spell(tar, pw)
        return "Spell Fizzled"
    return is_authorized


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence(tar: str, pw: int):
        spell_list = list(sp(tar, pw) for sp in spells)
        return spell_list
    return sequence


if __name__ == "__main__":
    test_values = [6, 18, 14, 20]
    test_targets = ['Dragon', 'Goblin', 'Wizard', 'Knight']
    combined = spell_combiner(heal, fireball)
    amplified = power_amplifier(fireball, 3)
    conditional = conditional_caster(condition, heal)
    sequence = spell_sequence([heal, fireball])
    print("Testing spell_combiner:\n")
    for i in range(4):
        print(f"{combined(test_targets[i], test_values[i])}")
    print("\nTesting spell_combiner:\n")
    for i in range(4):
        print(f"Power before: {test_values[i]}")
        print("Power amplified 3x:\n"
              f"{amplified(test_targets[i], test_values[i])}")
    print("\nTesting conditional_caster:\n")
    for i in range(4):
        print(f"Power: {test_values[i]}")
        print("Power (to be True ,power need to be greater then 9 and "
              "target can not be empty):\n"
              f"{conditional(test_targets[i], test_values[i])}")
    print("\nTesting spell_sequence:\n")
    for i in range(4):
        print(f"{sequence(test_targets[i], test_values[i])}")
