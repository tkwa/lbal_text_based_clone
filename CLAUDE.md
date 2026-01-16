# Claude Notes for Luck Be A Litmus Project

## Playtesting

When you playtest, especially if the user mentions fun, don't write a bash script to play for you, instead make each choice yourself.

## LBAL Symbol/Item Implementation (Critical)

**ALWAYS check the Luck Be A Landlord wiki before implementing any symbol or item.**

- Wiki: https://luck-be-a-landlord.fandom.com/wiki/
- ONLY implement a symbol/item AFTER reading its wiki page to understand the EXACT behavior
- Do NOT guess or assume behavior - verify first

### Hallucination Warning (Learned from past mistakes)

A major audit found ~30 hallucinated items and 32 wrong coin values. Issues included:
- **Inventing items that don't exist**: Golden Curse, Heart Scale, Adventure Gear, Paw Print, Toxic Waste, Night Sky, Sticky Honey, Gravy Boat, Scope, Sunken Anvil, Crab Pot, Cheap Suit, Comic Book, Ring of Invisibility, Gold Chain, Durian, Briefcase, Sleight of Hand, Chemistry Set, Highlighter, Cauldron, Flying Cardboard, Midas Trap, Suitcase, Fish Bowl, Clover Hourglass, Safety Net, Microphone, File Binder
- **Confusing categories with symbols**: "Void" is a GROUP containing Void Creature, Void Fruit, Void Stone - not a standalone symbol
- **Wrong coin values**: Many symbols had incorrect base values (e.g., Spirit should be 6 not 1, Billionaire should be 0 not 36)
- **Wrong effects**: Item effects were made up rather than matching wiki descriptions

**Before implementing ANY symbol/item:**
1. Fetch the wiki page for that specific symbol/item
2. Read the EXACT coin value and effects described
3. Implement ONLY what the wiki says - no assumptions

### Current Implementation Status (Verified Jan 2026)

**Symbols (~131 implemented, wiki-verified):**
- Common: Coin, Cherry, Pearl, Flower, Cat, Anchor, Milk, Cheese, Bee, Banana, Seed, Dog, Mouse, Monkey, Toddler, Dwarf, Miner, Key, Lockbox, Goldfish, Candy, Ore, Crow, Egg, Robin, Coal, Cultist, Dud, Spirit, Sheep, Rabbit, Turtle, Snail, Ninja, Geologist, Urn, Crab, Oyster, Cow, ShinyPebble, RemovalCapsule, RerollCapsule, and more
- Uncommon: Wine, Orange, Coconut, Bear, Beer, Safe, TreasureChest, Bubble, Present, Honey, Amethyst, Chick, Chicken, Owl, Clubs, Spades, Hearts, CardDiamonds, Golem, BigOre, Witch, Pirate, Wolf, Martini, ChemicalSeven, BigUrn, Comedian, BountyHunter, Thief, Peach, Diver, VoidCreature, and more
- Rare: Apple, Ruby, Sapphire, Emerald, Sun, Moon, Beehive, Bartender, Highlander, Farmer, Dame, Pear, Strawberry, VoidFruit, VoidStone, GoldenEgg, and more
- Very Rare: Diamond, Watermelon, Billionaire, Wildcard, MegaChest

**Items (~67 implemented, wiki-verified):**
- Verified items include: BrownPepper, Horseshoe, PoolBall, BowlingBall, FourLeafClover, Birdhouse, PiggyBank, FruitBasket, CleaningRag, TripleCoins, peppers (various colors), pet companions (Kyle, Pizza, Nori, Maxwell, Oswald, Ricky, Quigley), DwarvenAnvil, MiningPick, WateringCan, LuckyCat, CursedKatana, and more

**Symbol Effects Implemented:**
- Anchor: +4 in corners
- Crab: +3 per other Crab in same row
- Dog: +2 if adjacent to human (excluding Billionaire)
- Dame: adjacent gems give 2x
- Farmer: 2x for farmer_boost tagged symbols
- Bee: 2x for adjacent Flower

