"""Symbol definitions for the slot machine."""

from dataclasses import dataclass, field


@dataclass
class Symbol:
    """Base class for slot machine symbols."""

    name: str = "Symbol"
    coin_value: int = 0
    display_char: str = " "
    tags: set[str] = field(default_factory=set)
    payout_count: int = 0  # Tracks payouts for self-destruct
    spin_count: int = 0  # Tracks spins for transformation/destruct
    max_payouts: int = 0  # 0 = no self-destruct; >0 = destroys after N payouts
    max_spins: int = 0  # 0 = no timer; >0 = destroys/transforms after N spins

    def __str__(self) -> str:
        return self.display_char


@dataclass
class Empty(Symbol):
    """Empty slot on the grid."""

    name: str = "Empty"
    coin_value: int = 0
    display_char: str = " "


# === Starter Symbols ===


@dataclass
class Coin(Symbol):
    """Gives 1."""

    name: str = "Coin"
    coin_value: int = 1
    display_char: str = "$"


@dataclass
class Cherry(Symbol):
    """Gives 1."""

    name: str = "Cherry"
    coin_value: int = 1
    display_char: str = "CHR"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Pearl(Symbol):
    """Gives 1."""

    name: str = "Pearl"
    coin_value: int = 1
    display_char: str = "PRL"
    tags: set[str] = field(default_factory=lambda: {"mineral"})


@dataclass
class Flower(Symbol):
    """Gives 1."""

    name: str = "Flower"
    coin_value: int = 1
    display_char: str = "FLR"
    tags: set[str] = field(default_factory=lambda: {"farmer_boost"})


@dataclass
class Cat(Symbol):
    """Destroys adjacent Milk. Gives 9 for each Milk destroyed."""

    name: str = "Cat"
    coin_value: int = 1
    display_char: str = "CAT"
    tags: set[str] = field(default_factory=lambda: {"animal"})


# === Other Symbols ===


@dataclass
class Farmer(Symbol):
    """Adjacent Void Fruit, Banana, Cheese, Cherry, Chick, Coconut, Seed, Egg, Flower, Milk, Pear, Chicken, Orange,
    Peach, Strawberry, Golden Egg, Cow, Apple, and Watermelon give 2x more coins. Adjacent Seed are 50% more likely
    to grow."""

    name: str = "Farmer"
    coin_value: int = 2
    display_char: str = "FMR"
    tags: set[str] = field(default_factory=lambda: {"human"})


# === Common Symbols ===


@dataclass
class Anchor(Symbol):
    """Gives 1 every spin, and gives an additional 4 when in a corner."""

    name: str = "Anchor"
    coin_value: int = 1
    display_char: str = "anc"
    tags: set[str] = field(default_factory=set)


@dataclass
class Milk(Symbol):
    """Gives 1."""

    name: str = "Milk"
    coin_value: int = 1
    display_char: str = "MLK"
    tags: set[str] = field(default_factory=lambda: {"food"})


@dataclass
class Cheese(Symbol):
    """Gives 1."""

    name: str = "Cheese"
    coin_value: int = 1
    display_char: str = "CHZ"
    tags: set[str] = field(default_factory=lambda: {"food"})


@dataclass
class Wine(Symbol):
    """Permanently gives 1 more after giving 8 times."""

    name: str = "Wine"
    coin_value: int = 2
    display_char: str = "WIN"
    tags: set[str] = field(default_factory=lambda: {"alcohol"})


@dataclass
class Crab(Symbol):
    """Gives 1, plus 3 for each other Crab in the same horizontal line on the slot machine."""

    name: str = "Crab"
    coin_value: int = 1
    display_char: str = "crb"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Bee(Symbol):
    """Adjacent Flower, Beehive, and Honey give 2x more coins. Gives 1 more for each adjacent Flower, Beehive,
    or Honey."""

    name: str = "Bee"
    coin_value: int = 1
    display_char: str = "BEE"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Banana(Symbol):
    """Adds Banana Peel when destroyed."""

    name: str = "Banana"
    coin_value: int = 1
    display_char: str = "BAN"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Oyster(Symbol):
    """Has a 20% chance of adding Pearl. Adds Pearl when removed."""

    name: str = "Oyster"
    coin_value: int = 1
    display_char: str = "OYS"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Seed(Symbol):
    """Has a 25% chance to grow into Void Fruit, Banana, Cherry, Coconut, Flower, Pear, Orange, Peach, Apple,
    Strawberry, or Watermelon."""

    name: str = "Seed"
    coin_value: int = 1
    display_char: str = "SED"
    tags: set[str] = field(default_factory=lambda: {"plant"})


