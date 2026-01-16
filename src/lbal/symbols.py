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
    """Coin symbol - the basic money-making symbol."""

    name: str = "Coin"
    coin_value: int = 1
    display_char: str = "$"


@dataclass
class Cherry(Symbol):
    """Cherry - a fruit that Farmer can boost."""

    name: str = "Cherry"
    coin_value: int = 1
    display_char: str = "CHR"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Pearl(Symbol):
    """Pearl - a mineral with no special effect."""

    name: str = "Pearl"
    coin_value: int = 1
    display_char: str = "PRL"
    tags: set[str] = field(default_factory=lambda: {"mineral"})


@dataclass
class Flower(Symbol):
    """Flower - Farmer can boost it."""

    name: str = "Flower"
    coin_value: int = 1
    display_char: str = "FLR"
    tags: set[str] = field(default_factory=lambda: {"farmer_boost"})


@dataclass
class Cat(Symbol):
    """Cat - destroys adjacent Milk for 9 coins each."""

    name: str = "Cat"
    coin_value: int = 1
    display_char: str = "CAT"
    tags: set[str] = field(default_factory=lambda: {"animal"})


# === Other Symbols ===


@dataclass
class Farmer(Symbol):
    """Farmer - adjacent farmer_boost symbols give 2x coins."""

    name: str = "Farmer"
    coin_value: int = 2
    display_char: str = "FMR"
    tags: set[str] = field(default_factory=lambda: {"human"})


# === Common Symbols ===


@dataclass
class Anchor(Symbol):
    """Anchor - gives +4 more when in a corner."""

    name: str = "Anchor"
    coin_value: int = 1
    display_char: str = "anc"
    tags: set[str] = field(default_factory=set)


@dataclass
class Milk(Symbol):
    """Milk - destroyed by adjacent Cat for bonus coins."""

    name: str = "Milk"
    coin_value: int = 1
    display_char: str = "MLK"
    tags: set[str] = field(default_factory=lambda: {"food"})


@dataclass
class Cheese(Symbol):
    """Cheese - basic food symbol."""

    name: str = "Cheese"
    coin_value: int = 1
    display_char: str = "CHZ"
    tags: set[str] = field(default_factory=lambda: {"food"})


@dataclass
class Wine(Symbol):
    """Wine - gives +1 permanently after paying 8 times."""

    name: str = "Wine"
    coin_value: int = 2
    display_char: str = "WIN"
    tags: set[str] = field(default_factory=lambda: {"alcohol"})


@dataclass
class Crab(Symbol):
    """Crab - gives +3 for each other Crab in the same row."""

    name: str = "Crab"
    coin_value: int = 1
    display_char: str = "crb"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Bee(Symbol):
    """Bee - doubles adjacent Flower, Beehive, and Honey."""

    name: str = "Bee"
    coin_value: int = 1
    display_char: str = "BEE"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Banana(Symbol):
    """Banana - adds Banana Peel when destroyed."""

    name: str = "Banana"
    coin_value: int = 1
    display_char: str = "BAN"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Oyster(Symbol):
    """Oyster - gives bonus coins, can produce Pearl."""

    name: str = "Oyster"
    coin_value: int = 1
    display_char: str = "OYS"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Seed(Symbol):
    """Seed - can grow into Flower."""

    name: str = "Seed"
    coin_value: int = 1
    display_char: str = "SED"
    tags: set[str] = field(default_factory=lambda: {"plant"})


