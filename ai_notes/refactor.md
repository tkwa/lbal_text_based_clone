# Refactoring Plan for Luck Be A Litmus

## Current Codebase Analysis

### File Sizes and Responsibilities
| File | Lines | Purpose |
|------|-------|---------|
| symbols.py | ~1500 | 131 symbol class definitions |
| items.py | ~1250 | 100+ item class definitions (67 active) |
| slot_machine.py | ~220 | Grid mechanics, adjacency, payouts |
| game.py | ~390 | Main game loop, UI, state |
| rent.py | ~52 | Rent schedule tracking |
| cli.py | ~150 (est) | CLI command handling |
| server.py | ~200 (est) | AI mode server |

### Identified Issues

#### 1. Dead Code in items.py (High Priority)
**Problem**: ~35 hallucinated item classes still exist but aren't in ALL_ITEMS. They're dead code that confuses future development.

**Files affected**: items.py lines 700-1100

**Examples**:
- `ComicBook`, `Microphone`, `FishBowl`, `ShinyPebble` (as item)
- `RingofInvisibility`, `GravyBoat`, `Scope`, `FileBinder`
- `CrabPot`, `SunkenAnvil`, `CheapSuit`, `ChemistrySet`
- `Highlighter`, `Cauldron`, `Briefcase`, `Durian`
- `SleightOfHand`, `CloverHourglass`, `Suitcase`, `GoldChain`
- `MidasTrap`, `FlyingCardboard`, `PawPrint`, `AdventureGear`
- `VoidStone` (item), `NightSky`, `StickyHoney`, `ToxicWaste`
- `HeartScale`, `GoldenCurse`, `SafetyNet`, `BrokenMirror`
- `Guillotine`

**Action**: Delete these classes entirely.

#### 2. Item Rarity Pools Missing (Medium Priority)
**Problem**: Symbols have COMMON_SYMBOLS, UNCOMMON_SYMBOLS, RARE_SYMBOLS, VERY_RARE_SYMBOLS pools for weighted selection. Items only have ALL_ITEMS, so item selection currently uses no rarity weighting.

**Files affected**: items.py, game.py (if item selection is added)

**Action**: Add COMMON_ITEMS, UNCOMMON_ITEMS, RARE_ITEMS, VERY_RARE_ITEMS lists similar to symbols.py, grouping by Item.rarity field.

#### 3. Hardcoded Symbol Effects in SlotMachine (Medium Priority)
**Problem**: slot_machine.py has hardcoded effect checks for specific symbols:
- `is_adjacent_to_farmer()` - line 65
- `is_adjacent_to_bee()` - line 71
- `is_adjacent_to_dame()` - line 95
- Direct isinstance checks for Anchor, Crab, Dog, Flower

This makes adding new adjacency effects require modifying slot_machine.py.

**Files affected**: slot_machine.py lines 65-160

**Possible improvements**:
1. **Registry approach**: Symbol classes define their effects in a method, slot_machine queries them
2. **Visitor pattern**: Effects defined on symbols, slot_machine visits each symbol
3. **Keep as-is**: Current approach is readable and explicit; adding 10-15 more effects won't be unmanageable

**Recommendation**: Keep as-is for now. The explicit approach is easier to debug and understand. Refactor if effects count exceeds ~30.

#### 4. Symbol Class Repetition (Low Priority)
**Problem**: Each symbol class follows the same pattern:
```python
@dataclass
class Cherry(Symbol):
    """Cherry - a fruit that Farmer can boost."""
    name: str = "Cherry"
    coin_value: int = 1
    display_char: str = "c"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})
```

This is ~10 lines per symbol × 131 symbols = ~1300 lines of boilerplate.

**Alternative**: Data-driven approach with a factory:
```python
SYMBOL_DATA = {
    "Cherry": {"value": 1, "char": "c", "tags": ["fruit", "farmer_boost"]},
    ...
}
def create_symbol(name: str) -> Symbol: ...
```

**Recommendation**: Keep as-is. Explicit classes provide:
- Type checking with isinstance()
- IDE autocomplete
- Easy-to-read symbol-specific documentation
- No magic string lookups

The ~1300 lines are effectively a data file with validation.

#### 5. Missing Item Effect Implementations (High Priority)
**Problem**: Several items in ALL_ITEMS have descriptions but no actual effect implementation:
- `CardboardBox` - "Gives 1 per 0-coin symbol" - needs custom logic
- `XRayMachine` - "Ores produce better gems" - needs ore destruction hook
- `VoidParty` - has correct `get_symbol_bonus` but description says "+2" not implemented

**Files affected**: items.py

**Action**: Either implement these effects properly or remove them from ALL_ITEMS until implemented.

## Recommended Actions

### Immediate (Before Human Testing)
1. **Delete dead item classes** - Remove ~35 hallucinated classes from items.py
2. **Fix or remove incomplete items** - CardboardBox, XRayMachine have incomplete effects

### Short Term (After Human Testing)
3. **Add item rarity pools** - If item selection is implemented
4. **Add more symbol effects** - As needed for gameplay

### Not Recommended
- Data-driven symbol/item definitions (loses type safety, IDE support)
- Heavy abstraction of adjacency effects (current code is readable)
- Splitting symbols.py into multiple files (makes cross-references harder)

## Code Quality Notes

### What's Working Well
- Clear separation of concerns (symbols, items, machine, game, rent)
- Consistent patterns across symbols and items
- Good test coverage for core mechanics
- Debug logging throughout

### Style Consistency
- All files follow `ruff format` guidelines
- Type hints everywhere
- One-line docstrings preferred
- No circular imports

## Estimated Effort

| Task | Files | Lines Changed | Complexity |
|------|-------|---------------|------------|
| Delete dead item classes | items.py | -400 | Low |
| Fix incomplete items | items.py | +20 | Medium |
| Add item rarity pools | items.py | +30 | Low |
| Total | | ~+50/-400 | Low-Medium |