@dataclass
class Apple(Symbol):
    """Gives 3."""

    name: str = "Apple"
    coin_value: int = 3
    display_char: str = "APL"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Orange(Symbol):
    """Gives 2."""

    name: str = "Orange"
    coin_value: int = 2
    display_char: str = "ORG"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Coconut(Symbol):
    """Adds 2 Coconut Half when destroyed."""

    name: str = "Coconut"
    coin_value: int = 1
    display_char: str = "CCN"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Dog(Symbol):
    """Gives 2 more coins if adjacent to a Human (excluding Billionaire)."""

    name: str = "Dog"
    coin_value: int = 1
    display_char: str = "DOG"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Mouse(Symbol):
    """Destroys adjacent Cheese. Gives 20 per Cheese destroyed."""

    name: str = "Mouse"
    coin_value: int = 1
    display_char: str = "MSE"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Monkey(Symbol):
    """Destroys adjacent Banana, Coconut, and Coconut Half. Gives coin equal to 6x the value of symbols destroyed
    this way."""

    name: str = "Monkey"
    coin_value: int = 1
    display_char: str = "MNK"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Bear(Symbol):
    """Destroys adjacent Honey. Gives 40 for each Honey destroyed."""

    name: str = "Bear"
    coin_value: int = 2
    display_char: str = "BAR"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Honey(Symbol):
    """Gives 3."""

    name: str = "Honey"
    coin_value: int = 1
    display_char: str = "HNY"
    tags: set[str] = field(default_factory=lambda: {"food"})


@dataclass
class Toddler(Symbol):
    """Destroys adjacent Candy, Piñata and Bubble. Gives 6 for each Candy, Piñata and Bubble destroyed."""

    name: str = "Toddler"
    coin_value: int = 1
    display_char: str = "TOD"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Dame(Symbol):
    """Adjacent Void Stone, Amethyst, Pearl, Shiny Pebble, Sapphire, Emerald, Ruby, and Diamond give 2x more coins.
    Destroys adjacent Martini, giving 40 coins for each Martini destroyed."""

    name: str = "Dame"
    coin_value: int = 2
    display_char: str = "DAM"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Dwarf(Symbol):
    """Destroys adjacent Beer and Wine. Gives equal to 10x the value of symbols destroyed this way."""

    name: str = "Dwarf"
    coin_value: int = 1
    display_char: str = "DWF"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Beer(Symbol):
    """Gives 1."""

    name: str = "Beer"
    coin_value: int = 1
    display_char: str = "BER"
    tags: set[str] = field(default_factory=lambda: {"alcohol"})


@dataclass
class Miner(Symbol):
    """Destroys adjacent Ore and Big Ore. Gives 20 for each Ore and Big Ore destroyed."""

    name: str = "Miner"
    coin_value: int = 1
    display_char: str = "min"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Ore(Symbol):
    """Adds Void Stone, Amethyst, Pearl, Shiny Pebble, Sapphire, Emerald, Ruby, or Diamond when destroyed."""

    name: str = "Ore"
    coin_value: int = 1
    display_char: str = "ORE"
    tags: set[str] = field(default_factory=lambda: {"mineral"})


@dataclass
class Thief(Symbol):
    """Gives ? when destroyed. '?' increases by 4 each spin."""

    name: str = "Thief"
    coin_value: int = -1
    display_char: str = "THF"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Key(Symbol):
    """Destroys adjacent Lockbox, Safe, Treasure Chest, and Mega Chest, and then destroys itself after the
    previous effect happens."""

    name: str = "Key"
    coin_value: int = 1
    display_char: str = "KEY"
    tags: set[str] = field(default_factory=set)


@dataclass
class Lockbox(Symbol):
    """Gives 15 when destroyed."""

    name: str = "Lockbox"
    coin_value: int = 1
    display_char: str = "LBX"
    tags: set[str] = field(default_factory=lambda: {"container"})


@dataclass
class Safe(Symbol):
    """Gives 30 when destroyed."""

    name: str = "Safe"
    coin_value: int = 1
    display_char: str = "SAF"
    tags: set[str] = field(default_factory=lambda: {"container"})


@dataclass
class TreasureChest(Symbol):
    """Gives 50 when destroyed."""

    name: str = "Treasure Chest"
    coin_value: int = 2
    display_char: str = "TCH"
    tags: set[str] = field(default_factory=lambda: {"container"})


@dataclass
class Goldfish(Symbol):
    """Destroys adjacent Bubble. Gives 15 for each Bubble destroyed."""

    name: str = "Goldfish"
    coin_value: int = 1
    display_char: str = "GLD"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Bubble(Symbol):
    """Destroys itself after giving 2 coins 3 times."""

    name: str = "Bubble"
    coin_value: int = 2
    display_char: str = "BUB"
    tags: set[str] = field(default_factory=set)
    max_payouts: int = 3  # Self-destructs after 3 payouts


