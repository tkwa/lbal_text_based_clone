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


@dataclass
class BluePepper(Item):
    """Gives 3 coins if at least 3 Empty symbols."""

    name: str = "Blue Pepper"
    description: str = "Gives 3 if at least 3 Empty."
    rarity: str = "Common"


@dataclass
class GreenPepper(Item):
    """Gives 3 coins if at least 3 symbols are the same."""

    name: str = "Green Pepper"
    description: str = "Gives 3 if at least 3 same symbols."
    rarity: str = "Common"


@dataclass
class RedPepper(Item):
    """Gives 5 coins if every symbol is different."""

    name: str = "Red Pepper"
    description: str = "Gives 5 if every symbol different."
    rarity: str = "Common"


@dataclass
class PurplePepper(Item):
    """Gives 5 coins if 3+ adjacent same symbols."""

    name: str = "Purple Pepper"
    description: str = "Gives 5 if 3+ adjacent same symbols."
    rarity: str = "Common"


@dataclass
class CyanPepper(Item):
    """Gives 3 coins unless 3+ same symbols."""

    name: str = "Cyan Pepper"
    description: str = "Gives 3 unless 3+ same symbols."
    rarity: str = "Common"


@dataclass
class GrayPepper(Item):
    """Gives 6 coins when spending removal token."""

    name: str = "Gray Pepper"
    description: str = "Gives 6 when spending removal token."
    rarity: str = "Common"


@dataclass
class LimePepper(Item):
    """Gives 6 coins when spending reroll token."""

    name: str = "Lime Pepper"
    description: str = "Gives 6 when spending reroll token."
    rarity: str = "Common"


@dataclass
class WhitePepper(Item):
    """Gives 3 coins for multiples of 3 coins earned."""

    name: str = "White Pepper"
    description: str = "Gives 3 for multiples of 3 earned."
    rarity: str = "Common"


@dataclass
class DwarvenAnvil(Item):
    """Dwarf symbols give 2x coins."""

    name: str = "Dwarven Anvil"
    description: str = "Dwarf gives 2x coins."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Dwarf" else 1.0


@dataclass
class JackOLantern(Item):
    """Candy and Toddler give 2x coins."""

    name: str = "Jack-o'-lantern"
    description: str = "Candy and Toddler give 2x."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name in ("Candy", "Toddler") else 1.0


@dataclass
class MiningPick(Item):
    """Gives 10 coins when ore destroyed."""

    name: str = "Mining Pick"
    description: str = "Gives 10 when ore destroyed."
    rarity: str = "Common"


@dataclass
class WateringCan(Item):
    """Seeds 100% likely to grow and give 12 extra coins."""

    name: str = "Watering Can"
    description: str = "Seeds always grow, give 12 extra."
    rarity: str = "Common"


@dataclass
class TaxEvasion(Item):
    """Symbols cost 1 less coin."""

    name: str = "Tax Evasion"
    description: str = "Symbols cost 1 less."
    rarity: str = "Common"


@dataclass
class Lockpick(Item):
    """35% chance to destroy Lockbox, Safe, Treasure Chest."""

    name: str = "Lockpick"
    description: str = "35% destroy chests for bonus."
    rarity: str = "Common"


@dataclass
class LuckyCat(Item):
    """Better odds per Cat for rare symbols."""

    name: str = "Lucky Cat"
    description: str = "1.3x better rare odds per Cat."
    rarity: str = "Common"


@dataclass
class QuigleyTheWolf(Item):
    """Wolf gives 1 extra coin; dogs transform to wolves."""

    name: str = "Quigley the Wolf"
    description: str = "Wolf +1; dogs become wolves."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if symbol.name == "Wolf" else 0


@dataclass
class RainCloud(Item):
    """Rain symbols give 1 extra coin."""

    name: str = "Rain Cloud"
    description: str = "Rain gives 1 more."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if symbol.name == "Rain" else 0


@dataclass
class CursedKatana(Item):
    """Ninja gives 2x per adjacent ninja."""

    name: str = "Cursed Katana"
    description: str = "Ninja 2x per adjacent ninja."
    rarity: str = "Uncommon"


@dataclass
class RustyGear(Item):
    """3+ adjacent symbols give 2x coins."""

    name: str = "Rusty Gear"
    description: str = "3+ adjacent same give 2x."
    rarity: str = "Uncommon"


@dataclass
class AnthropologyDegree(Item):
    """Person symbols give 1 extra coin."""

    name: str = "Anthropology Degree"
    description: str = "Humans give 1 more."
    rarity: str = "Rare"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "human" in symbol.tags else 0


