"""Items for Luck Be A Litmus."""

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from lbal.symbols import Symbol


@dataclass
class Item:
    """Base class for all items."""

    name: str = "Item"
    description: str = ""
    rarity: str = "Common"
    enabled: bool = True

    def on_symbol_added(self) -> int:
        """Called when a symbol is added. Returns coins to award."""
        return 0

    def on_spin_start(self) -> int:
        """Called at the start of each spin. Returns coins to award."""
        return 0

    def on_spin_end(self, total_coins: int) -> int:
        """Called after spin completes. Returns additional coins to award."""
        return 0

    def on_spin_with_board(self, grid: list[list[Any]], total_coins: int) -> int:
        """Called with board state after spin. Returns additional coins."""
        return 0

    def on_skip(self) -> int:
        """Called when player skips adding a symbol. Returns coins to award."""
        return 0

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        """Return flat bonus for a symbol based on its tags."""
        return 0

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        """Return multiplier for a symbol based on its tags."""
        return 1.0

    def get_tokens_on_spin(self) -> tuple[int, int]:
        """Return (removal_tokens, reroll_tokens) to award after spin."""
        return (0, 0)


@dataclass
class BrownPepper(Item):
    """Gives 1 whenever a symbol is added."""

    name: str = "Brown Pepper"
    description: str = "Gives 1 coin whenever a symbol is added."
    rarity: str = "Common"

    def on_symbol_added(self) -> int:
        return 1


@dataclass
class Horseshoe(Item):
    """Gives 2."""

    name: str = "Horseshoe"
    description: str = "Gives 2 coins."
    rarity: str = "Uncommon"

    def on_spin_end(self, total_coins: int) -> int:
        return 2


@dataclass
class PoolBall(Item):
    """Gives 1."""

    name: str = "Pool Ball"
    description: str = "Gives 1 coin."
    rarity: str = "Common"

    def on_spin_end(self, total_coins: int) -> int:
        return 1


@dataclass
class BowlingBall(Item):
    """Gives 3."""

    name: str = "Bowling Ball"
    description: str = "Gives 3 coins."
    rarity: str = "Rare"

    def on_spin_end(self, total_coins: int) -> int:
        return 3


@dataclass
class BlackPepper(Item):
    """Gives 1 whenever a symbol is destroyed."""

    name: str = "Black Pepper"
    description: str = "Gives 1 coin whenever a symbol is destroyed."
    rarity: str = "Common"

    def on_symbol_destroyed(self) -> int:
        return 1


@dataclass
class ChiliPowder(Item):
    """Gives 2 more for each pepper you have."""

    name: str = "Chili Powder"
    description: str = "Gives 2 more for each pepper you have."
    rarity: str = "Common"


@dataclass
class PinkPepper(Item):
    """Gives 2 whenever you skip adding a symbol."""

    name: str = "Pink Pepper"
    description: str = "Gives 2 coins whenever you skip."
    rarity: str = "Common"

    def on_skip(self) -> int:
        return 2


@dataclass
class YellowPepper(Item):
    """Gives 2 if none of the symbols are Empty."""

    name: str = "Yellow Pepper"
    description: str = "Gives 2 coins if none of the symbols are Empty."
    rarity: str = "Common"

    def on_spin_with_board(self, grid: list[list[Any]], total_coins: int) -> int:
        has_empty = any(s.name == "Empty" for row in grid for s in row)
        return 0 if has_empty else 2


@dataclass
class Lemon(Item):
    """Empty give 1."""

    name: str = "Lemon"
    description: str = "Empty slots give 1 coin."
    rarity: str = "Uncommon"

    def on_spin_with_board(self, grid: list[list[Any]], total_coins: int) -> int:
        count = sum(1 for row in grid for s in row if s.name == "Empty")
        return count


@dataclass
class FourLeafClover(Item):
    """Gives 4."""

    name: str = "Four-leaf Clover"
    description: str = "Gives 4 coins."
    rarity: str = "Very Rare"

    def on_spin_end(self, total_coins: int) -> int:
        return 4


@dataclass
class Birdhouse(Item):
    """Chick, Chicken, Crow, Dove, Goose, Owl, Robin Hood, and Magpie give 1 more."""

    name: str = "Birdhouse"
    description: str = "Birds give 1 more coin."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "bird" in symbol.tags else 0