@dataclass
class Apple(Symbol):
    """Apple (Rare) - a valuable fruit."""

    name: str = "Apple"
    coin_value: int = 3
    display_char: str = "APL"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Orange(Symbol):
    """Orange (Uncommon) - a fruit worth 2 coins."""

    name: str = "Orange"
    coin_value: int = 2
    display_char: str = "ORG"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Coconut(Symbol):
    """Coconut (Uncommon) - adds 2 Coconut Half when destroyed."""

    name: str = "Coconut"
    coin_value: int = 1
    display_char: str = "CCN"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Dog(Symbol):
    """Dog - gives +2 if adjacent to human symbols."""

    name: str = "Dog"
    coin_value: int = 1
    display_char: str = "DOG"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Mouse(Symbol):
    """Mouse - destroys adjacent Cheese for 20 coins each."""

    name: str = "Mouse"
    coin_value: int = 1
    display_char: str = "MSE"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Monkey(Symbol):
    """Monkey - destroys adjacent Banana/Coconut for 6x their value."""

    name: str = "Monkey"
    coin_value: int = 1
    display_char: str = "MNK"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Bear(Symbol):
    """Bear - destroys adjacent Honey for 40 coins each."""

    name: str = "Bear"
    coin_value: int = 2
    display_char: str = "BAR"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Honey(Symbol):
    """Honey - destroyed by Bear for 40 coins."""

    name: str = "Honey"
    coin_value: int = 1
    display_char: str = "HNY"
    tags: set[str] = field(default_factory=lambda: {"food"})


@dataclass
class Toddler(Symbol):
    """Toddler - destroys adjacent sweets for 6 coins each."""

    name: str = "Toddler"
    coin_value: int = 1
    display_char: str = "TOD"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Dame(Symbol):
    """Dame - adjacent gems give 2x coins."""

    name: str = "Dame"
    coin_value: int = 2
    display_char: str = "DAM"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Dwarf(Symbol):
    """Dwarf - destroys adjacent Beer/Wine for 10x their value."""

    name: str = "Dwarf"
    coin_value: int = 1
    display_char: str = "DWF"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Beer(Symbol):
    """Beer - destroyed by Dwarf for 10x value."""

    name: str = "Beer"
    coin_value: int = 1
    display_char: str = "BER"
    tags: set[str] = field(default_factory=lambda: {"alcohol"})


@dataclass
class Miner(Symbol):
    """Miner - destroys adjacent Ore for 20 coins each."""

    name: str = "Miner"
    coin_value: int = 1
    display_char: str = "min"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Ore(Symbol):
    """Ore - destroyed by Miner, adds gem when destroyed."""

    name: str = "Ore"
    coin_value: int = 1
    display_char: str = "ORE"
    tags: set[str] = field(default_factory=lambda: {"mineral"})


@dataclass
class Thief(Symbol):
    """Thief - costs 1 coin, gives more when destroyed."""

    name: str = "Thief"
    coin_value: int = -1
    display_char: str = "THF"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Key(Symbol):
    """Key - destroys adjacent containers, then destroys itself."""

    name: str = "Key"
    coin_value: int = 1
    display_char: str = "KEY"
    tags: set[str] = field(default_factory=set)


@dataclass
class Lockbox(Symbol):
    """Lockbox - gives 15 coins when destroyed."""

    name: str = "Lockbox"
    coin_value: int = 1
    display_char: str = "LBX"
    tags: set[str] = field(default_factory=lambda: {"container"})


@dataclass
class Safe(Symbol):
    """Safe - gives 30 coins when destroyed."""

    name: str = "Safe"
    coin_value: int = 1
    display_char: str = "SAF"
    tags: set[str] = field(default_factory=lambda: {"container"})


@dataclass
class TreasureChest(Symbol):
    """Treasure Chest - gives 50 coins when destroyed."""

    name: str = "Treasure Chest"
    coin_value: int = 2
    display_char: str = "TCH"
    tags: set[str] = field(default_factory=lambda: {"container"})


@dataclass
class Goldfish(Symbol):
    """Goldfish - destroys adjacent Bubble for 15 coins each."""

    name: str = "Goldfish"
    coin_value: int = 1
    display_char: str = "GLD"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Bubble(Symbol):
    """Bubble - destroyed by Goldfish, self-destructs after 3 pays."""

    name: str = "Bubble"
    coin_value: int = 2
    display_char: str = "BUB"
    tags: set[str] = field(default_factory=set)
    max_payouts: int = 3  # Self-destructs after 3 payouts


