#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   functools_artifacts.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/08/07 13:54:10 by danicamp            #+#    #+#            #
#   Updated: 2026/08/07 16:59:03 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from functools import reduce, partial, lru_cache
from typing import Callable
from operator import add, mul


def enchantment(power: int, element: str, target: str) -> str:
    return f"Element: {element}\nTarget: {target}\nPower: {power}"


def spell_reducer(spells: list[int], operation: str) -> int:
    operations = {
        "add": add,
        "multiply": mul,
        "max": max,
        "min": min
    }
    if operation not in operations:
        raise ValueError("Unknown operation")
    if len(spells) == 0:
        return 0
    return reduce(operations[operation], spells)


def partial_enchanter(base_enchantment: Callable):
    return partial(base_enchantment, power=50)


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


if __name__ == "__main__":
    try:
        print("Testing spell_reducer:")
        print("Spell power list: [10, 150, 20, 30]")
        print("Operation 'add':")
        print(f"{spell_reducer([10, 150, 20, 30], "add")}")
        print("Operation 'multiply':")
        print(f"{spell_reducer([10, 150, 20, 30], "multiply")}")
        print("Operation 'max':")
        print(f"{spell_reducer([10, 150, 20, 30], "max")}")
        print("Operation 'min':")
        print(f"{spell_reducer([10, 150, 20, 30], "min")}")
        print("Testing Unknown operation:")
        print(f"{spell_reducer([10, 150, 20, 30], "mi")}")
        print("testing empty list:")
        print(f"{spell_reducer([], "min")}")
    except Exception as e:
        print(f"{e}")
    print("\nTesting partial_enchanter:")
    enc_list: list[Callable] = []
    for i in range(3):
        enc = partial_enchanter(enchantment)
        enc_list.append(enc)
    print(f"{enc_list[0](element="Water", target="Wizard")}")
    print(f"{enc_list[1](element="Fire", target="Dragon")}")
    print(f"{enc_list[2](element="Earth", target="Knight")}")
    print("\nTesting memoized_fibonacci:")
    for i in range(5):
        print(f"Fib({i}): {memoized_fibonacci(i)}")
    print(f"{memoized_fibonacci.cache_info()}")
    for i in range(5):
        print(f"Fib({i}): {memoized_fibonacci(i)}")
    print(f"{memoized_fibonacci.cache_info()}")
    print(f"Fib({5}): {memoized_fibonacci(5)}")
    print(f"{memoized_fibonacci.cache_info()}")