@dataclass
class PiggyBank(Item):
    """Gives 2. Destroy to receive 2.5x what it has collected."""

    name: str = "Piggy Bank"
    description: str = "Gives 2 coins. Destroy to receive 2.5x what it has collected."
    rarity: str = "Uncommon"

    def on_spin_end(self, total_coins: int) -> int:
        return 2


@dataclass
class HappyHour(Item):
    """Beer, Champagne, Chemical Seven, Martini, and Wine give 1 more."""

    name: str = "Happy Hour"
    description: str = "Alcohol gives 1 more coin."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "alcohol" in symbol.tags else 0


@dataclass
class FruitBasket(Item):
    """Apple, Banana, Cherry, Coconut, Coconut Half, Orange, Peach, Pear, Strawberry, Void Fruit, and Watermelon
    give 1 more."""

    name: str = "Fruit Basket"
    description: str = "Fruit gives 1 more coin."
    rarity: str = "Uncommon"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "fruit" in symbol.tags else 0


@dataclass
class CleaningRag(Item):
    """Amethyst, Diamond, Emerald, Pearl, Ruby, Sapphire, Shiny Pebble, and Void Stone give 1 more."""

    name: str = "Cleaning Rag"
    description: str = "Gems give 1 more coin."
    rarity: str = "Uncommon"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "gem" in symbol.tags else 0


@dataclass
class KyleTheKernite(Item):
    """Amethyst, Big Ore, Coal, Diamond, Emerald, Golem, Ore, Pearl, Ruby, Sapphire, Shiny Pebble, and Void Stone
    give 1 more."""

    name: str = "Kyle the Kernite"
    description: str = "Minerals give 1 more coin."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "mineral" in symbol.tags else 0


@dataclass
class TripleCoins(Item):
    """Coin gives 3x more Coins."""

    name: str = "Triple Coins"
    description: str = "Coin symbols give 3x coins."
    rarity: str = "Uncommon"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 3.0 if symbol.name == "Coin" else 1.0


@dataclass
class PizzaTheCat(Item):
    """Cat gives 1 more."""

    name: str = "Pizza the Cat"
    description: str = "Cat gives 1 more coin."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if symbol.name == "Cat" else 0


@dataclass
class NoriTheRabbit(Item):
    """Rabbit gives 1 more."""

    name: str = "Nori the Rabbit"
    description: str = "Rabbit gives 1 more coin."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if symbol.name == "Rabbit" else 0


@dataclass
class MaxwellTheBear(Item):
    """Bear gives 1.5x more Coins."""

    name: str = "Maxwell the Bear"
    description: str = "Bears give 1.5x coins."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 1.5 if symbol.name == "Bear" else 1.0


@dataclass
class OswaldTheMonkey(Item):
    """Monkey gives 2x more Coins."""

    name: str = "Oswald the Monkey"
    description: str = "Monkeys give 2x coins."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Monkey" else 1.0


@dataclass
class RickyTheBanana(Item):
    """Banana gives 2 more."""

    name: str = "Ricky the Banana"
    description: str = "Banana gives 2 more coins."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 2 if symbol.name == "Banana" else 0


@dataclass
class WantedPoster(Item):
    """Thief gives 3.5x more Coins."""

    name: str = "Wanted Poster"
    description: str = "Thief gives 3.5x coins."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 3.5 if symbol.name == "Thief" else 1.0


@dataclass
class BluePepper(Item):
    """Gives 3 if at least 3 symbols are Empty."""

    name: str = "Blue Pepper"
    description: str = "Gives 3 if at least 3 Empty."
    rarity: str = "Common"

    def on_spin_with_board(self, grid: list[list[Any]], total_coins: int) -> int:
        count = sum(1 for row in grid for s in row if s.name == "Empty")
        return 3 if count >= 3 else 0


@dataclass
class GreenPepper(Item):
    """Gives 3 if at least 3 symbols are the same."""

    name: str = "Green Pepper"
    description: str = "Gives 3 if at least 3 same symbols."
    rarity: str = "Common"

    def on_spin_with_board(self, grid: list[list[Any]], total_coins: int) -> int:
        from collections import Counter

        names = [s.name for row in grid for s in row if s.name != "Empty"]
        if not names:
            return 0
        counts = Counter(names)
        return 3 if counts.most_common(1)[0][1] >= 3 else 0