@dataclass
class Candy(Symbol):
    """Gives 1."""

    name: str = "Candy"
    coin_value: int = 1
    display_char: str = "CND"
    tags: set[str] = field(default_factory=lambda: {"food", "sweet"})


@dataclass
class Present(Symbol):
    """Destroys itself after 12 spins. Gives 10 when destroyed."""

    name: str = "Present"
    coin_value: int = 1
    display_char: str = "PRS"
    tags: set[str] = field(default_factory=lambda: {"sweet"})


@dataclass
class Ruby(Symbol):
    """Gives 1 more if there are at least 2 Rubies."""

    name: str = "Ruby"
    coin_value: int = 3
    display_char: str = "RBY"
    tags: set[str] = field(default_factory=lambda: {"gem", "mineral"})


@dataclass
class Sapphire(Symbol):
    """Gives 2."""

    name: str = "Sapphire"
    coin_value: int = 2
    display_char: str = "SPH"
    tags: set[str] = field(default_factory=lambda: {"gem", "mineral"})


@dataclass
class Emerald(Symbol):
    """Gives 1 more if there are at least 2 Emerald."""

    name: str = "Emerald"
    coin_value: int = 3
    display_char: str = "EMR"
    tags: set[str] = field(default_factory=lambda: {"gem", "mineral"})


@dataclass
class Diamond(Symbol):
    """Gives 1 more for each other Diamond."""

    name: str = "Diamond"
    coin_value: int = 5
    display_char: str = "dia"
    tags: set[str] = field(default_factory=lambda: {"gem", "mineral"})


@dataclass
class Amethyst(Symbol):
    """Whenever another symbol makes this symbol give additional Coin, this symbol permanently gives Coin 1 more."""

    name: str = "Amethyst"
    coin_value: int = 1
    display_char: str = "AME"
    tags: set[str] = field(default_factory=lambda: {"gem", "mineral"})


# === Bird Symbols ===


@dataclass
class Crow(Symbol):
    """Gives 2 every time it is rolled, but gives -1 instead every 4th spin."""

    name: str = "Crow"
    coin_value: int = 2
    display_char: str = "CRW"
    tags: set[str] = field(default_factory=lambda: {"bird", "animal"})


@dataclass
class Chick(Symbol):
    """Has a 10% chance to grow into Chicken."""

    name: str = "Chick"
    coin_value: int = 1
    display_char: str = "CHK"
    tags: set[str] = field(default_factory=lambda: {"bird", "animal"})


@dataclass
class Chicken(Symbol):
    """Has a 5% chance of adding Egg. Has a 1% chance of adding Golden Egg."""

    name: str = "Chicken"
    coin_value: int = 2
    display_char: str = "hen"
    tags: set[str] = field(default_factory=lambda: {"bird", "animal"})


@dataclass
class Egg(Symbol):
    """Has a 10% chance to transform into Chick."""

    name: str = "Egg"
    coin_value: int = 1
    display_char: str = "EGG"
    tags: set[str] = field(default_factory=lambda: {"bird"})


@dataclass
class Owl(Symbol):
    """Gives Coin 1 every 3 spins."""

    name: str = "Owl"
    coin_value: int = 1
    display_char: str = "owl"
    tags: set[str] = field(default_factory=lambda: {"bird", "animal"})


@dataclass
class RobinHood(Symbol):
    """Gives 25 every 4 spins. Adjacent Thief, Bronze Arrow, Golden Arrow, and Silver Arrow give 3 more. Destroys
    adjacent Billionaire, Target, and Apple. Gives 15 for each symbol destroyed."""

    name: str = "Robin Hood"
    coin_value: int = -4
    display_char: str = "RH"
    tags: set[str] = field(default_factory=lambda: {"human"})


# === Capsule Symbols ===


@dataclass
class RemovalCapsule(Symbol):
    """Destroys itself. Gives 1 Removal Token when destroyed."""

    name: str = "Removal Capsule"
    coin_value: int = 0
    display_char: str = "-X-"
    tags: set[str] = field(default_factory=lambda: {"capsule"})


@dataclass
class RerollCapsule(Symbol):
    """Destroys itself. Gives 1 Reroll Token when destroyed."""

    name: str = "Reroll Capsule"
    coin_value: int = 0
    display_char: str = "-?-"
    tags: set[str] = field(default_factory=lambda: {"capsule"})


@dataclass
class Coal(Symbol):
    """Transforms into Diamond after 20 spins."""

    name: str = "Coal"
    coin_value: int = 0
    display_char: str = "coa"
    tags: set[str] = field(default_factory=lambda: {"mineral"})
    max_spins: int = 20  # Transforms to Diamond after 20 spins


@dataclass
class Clubs(Symbol):
    """Adjacent Clubs and Spades give 1 more. Gives 1 more if there at least 3 Clubs, Diamonds, Hearts, or Spades."""

    name: str = "Clubs"
    coin_value: int = 1
    display_char: str = "clb"
    tags: set[str] = field(default_factory=lambda: {"card", "black_suit"})