@dataclass
class ChickenCoop(Item):
    """Egg-related symbols give 2 extra coins."""

    name: str = "Chicken Coop"
    description: str = "Egg symbols give 2 more."
    rarity: str = "Rare"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        if symbol.name in ("Egg", "Chick", "Chicken", "Golden Egg"):
            return 2
        return 0


@dataclass
class LuckyDice(Item):
    """Dice always roll maximum values."""

    name: str = "Lucky Dice"
    description: str = "Dice always roll max."
    rarity: str = "Rare"


@dataclass
class AncientLizardBlade(Item):
    """Gives 9 coins, -1 per duplicate symbol."""

    name: str = "Ancient Lizard Blade"
    description: str = "Gives 9, -1 per duplicate."
    rarity: str = "Very Rare"


@dataclass
class GoldenCarrot(Item):
    """5x better rare odds; rabbits give 5x coins."""

    name: str = "Golden Carrot"
    description: str = "5x rare odds; Rabbit 5x."
    rarity: str = "Very Rare"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 5.0 if symbol.name == "Rabbit" else 1.0


@dataclass
class Copycat(Item):
    """Cat symbols become wildcards."""

    name: str = "Copycat"
    description: str = "Cats become wildcards."
    rarity: str = "Very Rare"


@dataclass
class Recycling(Item):
    """Gain reroll token each spin."""

    name: str = "Recycling"
    description: str = "Gain reroll token each spin."
    rarity: str = "Very Rare"


@dataclass
class BlackCat(Item):
    """Gives 9 on multiples of 13; Cat gives 2x."""

    name: str = "Black Cat"
    description: str = "Gives 9 on multiples of 13; Cat 2x."
    rarity: str = "Uncommon"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Cat" else 1.0


@dataclass
class EggCarton(Item):
    """Collects eggs for 1 coin each (max 6)."""

    name: str = "Egg Carton"
    description: str = "Collects eggs for 1 each (max 6)."
    rarity: str = "Common"


@dataclass
class HolyWater(Item):
    """Hexes lose negative effects and give +1."""

    name: str = "Holy Water"
    description: str = "Hexes lose negatives, give +1."
    rarity: str = "Rare"


@dataclass
class ComfyPillow(Item):
    """Last spin: skip for guaranteed Rare+ item."""

    name: str = "Comfy Pillow"
    description: str = "Skip last spin for Rare+ item."
    rarity: str = "Uncommon"


@dataclass
class Quiver(Item):
    """Arrows select two random directions."""

    name: str = "Quiver"
    description: str = "Arrows hit two directions."
    rarity: str = "Rare"


@dataclass
class TreasureMap(Item):
    """Destroy after 20 spins to add Key + Chest."""

    name: str = "Treasure Map"
    description: str = "Destroy after 20 spins for Key + Chest."
    rarity: str = "Common"


@dataclass
class Guillotine(Item):
    """Human symbols have 30% chance to be destroyed for coins."""

    name: str = "Guillotine"
    description: str = "30% destroy humans for coins."
    rarity: str = "Common"


@dataclass
class Fertilizer(Item):
    """Seeds 30% more likely to grow."""

    name: str = "Fertilizer"
    description: str = "Seeds 30% more likely to grow."
    rarity: str = "Common"


@dataclass
class CoinOnAString(Item):
    """Gives 1/spin; removes Coins for 3 each beforehand."""

    name: str = "Coin on a String"
    description: str = "Gives 1; removes Coins for 3 each."
    rarity: str = "Uncommon"

    def on_spin_end(self, total_coins: int) -> int:
        return 1


@dataclass
class Sunglasses(Item):
    """Gives 1 if 3+ removal tokens."""

    name: str = "Sunglasses"
    description: str = "Gives 1 if 3+ removal tokens."
    rarity: str = "Rare"


@dataclass
class OilCan(Item):
    """Re-spin column for 2x every 5 spins."""

    name: str = "Oil Can"
    description: str = "Re-spin column for 2x every 5 spins."
    rarity: str = "Rare"


@dataclass
class Protractor(Item):
    """Corners adjacent to all symbols every 3 spins."""

    name: str = "Protractor"
    description: str = "Corners adjacent to all every 3 spins."
    rarity: str = "Rare"


@dataclass
class Telescope(Item):
    """Corners adjacent to all symbols every 2 spins."""

    name: str = "Telescope"
    description: str = "Corners adjacent to all every 2 spins."
    rarity: str = "Very Rare"


