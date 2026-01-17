# Missing Symbol and Item Implementations

This is a comprehensive audit of symbols and items that are declared but have incomplete or missing implementations.

## Symbol Categories with Issues

### 1. Counter/Timer-Based Effects (Not Implemented)

These symbols have spin-based counters mentioned in their docstrings but no actual counter logic:

| Symbol | Expected Behavior | Current Status |
|--------|-------------------|----------------|
| **Magpie** | Costs 1/spin, gives 9 every 4 spins | Only has coin_value: -1, no 4-spin counter |
| **Crow** | Gives 2 coins but -1 every 4th spin | Only has coin_value: 2, no 4th spin penalty |
| **Owl** | Gives 1 coin + another 1 every 3 spins | Only has coin_value: 1, no 3-spin bonus |
| **Sloth** | Gives coins every few spins | Only has coin_value: 1, no counter logic |
| **Robin Hood** | Costs 4/spin, gives 25 every 4 spins | Only has coin_value: -4, no 4-spin payout |
| **Golem** | Creates 5 Ore after 5 spins | No creation logic implemented |

### 2. Permanent Boost Effects (Not Implemented)

These symbols should permanently increase their value under certain conditions:

| Symbol | Expected Behavior | Current Status |
|--------|-------------------|----------------|
| **Wine** | Gives +1 permanently after paying 8 times | No permanent boost tracking |
| **Pear** | Permanently gains +1 when boosted | No permanent boost tracking |
| **Amethyst** | Permanently gives +1 when boosted | No permanent boost tracking |

### 3. Eater/Destruction Interactions (Not in process_eater_destruction)

These symbols should destroy adjacent symbols for bonus coins but aren't implemented:

| Eater Symbol | Target | Expected Bonus | Status |
|--------------|--------|----------------|--------|
| **Monkey** | Adjacent Banana/Coconut | 6x their value | Not implemented |
| **Toddler** | Adjacent Present/Candy/Piñata/Bubble | 6 coins each (wiki-verified) | Not implemented |
| **Dwarf** | Adjacent Beer/Wine | 10x their value | Not implemented |
| **Miner** | Adjacent Ore/Big Ore | 15 coins each (wiki-verified) | Not implemented |
| **Key** | Adjacent Lockbox/Safe/TreasureChest/MegaChest | Opens them, then Key destroys itself (wiki-verified) | Not implemented |
| **Bounty Hunter** | Adjacent Thief | 20 coins each | Not implemented |
| **Geologist** | Adjacent ores/low gems | +1 permanently per destroy | Not implemented |
| **Hooligan** | Adjacent Urns/Big Urns/Tombs | 6 coins each | Not implemented |
| **Diver** | Adjacent Anchors/Pearls | Bonus (check wiki) | Not implemented |
| **Eldritch Creature** | Adjacent Cultists/Witches/Hexes | +1 permanently per destroy | Not implemented |
| **General Zaroff** | Adjacent human faces | 25 coins each | Not implemented |
| **Robin Hood** | Adjacent Billionaire/Target/Apple | Destroy for bonus | Not implemented |

### 4. Production Effects (Not Implemented)

These symbols should spawn new symbols under certain conditions:

| Symbol | Production Effect | Status |
|--------|-------------------|--------|
| **Oyster** | Can produce Pearl | No production logic |
| **Seed** | Can grow into Flower | No growth logic |
| **Beehive** | 10% chance to add Honey each spin | No production logic |
| **Bartender** | 10% chance to add alcohol each spin | No production logic |
| **Cow** | Produces Milk | No production logic |
| **Goose** | 1% chance to add Golden Egg | No production logic |
| **King Midas** | Adds Coin each spin | No production logic |
| **Mine** | Adds 1 Ore each spin | No production logic |

### 5. Growth/Transformation Effects (Not Implemented)

| Symbol | Transformation | Status |
|--------|----------------|--------|
| **Chick** | 10% chance to grow into Chicken | No growth logic |
| **Egg** | 10% chance to hatch into Chick | No hatch logic |

### 6. On-Destruction Callbacks (Not Implemented)

These symbols should do something special when destroyed:

