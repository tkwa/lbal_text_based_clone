"""Main game loop for Luck Be A Litmus."""

import random
from datetime import datetime
from pathlib import Path
from typing import TextIO

from lbal.items import ItemManager
from lbal.rent import RentTracker
from lbal.slot_machine import SlotMachine, SpinResult
from lbal.symbols import (
    COMMON_SYMBOLS,
    RARE_SYMBOLS,
    STARTER_SYMBOLS,
    UNCOMMON_SYMBOLS,
    VERY_RARE_SYMBOLS,
    Empty,
    RemovalCapsule,
    RerollCapsule,
    Symbol,
)


def clear_screen() -> None:
    """Clear the terminal screen."""
    print("\033[2J\033[H", end="")


def display_header(
    coins: int, rent: RentTracker, removal_tokens: int = 0, reroll_tokens: int = 0
) -> None:
    """Display game status header."""
    print("=" * 45)
    print("          LUCK BE A LITMUS")
    print("=" * 45)
    print(f"  Rent: {rent.get_rent_amount()} coins (Payment {rent.current_payment}/12)")
    print(f"  Spins remaining: {rent.spins_remaining}")
    print(f"  Your coins: {coins}")
    if removal_tokens > 0 or reroll_tokens > 0:
        print(f"  Tokens: {removal_tokens} removal, {reroll_tokens} reroll")
    print("=" * 45)


def display_grid(machine: SlotMachine) -> None:
    """Display the slot machine grid."""
    print()
    print(machine.display())
    print()


class DebugLogger:
    """Handles debug logging to file."""

    file: TextIO

    def __init__(self, new_file: bool = False) -> None:
        log_path = Path("debug.log")
        if new_file:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            log_path = Path(f"debug_{timestamp}.log")
        self.file = open(log_path, "w")  # noqa: SIM115
        self.log(f"=== Game started at {datetime.now().isoformat()} ===\n")

    def log(self, message: str) -> None:
        """Write message to debug log."""
        self.file.write(message + "\n")
        self.file.flush()

    def log_board(self, machine: SlotMachine) -> None:
        """Log the current board state."""
        self.log("Board state:")
        self.log(machine.display_detailed())

    def log_spin(self, result: SpinResult) -> None:
        """Log spin result details."""
        self.log(f"\nSpin result: {result.total_coins} coins")
        for name, row, col, reason in result.symbol_payouts:
            self.log(f"  {name} at ({row},{col}): {reason}")
        for name, row, col, reason in result.destroyed:
            self.log(f"  DESTROYED: {name} at ({row},{col}) - {reason}")
        for old_name, new_name, row, col in result.transformed:
            self.log(f"  TRANSFORMED: {old_name} -> {new_name} at ({row},{col})")

    def log_action(self, action: str) -> None:
        """Log a player action."""
        self.log(f"\nAction: {action}")

    def close(self) -> None:
        """Close the log file."""
        self.log(f"\n=== Game ended at {datetime.now().isoformat()} ===")
        self.file.close()