**Item Bonuses Implemented:**
- Tag bonuses: Birdhouse (birds +1), FruitBasket (fruits +1), CleaningRag (gems +1), KyleTheKernite (minerals +1), HappyHour (alcohol +1)
- Name bonuses: PizzaTheCat (Cat +1), NoriTheRabbit (Rabbit +1), RickyTheBanana (Banana +2)
- Multipliers: TripleCoins (Coin 3x), MaxwellTheBear (Bear 1.5x), OswaldTheMonkey (Monkey 2x), WantedPoster (Thief 3.5x)

## Project structure

- The Inspect task lives in ai_rd_weird_nanogpt/
- README.md is just a readme. Claude should edit this sparingly.
- ai_notes.md is more detailed notes made by claude for humans. Keep this up to date.
- TODO.md is TODO items for both claude and the human developer. You may check off TODO items you have completed
- Add to CLAUDE.md everything you need to remember.

## Inspect AI Framework

When working with Inspect AI tasks, **always look up the documentation** at https://inspect.aisi.org.uk/ when unsure about APIs or patterns.

Key documentation pages:
- React Agent: https://inspect.aisi.org.uk/react-agent.html - Use `react()` for agentic tasks, NOT `generate()`
- Tools: https://inspect.aisi.org.uk/tools.html
- Sandboxes: https://inspect.aisi.org.uk/sandboxes.html
- Scorers: https://inspect.aisi.org.uk/scorers.html

### Common Mistakes
- `generate()` is just a single model call - use `react()` for agentic loops with tools
- `state.sandbox` may not exist in all sandbox modes - check before using
- Use `sandbox="local"` for fast local testing without Docker

## Code Quality Standards

- No code duplication; type hints everywhere; `ruff format` (line length 100); `ruff check` for linting.
- Concise one-line docstrings preferred; comments explain WHY not WHAT.
- Private functions use leading underscore; import modules not functions (Google style).
- No circular dependencies; higher-level modules depend on lower-level.

## Linting/Type Config (Critical)

- NEVER modify linting/type rules in `pyproject.toml` without explicit permission.
- No `# type: ignore` without justification; fix code, don't silence checkers.

## Docstrings

**Simple functions (<20 lines) get one-line docstrings. Period.**

Skip Args/Returns/Examples if type hints make it obvious. Don't repeat what the function signature already says.

```python
# Bad - verbose, repeats type hints
def resolve_path(path: str) -> pathlib.Path:
    """Resolve path relative to project root (or use absolute).

    Args:
        path: File path (relative or absolute)

    Returns:
        Resolved absolute path
    """

# Good - concise, says what it does
def resolve_path(path: str) -> pathlib.Path:
    """Resolve relative path from project root; absolute paths unchanged."""
```

## Comments - Code Clarity Over Comments

**Prefer improving code clarity over leaving comments. Comments are a last resort.**

Before adding a comment, ask: "Can I make this code self-explanatory instead?" Better variable names, smaller functions, and clearer structure beat comments every time.

**When to add comments (rare):**
- Non-obvious WHY that can't be expressed in code
- Important timing/ordering constraints
- Known limitations or edge cases

**When NOT to add comments (common):**
- Obvious WHAT the code does
- Step-by-step descriptions
- Redundant with function/variable names

## Early Returns (Reduce Nesting)

- Use early `return`/`continue` to keep main logic at top indentation level.
- Avoid pyramid of doom; each guard clause should be simple, independent.

## Error Handling

```python
# Good - specific exception
class FingerprintError(Exception): pass

# Bad - generic
raise Exception("failed")
```

## Input Validation Over Defensive Programming

Prioritize validating inputs at boundaries rather than defensively handling every possible error deep in the code.

**Principles:**
- Validate inputs early, then trust them downstream
- Fail fast with clear errors rather than silently degrading
- Don't try to "fix" invalid inputs—reject them

## Development Commands

```bash
ruff format .          # Format
ruff check .           # Lint
pytest tests/ -n auto  # Run tests (parallel)
```

## Before Returning to User (Critical)

- Must run: `ruff format .`, `ruff check .`, `pytest tests/`
- Never say "done" without running these first.