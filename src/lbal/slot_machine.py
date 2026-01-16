"""Slot machine grid and spin mechanics."""

import random
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from lbal.symbols import (
    Anchor,
    Bear,
    Bee,
    Billionaire,
    Bubble,
    Cat,
    Cheese,
    Coal,
    Crab,
    Dame,
    Diamond,
    Dog,
    Empty,
    Farmer,
    Flower,
    Goldfish,
    Honey,
    Milk,
    Mouse,
    Symbol,
)

if TYPE_CHECKING:
    from lbal.items import ItemManager

ROWS = 4
COLS = 5


@dataclass
class SpinResult:
    """Result of a spin with detailed breakdown."""

    total_coins: int = 0
    symbol_payouts: list[tuple[str, int, int, str]] = field(default_factory=list)
    destroyed: list[tuple[str, int, int, str]] = field(
        default_factory=list
    )  # (name, row, col, reason)
    transformed: list[tuple[str, str, int, int]] = field(
        default_factory=list
    )  # (from, to, row, col)


class SlotMachine:
    """5×4 slot machine grid that holds symbols."""

    def __init__(self) -> None:
        self.grid: list[list[Symbol]] = [[Empty() for _ in range(COLS)] for _ in range(ROWS)]

    def get_all_symbols(self) -> list[Symbol]:
        """Return flat list of all non-empty symbols."""
        return [s for row in self.grid for s in row if not isinstance(s, Empty)]

    def get_adjacent_positions(self, row: int, col: int) -> list[tuple[int, int]]:
        """Return list of valid adjacent positions (8-directional)."""
        positions: list[tuple[int, int]] = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = row + dr, col + dc
                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    positions.append((nr, nc))
        return positions

    def get_adjacent_symbols(self, row: int, col: int) -> list[Symbol]:
        """Return list of adjacent non-empty symbols."""
        return [
            self.grid[r][c]
            for r, c in self.get_adjacent_positions(row, col)
            if not isinstance(self.grid[r][c], Empty)
        ]

    def is_adjacent_to_farmer(self, row: int, col: int) -> bool:
        """Check if position is adjacent to a Farmer symbol."""
        return any(
            isinstance(self.grid[r][c], Farmer) for r, c in self.get_adjacent_positions(row, col)
        )

    def is_adjacent_to_bee(self, row: int, col: int) -> bool:
        """Check if position is adjacent to a Bee symbol."""
        return any(
            isinstance(self.grid[r][c], Bee) for r, c in self.get_adjacent_positions(row, col)
        )

    def is_corner(self, row: int, col: int) -> bool:
        """Check if position is a corner of the grid."""
        return (row == 0 or row == ROWS - 1) and (col == 0 or col == COLS - 1)

    def count_crabs_in_row(self, row: int) -> int:
        """Count Crab symbols in the given row."""
        return sum(1 for col in range(COLS) if isinstance(self.grid[row][col], Crab))

    def is_adjacent_to_human(self, row: int, col: int, exclude_billionaire: bool = False) -> bool:
        """Check if position is adjacent to a human symbol."""
        for r, c in self.get_adjacent_positions(row, col):
            symbol = self.grid[r][c]
            if "human" in symbol.tags:
                if exclude_billionaire and isinstance(symbol, Billionaire):
                    continue
                return True
        return False

    def is_adjacent_to_dame(self, row: int, col: int) -> bool:
        """Check if position is adjacent to a Dame symbol."""
        return any(
            isinstance(self.grid[r][c], Dame) for r, c in self.get_adjacent_positions(row, col)
        )

    def count_adjacent_empty(self, row: int, col: int) -> int:
        """Count adjacent empty spaces."""
        return sum(
            1
            for r, c in self.get_adjacent_positions(row, col)
            if isinstance(self.grid[r][c], Empty)
        )

    def process_eater_destruction(self, result: "SpinResult") -> int:
        """Process symbols that eat adjacent symbols. Returns bonus coins."""
        bonus_coins = 0
        to_destroy: list[tuple[int, int, str]] = []

        for row in range(ROWS):
            for col in range(COLS):
                symbol = self.grid[row][col]
                if isinstance(symbol, Empty):
                    continue

                # Cat eats adjacent Milk for 9 each
                if isinstance(symbol, Cat):
                    for r, c in self.get_adjacent_positions(row, col):
                        if isinstance(self.grid[r][c], Milk):
                            to_destroy.append((r, c, f"eaten by Cat at ({row},{col})"))
                            bonus_coins += 9

                # Bear eats adjacent Honey for 40 each
                elif isinstance(symbol, Bear):
                    for r, c in self.get_adjacent_positions(row, col):
                        if isinstance(self.grid[r][c], Honey):
                            to_destroy.append((r, c, f"eaten by Bear at ({row},{col})"))
                            bonus_coins += 40

                # Mouse eats adjacent Cheese for 20 each
                elif isinstance(symbol, Mouse):
                    for r, c in self.get_adjacent_positions(row, col):
                        if isinstance(self.grid[r][c], Cheese):
                            to_destroy.append((r, c, f"eaten by Mouse at ({row},{col})"))
                            bonus_coins += 20

                # Goldfish eats adjacent Bubble for 15 each
                elif isinstance(symbol, Goldfish):
                    for r, c in self.get_adjacent_positions(row, col):
                        if isinstance(self.grid[r][c], Bubble):
                            to_destroy.append((r, c, f"eaten by Goldfish at ({row},{col})"))
                            bonus_coins += 15

        # Process destructions (avoid duplicates)
        destroyed_positions: set[tuple[int, int]] = set()
        for r, c, reason in to_destroy:
            if (r, c) not in destroyed_positions:
                destroyed_positions.add((r, c))
                name = self.grid[r][c].name
                result.destroyed.append((name, r, c, reason))
                self.grid[r][c] = Empty()

        return bonus_coins

    def process_self_destruct(self, result: "SpinResult") -> None:
        """Process payout-based self-destruction and spin-based timers."""
        for row in range(ROWS):
            for col in range(COLS):
                symbol = self.grid[row][col]
                if isinstance(symbol, Empty):
                    continue

                # Increment payout count for symbols with max_payouts
                if symbol.max_payouts > 0:
                    symbol.payout_count += 1
                    if symbol.payout_count >= symbol.max_payouts:
                        result.destroyed.append(
                            (
                                symbol.name,
                                row,
                                col,
                                f"self-destruct after {symbol.max_payouts} payouts",
                            )
                        )
                        self.grid[row][col] = Empty()
                        continue

                # Increment spin count for symbols with max_spins
                if symbol.max_spins > 0:
                    symbol.spin_count += 1
                    if symbol.spin_count >= symbol.max_spins:
                        # Coal transforms to Diamond
                        if isinstance(symbol, Coal):
                            new_symbol = Diamond()
                            self.grid[row][col] = new_symbol
                            result.transformed.append((symbol.name, "Diamond", row, col))
                        else:
                            # Other symbols just self-destruct
                            result.destroyed.append(
                                (
                                    symbol.name,
                                    row,
                                    col,
                                    f"self-destruct after {symbol.max_spins} spins",
                                )
                            )
                            self.grid[row][col] = Empty()

    def calculate_symbol_payout(
        self, row: int, col: int, item_bonus: int = 0, item_multiplier: float = 1.0
    ) -> tuple[int, str]:
        """Calculate payout for a symbol at given position, returning (coins, reason)."""
        symbol = self.grid[row][col]
        if isinstance(symbol, Empty):
            return 0, ""

        base = symbol.coin_value
        bonus = item_bonus
        multiplier = item_multiplier
        reasons: list[str] = [f"base {base}"]
        if item_bonus > 0:
            reasons.append(f"+{item_bonus} (items)")
        if item_multiplier > 1.0:
            reasons.append(f"x{item_multiplier:.1f} (items)")

        # Farmer adjacency bonus: 2x for symbols with farmer_boost tag
        if "farmer_boost" in symbol.tags and self.is_adjacent_to_farmer(row, col):
            multiplier *= 2
            reasons.append("x2 (Farmer)")

        # Bee adjacency bonus: 2x for Flower symbols
        if isinstance(symbol, Flower) and self.is_adjacent_to_bee(row, col):
            multiplier *= 2
            reasons.append("x2 (Bee)")

        # Anchor corner bonus: +4 in corners
        if isinstance(symbol, Anchor) and self.is_corner(row, col):
            bonus += 4
            reasons.append("+4 (corner)")

        # Crab row bonus: +3 per other Crab in same row
        if isinstance(symbol, Crab):
            other_crabs = self.count_crabs_in_row(row) - 1
            if other_crabs > 0:
                crab_bonus = other_crabs * 3
                bonus += crab_bonus
                reasons.append(f"+{crab_bonus} ({other_crabs} crabs)")

        # Dog human adjacency bonus: +2 if adjacent to human (excluding Billionaire)
        if isinstance(symbol, Dog):
            if self.is_adjacent_to_human(row, col, exclude_billionaire=True):
                bonus += 2
                reasons.append("+2 (human)")

        # Dame gem adjacency bonus: 2x for gems
        if "gem" in symbol.tags and self.is_adjacent_to_dame(row, col):
            multiplier *= 2
            reasons.append("x2 (Dame)")

        total = int(base * multiplier + bonus)
        return total, " ".join(reasons)

    def spin(self, rng: random.Random, items: "ItemManager | None" = None) -> SpinResult:
        """Shuffle symbol positions and calculate payouts with effects."""
        symbols = self.get_all_symbols()
        empty_count = ROWS * COLS - len(symbols)

        all_slots: list[Symbol] = symbols + [Empty() for _ in range(empty_count)]
        rng.shuffle(all_slots)

        idx = 0
        for row in range(ROWS):
            for col in range(COLS):
                self.grid[row][col] = all_slots[idx]
                idx += 1

        # Calculate payouts with effects
        result = SpinResult()
        for row in range(ROWS):
            for col in range(COLS):
                symbol = self.grid[row][col]
                if isinstance(symbol, Empty):
                    continue
                item_bonus = items.get_symbol_bonus(symbol) if items else 0
                item_mult = items.get_symbol_multiplier(symbol) if items else 1.0
                payout, reason = self.calculate_symbol_payout(row, col, item_bonus, item_mult)
                result.symbol_payouts.append((symbol.name, row, col, reason))
                result.total_coins += payout

        # Process eater destruction (Cat eats Milk, Bear eats Honey, etc.)
        destruction_bonus = self.process_eater_destruction(result)
        result.total_coins += destruction_bonus

        # Process self-destruct counters and transformations
        self.process_self_destruct(result)

        return result

    def add_symbol(self, symbol: Symbol) -> bool:
        """Add a symbol to the first empty slot. Returns True if successful."""
        for row in range(ROWS):
            for col in range(COLS):
                if isinstance(self.grid[row][col], Empty):
                    self.grid[row][col] = symbol
                    return True
        return False

    def is_full(self) -> bool:
        """Check if the grid has no empty slots."""
        return all(not isinstance(s, Empty) for row in self.grid for s in row)

    def display(self) -> str:
        """Return ASCII representation of the grid."""
        lines: list[str] = []
        for row in self.grid:
            cells = " ".join(f"[{s.display_char:^3}]" for s in row)
            lines.append(cells)
        return "\n".join(lines)

    def display_detailed(self) -> str:
        """Return grid with coordinates for debug logging."""
        lines: list[str] = ["    " + "  ".join(f"  {c}  " for c in range(COLS))]
        for row_idx, row in enumerate(self.grid):
            cells = " ".join(f"[{s.display_char:^3}]" for s in row)
            lines.append(f"{row_idx}   {cells}")
        return "\n".join(lines)