@dataclass
class Spades(Symbol):
    """Adjacent Spades and Clubs give 1 more. Gives 1 more if there at least 3 Clubs, Diamonds, Hearts, or Spades."""

    name: str = "Spades"
    coin_value: int = 1
    display_char: str = "spd"
    tags: set[str] = field(default_factory=lambda: {"card", "black_suit"})


@dataclass
class Hearts(Symbol):
    """Adjacent Hearts and Diamonds give 1 more. Gives 1 more if there at least 3 Clubs, Diamonds, Hearts, or Spades."""

    name: str = "Hearts"
    coin_value: int = 1
    display_char: str = "hrt"
    tags: set[str] = field(default_factory=lambda: {"card", "red_suit"})


@dataclass
class CardDiamonds(Symbol):
    """Adjacent Hearts and Diamonds give 1 more. Gives 1 more if there at least 3 Clubs, Diamonds, Hearts, or Spades."""

    name: str = "Diamonds"
    coin_value: int = 1
    display_char: str = "dmd"
    tags: set[str] = field(default_factory=lambda: {"card", "red_suit"})


@dataclass
class Golem(Symbol):
    """Destroys itself after 5 spins. Adds 5 ore when destroyed."""

    name: str = "Golem"
    coin_value: int = 0
    display_char: str = "glm"
    tags: set[str] = field(default_factory=lambda: {"mineral"})


@dataclass
class BigOre(Symbol):
    """Adds 2 Void Stone, Amethyst, Pearl, Shiny Pebble, Sapphire, Emerald, Ruby, or Diamond when destroyed."""

    name: str = "Big Ore"
    coin_value: int = 2
    display_char: str = "BOR"
    tags: set[str] = field(default_factory=lambda: {"mineral", "ore"})


@dataclass
class Cultist(Symbol):
    """Gives 1 more for each other Cultist. Gives 1 more if there are at least 3 Cultist."""

    name: str = "Cultist"
    coin_value: int = 0
    display_char: str = "clt"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Dud(Symbol):
    """Destroys itself after 33 spins. Cannot be removed."""

    name: str = "Dud"
    coin_value: int = 0
    display_char: str = "dud"
    tags: set[str] = field(default_factory=set)
    max_spins: int = 33  # Self-destructs after 33 spins


@dataclass
class Witch(Symbol):
    """Adjacent Cat, Owl, Crow, Apple, Hex of Destruction, Hex of Draining, Hex of Emptiness, Hex of Hoarding,
    Hex of Midas, Hex of Tedium, Hex of Thievery, Eldritch Creature, and Spirit give 2x more Coin."""

    name: str = "Witch"
    coin_value: int = 2
    display_char: str = "wch"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Pirate(Symbol):
    """Destroys adjacent Anchor, Beer, Coin, Lockbox, Safe, Orange, Treasure Chest, and Mega Chest. Permanently
    gives 1 for each symbol destroyed."""

    name: str = "Pirate"
    coin_value: int = 2
    display_char: str = "pir"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Spirit(Symbol):
    """Destroys itself after giving 4 times."""

    name: str = "Spirit"
    coin_value: int = 6
    display_char: str = "spr"
    tags: set[str] = field(default_factory=set)
    max_payouts: int = 4  # Self-destructs after 4 payouts


@dataclass
class Sun(Symbol):
    """Adjacent Flower give 5x more Coins. Adjacent Seed are 50% more likely to grow."""

    name: str = "Sun"
    coin_value: int = 3
    display_char: str = "sun"
    tags: set[str] = field(default_factory=set)


@dataclass
class Moon(Symbol):
    """Adjacent Owl, Rabbit, and Wolf give 3x more Coins. Adds 3 Cheese when destroyed."""

    name: str = "Moon"
    coin_value: int = 3
    display_char: str = "moo"
    tags: set[str] = field(default_factory=set)


@dataclass
class Wolf(Symbol):
    """Gives 2 Coins."""

    name: str = "Wolf"
    coin_value: int = 2
    display_char: str = "wlf"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Rabbit(Symbol):
    """Permanently gives 2 more after giving 1 ten times."""

    name: str = "Rabbit"
    coin_value: int = 1
    display_char: str = "rab"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Turtle(Symbol):
    """Gives 4 every 3 spins."""

    name: str = "Turtle"
    coin_value: int = 1
    display_char: str = "trt"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Snail(Symbol):
    """Gives 0, but it gives 5 every 4 spins."""

    name: str = "Snail"
    coin_value: int = 1
    display_char: str = "snl"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Watermelon(Symbol):
    """Gives 1 more for each other Watermelon."""

    name: str = "Watermelon"
    coin_value: int = 4
    display_char: str = "wml"
    tags: set[str] = field(default_factory=lambda: {"fruit"})