@dataclass
class Candy(Symbol):
    """Candy - destroyed by Toddler for 6 coins."""

    name: str = "Candy"
    coin_value: int = 1
    display_char: str = "CND"
    tags: set[str] = field(default_factory=lambda: {"food", "sweet"})


@dataclass
class Present(Symbol):
    """Present - destroyed by Toddler for 6 coins."""

    name: str = "Present"
    coin_value: int = 1
    display_char: str = "PRS"
    tags: set[str] = field(default_factory=lambda: {"sweet"})


@dataclass
class Ruby(Symbol):
    """Ruby - valuable gem."""

    name: str = "Ruby"
    coin_value: int = 3
    display_char: str = "RBY"
    tags: set[str] = field(default_factory=lambda: {"gem", "mineral"})


@dataclass
class Sapphire(Symbol):
    """Sapphire - gives 2 per spin."""

    name: str = "Sapphire"
    coin_value: int = 2
    display_char: str = "SPH"
    tags: set[str] = field(default_factory=lambda: {"gem", "mineral"})


@dataclass
class Emerald(Symbol):
    """Emerald - valuable gem."""

    name: str = "Emerald"
    coin_value: int = 3
    display_char: str = "EMR"
    tags: set[str] = field(default_factory=lambda: {"gem", "mineral"})


@dataclass
class Diamond(Symbol):
    """Diamond - most valuable gem."""

    name: str = "Diamond"
    coin_value: int = 5
    display_char: str = "dia"
    tags: set[str] = field(default_factory=lambda: {"gem", "mineral"})


@dataclass
class Amethyst(Symbol):
    """Amethyst - permanently gives +1 when boosted by other symbols."""

    name: str = "Amethyst"
    coin_value: int = 1
    display_char: str = "AME"
    tags: set[str] = field(default_factory=lambda: {"gem", "mineral"})


# === Bird Symbols ===


@dataclass
class Crow(Symbol):
    """Crow - gives 2 coins but -1 every 4th spin."""

    name: str = "Crow"
    coin_value: int = 2
    display_char: str = "CRW"
    tags: set[str] = field(default_factory=lambda: {"bird", "animal"})


@dataclass
class Chick(Symbol):
    """Chick - 10% chance to grow into Chicken."""

    name: str = "Chick"
    coin_value: int = 1
    display_char: str = "CHK"
    tags: set[str] = field(default_factory=lambda: {"bird", "animal"})


@dataclass
class Chicken(Symbol):
    """Chicken - produces Egg when destroyed."""

    name: str = "Chicken"
    coin_value: int = 2
    display_char: str = "hen"
    tags: set[str] = field(default_factory=lambda: {"bird", "animal"})


@dataclass
class Egg(Symbol):
    """Egg - 10% chance to hatch into Chick."""

    name: str = "Egg"
    coin_value: int = 1
    display_char: str = "EGG"
    tags: set[str] = field(default_factory=lambda: {"bird"})


@dataclass
class Owl(Symbol):
    """Owl - gives 1 coin every spin and another 1 every 3 spins."""

    name: str = "Owl"
    coin_value: int = 1
    display_char: str = "owl"
    tags: set[str] = field(default_factory=lambda: {"bird", "animal"})


@dataclass
class RobinHood(Symbol):
    """Robin Hood - costs 4/spin, gives 25 every 4 spins, destroys Billionaire/Target/Apple."""

    name: str = "Robin Hood"
    coin_value: int = -4
    display_char: str = "RH"
    tags: set[str] = field(default_factory=lambda: {"human"})


# === Capsule Symbols ===


@dataclass
class RemovalCapsule(Symbol):
    """Removal Capsule - grants 1 removal token when added, then disappears."""

    name: str = "Removal Capsule"
    coin_value: int = 0
    display_char: str = "-X-"
    tags: set[str] = field(default_factory=lambda: {"capsule"})


