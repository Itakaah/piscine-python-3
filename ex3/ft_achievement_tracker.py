import random

ALL_ACHIEVEMENTS: list[str] = [
    'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner',
    'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable',
    'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind',
    'Boss Slayer', 'Hidden Path Finder', 'Legend', 'Ghost Mode',
    'Dragon Slayer', 'Night Owl', 'Speedster', 'Perfectionist',
]

def gen_player_achievements() -> set[str]:
    number: int = random.randint(3, len(ALL_ACHIEVEMENTS))
    return set(random.sample(ALL_ACHIEVEMENTS, number))

if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    alice: set[str] = gen_player_achievements()
    bob: set[str] = gen_player_achievements()
    charlie: set[str] = gen_player_achievements()
    dylan: set[str] = gen_player_achievements()

    print()
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")

    print()
    print(f"All distinct achievements: {alice.union(charlie, bob, dylan)}")

    print()
    print(f"Common achievements: {alice.intersection(bob, charlie, dylan)}")

    print()
    print(f"Only Alice has: {alice - bob.union(dylan, charlie)}")
    print(f"Only Bob has: {bob - alice.union(dylan, charlie)}")
    print(f"Only Charlie has: {charlie - bob.union(dylan, alice)}")
    print(f"Only Dylan has: {dylan - bob.union(alice, charlie)}")

    print()
    print(f"Alice is missing: {set(ALL_ACHIEVEMENTS) - alice}")
    print(f"Bob is missing: {set(ALL_ACHIEVEMENTS) - bob}")
    print(f"Charlie is missing: {set(ALL_ACHIEVEMENTS) - charlie}")
    print(f"Dylan is missing: {set(ALL_ACHIEVEMENTS) - dylan}")