| Symbol | On Destruction | Status |
|--------|----------------|--------|
| **Banana** | Adds Banana Peel | No callback |
| **Coconut** | Adds 2 Coconut Half | No callback |
| **Chicken** | Produces Egg | No callback |
| **Thief** | Gives bonus coins | No callback |
| **Big Ore** | Adds 2 random gems | No callback |
| **Chemical Seven** | Gives 7 coins, adds Lucky Seven item | No callback |
| **Billionaire** | Gives 39 coins | No callback |
| **Tomb** | Adds Spirit | No callback |
| **Frozen Fossil** | Adds Eldritch Creature after 20 spins | Has max_spins but no creation |
| **Mine** | Adds Mining Pick item | No callback |

### 7. On-Removal Callbacks (Not Implemented)

| Symbol | On Removal | Status |
|--------|------------|--------|
| **Jellyfish** | Grants 1 removal token | No callback |
| **Sand Dollar** | Gives 10 coins | No callback |

### 8. Adjacency Multiplier Effects (Not in calculate_symbol_payout)

These should give multipliers to adjacent symbols:

| Symbol | Effect | Status |
|--------|--------|--------|
| **Sun** | Adjacent Flowers give 5x more (wiki-verified), Seeds +50% grow chance | Not implemented |
| **Moon** | Adjacent Owl/Rabbit/Wolf give 3x more (wiki-verified), adds 3 Cheese when destroyed | Not implemented |
| **Comedian** | Adjacent Banana/Dog/Monkey/Toddler/Joker give 3x | Not implemented |
| **Light Bulb** | Adjacent minerals give 2x, destroys after 5 boosts | Not implemented |
| **Joker** | Adjacent suit cards give 2x | Not implemented |
| **King Midas** | Adjacent Coin give 3x | Not implemented |
| **Rain** | Adjacent Flower 2x | Not implemented |

### 9. Symbol-Boosting Effects (Not Implemented)

| Symbol | Boost Effect | Status |
|--------|--------------|--------|
| **Card Shark** | Boosts card symbols | Not implemented |
| **Chef** | Boosts food symbols | Not implemented |
| **Mrs. Fruit** | Boosts fruit symbols | Not implemented |
| **Beastmaster** | Boosts animal symbols | Not implemented |

### 10. Card Suit Mechanics (Not Implemented)

| Symbol | Expected Behavior | Status |
|--------|-------------------|--------|
| **Clubs** | +1 per adjacent Clubs/Spades, +1 if 3+ suits on board | Not implemented |
| **Spades** | +1 per adjacent Clubs/Spades, +1 if 3+ suits on board | Not implemented |
| **Hearts** | +1 per adjacent Hearts/Diamonds, +1 if 3+ suits on board | Not implemented |
| **CardDiamonds** | +1 per adjacent Hearts/Diamonds, +1 if 3+ suits on board | Not implemented |

### 11. Special Mechanics (Not Implemented)

| Symbol | Mechanic | Status |
|--------|----------|--------|
| **Wildcard** | Gives coins equal to highest adjacent symbol | Not implemented |
| **Watermelon** | +1 per other Watermelon on board | Not implemented |
| **Strawberry** | +1 if 2+ Strawberries on board | Not implemented |
| **Cultist** | Wiki-verified: +1 per other Cultist on board, +1 bonus if 3+ Cultists | Not implemented |
| **Highlander** | Only one can ever exist | No uniqueness check |
| **Three-Sided Die** | Gives 1-3 randomly | coin_value: 2, no random |
| **Five-Sided Die** | Gives 1-5 randomly | coin_value: 3, no random |
| **Gambler** | Destroyed when dice roll 1, pays 2/spin after destruction | No dice logic |
| **Void symbols** | Adjacent Empty give +1, gives 8 when destroyed | Not implemented |

### 12. Arrow Mechanics (Not Implemented)

| Symbol | Effect | Status |
|--------|--------|--------|
| **Bronze Arrow** | Pointed symbols give 2x | Not implemented |
| **Silver Arrow** | Pointed symbols give 3x | Not implemented |
| **Golden Arrow** | Pointed symbols give 4x | Not implemented |
| **Target** | Gives 10 when destroyed by arrows | Not implemented |

### 13. Other Missing Mechanics