@dataclass
class RerollCapsule(Symbol):
    """Reroll Capsule - grants 1 reroll token when added, then disappears."""

    name: str = "Reroll Capsule"
    coin_value: int = 0
    display_char: str = "-?-"
    tags: set[str] = field(default_factory=lambda: {"capsule"})


@dataclass
class Coal(Symbol):
    """Coal - transforms into Diamond after 20 spins."""

    name: str = "Coal"
    coin_value: int = 0
    display_char: str = "coa"
    tags: set[str] = field(default_factory=lambda: {"mineral"})
    max_spins: int = 20  # Transforms to Diamond after 20 spins


@dataclass
class Clubs(Symbol):
    """Clubs - +1 per adjacent Clubs/Spades, +1 if 3+ suits on board."""

    name: str = "Clubs"
    coin_value: int = 1
    display_char: str = "clb"
    tags: set[str] = field(default_factory=lambda: {"card", "black_suit"})


@dataclass
class Spades(Symbol):
    """Spades - +1 per adjacent Clubs/Spades, +1 if 3+ suits on board."""

    name: str = "Spades"
    coin_value: int = 1
    display_char: str = "spd"
    tags: set[str] = field(default_factory=lambda: {"card", "black_suit"})


@dataclass
class Hearts(Symbol):
    """Hearts - +1 per adjacent Hearts/Diamonds, +1 if 3+ suits on board."""

    name: str = "Hearts"
    coin_value: int = 1
    display_char: str = "hrt"
    tags: set[str] = field(default_factory=lambda: {"card", "red_suit"})


@dataclass
class CardDiamonds(Symbol):
    """Diamonds card - +1 per adjacent Hearts/Diamonds, +1 if 3+ suits on board."""

    name: str = "Diamonds"
    coin_value: int = 1
    display_char: str = "dmd"
    tags: set[str] = field(default_factory=lambda: {"card", "red_suit"})


@dataclass
class Golem(Symbol):
    """Golem - creates 5 Ore after 5 spins."""

    name: str = "Golem"
    coin_value: int = 0
    display_char: str = "glm"
    tags: set[str] = field(default_factory=lambda: {"mineral"})


@dataclass
class BigOre(Symbol):
    """Big Ore - adds 2 random gems when destroyed."""

    name: str = "Big Ore"
    coin_value: int = 2
    display_char: str = "BOR"
    tags: set[str] = field(default_factory=lambda: {"mineral", "ore"})


@dataclass
class Cultist(Symbol):
    """Cultist - scales in value with other Cultists."""

    name: str = "Cultist"
    coin_value: int = 0
    display_char: str = "clt"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Dud(Symbol):
    """Dud - destroys itself after 33 spins."""

    name: str = "Dud"
    coin_value: int = 0
    display_char: str = "dud"
    tags: set[str] = field(default_factory=set)
    max_spins: int = 33  # Self-destructs after 33 spins


@dataclass
class Witch(Symbol):
    """Witch - gives 2 coins."""

    name: str = "Witch"
    coin_value: int = 2
    display_char: str = "wch"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Pirate(Symbol):
    """Pirate - gives 2 coins."""

    name: str = "Pirate"
    coin_value: int = 2
    display_char: str = "pir"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Spirit(Symbol):
    """Spirit - gives 6, destroys self after 4 payouts."""

    name: str = "Spirit"
    coin_value: int = 6
    display_char: str = "spr"
    tags: set[str] = field(default_factory=set)
    max_payouts: int = 4  # Self-destructs after 4 payouts


@dataclass
class Sun(Symbol):
    """Sun - adjacent symbols give 3x more."""

    name: str = "Sun"
    coin_value: int = 3
    display_char: str = "sun"
    tags: set[str] = field(default_factory=set)


