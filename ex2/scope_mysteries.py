#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   scope_mysteries.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/08/07 12:36:07 by danicamp            #+#    #+#            #
#   Updated: 2026/08/07 13:52:08 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from typing import Callable, Any


def mage_counter() -> Callable:
    count: int = 0

    def counter():
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    total_power = initial_power

    def add_power(pw: int):
        nonlocal total_power
        total_power += pw
        return total_power
    return add_power


def enchantment_factory(enchantment_type: str) -> Callable:
    def apply_enchantment(item: str):
        return f"{enchantment_type} {item}"
    return apply_enchantment


def memory_vault() -> dict[str, Callable]:
    memory = {}

    def store(key: str, value: Any) -> None:
        memory[key] = value

    def recall(key: str) -> Any:
        if key in memory:
            return memory[key]
        return "Memory not found"
    return {"store": store, "recall": recall}


if __name__ == "__main__":
    total_power = spell_accumulator(10)
    print("Testing mage_count:\n")
    print("Creating the first counter:")
    counter1 = mage_counter()
    for i in range(10):
        print("Calling mage_counter():")
        print(f"Counter1 = {counter1()}")
    print("\nCreating the second counter:")
    counter2 = mage_counter()
    for i in range(5):
        print("Calling mage_counter():")
        print(f"Counter2 = {counter2()}")
    print(f"\nCalling both counters: {counter1()}, {counter2()}")
    print("\nTesting spell_accumulator:\n")
    print(f"Initial power: {total_power(0)}")
    for i in range(3):
        print(f"Adding 5 of power: {total_power(5)}")
    enchantment_types = ['Earthen', 'Flaming', 'Windy']
    items_to_enchant = ['Cloak', 'Ring', 'Wand', 'Amulet']
    print("\nTesting enchantment_factory:\n")
    for enc in enchantment_types:
        factory = enchantment_factory(enc)
        for item in items_to_enchant:
            print(f"Enchanted item: {factory(item)}")
        print()
    print("\nTesting enchantment_factory:\n")
    vault = memory_vault()
    for item in items_to_enchant:
        vault["store"](item, 1)
    print("Saved in memory:")
    for item in items_to_enchant:
        print(f"{item}: {vault["recall"](item)}")
    print("\nTesting key out of memory:")
    print(f"{"Nada"}: {vault["recall"]("Nada")}")    
