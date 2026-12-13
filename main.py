#!/usr/bin/env python3
"""Write one Yelp-style review by a game character rating its player.

Pure standard library. The gate is a UTF-8 text file at
/output/entry.txt holding 1 to 199 characters, not only whitespace.
"""

import os

# Draft candidates, each built around a different concrete player habit:
# save-scumming, potion hoarding, stat-over-style armour, naming the hero,
# button-mashing, and character creation hidden under a helmet.
CANDIDATES = (
    "★☆☆☆☆ Fearless rogue here: he saves before every door, reloads if I "
    "miss one lockpick, then brags we never fail. Sir, this is our 43rd "
    "Tuesday at this door. Would not quest again.",
    "★☆☆☆☆ Party healer, currently 3 HP: he is saving all 99 elixirs "
    "'for a real emergency.' Sir, you are reading my obituary. "
    "Would not heal again.",
    "★☆☆☆☆ Chosen knight of prophecy here: he sends me to fight dragons "
    "in a clown hat and one boot because +2 defense. Dignity was not in "
    "the loot table. Would not quest again.",
    "★☆☆☆☆ Prophesied savior of kingdoms here; he named me "
    "xX_ButtLord_Xx, so every royal decree now begins, "
    "'Hail, xX_ButtLord_Xx.' Would not quest again.",
    "★☆☆☆☆ I am a black-belt combo master; he found one sweep, spammed "
    "it 400 times, then called the CPU cheap when it finally ducked.",
    "★☆☆☆☆ He spent three hours sculpting my cheekbones, then sealed me "
    "in a helmet for 80 hours. The cheekbones were five stars. "
    "The player is not.",
)

# The save-scumming rogue wins the draft: the habit is concrete and less
# obvious than respawns or rage quits, the lockpick keeps the rogue's voice,
# and "this Tuesday 43 times" turns the complaint into the joke.
ENTRY = CANDIDATES[0]


def main() -> None:
    # Self-check the published gate before writing anything: one line of
    # UTF-8 text, 1 to 199 characters, not only whitespace, and carrying
    # the star rating the review format asks for.
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 199
    assert ENTRY.startswith("★☆☆☆☆ ")
    for candidate in CANDIDATES:
        assert 1 <= len(candidate) <= 199
        assert "\n" not in candidate

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