@dataclass
class Moon(Symbol):
    """Moon - adjacent Owl/Rabbit/Wolf give 3x more."""

    name: str = "Moon"
    coin_value: int = 3
    display_char: str = "moo"
    tags: set[str] = field(default_factory=set)


@dataclass
class Wolf(Symbol):
    """Wolf - gives 2 coins."""

    name: str = "Wolf"
    coin_value: int = 2
    display_char: str = "wlf"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Rabbit(Symbol):
    """Rabbit - gives 1 coin."""

    name: str = "Rabbit"
    coin_value: int = 1
    display_char: str = "rab"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Turtle(Symbol):
    """Turtle - gives 1 coin."""

    name: str = "Turtle"
    coin_value: int = 1
    display_char: str = "trt"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Snail(Symbol):
    """Snail - gives 1 coin."""

    name: str = "Snail"
    coin_value: int = 1
    display_char: str = "snl"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Watermelon(Symbol):
    """Watermelon - gives +1 per other Watermelon."""

    name: str = "Watermelon"
    coin_value: int = 4
    display_char: str = "wml"
    tags: set[str] = field(default_factory=lambda: {"fruit"})


@dataclass
class Beehive(Symbol):
    """Beehive - 10% chance to add Honey each spin."""

    name: str = "Beehive"
    coin_value: int = 3
    display_char: str = "bhv"
    tags: set[str] = field(default_factory=set)


@dataclass
class Bartender(Symbol):
    """Bartender - 10% chance to add alcohol symbol each spin."""

    name: str = "Bartender"
    coin_value: int = 3
    display_char: str = "brt"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Martini(Symbol):
    """Martini - an alcohol symbol."""

    name: str = "Martini"
    coin_value: int = 2
    display_char: str = "mrt"
    tags: set[str] = field(default_factory=lambda: {"alcohol"})


@dataclass
class ChemicalSeven(Symbol):
    """Chemical Seven - gives 7 when destroyed, adds Lucky Seven item."""

    name: str = "Chemical Seven"
    coin_value: int = 0
    display_char: str = "c7"
    tags: set[str] = field(default_factory=lambda: {"alcohol"})


@dataclass
class Geologist(Symbol):
    """Geologist - destroys adjacent ores/low gems, +1 per destroy."""

    name: str = "Geologist"
    coin_value: int = 2
    display_char: str = "geo"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Highlander(Symbol):
    """Highlander - gives 6, only one can ever exist."""

    name: str = "Highlander"
    coin_value: int = 6
    display_char: str = "hld"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Wildcard(Symbol):
    """Wildcard - gives coins equal to highest adjacent symbol."""

    name: str = "Wildcard"
    coin_value: int = 0
    display_char: str = "wcd"
    tags: set[str] = field(default_factory=set)


@dataclass
class Ninja(Symbol):
    """Ninja - gives 1 coin, can synergize with Mouse."""

    name: str = "Ninja"
    coin_value: int = 1
    display_char: str = "nin"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Billionaire(Symbol):
    """Billionaire - gives 39 when destroyed."""

    name: str = "Billionaire"
    coin_value: int = 0
    display_char: str = "bil"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class BountyHunter(Symbol):
    """Bounty Hunter - destroys adjacent Thieves for 20 each."""

    name: str = "Bounty Hunter"
    coin_value: int = 1
    display_char: str = "bnh"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Comedian(Symbol):
    """Comedian - adjacent Banana/Dog/Monkey/Toddler/Joker give 3x."""

    name: str = "Comedian"
    coin_value: int = 3
    display_char: str = "cmd"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Urn(Symbol):
    """Urn - gives coins."""

    name: str = "Urn"
    coin_value: int = 1
    display_char: str = "urn"
    tags: set[str] = field(default_factory=set)


@dataclass
class BigUrn(Symbol):
    """Big Urn - gives coins."""

    name: str = "Big Urn"
    coin_value: int = 2
    display_char: str = "BUR"
    tags: set[str] = field(default_factory=set)


