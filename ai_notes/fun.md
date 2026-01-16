# Fun/Unfun Notes from Playtesting

## Game 1 (Seed 42) - Lost at Rent 2 (48/50 coins)

### What was FUN:
- **Meaningful early choices**: Bubble (2 coins) vs Magpie (-1) vs Dud (0) - obvious best pick but still felt good
- **Synergy moments**: Picked Lockbox early, then Key appeared later - felt rewarding that my choice "paid off"
- **Bubble self-destruct**: Knowing it would pop after 3 payouts added tension. Saw it disappear as expected.
- **Escalating pressure**: 25 rent is easy, 50 rent is hard. The ramp creates drama.
- **The math being tight**: Losing by 2 coins felt fair - I could have done better with different choices

### What was UNFUN:
- **Boring Commons choices**: Most choices were "1 coin vs 1 coin vs 1 coin" - no interesting tradeoffs
- **Key+Lockbox didn't work**: They landed adjacent but nothing happened (not implemented)
- **Early game lacks variety**: 100% Commons at rent 0 means you never see interesting symbols until later
- **No items**: Would add strategic depth if items were offered alongside symbols

### Missing Features Noticed:
- Key should destroy adjacent Lockbox/Safe/Treasure Chest
- Need more eater destruction combos implemented

### BUGS TO FIX:
- ~~**Sheep symbol exists but shouldn't** - not in the original game, hallucinated~~ FIXED
- **Turtle needs fixing** - behavior may be incorrect

## Game 2 (Seed 300) - Lost at Rent 5 (195/200 coins)

### What was FUN:
- **Higher value choices appeared**: Five-Sided Die (3), Three-Sided Die (2), Pufferfish (2) gave meaningful upgrades
- **Close finish adds tension**: Losing by 5 coins felt fair - I could see where I might have done better
- **Bubble self-destruct worked** - disappeared after 3 payouts as expected

### What was UNFUN:
- **20-symbol cap breaks the game**: After 20 symbols, new symbols disappear. This is a major bug that capped my income.
- **Still lots of "1 vs 1 vs 1" choices**: Many turns had no meaningful decision
- **No humans appeared**: Dog never triggered because I never saw Toddler, Dwarf, Miner, etc.

### Notes:
- Board is 5×4 = 20 slots. When you have >20 symbols, 20 are randomly chosen each spin. This is correct behavior - I mistakenly thought symbols were disappearing.
- Having more symbols than board slots means not all symbols appear each spin - this adds variance and strategy (do you want more symbols or higher-value ones?)

