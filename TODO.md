Items for human to address:


TODO for either claude or human
- [x] Read enough of the wiki https://luck-be-a-landlord.fandom.com/wiki/Luck_be_a_Landlord_Wiki to generate an information-dense summary of the game sufficient to reimplement it and make a plan in ai_notes/implementation.md
- [x] implement a version of the game where the only symbol is Coin and there are no items
- [x] implement starting symbols and Farmer and adjacency
- [x] implement ai mode. in this mode a server runs locally started by `lbal start` and the ai can interact with it like `lbal choose 1` and `lbal spin`. human still use the client. try to minimize code duplication
- [x] implement inventory screen-- should be able to view inventory from choice or spin screen with command I
- [x] empty command on spin screen should spin
- [x] implement removal and reroll capsules and tokens. reroll should be accessible from choice screen. removal menu should be accessible from either choice or spin screen
- [x] implement debug command family `lbal debug`, which can only be used when game is started with debug command. subcommands `spawn`, `remove`, `setcoins`
- [x] add tests. tests should include
  - start, first spin should give 5 coins, skip 5 times, should get game over
  - start, spawn 25 cherries, first spin should give 5 coins
- [x] each spin deducts 1 coin, as in the original game, except if the number of coins is 0
- [x] implement Items starting with Brown Pepper, can be viewed with `lbal item`
- [x] implement items screen allowing one to enable/disable items. `lbal item [enable/disable] [item name]`
- [x] Scrape description of symbols and items from the wiki https://luck-be-a-landlord.fandom.com/wiki/Luck_be_a_Landlord_Wiki and put them in an appropriate data structure, and implement as many as you can.
    - 131 symbols implemented with wiki-verified coin values and rarities
    - 67 wiki-verified items in pool (removed ~30 hallucinated items)
    - Tests passing, code lints clean
- [ ] Implement symbol destruction; e.g. Bubble should destruct. 
- [ ] (for human) test game up to this point. Claude should not do todo items beyond this
- [ ] implement Essences
- [ ] (for human) test again
- [ ] implement in inspect