@dataclass
class RedPepper(Item):
    """Gives 5 if every symbol is different."""

    name: str = "Red Pepper"
    description: str = "Gives 5 if every symbol different."
    rarity: str = "Common"

    def on_spin_with_board(self, grid: list[list[Any]], total_coins: int) -> int:
        names = [s.name for row in grid for s in row if s.name != "Empty"]
        if not names:
            return 0
        return 5 if len(names) == len(set(names)) else 0


@dataclass
class PurplePepper(Item):
    """Gives 5 if at least 3 symbols are adjacent and the same."""

    name: str = "Purple Pepper"
    description: str = "Gives 5 if 3+ adjacent same symbols."
    rarity: str = "Common"


@dataclass
class CyanPepper(Item):
    """Gives 3 unless 3 or more symbols are the same."""

    name: str = "Cyan Pepper"
    description: str = "Gives 3 unless 3+ same symbols."
    rarity: str = "Common"

    def on_spin_with_board(self, grid: list[list[Any]], total_coins: int) -> int:
        from collections import Counter

        names = [s.name for row in grid for s in row if s.name != "Empty"]
        if not names:
            return 3
        counts = Counter(names)
        has_3_same = counts.most_common(1)[0][1] >= 3
        return 0 if has_3_same else 3


@dataclass
class GrayPepper(Item):
    """Gives 6 whenever you spend a removal token."""

    name: str = "Gray Pepper"
    description: str = "Gives 6 when spending removal token."
    rarity: str = "Common"


@dataclass
class LimePepper(Item):
    """Gives 6 whenever you spend a reroll token."""

    name: str = "Lime Pepper"
    description: str = "Gives 6 when spending reroll token."
    rarity: str = "Common"


@dataclass
class WhitePepper(Item):
    """Gives 3 if you earned a multiple of 3."""

    name: str = "White Pepper"
    description: str = "Gives 3 for multiples of 3 earned."
    rarity: str = "Common"

    def on_spin_with_board(self, grid: list[list[Any]], total_coins: int) -> int:
        return 3 if total_coins > 0 and total_coins % 3 == 0 else 0


@dataclass
class DwarvenAnvil(Item):
    """Dwarf gives 2x more Coins."""

    name: str = "Dwarven Anvil"
    description: str = "Dwarf gives 2x coins."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Dwarf" else 1.0


@dataclass
class JackOLantern(Item):
    """Candy and Toddler give 2x more Coins."""

    name: str = "Jack-o'-lantern"
    description: str = "Candy and Toddler give 2x."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name in ("Candy", "Toddler") else 1.0


@dataclass
class MiningPick(Item):
    """Gives 10 whenever Ore or Big Ore is destroyed."""

    name: str = "Mining Pick"
    description: str = "Gives 10 when ore destroyed."
    rarity: str = "Common"


@dataclass
class WateringCan(Item):
    """Seed is 100% likely to grow. Gives 12 whenever Seed grows."""

    name: str = "Watering Can"
    description: str = "Seeds always grow, give 12 extra."
    rarity: str = "Common"


@dataclass
class TaxEvasion(Item):
    """Symbols cost 1 less."""

    name: str = "Tax Evasion"
    description: str = "Symbols cost 1 less."
    rarity: str = "Common"


@dataclass
class Lockpick(Item):
    """Has a 35% chance of destroying Lockbox, Safe, Treasure Chest, and Mega Chest."""

    name: str = "Lockpick"
    description: str = "35% destroy chests for bonus."
    rarity: str = "Common"


@dataclass
class LuckyCat(Item):
    """Rare, Very Rare, and Item are 1.3x more likely to be offered for each Cat you have."""

    name: str = "Lucky Cat"
    description: str = "1.3x better rare odds per Cat."
    rarity: str = "Common"


@dataclass
class QuigleyTheWolf(Item):
    """Wolf gives 1 more. Transforms all Dog into Wolf when acquired."""

    name: str = "Quigley the Wolf"
    description: str = "Wolf +1; dogs become wolves."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if symbol.name == "Wolf" else 0