@dataclass
class Beehive(Symbol):
    """Has a 10% chance of adding Honey."""

    name: str = "Beehive"
    coin_value: int = 3
    display_char: str = "bhv"
    tags: set[str] = field(default_factory=set)


@dataclass
class Bartender(Symbol):
    """Has a 10% chance of adding Chemical Seven, Beer, Wine, or Martini."""

    name: str = "Bartender"
    coin_value: int = 3
    display_char: str = "brt"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Martini(Symbol):
    """Gives 3 Coins."""

    name: str = "Martini"
    coin_value: int = 2
    display_char: str = "mrt"
    tags: set[str] = field(default_factory=lambda: {"alcohol"})


@dataclass
class ChemicalSeven(Symbol):
    """Destroys itself. Gives 7 and adds 1 Lucky Seven item when destroyed."""

    name: str = "Chemical Seven"
    coin_value: int = 0
    display_char: str = "c7"
    tags: set[str] = field(default_factory=lambda: {"alcohol"})


@dataclass
class Geologist(Symbol):
    """Destroys adjacent Big Ore, Ore, Pearl, Shiny Pebble, and Sapphire. Permanently gives 1 for each symbol
    destroyed."""

    name: str = "Geologist"
    coin_value: int = 2
    display_char: str = "geo"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Highlander(Symbol):
    """There can only be one. Cannot be destroyed. If you would add Highlander while you have Highlander, gain 77
    instead."""

    name: str = "Highlander"
    coin_value: int = 6
    display_char: str = "hld"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Wildcard(Symbol):
    """Gives the base values of each symbol adjacent to it, excluding Empty."""

    name: str = "Wildcard"
    coin_value: int = 0
    display_char: str = "wcd"
    tags: set[str] = field(default_factory=set)


@dataclass
class Ninja(Symbol):
    """Destroys a random Toddler, Snail, Turtle, or Mouse. Gives 5 for each symbol destroyed."""

    name: str = "Ninja"
    coin_value: int = 1
    display_char: str = "nin"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Billionaire(Symbol):
    """Gives 39 when destroyed."""

    name: str = "Billionaire"
    coin_value: int = 0
    display_char: str = "bil"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class BountyHunter(Symbol):
    """Destroys adjacent Thief. Gives 20 for each Thief destroyed."""

    name: str = "Bounty Hunter"
    coin_value: int = 1
    display_char: str = "bnh"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Comedian(Symbol):
    """Adjacent Banana, Banana Peel, Dog, Monkey, Toddler, and Joker give 3x more Coins."""

    name: str = "Comedian"
    coin_value: int = 3
    display_char: str = "cmd"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Urn(Symbol):
    """Adds 1 Spirit when destroyed."""

    name: str = "Urn"
    coin_value: int = 1
    display_char: str = "urn"
    tags: set[str] = field(default_factory=set)


@dataclass
class BigUrn(Symbol):
    """Adds 3 Spirits when destroyed."""

    name: str = "Big Urn"
    coin_value: int = 2
    display_char: str = "BUR"
    tags: set[str] = field(default_factory=set)


@dataclass
class Pear(Symbol):
    """Whenever another symbol makes this symbol give additional Coins, this symbol permanently gives 1 more."""

    name: str = "Pear"
    coin_value: int = 1
    display_char: str = "per"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Peach(Symbol):
    """Adds 2 Seed when destroyed."""

    name: str = "Peach"
    coin_value: int = 2
    display_char: str = "pch"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Strawberry(Symbol):
    """Gives 1 more if there are at least 2 Strawberry."""

    name: str = "Strawberry"
    coin_value: int = 3
    display_char: str = "str"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class VoidFruit(Symbol):
    """Adjacent Empty spaces give 1. Gives 8 when destroyed."""

    name: str = "Void Fruit"
    coin_value: int = 0
    display_char: str = "vfr"
    tags: set[str] = field(default_factory=lambda: {"void", "fruit", "farmer_boost"})


@dataclass
class VoidStone(Symbol):
    """Adjacent Empty spaces give 1. Gives 8 when destroyed."""

    name: str = "Void Stone"
    coin_value: int = 0
    display_char: str = "vst"
    tags: set[str] = field(default_factory=lambda: {"void", "gem"})


@dataclass
class ShinyPebble(Symbol):
    """Gives 1."""

    name: str = "Shiny Pebble"
    coin_value: int = 1
    display_char: str = "peb"
    tags: set[str] = field(default_factory=lambda: {"gem"})


@dataclass
class Cow(Symbol):
    """Has a 30% chance of adding Milk."""

    name: str = "Cow"
    coin_value: int = 1
    display_char: str = "cow"
    tags: set[str] = field(default_factory=lambda: {"animal", "farmer_boost"})