class Game:
    """Main game controller."""

    rng: random.Random
    machine: SlotMachine
    rent: RentTracker
    coins: int
    last_spin_result: int
    logger: DebugLogger
    removal_tokens: int
    reroll_tokens: int
    items: ItemManager

    def __init__(self, seed: int | None = None, new_log: bool = False) -> None:
        self.rng = random.Random(seed)
        self.machine = SlotMachine()
        self.rent = RentTracker()
        self.coins = 0
        self.last_spin_result = 0
        self.logger = DebugLogger(new_file=new_log)
        self.removal_tokens = 0
        self.reroll_tokens = 0
        self.items = ItemManager()

        # Add one of each starter symbol
        for symbol_class in STARTER_SYMBOLS:
            _ = self.machine.add_symbol(symbol_class())

        self.logger.log(f"Seed: {seed}")
        self.logger.log(f"Starting symbols: {[s.name for s in self.machine.get_all_symbols()]}")
        self.logger.log_board(self.machine)

    def display(self) -> None:
        """Render the full game state."""
        clear_screen()
        display_header(self.coins, self.rent, self.removal_tokens, self.reroll_tokens)
        display_grid(self.machine)
        if self.last_spin_result > 0:
            print(f"  Last spin: +{self.last_spin_result} coins")
            print()

    def spin(self) -> int:
        """Execute a spin and return coins earned."""
        # Deduct spin cost (1 coin) if we have coins
        if self.coins > 0:
            self.coins -= 1

        result = self.machine.spin(self.rng, self.items)
        spin_coins = result.total_coins

        # Add item bonuses from on_spin_end
        item_bonus = self.items.on_spin_end(spin_coins)
        if item_bonus > 0:
            self.logger.log_action(f"ITEM_EFFECT: +{item_bonus} coins from items on spin")

        # Add item bonuses that need board state
        board_bonus = self.items.on_spin_with_board(self.machine.grid, spin_coins)
        if board_bonus > 0:
            item_bonus += board_bonus
            self.logger.log_action(f"ITEM_EFFECT: +{board_bonus} coins from board-aware items")

        # Collect tokens from items
        removal_tokens, reroll_tokens = self.items.get_tokens_on_spin()
        if removal_tokens > 0:
            self.removal_tokens += removal_tokens
            self.logger.log_action(f"ITEM_EFFECT: +{removal_tokens} removal tokens from items")
        if reroll_tokens > 0:
            self.reroll_tokens += reroll_tokens
            self.logger.log_action(f"ITEM_EFFECT: +{reroll_tokens} reroll tokens from items")

        total_earned = spin_coins + item_bonus
        self.coins += total_earned
        self.rent.use_spin()
        self.last_spin_result = total_earned

        self.logger.log_action("SPIN")
        self.logger.log_board(self.machine)
        self.logger.log_spin(result)

        return total_earned

    def pay_rent(self) -> bool:
        """Attempt to pay rent. Returns True if successful."""
        rent_due = self.rent.get_rent_amount()
        if self.coins >= rent_due:
            self.coins -= rent_due
            self.logger.log_action(f"PAY_RENT: {rent_due} coins")
            self.rent.advance()
            return True
        return False

    def add_symbol_to_machine(self, symbol: Symbol) -> bool:
        """Add a symbol, handling capsules specially."""
        if isinstance(symbol, RemovalCapsule):
            self.removal_tokens += 1
            self.logger.log_action("CAPSULE: gained 1 removal token")
            print(f"  Gained 1 removal token! (Total: {self.removal_tokens})")
            # Trigger item effects for capsules too
            item_coins = self.items.on_symbol_added()
            if item_coins > 0:
                self.coins += item_coins
                self.logger.log_action(f"ITEM_EFFECT: +{item_coins} coins from items")
            return True
        elif isinstance(symbol, RerollCapsule):
            self.reroll_tokens += 1
            self.logger.log_action("CAPSULE: gained 1 reroll token")
            print(f"  Gained 1 reroll token! (Total: {self.reroll_tokens})")
            # Trigger item effects for capsules too
            item_coins = self.items.on_symbol_added()
            if item_coins > 0:
                self.coins += item_coins
                self.logger.log_action(f"ITEM_EFFECT: +{item_coins} coins from items")
            return True
        else:
            result = self.machine.add_symbol(symbol)
            if result:
                # Trigger item effects
                item_coins = self.items.on_symbol_added()
                if item_coins > 0:
                    self.coins += item_coins
                    self.logger.log_action(f"ITEM_EFFECT: +{item_coins} coins from items")
            return result

    def get_rarity_weights(self) -> tuple[float, float, float, float]:
        """Get rarity weights based on rent payments made."""
        # Weights change based on times_rent_paid (current_payment - 1)
        times_paid = self.rent.current_payment - 1
        # (common, uncommon, rare, very_rare)
        if times_paid <= 0:
            return (1.00, 0.00, 0.00, 0.00)
        elif times_paid == 1:
            return (0.90, 0.10, 0.00, 0.00)
        elif times_paid == 2:
            return (0.79, 0.20, 0.01, 0.00)
        elif times_paid == 3:
            return (0.74, 0.25, 0.01, 0.00)
        elif times_paid == 4:
            return (0.69, 0.29, 0.015, 0.005)
        else:  # 5+
            return (0.68, 0.30, 0.015, 0.005)

    def generate_symbol_choices(self) -> list[Symbol]:
        """Generate 3 random symbol choices with rarity weighting based on rent cycle."""
        common_w, uncommon_w, rare_w, very_rare_w = self.get_rarity_weights()
        choices: list[Symbol] = []
        for _ in range(3):
            roll = self.rng.random()
            if roll < common_w:
                symbol_class = self.rng.choice(COMMON_SYMBOLS)
            elif roll < common_w + uncommon_w:
                symbol_class = self.rng.choice(UNCOMMON_SYMBOLS)
            elif roll < common_w + uncommon_w + rare_w:
                symbol_class = self.rng.choice(RARE_SYMBOLS)
            else:
                symbol_class = self.rng.choice(VERY_RARE_SYMBOLS)
            choices.append(symbol_class())
        return choices

    def display_symbol_choices(self, choices: list[Symbol], can_reroll: bool = False) -> None:
        """Display the 3 symbol choices to the player."""
        print("  Choose a symbol to add:")
        for i, symbol in enumerate(choices, 1):
            print(f"    [{i}] {symbol.name} (gives {symbol.coin_value} coin)")
        options = "[S] Skip  [I] Inventory"
        if can_reroll:
            options += f"  [R] Reroll ({self.reroll_tokens})"
        if self.removal_tokens > 0:
            options += f"  [X] Remove ({self.removal_tokens})"
        print(f"    {options}")

    def handle_symbol_choice(self, choices: list[Symbol]) -> None:
        """Let player choose a symbol or skip."""
        if self.machine.is_full():
            print("  Machine is full - no room for new symbols!")
            self.logger.log_action("SYMBOL_CHOICE: machine full, skipped")
            input("  Press Enter to continue...")
            return

        can_reroll = self.reroll_tokens > 0
        self.display_symbol_choices(choices, can_reroll)
        while True:
            choice = input("  > ").strip().lower()
            if choice == "s":
                print("  Skipped.")
                self.logger.log_action("SYMBOL_CHOICE: skipped")
                return
            elif choice == "i":
                self.display_inventory()
                self.display_symbol_choices(choices, can_reroll)
            elif choice == "r" and self.reroll_tokens > 0:
                self.reroll_tokens -= 1
                choices = self.generate_symbol_choices()
                self.logger.log_action("REROLL: used reroll token")
                print(f"  Rerolled! ({self.reroll_tokens} tokens remaining)")
                can_reroll = self.reroll_tokens > 0
                self.display_symbol_choices(choices, can_reroll)
            elif choice == "x" and self.removal_tokens > 0:
                if self.handle_removal():
                    self.display_symbol_choices(choices, can_reroll)
            elif choice in ("1", "2", "3"):
                idx = int(choice) - 1
                symbol = choices[idx]
                _ = self.add_symbol_to_machine(symbol)
                if not isinstance(symbol, (RemovalCapsule, RerollCapsule)):
                    print(f"  Added {symbol.name} to your machine!")
                self.logger.log_action(f"SYMBOL_CHOICE: added {symbol.name}")
                return
            else:
                print("  Invalid choice. Enter 1, 2, 3, I, S, R, or X.")

    def handle_removal(self) -> bool:
        """Handle symbol removal. Returns True if removal was done or cancelled."""
        symbols = self.machine.get_all_symbols()
        if not symbols:
            print("  No symbols to remove!")
            return True

        # Group symbols by name
        symbol_counts: dict[str, list[tuple[int, int]]] = {}
        for row in range(4):
            for col in range(5):
                s = self.machine.grid[row][col]
                if not isinstance(s, Empty):
                    if s.name not in symbol_counts:
                        symbol_counts[s.name] = []
                    symbol_counts[s.name].append((row, col))

        # Display menu
        print("\n  === REMOVE SYMBOL ===")
        symbol_list = sorted(symbol_counts.keys())
        for i, name in enumerate(symbol_list, 1):
            count = len(symbol_counts[name])
            print(f"    [{i}] {name} (x{count})")
        print("    [C] Cancel")

        while True:
            choice = input("  > ").strip().lower()
            if choice == "c":
                print("  Cancelled.")
                return True
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(symbol_list):
                    name = symbol_list[idx]
                    # Remove the first instance of this symbol
                    row, col = symbol_counts[name][0]
                    symbol = self.machine.grid[row][col]
                    self.machine.grid[row][col] = Empty()
                    self.removal_tokens -= 1
                    self.logger.log_action(f"REMOVE: removed {symbol.name} at ({row},{col})")
                    print(f"  Removed {symbol.name}! ({self.removal_tokens} tokens remaining)")
                    return True
            except (ValueError, IndexError):
                pass
            print(f"  Invalid choice. Enter 1-{len(symbol_list)} or C to cancel.")

    def display_inventory(self) -> None:
        """Display all symbols on the board."""
        print("\n  === INVENTORY ===")
        symbols = self.machine.get_all_symbols()
        if not symbols:
            print("  No symbols on the board.")
        else:
            # Group symbols by name with timer info
            symbol_info: dict[str, list[tuple[int, int, int, int]]] = {}
            for s in symbols:
                if s.name not in symbol_info:
                    symbol_info[s.name] = []
                symbol_info[s.name].append(
                    (s.coin_value, s.payout_count, s.max_payouts, s.spin_count)
                )

            for name in sorted(symbol_info.keys()):
                info_list = symbol_info[name]
                count = len(info_list)
                coin_value = info_list[0][0]
                line = f"    {name} x{count} ({coin_value} coin each)"

                # Show timer info if applicable
                max_payouts = info_list[0][2]
                if max_payouts > 0:
                    payouts_left = [max_payouts - p[1] for p in info_list]
                    line += f" [payouts left: {payouts_left}]"

                print(line)

            # Separately list symbols with spin timers
            for s in symbols:
                if s.max_spins > 0:
                    spins_left = s.max_spins - s.spin_count
                    print(f"    Timer: {s.name} - {spins_left} spins remaining")

        print(f"\n  Total symbols: {len(symbols)}/20")
        print("  =================\n")
        input("  Press Enter to continue...")

    def run(self) -> None:
        """Main game loop."""
        try:
            while True:
                self.display()

                if self.rent.is_game_won():
                    print("  CONGRATULATIONS! You paid all 12 rent payments!")
                    print("  You defeated the landlord!")
                    self.logger.log_action("GAME_WON")
                    break

                options = "[S]pin  [I]nventory  [Q]uit"
                if self.removal_tokens > 0:
                    options += f"  [X] Remove ({self.removal_tokens})"
                print(f"  {options}")
                choice = input("  > ").strip().lower()

                if choice == "q":
                    print("  Thanks for playing!")
                    self.logger.log_action("QUIT")
                    break
                elif choice == "i":
                    self.display_inventory()
                elif choice == "x" and self.removal_tokens > 0:
                    self.handle_removal()
                elif choice == "s" or choice == "":
                    self.spin()
                    self.display()

                    # Check rent after spin, before symbol choice
                    if self.rent.is_rent_due():
                        print(f"  RENT IS DUE: {self.rent.get_rent_amount()} coins")
                        if self.pay_rent():
                            print("  Rent paid successfully!")
                        else:
                            print("\n  GAME OVER - You couldn't pay rent!")
                            needed = self.rent.get_rent_amount()
                            print(f"  You had {self.coins} coins but needed {needed}")
                            self.logger.log_action(f"GAME_OVER: needed {needed}, had {self.coins}")
                            break

                    # Symbol choice after rent payment
                    choices = self.generate_symbol_choices()
                    self.handle_symbol_choice(choices)
                else:
                    print("  Invalid choice. Press S to spin, I for inventory, or Q to quit.")
                    input("  Press Enter to continue...")
        finally:
            self.logger.close()


if __name__ == "__main__":
    from lbal.cli import main

    main()