@dataclass
class RainCloud(Item):
    """Rain gives 1 more."""

    name: str = "Rain Cloud"
    description: str = "Rain gives 1 more."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if symbol.name == "Rain" else 0


@dataclass
class CursedKatana(Item):
    """Ninja gives 2x more Coins for each adjacent Ninja."""

    name: str = "Cursed Katana"
    description: str = "Ninja 2x per adjacent ninja."
    rarity: str = "Uncommon"


@dataclass
class RustyGear(Item):
    """If at least 3 symbols are adjacent and the same, each gives 2x more Coins."""

    name: str = "Rusty Gear"
    description: str = "3+ adjacent same give 2x."
    rarity: str = "Uncommon"


@dataclass
class AnthropologyDegree(Item):
    """Bartender, Bounty Hunter, Comedian, Dame, Diver, Dwarf, Farmer, General Zaroff, Geologist, Highlander,
    Hooligan, King Midas, Miner, Mrs. Fruit, Ninja, Pirate, Thief, Toddler, and Witch give 1 more."""

    name: str = "Anthropology Degree"
    description: str = "Humans give 1 more."
    rarity: str = "Rare"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "human" in symbol.tags else 0


@dataclass
class ChickenCoop(Item):
    """Egg, Chick, Chicken, Golden Egg, and Omelette give 2 more."""

    name: str = "Chicken Coop"
    description: str = "Egg symbols give 2 more."
    rarity: str = "Rare"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        if symbol.name in ("Egg", "Chick", "Chicken", "Golden Egg"):
            return 2
        return 0


@dataclass
class LuckyDice(Item):
    """Five-Sided Die, Three-Sided Die, and Gambler always roll their maximum value."""

    name: str = "Lucky Dice"
    description: str = "Dice always roll max."
    rarity: str = "Rare"


@dataclass
class AncientLizardBlade(Item):
    """Gives 9. Gives 1 less for each pair of symbols that are the same."""

    name: str = "Ancient Lizard Blade"
    description: str = "Gives 9, -1 per duplicate."
    rarity: str = "Very Rare"


@dataclass
class GoldenCarrot(Item):
    """Rare, Very Rare, and Item are 5x more likely to be offered. Rabbit gives 5x more Coins."""

    name: str = "Golden Carrot"
    description: str = "5x rare odds; Rabbit 5x."
    rarity: str = "Very Rare"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 5.0 if symbol.name == "Rabbit" else 1.0


@dataclass
class Copycat(Item):
    """Cat behaves like Wildcard."""

    name: str = "Copycat"
    description: str = "Cats become wildcards."
    rarity: str = "Very Rare"


@dataclass
class Recycling(Item):
    """Gives 1 Reroll Token each spin."""

    name: str = "Recycling"
    description: str = "Gain reroll token each spin."
    rarity: str = "Very Rare"

    def get_tokens_on_spin(self) -> tuple[int, int]:
        return (0, 1)  # Give 1 reroll token each spin


@dataclass
class BlackCat(Item):
    """Gives 9 if you earned a multiple of 13. Cat gives 2x more Coins."""

    name: str = "Black Cat"
    description: str = "Gives 9 on multiples of 13; Cat 2x."
    rarity: str = "Uncommon"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Cat" else 1.0


@dataclass
class EggCarton(Item):
    """Collects Eggs. Gives 1 for each Egg collected. Destroy to receive 5x what it has collected."""

    name: str = "Egg Carton"
    description: str = "Collects eggs for 1 each (max 6)."
    rarity: str = "Common"


@dataclass
class HolyWater(Item):
    """Hex of Destruction, Hex of Draining, Hex of Emptiness, Hex of Hoarding, Hex of Midas, Hex of Tedium, and
    Hex of Thievery lose their negative effects. Hexes give 1 more."""

    name: str = "Holy Water"
    description: str = "Hexes lose negatives, give +1."
    rarity: str = "Rare"


@dataclass
class ComfyPillow(Item):
    """You may skip the last spin before paying rent. If you do, you are guaranteed to be offered a Rare symbol
    or better."""

    name: str = "Comfy Pillow"
    description: str = "Skip last spin for Rare+ item."
    rarity: str = "Uncommon"


@dataclass
class Quiver(Item):
    """Bronze Arrow, Silver Arrow, and Golden Arrow point in 2 directions."""

    name: str = "Quiver"
    description: str = "Arrows hit two directions."
    rarity: str = "Rare"