@dataclass
class GoldenEgg(Symbol):
    """Gives 4."""

    name: str = "Golden Egg"
    coin_value: int = 4
    display_char: str = "GEG"
    tags: set[str] = field(default_factory=lambda: {"bird", "farmer_boost"})


@dataclass
class Diver(Symbol):
    """Destroys adjacent Anchor, Coin, Lockbox, Pearl, Oyster, Safe, Treasure Chest, and Mega Chest. Permanently
    gives 1 for each symbol destroyed."""

    name: str = "Diver"
    coin_value: int = 2
    display_char: str = "div"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class MegaChest(Symbol):
    """Gives 100 when destroyed."""

    name: str = "Mega Chest"
    coin_value: int = 0
    display_char: str = "MCH"
    tags: set[str] = field(default_factory=lambda: {"container"})


@dataclass
class BananaPeel(Symbol):
    """Destroys adjacent Thief. Gives 3 for each Thief destroyed. Destroys itself."""

    name: str = "Banana Peel"
    coin_value: int = 1
    display_char: str = "bp"
    tags: set[str] = field(default_factory=set)


@dataclass
class Goose(Symbol):
    """Has a 1% chance of adding Golden Egg."""

    name: str = "Goose"
    coin_value: int = 1
    display_char: str = "gse"
    tags: set[str] = field(default_factory=lambda: {"animal", "bird"})


@dataclass
class Magpie(Symbol):
    """Gives 9 every 4 spins."""

    name: str = "Magpie"
    coin_value: int = -1
    display_char: str = "mpg"
    tags: set[str] = field(default_factory=lambda: {"animal", "bird"})


@dataclass
class Gambler(Symbol):
    """Gives 2 every spin when destroyed."""

    name: str = "Gambler"
    coin_value: int = 1
    display_char: str = "gmb"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class LightBulb(Symbol):
    """Adjacent Ore and Amethyst, Big Ore, Coal, Diamond, Emerald, Pearl, Ruby, Sapphire, Shiny Pebble, and Void
    Stone give 2x more Coins. Destroys itself after boosting other symbols 7 times."""

    name: str = "Light Bulb"
    coin_value: int = 1
    display_char: str = "lb"
    tags: set[str] = field(default_factory=set)


@dataclass
class ThreeSidedDie(Symbol):
    """Gives 1, 2, or 3 randomly."""

    name: str = "Three-Sided Die"
    coin_value: int = 2
    display_char: str = "d3"
    tags: set[str] = field(default_factory=lambda: {"die"})


@dataclass
class FiveSidedDie(Symbol):
    """Gives 1, 2, 3, 4, or 5 randomly."""

    name: str = "Five-Sided Die"
    coin_value: int = 3
    display_char: str = "d5"
    tags: set[str] = field(default_factory=lambda: {"die"})


@dataclass
class Sloth(Symbol):
    """Gives 4 every 5 spins."""

    name: str = "Sloth"
    coin_value: int = 1
    display_char: str = "slo"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Hooligan(Symbol):
    """Destroys adjacent Urn, Big Urn, and Tomb. Gives 6 for each symbol destroyed."""

    name: str = "Hooligan"
    coin_value: int = 2
    display_char: str = "hoo"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Target(Symbol):
    """Gives 10 when destroyed."""

    name: str = "Target"
    coin_value: int = 2
    display_char: str = "tgt"
    tags: set[str] = field(default_factory=set)


@dataclass
class Rain(Symbol):
    """Adjacent Flower give 2x more Coins. Adjacent Seed are 50% more likely to grow."""

    name: str = "Rain"
    coin_value: int = 2
    display_char: str = "rai"
    tags: set[str] = field(default_factory=set)


@dataclass
class Jellyfish(Symbol):
    """Gives 1 Removal Token when destroyed. You may choose not to add Jellyfish after choosing it."""

    name: str = "Jellyfish"
    coin_value: int = 2
    display_char: str = "jly"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Pufferfish(Symbol):
    """Gives 2."""

    name: str = "Pufferfish"
    coin_value: int = 2
    display_char: str = "puf"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class SandDollar(Symbol):
    """Gives 10 when destroyed."""

    name: str = "Sand Dollar"
    coin_value: int = 2
    display_char: str = "sd"
    tags: set[str] = field(default_factory=set)


@dataclass
class BarOfSoap(Symbol):
    """Prevents adjacent Thief from destroying symbols. Adjacent Thief give 3 instead of taking Coins."""

    name: str = "Bar of Soap"
    coin_value: int = 1
    display_char: str = "sop"
    tags: set[str] = field(default_factory=set)