@dataclass
class Pear(Symbol):
    """Pear - permanently gains +1 when boosted by other symbols."""

    name: str = "Pear"
    coin_value: int = 1
    display_char: str = "per"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Peach(Symbol):
    """Peach - adds Seed when destroyed."""

    name: str = "Peach"
    coin_value: int = 2
    display_char: str = "pch"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class Strawberry(Symbol):
    """Strawberry - gives +1 if 2+ Strawberries on board."""

    name: str = "Strawberry"
    coin_value: int = 3
    display_char: str = "str"
    tags: set[str] = field(default_factory=lambda: {"fruit", "farmer_boost"})


@dataclass
class VoidFruit(Symbol):
    """Void Fruit - adjacent Empty give +1, gives 8 when destroyed."""

    name: str = "Void Fruit"
    coin_value: int = 0
    display_char: str = "vfr"
    tags: set[str] = field(default_factory=lambda: {"void", "fruit", "farmer_boost"})


@dataclass
class VoidStone(Symbol):
    """Void Stone - adjacent Empty give +1, gives 8 when destroyed."""

    name: str = "Void Stone"
    coin_value: int = 0
    display_char: str = "vst"
    tags: set[str] = field(default_factory=lambda: {"void", "gem"})


@dataclass
class ShinyPebble(Symbol):
    """Shiny Pebble - a small gem."""

    name: str = "Shiny Pebble"
    coin_value: int = 1
    display_char: str = "peb"
    tags: set[str] = field(default_factory=lambda: {"gem"})


@dataclass
class Cow(Symbol):
    """Cow - produces Milk."""

    name: str = "Cow"
    coin_value: int = 1
    display_char: str = "cow"
    tags: set[str] = field(default_factory=lambda: {"animal", "farmer_boost"})


@dataclass
class GoldenEgg(Symbol):
    """Golden Egg - a valuable egg."""

    name: str = "Golden Egg"
    coin_value: int = 4
    display_char: str = "GEG"
    tags: set[str] = field(default_factory=lambda: {"bird", "farmer_boost"})


@dataclass
class Diver(Symbol):
    """Diver - can destroy anchors and pearls for bonus."""

    name: str = "Diver"
    coin_value: int = 2
    display_char: str = "div"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class MegaChest(Symbol):
    """Mega Chest - gives 100 when destroyed."""

    name: str = "Mega Chest"
    coin_value: int = 0
    display_char: str = "MCH"
    tags: set[str] = field(default_factory=lambda: {"container"})


@dataclass
class BananaPeel(Symbol):
    """Banana Peel - destroys adjacent Thief, then destroys itself."""

    name: str = "Banana Peel"
    coin_value: int = 1
    display_char: str = "bp"
    tags: set[str] = field(default_factory=set)


@dataclass
class Goose(Symbol):
    """Goose - 1% chance to add Golden Egg."""

    name: str = "Goose"
    coin_value: int = 1
    display_char: str = "gse"
    tags: set[str] = field(default_factory=lambda: {"animal", "bird"})


@dataclass
class Magpie(Symbol):
    """Magpie - costs 1/spin, gives 9 every 4 spins."""

    name: str = "Magpie"
    coin_value: int = -1
    display_char: str = "mpg"
    tags: set[str] = field(default_factory=lambda: {"animal", "bird"})


@dataclass
class Gambler(Symbol):
    """Gambler - destroyed when dice roll 1, pays 2 per spin when destroyed."""

    name: str = "Gambler"
    coin_value: int = 1
    display_char: str = "gmb"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class LightBulb(Symbol):
    """Light Bulb - adjacent minerals give 2x, destroys after 5 boosts."""

    name: str = "Light Bulb"
    coin_value: int = 1
    display_char: str = "lb"
    tags: set[str] = field(default_factory=set)