| Symbol | Issue |
|--------|-------|
| **Bee** | Wiki-verified: Should boost adjacent Flower/Beehive/Honey 2x AND gain +1 per adjacent. Code only does 2x Flower |
| **Bar of Soap** | "Cleans adjacent symbols" - unclear what this means |
| **Matryoshka Doll** | "Contains smaller dolls" - unclear mechanics |
| **Midas Bomb** | "Turns adjacent symbols to gold" - not implemented |
| **Magic Key** | "Opens chests" - not implemented |
| **Rabbit Fluff** | "1.2x better rare odds" - no rarity modifier system |
| **Omelette** | "Created from eggs" - should be produced somehow |

---

## Item Issues

### 1. Items with No Implementation

These items are declared but have no actual effect code:

| Item | Expected Effect | Status |
|------|-----------------|--------|
| **Chili Powder** | +2 for each pepper item owned | No implementation |
| **Purple Pepper** | +5 if 3+ adjacent same symbols | No implementation |
| **Gray Pepper** | +6 when spending removal token | No hook in removal flow |
| **Lime Pepper** | +6 when spending reroll token | No hook in reroll flow |
| **Mining Pick** | +10 when ore destroyed | No destruction hook |
| **Watering Can** | Seeds 100% grow, +12 extra | Seeds don't grow at all |
| **Tax Evasion** | Symbols cost 1 less | No symbol cost system |
| **Lockpick** | 35% destroy chests for bonus | No implementation |
| **Lucky Cat** | 1.3x better rare odds per Cat | No rarity modifier system |
| **Quigley the Wolf** | Dogs transform to wolves | No transformation logic |
| **Cursed Katana** | Ninja 2x per adjacent ninja | No adjacency check |
| **Rusty Gear** | 3+ adjacent same give 2x | No adjacency detection |
| **Egg Carton** | Collects eggs for 1 each (max 6) | No collection logic |
| **Holy Water** | Hexes lose negatives, give +1 | No hex modification |
| **Comfy Pillow** | Skip last spin for Rare+ item | No last-spin detection |
| **Quiver** | Arrows hit two directions | No arrow system |
| **Treasure Map** | Destroy after 20 spins for Key + Chest | No spin counter |
| **Fertilizer** | Seeds 30% more likely to grow | Seeds don't grow |
| **Coin on a String** | Removes Coins for 3 each | Only gives 1, no removal |
| **Sunglasses** | +1 if 3+ removal tokens | No token count check |
| **Oil Can** | Re-spin column for 2x every 5 spins | No implementation |
| **Protractor** | Corners adjacent to all every 3 spins | No implementation |
| **Telescope** | Corners adjacent to all every 2 spins | No implementation |
| **Swapping Device** | Random symbol swap each spin | No swap logic |
| **Ancient Lizard Blade** | +9, -1 per duplicate symbol | No duplicate detection |
| **Copycat** | Cats become wildcards | No transformation |
| **Booster Pack** | Destroy for symbol pool | No destruction UI |
| **X-ray Machine** | Ore/Big Ore only add Rare+ gems | No gem filtering |
| **Checkered Flag** | Countdown symbols take 1 less spin | No counter modification |
| **Lucky Dice** | Dice always roll max | No dice system |

### 2. Items with Partial Implementation

| Item | Issue |
|------|-------|
| **Black Cat** | Has 2x Cat multiplier, but missing "gives 9 on multiples of 13" |
| **Piggy Bank** | Gives flat 2/spin, missing collection + destroy for 2.5x mechanic |

---

## Summary Statistics

- **Symbols with missing implementations:** ~75+
- **Items with missing implementations:** ~30+
- **Core mechanics not implemented:**
  - Spin counters for periodic effects
  - Permanent stat boosts
  - Production/spawning system
  - On-destruction callbacks
  - On-removal callbacks
  - Arrow pointing mechanics
  - Card suit synergies
  - Dice randomization
  - Symbol transformation system
  - Rarity modifiers

## Priority Fixes (Most Common/Important)

1. **Eater destruction** - Many eaters missing (Monkey, Toddler, Dwarf, Miner, Key)
2. **Spin counters** - Magpie, Owl, Crow, Sloth all need periodic effects
3. **Production system** - Beehive, Bartender, Cow, Goose need to spawn symbols
4. **On-destruction callbacks** - Banana, Coconut, Thief, Billionaire need bonus on death
5. **Adjacency multipliers** - Sun, Moon, Comedian need to boost adjacent symbols