@dataclass
class SwappingDevice(Item):
    """Random symbol swap each spin."""

    name: str = "Swapping Device"
    description: str = "Random symbol swap each spin."
    rarity: str = "Uncommon"


@dataclass
class ComicBook(Item):
    """Superhero symbols give +1."""

    name: str = "Comic Book"
    description: str = "Superheros give +1."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if symbol.name == "Superhero" else 0


@dataclass
class Microphone(Item):
    """Singers give 2x coins."""

    name: str = "Microphone"
    description: str = "Singers give 2x."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name in ("Singer", "Disco Ball") else 1.0


@dataclass
class FishBowl(Item):
    """Fish symbols give +1."""

    name: str = "Fish Bowl"
    description: str = "Fish give +1."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "fish" in symbol.tags else 0


@dataclass
class ShinyPebble(Item):
    """Magpie gives 2x coins."""

    name: str = "Shiny Pebble"
    description: str = "Magpie gives 2x."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Magpie" else 1.0


@dataclass
class RingofInvisibility(Item):
    """Thieves don't steal from you."""

    name: str = "Ring of Invisibility"
    description: str = "Thieves can't steal from you."
    rarity: str = "Rare"


@dataclass
class GravyBoat(Item):
    """Food symbols give +1."""

    name: str = "Gravy Boat"
    description: str = "Food gives +1."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "food" in symbol.tags else 0


@dataclass
class Scope(Item):
    """Snipers give 2x coins."""

    name: str = "Scope"
    description: str = "Snipers give 2x."
    rarity: str = "Rare"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Sniper" else 1.0


@dataclass
class FileBinder(Item):
    """Adds a Tax Form symbol when obtained."""

    name: str = "File Binder"
    description: str = "Adds Tax Form symbol."
    rarity: str = "Common"


@dataclass
class CrabPot(Item):
    """Crabs give +1."""

    name: str = "Crab Pot"
    description: str = "Crabs give +1."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if symbol.name == "Crab" else 0


@dataclass
class SunkenAnvil(Item):
    """Anchor gives 2x coins."""

    name: str = "Sunken Anvil"
    description: str = "Anchor gives 2x."
    rarity: str = "Rare"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Anchor" else 1.0


@dataclass
class CardboardBox(Item):
    """Gives 1 per symbol that isn't giving coins."""

    name: str = "Cardboard Box"
    description: str = "Gives 1 per 0-coin symbol."
    rarity: str = "Uncommon"


@dataclass
class CheapSuit(Item):
    """Billionaires give 1x more coins."""

    name: str = "Cheap Suit"
    description: str = "Billionaires give +1x."
    rarity: str = "Rare"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Billionaire" else 1.0


@dataclass
class VoidParty(Item):
    """Void symbols give +2."""

    name: str = "Void Party"
    description: str = "Void gives +2."
    rarity: str = "Very Rare"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 2 if "void" in symbol.tags else 0


@dataclass
class CheckeredFlag(Item):
    """Robin Hood/Magpie/Sloth/Snail/Turtle/Owl take 1 less spin."""

    name: str = "Checkered Flag"
    description: str = "Countdown symbols take 1 less spin."
    rarity: str = "Common"


@dataclass
class BoosterPack(Item):
    """Destroy for 4 Common, 3 Uncommon, 1 Rare symbols."""

    name: str = "Booster Pack"
    description: str = "Destroy for symbol choice pool."
    rarity: str = "Rare"


@dataclass
class SafetyNet(Item):
    """Destroy to pay half rent once."""

    name: str = "Safety Net"
    description: str = "Destroy to pay half rent once."
    rarity: str = "Rare"


@dataclass
class BrokenMirror(Item):
    """Copies all items when destroyed."""

    name: str = "Broken Mirror"
    description: str = "Copies all items when destroyed."
    rarity: str = "Rare"


@dataclass
class ChemistrySet(Item):
    """Chemicals give +1."""

    name: str = "Chemistry Set"
    description: str = "Chemicals give +1."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "chemical" in symbol.tags else 0


@dataclass
class Highlighter(Item):
    """Tax Forms give +1."""

    name: str = "Highlighter"
    description: str = "Tax Forms give +1."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if symbol.name == "Tax Form" else 0


@dataclass
class Cauldron(Item):
    """Witches give 2x coins."""

    name: str = "Cauldron"
    description: str = "Witches give 2x."
    rarity: str = "Uncommon"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Witch" else 1.0


