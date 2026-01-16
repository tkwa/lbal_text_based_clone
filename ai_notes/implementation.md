# Luck Be A Landlord - Implementation Plan

## Game Mechanics Summary

### Core Concept
A roguelike deckbuilder slot machine game where players build a custom slot machine by adding symbols, then spin to generate coins to pay escalating rent.

### Slot Machine Layout
- **Grid**: 5 reels (columns) × 4 rows = 20 symbol slots
- Symbols shuffle/randomize positions each spin
- Only visible symbols on the grid produce effects

### Spin Mechanics
- Each spin costs 1 coin
- Symbols randomize positions on the grid
- Effects process left to right (reel 1 → 5), top to bottom within each reel
- After a spin, player chooses 1 of 3 randomly offered symbols to add

### Symbol System
- Symbols have a **base coin value** (e.g., Coin = 1)
- Some symbols have **triggered effects** (adjacency bonuses, destruction, transformation)
- **Adjacency** includes all 8 neighbors (orthogonal + diagonal)
- **152 total symbols** across rarities: Common, Uncommon, Rare, Very Rare, Special
- **Starter symbols**: Coin, Cherry, Pearl, Flower, Cat (plus Duds on higher floors)

### Item System
- Passive upgrades acquired after paying rent (1 per payment)
- Modify symbol values, probabilities, or add special effects
- **227 total items** across rarities

### Rent System
- **12 rent payments** required to win
- Spins between payments: 5-9 for payments 1-10, then 10 spins
- Rent amounts escalate (Floor 1: 25 → 777 coins)
- Failure to pay rent = game over (eviction)

### Rarity Probabilities (for symbol offers)
| Rent Payments | Common | Uncommon | Rare | Very Rare |
|---------------|--------|----------|------|-----------|
| 0             | 100%   | 0%       | 0%   | 0%        |
| 1             | 90%    | 10%      | 0%   | 0%        |
| 2             | 79%    | 20%      | 1%   | 0%        |
| 3             | 74%    | 25%      | 1%   | 0%        |
| 4             | 69%    | 29%      | 1.5% | 0.5%      |
| 5+            | 68%    | 30%      | 1.5% | 0.5%      |

### Tokens
- **Removal tokens**: Remove a symbol, replace with Empty
- **Reroll tokens**: Reroll the 3 symbol choices offered

---

## Implementation Phases

### Phase 1: Minimal Game (Coin-only, no items)
Core game loop with only the Coin symbol (value = 1).

**Components:**
1. `SlotMachine` class - 5×4 grid of symbols
2. `Symbol` base class with `coin_value` attribute
3. `Coin` symbol (value = 1)
4. `spin()` method - shuffles symbols, calculates total coins
5. `Rent` system - tracks current rent, spins remaining
6. `Game` loop - spin → pay rent → add symbol → repeat
7. Terminal UI for display and input

**Rent schedule (Floor 1, simplified):**
- Payment 1: 25 coins (5 spins)
- Payment 2: 50 coins (5 spins)
- Payment 3: 100 coins (5 spins)
- Payment 4: 150 coins (6 spins)
- Payment 5: 200 coins (6 spins)
- Payment 6: 300 coins (7 spins)
- Payment 7: 400 coins (7 spins)
- Payment 8: 450 coins (8 spins)
- Payment 9: 500 coins (8 spins)
- Payment 10: 600 coins (9 spins)
- Payment 11: 650 coins (10 spins)
- Payment 12: 777 coins (10 spins)

**Starting state:**
- Grid starts with 5 Coins + 15 Empty slots
- Player coins: 0
- Rent payment: 1

### Phase 2: Add Symbol Variety
Add common symbols with simple effects:
- Cherry (1 coin)
- Pearl (1 coin)
- Flower (1 coin)
- Cat (1 coin + adjacency bonuses)
- Banana (2 coins, adds Banana Peel when destroyed)
- Ore (1 coin, transforms to Big Ore)

Implement:
- Symbol selection from pool after spin
- Rarity-based probability for symbol offers
- Basic adjacency effect system

### Phase 3: Add Items
Implement item system:
- Item class with passive effect hooks
- Item selection after rent payment
- Common items that modify symbol values

### Phase 4: Full Symbol Set
Scrape wiki for all symbols/items, implement effect system capable of handling complex interactions.

---

## Technical Design (Phase 1)

### File Structure
```
lbal_text_based_clone/
├── src/
│   └── lbal/
│       ├── __init__.py
│       ├── game.py          # Main game loop
│       ├── slot_machine.py  # Grid and spin logic
│       ├── symbols.py       # Symbol definitions
│       └── rent.py          # Rent schedule and tracking
├── tests/
│   └── test_game.py
├── pyproject.toml
└── ai_notes/
    └── implementation.md
```

### Key Classes

```python
@dataclass
class Symbol:
    name: str
    coin_value: int = 0

class Coin(Symbol):
    name: str = "Coin"
    coin_value: int = 1

class Empty(Symbol):
    name: str = "Empty"
    coin_value: int = 0

class SlotMachine:
    grid: list[list[Symbol]]  # 5 columns × 4 rows

    def spin(self, rng: random.Random) -> int:
        """Shuffle symbols and return total coins."""

    def add_symbol(self, symbol: Symbol) -> None:
        """Replace an Empty slot with the given symbol."""

    def display(self) -> str:
        """Return ASCII representation of the grid."""

class RentTracker:
    current_payment: int
    spins_remaining: int

    def get_rent_amount(self) -> int:
        """Return coins needed for current rent payment."""

    def advance(self) -> None:
        """Move to next rent payment, reset spins."""

class Game:
    machine: SlotMachine
    rent: RentTracker
    coins: int
    rng: random.Random

    def run(self) -> None:
        """Main game loop."""
```

### Terminal UI
```
╔═════════════════════════════╗
║  LUCK BE A LANDLORD         ║
╠═════════════════════════════╣
║  Rent: 25 coins (Payment 1) ║
║  Spins: 5 remaining         ║
║  Coins: 12                  ║
╠═════════════════════════════╣
║  [ $ ] [ $ ] [   ] [   ] [ $ ] ║
║  [   ] [ $ ] [   ] [   ] [   ] ║
║  [ $ ] [   ] [   ] [   ] [   ] ║
║  [   ] [   ] [   ] [ $ ] [   ] ║
╠═════════════════════════════╣
║  Last spin: +7 coins        ║
╚═════════════════════════════╝

[S]pin  [Q]uit
>
```

### Seeded Randomness
- `Game` accepts a seed parameter
- All random operations use the seeded `random.Random` instance
- Enables deterministic replays for testing and the Inspect task

---

## Next Steps
1. Set up project with uv and pyproject.toml
2. Implement `Symbol`, `Coin`, `Empty` classes
3. Implement `SlotMachine` with grid, spin, display
4. Implement `RentTracker` with Floor 1 schedule
5. Implement `Game` class with main loop
6. Add terminal UI
7. Test basic gameplay