@dataclass
class ThreeSidedDie(Symbol):
    """Three-Sided Die - gives 1-3 randomly."""

    name: str = "Three-Sided Die"
    coin_value: int = 2
    display_char: str = "d3"
    tags: set[str] = field(default_factory=lambda: {"die"})


@dataclass
class FiveSidedDie(Symbol):
    """Five-Sided Die - gives 1-5 randomly."""

    name: str = "Five-Sided Die"
    coin_value: int = 3
    display_char: str = "d5"
    tags: set[str] = field(default_factory=lambda: {"die"})


@dataclass
class Sloth(Symbol):
    """Sloth - gives coins every few spins."""

    name: str = "Sloth"
    coin_value: int = 1
    display_char: str = "slo"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Hooligan(Symbol):
    """Hooligan - destroys adjacent Urns/Big Urns/Tombs for 6 each."""

    name: str = "Hooligan"
    coin_value: int = 2
    display_char: str = "hoo"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Target(Symbol):
    """Target - gives 2, gives 10 when destroyed by arrows."""

    name: str = "Target"
    coin_value: int = 2
    display_char: str = "tgt"
    tags: set[str] = field(default_factory=set)


@dataclass
class Rain(Symbol):
    """Rain - adjacent Flower 2x, adjacent Seeds 50% more likely to grow."""

    name: str = "Rain"
    coin_value: int = 2
    display_char: str = "rai"
    tags: set[str] = field(default_factory=set)


@dataclass
class Jellyfish(Symbol):
    """Jellyfish - gives 2, grants 1 removal token when removed."""

    name: str = "Jellyfish"
    coin_value: int = 2
    display_char: str = "jly"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class Pufferfish(Symbol):
    """Pufferfish - aquatic symbol."""

    name: str = "Pufferfish"
    coin_value: int = 2
    display_char: str = "puf"
    tags: set[str] = field(default_factory=lambda: {"animal"})


@dataclass
class SandDollar(Symbol):
    """Sand Dollar - gives 2, gives 10 when removed."""

    name: str = "Sand Dollar"
    coin_value: int = 2
    display_char: str = "sd"
    tags: set[str] = field(default_factory=set)


@dataclass
class BarOfSoap(Symbol):
    """Bar of Soap - cleans adjacent symbols."""

    name: str = "Bar of Soap"
    coin_value: int = 1
    display_char: str = "sop"
    tags: set[str] = field(default_factory=set)


@dataclass
class BronzeArrow(Symbol):
    """Bronze Arrow - pointed symbols give 2x."""

    name: str = "Bronze Arrow"
    coin_value: int = 0
    display_char: str = "ba"
    tags: set[str] = field(default_factory=lambda: {"arrow"})


@dataclass
class SilverArrow(Symbol):
    """Silver Arrow - pointed symbols give 3x."""

    name: str = "Silver Arrow"
    coin_value: int = 0
    display_char: str = "sa"
    tags: set[str] = field(default_factory=lambda: {"arrow"})


@dataclass
class GoldenArrow(Symbol):
    """Golden Arrow - pointed symbols give 4x."""

    name: str = "Golden Arrow"
    coin_value: int = 0
    display_char: str = "ga"
    tags: set[str] = field(default_factory=lambda: {"arrow"})


@dataclass
class CoconutHalf(Symbol):
    """Coconut Half - created when Coconut is destroyed."""

    name: str = "Coconut Half"
    coin_value: int = 2
    display_char: str = "ch"
    tags: set[str] = field(default_factory=lambda: {"fruit"})


@dataclass
class RabbitFluff(Symbol):
    """Rabbit Fluff - 1.2x better rare odds."""

    name: str = "Rabbit Fluff"
    coin_value: int = 2
    display_char: str = "rf"
    tags: set[str] = field(default_factory=set)


@dataclass
class MatryoshkaDoll(Symbol):
    """Matryoshka Doll - contains smaller dolls."""

    name: str = "Matryoshka Doll"
    coin_value: int = 1
    display_char: str = "mat"
    tags: set[str] = field(default_factory=set)