@dataclass
class Briefcase(Item):
    """Gives 3 coins every 3 spins."""

    name: str = "Briefcase"
    description: str = "Gives 3 every 3 spins."
    rarity: str = "Common"


@dataclass
class Durian(Item):
    """Gives 15 coins, then destroys self and adjacent items."""

    name: str = "Durian"
    description: str = "Gives 15, destroys adjacent items."
    rarity: str = "Uncommon"


@dataclass
class SleightOfHand(Item):
    """Card symbols give +1."""

    name: str = "Sleight of Hand"
    description: str = "Cards give +1."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "card" in symbol.tags else 0


@dataclass
class CloverHourglass(Item):
    """Gains 1 spin before rent every 3 rents."""

    name: str = "Clover Hourglass"
    description: str = "+1 spin every 3 rents."
    rarity: str = "Very Rare"


@dataclass
class Suitcase(Item):
    """Gives 5 coins every 5 spins."""

    name: str = "Suitcase"
    description: str = "Gives 5 every 5 spins."
    rarity: str = "Uncommon"


@dataclass
class GoldChain(Item):
    """Celebrities give 2x coins."""

    name: str = "Gold Chain"
    description: str = "Celebrities give 2x."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Celebrity" else 1.0


@dataclass
class MidasTrap(Item):
    """50% to transform adjacent symbols to Coin."""

    name: str = "Midas' Trap"
    description: str = "50% transform adjacent to Coin."
    rarity: str = "Very Rare"


@dataclass
class FlyingCardboard(Item):
    """Empty gives 1 coin each."""

    name: str = "Flying Cardboard"
    description: str = "Empty gives 1 each."
    rarity: str = "Rare"


@dataclass
class PawPrint(Item):
    """Animals give +1."""

    name: str = "Paw Print"
    description: str = "Animals give +1."
    rarity: str = "Uncommon"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 1 if "animal" in symbol.tags else 0


@dataclass
class XRayMachine(Item):
    """Ores produce better gems when destroyed."""

    name: str = "X-ray Machine"
    description: str = "Ores produce better gems."
    rarity: str = "Rare"


@dataclass
class AdventureGear(Item):
    """Explorer gives 2x coins."""

    name: str = "Adventure Gear"
    description: str = "Explorer gives 2x."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Explorer" else 1.0


@dataclass
class VoidStone(Item):
    """Void creatures give +3."""

    name: str = "Void Stone"
    description: str = "Void creatures give +3."
    rarity: str = "Rare"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 3 if "void" in symbol.tags else 0


@dataclass
class NightSky(Item):
    """Moon gives 2x coins."""

    name: str = "Night Sky"
    description: str = "Moon gives 2x."
    rarity: str = "Common"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Moon" else 1.0


@dataclass
class StickyHoney(Item):
    """Bees give +2."""

    name: str = "Sticky Honey"
    description: str = "Bees give +2."
    rarity: str = "Common"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        return 2 if symbol.name == "Bee" else 0


@dataclass
class ToxicWaste(Item):
    """Chemical spills give 2x coins."""

    name: str = "Toxic Waste"
    description: str = "Chemical Spills give 2x."
    rarity: str = "Uncommon"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Chemical Spill" else 1.0


@dataclass
class HeartScale(Item):
    """Dragon gives 2x coins."""

    name: str = "Heart Scale"
    description: str = "Dragon gives 2x."
    rarity: str = "Rare"

    def get_symbol_multiplier(self, symbol: "Symbol") -> float:
        return 2.0 if symbol.name == "Dragon" else 1.0


@dataclass
class GoldenCurse(Item):
    """Golden symbols give +5."""

    name: str = "Golden Curse"
    description: str = "Golden gives +5."
    rarity: str = "Very Rare"

    def get_symbol_bonus(self, symbol: "Symbol") -> int:
        if "Golden" in symbol.name:
            return 5
        return 0


# All available items (verified against wiki)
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
    CursedKatana,
    RustyGear,
    AnthropologyDegree,
    ChickenCoop,
    LuckyDice,
    AncientLizardBlade,
    GoldenCarrot,
    Copycat,
    Recycling,
    BlackCat,
    EggCarton,
    HolyWater,
    ComfyPillow,
    Quiver,
    TreasureMap,
    Fertilizer,
    CoinOnAString,
    Sunglasses,
    OilCan,
    Protractor,
    Telescope,
    SwappingDevice,
    CardboardBox,
    VoidParty,
    CheckeredFlag,
    BoosterPack,
    XRayMachine,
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