@dataclass
class TreasureMap(Item):
    """Destroys itself after 20 spins. Adds Key and Treasure Chest when destroyed."""

    name: str = "Treasure Map"
    description: str = "Destroy after 20 spins for Key + Chest."
    rarity: str = "Common"


@dataclass
class Fertilizer(Item):
    """Seed is 30% more likely to grow."""

    name: str = "Fertilizer"
    description: str = "Seeds 30% more likely to grow."
    rarity: str = "Common"


@dataclass
class CoinOnAString(Item):
    """Gives 1. Before giving Coins, destroys all Coin for 3 each."""

    name: str = "Coin on a String"
    description: str = "Gives 1; removes Coins for 3 each."
    rarity: str = "Uncommon"

    def on_spin_end(self, total_coins: int) -> int:
        return 1


@dataclass
class Sunglasses(Item):
    """Gives 1 if you have at least 3 Removal Tokens."""

    name: str = "Sunglasses"
    description: str = "Gives 1 if 3+ removal tokens."
    rarity: str = "Rare"


@dataclass
class OilCan(Item):
    """Every 5 spins, randomly select a column. Each symbol in that column gives 2x more Coins after re-spinning
    its position."""

    name: str = "Oil Can"
    description: str = "Re-spin column for 2x every 5 spins."
    rarity: str = "Rare"


@dataclass
class Protractor(Item):
    """Every 3 spins, symbols in the corners are adjacent to all other symbols."""

    name: str = "Protractor"
    description: str = "Corners adjacent to all every 3 spins."
    rarity: str = "Rare"


@dataclass
class Telescope(Item):
    """Every 2 spins, symbols in the corners are adjacent to all other symbols."""

    name: str = "Telescope"
    description: str = "Corners adjacent to all every 2 spins."
    rarity: str = "Very Rare"


@dataclass
class SwappingDevice(Item):
    """Swaps the positions of 2 random symbols after spinning."""

    name: str = "Swapping Device"
    description: str = "Random symbol swap each spin."
    rarity: str = "Uncommon"


@dataclass
class CardboardBox(Item):
    """Gives 1 Removal Token every 9 spins."""

    name: str = "Cardboard Box"
    description: str = "Gives 1 removal token every 9 spins."
    rarity: str = "Uncommon"
    spin_counter: int = 0

    def get_tokens_on_spin(self) -> tuple[int, int]:
        self.spin_counter += 1
        if self.spin_counter >= 9:
            self.spin_counter = 0
            return (1, 0)  # Give 1 removal token
        return (0, 0)


@dataclass
class VoidParty(Item):
    """Void Creature, Void Fruit, and Void Stone give 2 more."""

    name: str = "Void Party"
    description: str = "Void gives +2."
    rarity: str = "Very Rare"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 2 if "void" in symbol.tags else 0


@dataclass
class CheckeredFlag(Item):
    """Robin Hood, Magpie, Sloth, Snail, Turtle, Crow, and Owl take 1 less spin to give Coins."""

    name: str = "Checkered Flag"
    description: str = "Countdown symbols take 1 less spin."
    rarity: str = "Common"


@dataclass
class BoosterPack(Item):
    """Destroy to choose from 4 Common, 3 Uncommon, and 1 Rare symbol."""

    name: str = "Booster Pack"
    description: str = "Destroy for symbol choice pool."
    rarity: str = "Rare"


@dataclass
class XRayMachine(Item):
    """Ore and Big Ore will only add Rare gems or better."""

    name: str = "X-ray Machine"
    description: str = "Ore and Big Ore only add Rare+ gems."
    rarity: str = "Uncommon"


# Item rarity pools for weighted selection
COMMON_ITEMS: list[type[Item]] = [
    BrownPepper,
    PoolBall,
    BlackPepper,
    ChiliPowder,
    PinkPepper,
    YellowPepper,
    Birdhouse,
    HappyHour,
    KyleTheKernite,
    PizzaTheCat,
    NoriTheRabbit,
    MaxwellTheBear,
    OswaldTheMonkey,
    RickyTheBanana,
    WantedPoster,
    BluePepper,
    GreenPepper,
    RedPepper,
    PurplePepper,
    CyanPepper,
    GrayPepper,
    LimePepper,
    WhitePepper,
    DwarvenAnvil,
    JackOLantern,
    MiningPick,
    WateringCan,
    TaxEvasion,
    Lockpick,
    LuckyCat,
    QuigleyTheWolf,
    RainCloud,
    EggCarton,
    TreasureMap,
    Fertilizer,
    CheckeredFlag,
]

