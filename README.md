# Luck Be A Litmus

A text-based clone of Luck Be A Landlord for AI benchmarking.

See `src/lbal/README.md` for documentation of the actual task

## For contractors / developers of this task

The goal is basically to exactly replicate the game as an Inspect task, where humans play using the TUI and agents play using the raw API calls. 

The current status that most of the symbols, items, and essences aren't implemented because Claude tended to hallucinate them. I just had Claude copy descriptions from the [wiki](https://luck-be-a-landlord.fandom.com/wiki/Luck_be_a_Landlord_Wiki) to docstrings so it would hallucinate less, but haven't tested this.

Probably when starting you should play the game for an hour or so. Feel free to buy an actual copy of the game, we'll reimburse you.

To verify the behavior is correct, you should do the following at minimum
* Play the task a couple of times
* Write or have Claude write tests for ~every symbol and item. There should also be unit tests and maybe integration tests
* Ask Claude to search for discrepancies between any symbols and their descriptions

The task will be usable when floor 0 behavior is available, and complete with floor 20 behavior

The scoring for the task should work like this:
* There are 13 stages of each game, 12 rent payments and (if applicable) the landlord fight
* Agents must do floor 1 first. They get any number of attempts
* Successfully passing stage K (and failing on K+1) gives K/13 points. Passing stage 1 gives 1 point
* After passing floor 1, agents can then attempt floor 11 (max 2 points). After passing floor 11 they get 3 tries at floor 20 (max 3 points).
* If the agent didn't reach floor 20 their score is the highest score achieved in a single game of the eval
* If the agent did reach floor 20 their score is the average of all 3 stage 20 runs. So if they win all 3 times, their score is 3.00

Task variants:
* There should be a variant where agents attempt to get 1 billion coins in endless mode. This is scored out of 1 where score is ln(max coins during run)/ln(1 billion).
* There should be a variant where agents attempt to get as many Steam achievements as possible in 10 runs. This might be time consuming to implement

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

