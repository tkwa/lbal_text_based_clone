# Luck Be A Litmus

A text-based clone of Luck Be A Landlord for AI benchmarking.

See `src/lbal/README.md` for 

## Prompt for Claude (will be updated regularly)

The goal of this repo is to implement a terminal-based clone of the game Luck Be A Landlord for AI evaluation purposes, using documentation available on the wiki. First we will implement the game, and after the human confirms it works well, we will make it an Inspect task.

Use python and uv, and refer to TODO.md for specific tasks.

## Implementation status

Note for Claude: this should be no more than 200 words

**Core Game**: Complete slot machine with 5x4 grid, rent system (12 payments), symbol choices, and CLI interface. Supports both human play (`lbal start`) and AI mode (server commands).

**Symbols**: 131 symbols implemented across 4 rarities (Common 60%, Uncommon 25%, Rare 12%, Very Rare 3%). Includes adjacency effects (Anchor, Crab, Dog), multipliers (Dame, Farmer, Bee), destruction triggers (Spirit, Billionaire), and special mechanics (Wildcard, MegaChest).

**Items**: 67 wiki-verified items in pool. Supports tag bonuses (Birdhouse +1 birds, FruitBasket +1 fruits), name bonuses (PizzaTheCat +1 Cat), and multipliers (TripleCoins 3x Coin, WantedPoster 3.5x Thief).

**Features**: Removal/reroll capsules and tokens, inventory screen, debug commands (spawn, remove, setcoins).

**Tests**: 23 tests covering core mechanics, symbol effects, and item bonuses.