@dataclass
class BronzeArrow(Symbol):
    """Symbols pointed to give 2x more Coins. Destroys Target, Apple, and Coconut that are pointed to. Gives 10
    for each Target destroyed. Gives 3 for each Apple and Coconut destroyed."""

    name: str = "Bronze Arrow"
    coin_value: int = 0
    display_char: str = "ba"
    tags: set[str] = field(default_factory=lambda: {"arrow"})


@dataclass
class SilverArrow(Symbol):
    """Symbols pointed to give 3x more Coins. Destroys Target, Apple, and Coconut that are pointed to. Gives 10
    for each Target destroyed. Gives 3 for each Apple and Coconut destroyed."""

    name: str = "Silver Arrow"
    coin_value: int = 0
    display_char: str = "sa"
    tags: set[str] = field(default_factory=lambda: {"arrow"})


@dataclass
class GoldenArrow(Symbol):
    """Symbols pointed to give 4x more Coins. Destroys Target, Apple, and Coconut that are pointed to. Gives 10
    for each Target destroyed. Gives 3 for each Apple and Coconut destroyed."""

    name: str = "Golden Arrow"
    coin_value: int = 0
    display_char: str = "ga"
    tags: set[str] = field(default_factory=lambda: {"arrow"})


@dataclass
class CoconutHalf(Symbol):
    """Gives 2."""

    name: str = "Coconut Half"
    coin_value: int = 2
    display_char: str = "ch"
    tags: set[str] = field(default_factory=lambda: {"fruit"})


@dataclass
class RabbitFluff(Symbol):
    """Rare, Very Rare, and Item are 1.2x more likely to be offered."""

    name: str = "Rabbit Fluff"
    coin_value: int = 2
    display_char: str = "rf"
    tags: set[str] = field(default_factory=set)


@dataclass
class MatryoshkaDoll(Symbol):
    """Gives 1. Adds Matryoshka Doll 2 when destroyed."""

    name: str = "Matryoshka Doll"
    coin_value: int = 1
    display_char: str = "mat"
    tags: set[str] = field(default_factory=set)


@dataclass
class VoidCreature(Symbol):
    """Adjacent Empty spaces give 1. Gives 8 when destroyed."""

    name: str = "Void Creature"
    coin_value: int = 0
    display_char: str = "vcr"
    tags: set[str] = field(default_factory=lambda: {"void"})


@dataclass
class EldritchCreature(Symbol):
    """Destroys adjacent Cultist and Witch. Permanently gives 1 for each symbol destroyed."""

    name: str = "Eldritch Creature"
    coin_value: int = 4
    display_char: str = "eld"
    tags: set[str] = field(default_factory=lambda: {"void"})


@dataclass
class MidasBomb(Symbol):
    """Destroys itself after 4 spins. Transforms all adjacent symbols into Coin when destroyed."""

    name: str = "Midas Bomb"
    coin_value: int = 0
    display_char: str = "mdb"
    tags: set[str] = field(default_factory=set)


@dataclass
class KingMidas(Symbol):
    """Adds 1 Coin each spin. Adjacent Coin give 3x more Coins."""

    name: str = "King Midas"
    coin_value: int = 1
    display_char: str = "km"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Joker(Symbol):
    """Adjacent Clubs, Diamonds, Hearts, and Spades give 2x more Coins."""

    name: str = "Joker"
    coin_value: int = 3
    display_char: str = "jok"
    tags: set[str] = field(default_factory=lambda: {"card"})


@dataclass
class CardShark(Symbol):
    """Destroys adjacent Clubs, Diamonds, Hearts, Spades, and Joker. Gives 10 for each symbol destroyed."""

    name: str = "Card Shark"
    coin_value: int = 2
    display_char: str = "csk"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Chef(Symbol):
    """Adjacent Candy, Cheese, Coconut Half, Egg, Golden Egg, Honey, Milk, Omelette, Peach, and Strawberry give 2x
    more Coins."""

    name: str = "Chef"
    coin_value: int = 2
    display_char: str = "chf"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Dove(Symbol):
    """Gives 2."""

    name: str = "Dove"
    coin_value: int = 2
    display_char: str = "dov"
    tags: set[str] = field(default_factory=lambda: {"animal", "bird"})


@dataclass
class Omelette(Symbol):
    """Gives 3."""

    name: str = "Omelette"
    coin_value: int = 3
    display_char: str = "oml"
    tags: set[str] = field(default_factory=lambda: {"food"})


@dataclass
class Mine(Symbol):
    """Adds 1 Ore each spin. Adds Mining Pick item when destroyed."""

    name: str = "Mine"
    coin_value: int = 4
    display_char: str = "mne"
    tags: set[str] = field(default_factory=set)


@dataclass
class MagicKey(Symbol):
    """Destroys adjacent Lockbox, Safe, Treasure Chest, and Mega Chest without extinguishing."""

    name: str = "Magic Key"
    coin_value: int = 2
    display_char: str = "mk"
    tags: set[str] = field(default_factory=set)


