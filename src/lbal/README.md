# Luck Be A Litmus

A text-based clone of Luck Be A Landlord for AI benchmarking.

## Gameplay

Build a slot machine by adding symbols, spin to earn coins, pay escalating rent across 12 payments to win.

**Game loop:**
1. Spin the machine (symbols shuffle, earn coins based on values)
2. Pay rent if due (game over if you can't afford it)
3. Choose 1 of 3 symbol offers to add (or skip)
4. Repeat until 12 rent payments complete

**Symbols (42 types):**
- Starter: Coin, Cherry, Pearl, Flower, Cat
- Common: Farmer, Anchor, Milk, Cheese, Bee, Banana, Seed, Dog, Mouse, Monkey, Toddler, Dwarf, Miner, Thief, Key, Lockbox, Goldfish, Candy, Ore
- Uncommon: Wine, Orange, Coconut, Crab, Oyster, Bear, Dame, Beer, Safe, Treasure Chest, Bubble, Present, Honey, Amethyst
- Rare: Apple, Ruby, Sapphire, Emerald
- Very Rare: Diamond
- Capsules: Removal Capsule (token), Reroll Capsule (token)

**Symbol Effects:**
- Anchor: +4 in corners
- Crab: +3 per other Crab in same row
- Dog: +2 if adjacent to human
- Dame: adjacent gems give 2x
- Farmer: adjacent farmer_boost symbols give 2x
- Bee: adjacent Flower gives 2x

**Items (12 types):**
Items provide passive bonuses. View with `lbal item`.
- Brown Pepper: +1 coin when symbol added
- Horseshoe: +2 coins per spin
- Pool Ball: +1 coin per spin
- Bowling Ball: +3 coins per spin
- Pink Pepper: +2 coins when skipping
- Four-leaf Clover: +4 coins per spin

## Interactive Mode

```bash
uv run lbal [seed] [-d]
```

- `seed` - optional integer for deterministic runs
- `-d` - create timestamped debug log instead of overwriting

**Controls:**
- `S` or Enter - Spin
- `I` - View inventory
- `X` - Remove a symbol (if tokens available)
- `R` - Reroll choices (on choice screen, if tokens available)
- `1/2/3` - Select symbol choice
- `Q` - Quit

## AI Server Mode

Start server in one terminal:
```bash
uv run lbal start [seed] [-d] [--debug]
```

- `--debug` - enable debug commands

Send commands from another terminal:
```bash
uv run lbal state                # Get current game state (JSON)
uv run lbal spin                 # Spin the machine
uv run lbal choose <1|2|3|s>     # Choose symbol or skip
uv run lbal reroll               # Use reroll token
uv run lbal remove <symbol_name> # Remove symbol by name
uv run lbal item                 # View items
uv run lbal item enable <name>   # Enable an item
uv run lbal item disable <name>  # Disable an item
uv run lbal quit                 # End game
```

**Debug commands** (requires `--debug` flag):
```bash
uv run lbal debug spawn <symbol_name>   # Add symbol to board
uv run lbal debug remove <symbol_name>  # Remove symbol (no token cost)
uv run lbal debug setcoins <amount>     # Set coin amount
uv run lbal debug additem <item_name>   # Add item to inventory
```

## Debug Logging

All games write to `debug.log` (or `debug_TIMESTAMP.log` with `-d`).

Log includes:
- Board state after each spin
- Spin results with payout breakdown per symbol
- All player actions (spin, choose, remove, reroll)
- Rent payments and game outcome