@dataclass
class VoidCreature(Symbol):
    """Void Creature - adjacent Empty give +1, gives 8 when destroyed."""

    name: str = "Void Creature"
    coin_value: int = 0
    display_char: str = "vcr"
    tags: set[str] = field(default_factory=lambda: {"void"})


@dataclass
class EldritchCreature(Symbol):
    """Eldritch Creature - destroys Cultists/Witches/Hexes, +1 per destroy."""

    name: str = "Eldritch Creature"
    coin_value: int = 4
    display_char: str = "eld"
    tags: set[str] = field(default_factory=lambda: {"void"})


@dataclass
class MidasBomb(Symbol):
    """Midas Bomb - turns adjacent symbols to gold."""

    name: str = "Midas Bomb"
    coin_value: int = 0
    display_char: str = "mdb"
    tags: set[str] = field(default_factory=set)


@dataclass
class KingMidas(Symbol):
    """King Midas - adds Coin each spin, adjacent Coin give 3x."""

    name: str = "King Midas"
    coin_value: int = 1
    display_char: str = "km"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Joker(Symbol):
    """Joker - adjacent suit cards give 2x."""

    name: str = "Joker"
    coin_value: int = 3
    display_char: str = "jok"
    tags: set[str] = field(default_factory=lambda: {"card"})


@dataclass
class CardShark(Symbol):
    """Card Shark - boosts card symbols."""

    name: str = "Card Shark"
    coin_value: int = 2
    display_char: str = "csk"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Chef(Symbol):
    """Chef - boosts food symbols."""

    name: str = "Chef"
    coin_value: int = 2
    display_char: str = "chf"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Dove(Symbol):
    """Dove - a peaceful bird."""

    name: str = "Dove"
    coin_value: int = 2
    display_char: str = "dov"
    tags: set[str] = field(default_factory=lambda: {"animal", "bird"})


@dataclass
class Omelette(Symbol):
    """Omelette - created from eggs."""

    name: str = "Omelette"
    coin_value: int = 3
    display_char: str = "oml"
    tags: set[str] = field(default_factory=lambda: {"food"})


@dataclass
class Mine(Symbol):
    """Mine - adds 1 Ore each spin, adds Mining Pick when destroyed."""

    name: str = "Mine"
    coin_value: int = 4
    display_char: str = "mne"
    tags: set[str] = field(default_factory=set)


@dataclass
class MagicKey(Symbol):
    """Magic Key - opens chests."""

    name: str = "Magic Key"
    coin_value: int = 2
    display_char: str = "mk"
    tags: set[str] = field(default_factory=set)


@dataclass
class Tomb(Symbol):
    """Tomb - gives 3, adds Spirit when destroyed."""

    name: str = "Tomb"
    coin_value: int = 3
    display_char: str = "tmb"
    tags: set[str] = field(default_factory=set)


@dataclass
class FrozenFossil(Symbol):
    """Frozen Fossil - adds Eldritch Creature after 20 spins."""

    name: str = "Frozen Fossil"
    coin_value: int = 0
    display_char: str = "fos"
    tags: set[str] = field(default_factory=set)


@dataclass
class GeneralZaroff(Symbol):
    """General Zaroff - destroys adjacent faces for 25 each."""

    name: str = "General Zaroff"
    coin_value: int = 1
    display_char: str = "gz"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class MrsFruit(Symbol):
    """Mrs. Fruit - boosts fruit symbols."""

    name: str = "Mrs. Fruit"
    coin_value: int = 2
    display_char: str = "mrf"
    tags: set[str] = field(default_factory=lambda: {"human"})


@dataclass
class Beastmaster(Symbol):
    """Beastmaster - boosts animal symbols."""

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
ALL_SYMBOLS: list[type[Symbol]] = (
    COMMON_SYMBOLS + UNCOMMON_SYMBOLS + RARE_SYMBOLS + VERY_RARE_SYMBOLS
)