@dataclass
class Tomb(Symbol):
    """Adds 2 Spirit when destroyed."""

    name: str = "Tomb"
    coin_value: int = 3
    display_char: str = "tmb"
    tags: set[str] = field(default_factory=set)


@dataclass
class FrozenFossil(Symbol):
    """Destroys itself after 20 spins. Adds 1 Eldritch Creature when destroyed."""

    name: str = "Frozen Fossil"
    coin_value: int = 0
    display_char: str = "fos"
    tags: set[str] = field(default_factory=set)


@dataclass
class GeneralZaroff(Symbol):
    """Destroys an adjacent human. Gives 25 for each human destroyed."""

    name: str = "General Zaroff"
    coin_value: int = 1
    display_char: str = "gz"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class MrsFruit(Symbol):
    """Adjacent Apple, Banana, Cherry, Coconut, Coconut Half, Orange, Peach, Pear, Strawberry, Void Fruit, and
    Watermelon give 3x more Coins."""

    name: str = "Mrs. Fruit"
    coin_value: int = 2
    display_char: str = "mrf"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Beastmaster(Symbol):
    """Adjacent Bear, Cat, Chicken, Cow, Dog, Goose, Monkey, Mouse, Rabbit, Sloth, Snail, Turtle, and Wolf give 2x
    more Coins."""

    name: str = "Beastmaster"
    coin_value: int = 2
    display_char: str = "bst"
    tags: set[str] = field(default_factory=lambda: {"human"})


# All available symbols for the symbol pool
STARTER_SYMBOLS: list[type[Symbol]] = [Coin, Cherry, Pearl, Flower, Cat]

# Common rarity symbols
COMMON_SYMBOLS: list[type[Symbol]] = [
    Coin,
    Cherry,
    Pearl,
    Flower,
    Cat,
    Anchor,
    Milk,
    Cheese,
    Bee,
    Banana,
    Seed,
    Dog,
    Mouse,
    Monkey,
    Toddler,
    Dwarf,
    Miner,
    Key,
    Lockbox,
    Goldfish,
    Candy,
    Ore,
    Crow,
    Egg,
    Coal,
    Cultist,
    Dud,
    Turtle,
    Snail,
    Urn,
    Crab,
    Oyster,
    ShinyPebble,
    Owl,
    BountyHunter,
    Beer,
    Bubble,
    Present,
    BananaPeel,
    Goose,
    Magpie,
    Gambler,
    LightBulb,
    ThreeSidedDie,
]

# Uncommon rarity symbols
UNCOMMON_SYMBOLS: list[type[Symbol]] = [
    Wine,
    Orange,
    Coconut,
    Bear,
    Peach,
    Safe,
    Chick,
    Clubs,
    Spades,
    Hearts,
    CardDiamonds,
    Golem,
    BigOre,
    Wolf,
    ChemicalSeven,
    BigUrn,
    Thief,
    Ninja,
    Rabbit,
    RemovalCapsule,
    RerollCapsule,
    VoidFruit,
    VoidStone,
    Sapphire,
    FiveSidedDie,
    Sloth,
    Hooligan,
    Target,
    Rain,
    Jellyfish,
    Pufferfish,
    SandDollar,
    BarOfSoap,
    BronzeArrow,
    CoconutHalf,
    RabbitFluff,
    MatryoshkaDoll,
    VoidCreature,
]

# Rare rarity symbols
RARE_SYMBOLS: list[type[Symbol]] = [
    Apple,
    Ruby,
    Emerald,
    Sun,
    Moon,
    Beehive,
    Bartender,
    Farmer,
    Dame,
    Pear,
    Strawberry,
    GoldenEgg,
    Spirit,
    Geologist,
    Cow,
    Honey,
    Chicken,
    Comedian,
    Diver,
    TreasureChest,
    Martini,
    Witch,
    Amethyst,
    RobinHood,
    SilverArrow,
    Joker,
    CardShark,
    Chef,
    Dove,
    Omelette,
    Mine,
    MagicKey,
    Tomb,
    FrozenFossil,
    GeneralZaroff,
    MrsFruit,
    Beastmaster,
]

# Very rare symbols
VERY_RARE_SYMBOLS: list[type[Symbol]] = [
    Diamond,
    Watermelon,
    Billionaire,
    Wildcard,
    MegaChest,
    Highlander,
    Pirate,
    GoldenArrow,
    EldritchCreature,
    MidasBomb,
    KingMidas,
]

# All symbols combined for debug spawn
ALL_SYMBOLS: list[type[Symbol]] = COMMON_SYMBOLS + UNCOMMON_SYMBOLS + RARE_SYMBOLS + VERY_RARE_SYMBOLS