UNCOMMON_ITEMS: list[type[Item]] = [
    Horseshoe,
    Lemon,
    PiggyBank,
    FruitBasket,
    CleaningRag,
    TripleCoins,
    CursedKatana,
    RustyGear,
    BlackCat,
    ComfyPillow,
    CoinOnAString,
    SwappingDevice,
    CardboardBox,
    XRayMachine,
]

RARE_ITEMS: list[type[Item]] = [
    BowlingBall,
    AnthropologyDegree,
    ChickenCoop,
    LuckyDice,
    HolyWater,
    Quiver,
    Sunglasses,
    OilCan,
    Protractor,
    BoosterPack,
]

VERY_RARE_ITEMS: list[type[Item]] = [
    FourLeafClover,
    AncientLizardBlade,
    GoldenCarrot,
    Copycat,
    Recycling,
    Telescope,
    VoidParty,
]

# All available items (verified against wiki)
ALL_ITEMS: list[type[Item]] = COMMON_ITEMS + UNCOMMON_ITEMS + RARE_ITEMS + VERY_RARE_ITEMS


class ItemManager:
    """Manages the player's items."""

    items: list[Item]

    def __init__(self) -> None:
        self.items = []

    def add_item(self, item: Item) -> None:
        """Add an item to the inventory."""
        self.items.append(item)

    def get_enabled_items(self) -> list[Item]:
        """Get all enabled items."""
        return [item for item in self.items if item.enabled]

    def on_symbol_added(self) -> int:
        """Trigger all enabled items' on_symbol_added effects."""
        total = 0
        for item in self.get_enabled_items():
            total += item.on_symbol_added()
        return total

    def on_spin_start(self) -> int:
        """Trigger all enabled items' on_spin_start effects."""
        total = 0
        for item in self.get_enabled_items():
            total += item.on_spin_start()
        return total

    def on_spin_end(self, total_coins: int) -> int:
        """Trigger all enabled items' on_spin_end effects."""
        total = 0
        for item in self.get_enabled_items():
            total += item.on_spin_end(total_coins)
        return total

    def on_spin_with_board(self, grid: list[list[Any]], total_coins: int) -> int:
        """Trigger all enabled items' board-aware effects."""
        total = 0
        for item in self.get_enabled_items():
            total += item.on_spin_with_board(grid, total_coins)
        return total

    def on_skip(self) -> int:
        """Trigger all enabled items' on_skip effects."""
        total = 0
        for item in self.get_enabled_items():
            total += item.on_skip()
        return total

    def enable_item(self, name: str) -> bool:
        """Enable an item by name. Returns True if found."""
        for item in self.items:
            if item.name.lower() == name.lower():
                item.enabled = True
                return True
        return False

    def disable_item(self, name: str) -> bool:
        """Disable an item by name. Returns True if found."""
        for item in self.items:
            if item.name.lower() == name.lower():
                item.enabled = False
                return True
        return False

    def get_item_by_name(self, name: str) -> Item | None:
        """Find an item by name."""
        for item in self.items:
            if item.name.lower() == name.lower():
                return item
        return None

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        """Get total flat bonus for a symbol from all enabled items."""
        total = 0
        for item in self.get_enabled_items():
            total += item.get_symbol_bonus(symbol)
        return total

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        """Get combined multiplier for a symbol from all enabled items."""
        multiplier = 1.0
        for item in self.get_enabled_items():
            item_mult = item.get_symbol_multiplier(symbol)
            if item_mult != 1.0:
                multiplier *= item_mult
        return multiplier

    def get_tokens_on_spin(self) -> tuple[int, int]:
        """Collect tokens from all enabled items. Returns (removal, reroll)."""
        removal = 0
        reroll = 0
        for item in self.get_enabled_items():
            r, rr = item.get_tokens_on_spin()
            removal += r
            reroll += rr
        return (removal, reroll)
