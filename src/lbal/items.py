"""Items for Luck Be A Litmus."""

from dataclasses import dataclass
from typing import TYPE_CHECKING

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

    def on_skip(self) -> int:
        """Called when player skips adding a symbol. Returns coins to award."""
        return 0

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        """Return flat bonus for a symbol based on its tags."""
        return 0

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        """Return multiplier for a symbol based on its tags."""
        return 1.0


@dataclass
class BrownPepper(Item):
    """Gives 1 coin whenever a symbol is added."""

    name: str = "Brown Pepper"
    description: str = "Gives 1 coin whenever a symbol is added."
    rarity: str = "Common"

    def on_symbol_added(self) -> int:
        return 1


@dataclass
class Horseshoe(Item):
    """Gives 2 coins per spin."""

    name: str = "Horseshoe"
    description: str = "Gives 2 coins."
    rarity: str = "Uncommon"

    def on_spin_end(self, total_coins: int) -> int:
        return 2


@dataclass
class PoolBall(Item):
    """Gives 1 coin per spin."""

    name: str = "Pool Ball"
    description: str = "Gives 1 coin."
    rarity: str = "Common"

    def on_spin_end(self, total_coins: int) -> int:
        return 1


@dataclass
class BowlingBall(Item):
    """Gives 3 coins per spin."""

    name: str = "Bowling Ball"
    description: str = "Gives 3 coins."
    rarity: str = "Rare"

    def on_spin_end(self, total_coins: int) -> int:
        return 3


@dataclass
class BlackPepper(Item):
    """Gives 1 coin whenever a symbol is destroyed."""

    name: str = "Black Pepper"
    description: str = "Gives 1 coin whenever a symbol is destroyed."
    rarity: str = "Common"

    def on_symbol_destroyed(self) -> int:
        return 1


@dataclass
class ChiliPowder(Item):
    """Gives 2 more coins for each pepper item you have."""

    name: str = "Chili Powder"
    description: str = "Gives 2 more for each pepper you have."
    rarity: str = "Common"


@dataclass
class PinkPepper(Item):
    """Gives 2 coins when you skip adding a symbol."""

    name: str = "Pink Pepper"
    description: str = "Gives 2 coins whenever you skip."
    rarity: str = "Common"

    def on_skip(self) -> int:
        return 2


@dataclass
class YellowPepper(Item):
    """Gives 2 coins if no empty slots on board."""

    name: str = "Yellow Pepper"
    description: str = "Gives 2 coins if none of the symbols are Empty."
    rarity: str = "Common"


@dataclass
class Lemon(Item):
    """Empty slots give 1 coin each."""

    name: str = "Lemon"
    description: str = "Empty slots give 1 coin."
    rarity: str = "Uncommon"


@dataclass
class FourLeafClover(Item):
    """Gives 4 coins per spin."""

    name: str = "Four-leaf Clover"
    description: str = "Gives 4 coins."
    rarity: str = "Very Rare"

    def on_spin_end(self, total_coins: int) -> int:
        return 4


@dataclass
class Birdhouse(Item):
    """Birds give 1 more coin."""

    name: str = "Birdhouse"
    description: str = "Birds give 1 more coin."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "bird" in symbol.tags else 0


@dataclass
class PiggyBank(Item):
    """Collects 2 coins per spin (simplified from destroy mechanic)."""

    name: str = "Piggy Bank"
    description: str = "Gives 2 coins. Destroy to receive 2.5x what it has collected."
    rarity: str = "Uncommon"

    def on_spin_end(self, total_coins: int) -> int:
        return 2


@dataclass
class HappyHour(Item):
    """Alcohol symbols give 1 extra coin."""

    name: str = "Happy Hour"
    description: str = "Alcohol gives 1 more coin."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "alcohol" in symbol.tags else 0


@dataclass
class FruitBasket(Item):
    """Fruit symbols give 1 extra coin."""

    name: str = "Fruit Basket"
    description: str = "Fruit gives 1 more coin."
    rarity: str = "Uncommon"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "fruit" in symbol.tags else 0


@dataclass
class CleaningRag(Item):
    """Gem symbols give 1 extra coin."""

    name: str = "Cleaning Rag"
    description: str = "Gems give 1 more coin."
    rarity: str = "Uncommon"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "gem" in symbol.tags else 0


@dataclass
class KyleTheKernite(Item):
    """Minerals give 1 extra coin."""

    name: str = "Kyle the Kernite"
    description: str = "Minerals give 1 more coin."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "mineral" in symbol.tags else 0


@dataclass
class TripleCoins(Item):
    """Coin symbols give 3x coins."""

    name: str = "Triple Coins"
    description: str = "Coin symbols give 3x coins."
    rarity: str = "Uncommon"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 3.0 if symbol.name == "Coin" else 1.0


@dataclass
class PizzaTheCat(Item):
    """Cat symbols give 1 extra coin."""

    name: str = "Pizza the Cat"
    description: str = "Cat gives 1 more coin."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if symbol.name == "Cat" else 0


@dataclass
class NoriTheRabbit(Item):
    """Rabbit symbols give 1 extra coin."""

    name: str = "Nori the Rabbit"
    description: str = "Rabbit gives 1 more coin."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if symbol.name == "Rabbit" else 0


@dataclass
class MaxwellTheBear(Item):
    """Bear symbols give 1.5x coins."""

    name: str = "Maxwell the Bear"
    description: str = "Bears give 1.5x coins."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 1.5 if symbol.name == "Bear" else 1.0


@dataclass
class OswaldTheMonkey(Item):
    """Monkey symbols give 2x coins."""

    name: str = "Oswald the Monkey"
    description: str = "Monkeys give 2x coins."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Monkey" else 1.0


@dataclass
class RickyTheBanana(Item):
    """Banana symbols give 2 extra coins."""

    name: str = "Ricky the Banana"
    description: str = "Banana gives 2 more coins."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 2 if symbol.name == "Banana" else 0


@dataclass
class WantedPoster(Item):
    """Thief symbols give 3.5x coins."""

    name: str = "Wanted Poster"
    description: str = "Thief gives 3.5x coins."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 3.5 if symbol.name == "Thief" else 1.0


# All available items
ALL_ITEMS: list[type[Item]] = [
    BrownPepper,
    Horseshoe,
    PoolBall,
    BowlingBall,
    BlackPepper,
    ChiliPowder,
    PinkPepper,
    YellowPepper,
    Lemon,
    FourLeafClover,
    Birdhouse,
    PiggyBank,
    HappyHour,
    FruitBasket,
    CleaningRag,
    KyleTheKernite,
    TripleCoins,
    PizzaTheCat,
    NoriTheRabbit,
    MaxwellTheBear,
    OswaldTheMonkey,
    RickyTheBanana,
    WantedPoster,
]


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
