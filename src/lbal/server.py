"""Server for AI mode - accepts commands via socket."""

import json
import socket
import sys
from pathlib import Path

from lbal.game import Game

DEFAULT_PORT = 19823
SOCKET_PATH = Path("/tmp/lbal_game.sock")


def get_game_state(game: Game, pending_choices: list | None = None) -> dict:
    """Return current game state as a dictionary."""
    symbols_on_board = []
    for row in range(4):
        for col in range(5):
            s = game.machine.grid[row][col]
            if s.name != "Empty":
                symbols_on_board.append(
                    {
                        "name": s.name,
                        "row": row,
                        "col": col,
                        "coin_value": s.coin_value,
                    }
                )

    items_list = [
        {"name": item.name, "description": item.description, "enabled": item.enabled}
        for item in game.items.items
    ]

    state = {
        "coins": game.coins,
        "rent_payment": game.rent.current_payment,
        "rent_amount": game.rent.get_rent_amount(),
        "spins_remaining": game.rent.spins_remaining,
        "last_spin_result": game.last_spin_result,
        "removal_tokens": game.removal_tokens,
        "reroll_tokens": game.reroll_tokens,
        "symbols_on_board": symbols_on_board,
        "items": items_list,
        "board_display": game.machine.display(),
        "game_over": False,
        "game_won": game.rent.is_game_won(),
        "rent_due": game.rent.is_rent_due(),
        "pending_choices": None,
    }

    if pending_choices:
        state["pending_choices"] = [
            {"index": i + 1, "name": s.name, "coin_value": s.coin_value}
            for i, s in enumerate(pending_choices)
        ]

    return state


class GameServer:
    """Server that manages game state and accepts commands."""

    game: Game
    pending_choices: list | None
    waiting_for_choice: bool
    debug_mode: bool

    def __init__(
        self, seed: int | None = None, new_log: bool = False, debug_mode: bool = False
    ) -> None:
        self.game = Game(seed=seed, new_log=new_log)
        self.pending_choices = None
        self.waiting_for_choice = False
        self.debug_mode = debug_mode

    def handle_command(self, cmd: str) -> dict:
        """Process a command and return response."""
        cmd = cmd.strip().lower()
        parts = cmd.split()

        if not parts:
            return {
                "error": "Empty command",
                "state": get_game_state(self.game, self.pending_choices),
            }

        action = parts[0]

        if self.game.rent.is_game_won():
            return {"error": "Game already won", "state": get_game_state(self.game)}

        if action == "spin":
            if self.waiting_for_choice:
                return {
                    "error": "Must choose or skip first",
                    "state": get_game_state(self.game, self.pending_choices),
                }

            _ = self.game.spin()

            # Check rent
            if self.game.rent.is_rent_due():
                if not self.game.pay_rent():
                    state = get_game_state(self.game)
                    state["game_over"] = True
                    state["error"] = f"Game over - needed {self.game.rent.get_rent_amount()} coins"
                    return {"state": state}

            # Generate choices
            self.pending_choices = self.game.generate_symbol_choices()
            self.waiting_for_choice = True

            return {"state": get_game_state(self.game, self.pending_choices)}

        elif action == "choose":
            if not self.waiting_for_choice:
                return {"error": "No pending choice", "state": get_game_state(self.game)}

            if len(parts) < 2:
                return {
                    "error": "Usage: choose <1|2|3|s>",
                    "state": get_game_state(self.game, self.pending_choices),
                }

            choice = parts[1]
            if choice == "s" or choice == "skip":
                self.game.logger.log_action("SYMBOL_CHOICE: skipped")
                # Trigger skip item effects
                skip_coins = self.game.items.on_skip()
                if skip_coins > 0:
                    self.game.coins += skip_coins
                    self.game.logger.log_action(f"ITEM_EFFECT: +{skip_coins} coins from skip")
            elif choice in ("1", "2", "3"):
                idx = int(choice) - 1
                if self.pending_choices:
                    symbol = self.pending_choices[idx]
                    _ = self.game.add_symbol_to_machine(symbol)
                    self.game.logger.log_action(f"SYMBOL_CHOICE: added {symbol.name}")
            else:
                return {
                    "error": "Invalid choice. Use 1, 2, 3, or s",
                    "state": get_game_state(self.game, self.pending_choices),
                }

            self.pending_choices = None
            self.waiting_for_choice = False
            return {"state": get_game_state(self.game)}

        elif action == "reroll":
            if not self.waiting_for_choice:
                return {"error": "No pending choice to reroll", "state": get_game_state(self.game)}
            if self.game.reroll_tokens <= 0:
                return {
                    "error": "No reroll tokens",
                    "state": get_game_state(self.game, self.pending_choices),
                }

            self.game.reroll_tokens -= 1
            self.pending_choices = self.game.generate_symbol_choices()
            self.game.logger.log_action("REROLL: used reroll token")
            return {"state": get_game_state(self.game, self.pending_choices)}

        elif action == "remove":
            if self.game.removal_tokens <= 0:
                return {
                    "error": "No removal tokens",
                    "state": get_game_state(self.game, self.pending_choices),
                }
            if len(parts) < 2:
                return {
                    "error": "Usage: remove <symbol_name>",
                    "state": get_game_state(self.game, self.pending_choices),
                }

            from lbal.symbols import Empty

            # Find symbol by name (case-insensitive, join multiple words)
            target_name = " ".join(parts[1:]).lower()

            # Search for matching symbol
            for row in range(4):
                for col in range(5):
                    symbol = self.game.machine.grid[row][col]
                    if not isinstance(symbol, Empty) and symbol.name.lower() == target_name:
                        self.game.machine.grid[row][col] = Empty()
                        self.game.removal_tokens -= 1
                        self.game.logger.log_action(
                            f"REMOVE: removed {symbol.name} at ({row},{col})"
                        )
                        return {"state": get_game_state(self.game, self.pending_choices)}

            return {
                "error": f"Symbol '{target_name}' not found on board",
                "state": get_game_state(self.game, self.pending_choices),
            }

        elif action == "state":
            return {"state": get_game_state(self.game, self.pending_choices)}

        elif action == "item":
            if len(parts) == 1:
                # Return items list
                items_info = [
                    {"name": item.name, "description": item.description, "enabled": item.enabled}
                    for item in self.game.items.items
                ]
                return {
                    "items": items_info,
                    "state": get_game_state(self.game, self.pending_choices),
                }

            subcmd = parts[1]
            if subcmd == "enable":
                if len(parts) < 3:
                    return {
                        "error": "Usage: item enable <item_name>",
                        "state": get_game_state(self.game, self.pending_choices),
                    }
                item_name = " ".join(parts[2:])
                if self.game.items.enable_item(item_name):
                    self.game.logger.log_action(f"ITEM_ENABLE: {item_name}")
                    return {"state": get_game_state(self.game, self.pending_choices)}
                return {
                    "error": f"Item '{item_name}' not found",
                    "state": get_game_state(self.game, self.pending_choices),
                }

            elif subcmd == "disable":
                if len(parts) < 3:
                    return {
                        "error": "Usage: item disable <item_name>",
                        "state": get_game_state(self.game, self.pending_choices),
                    }
                item_name = " ".join(parts[2:])
                if self.game.items.disable_item(item_name):
                    self.game.logger.log_action(f"ITEM_DISABLE: {item_name}")
                    return {"state": get_game_state(self.game, self.pending_choices)}
                return {
                    "error": f"Item '{item_name}' not found",
                    "state": get_game_state(self.game, self.pending_choices),
                }

            else:
                return {
                    "error": "Usage: item [enable|disable] <item_name>",
                    "state": get_game_state(self.game, self.pending_choices),
                }

        elif action == "quit":
            return {"quit": True, "state": get_game_state(self.game)}

        elif action == "debug":
            if not self.debug_mode:
                return {
                    "error": "Debug mode not enabled. Start server with --debug flag.",
                    "state": get_game_state(self.game, self.pending_choices),
                }

            if len(parts) < 2:
                return {
                    "error": "Usage: debug <spawn|remove|setcoins|additem> [args]",
                    "state": get_game_state(self.game, self.pending_choices),
                }

            subcmd = parts[1]

            if subcmd == "spawn":
                if len(parts) < 3:
                    return {
                        "error": "Usage: debug spawn <symbol_name>",
                        "state": get_game_state(self.game, self.pending_choices),
                    }
                symbol_name = " ".join(parts[2:]).lower()
                # Find symbol class by name from all symbols
                from lbal.symbols import ALL_SYMBOLS

                for symbol_class in ALL_SYMBOLS:
                    if symbol_class().name.lower() == symbol_name:
                        _ = self.game.machine.add_symbol(symbol_class())
                        self.game.logger.log_action(f"DEBUG_SPAWN: {symbol_name}")
                        return {"state": get_game_state(self.game, self.pending_choices)}
                return {
                    "error": f"Unknown symbol: {symbol_name}",
                    "state": get_game_state(self.game, self.pending_choices),
                }

            elif subcmd == "remove":
                if len(parts) < 3:
                    return {
                        "error": "Usage: debug remove <symbol_name>",
                        "state": get_game_state(self.game, self.pending_choices),
                    }
                from lbal.symbols import Empty

                target_name = " ".join(parts[2:]).lower()
                for row in range(4):
                    for col in range(5):
                        symbol = self.game.machine.grid[row][col]
                        if not isinstance(symbol, Empty) and symbol.name.lower() == target_name:
                            self.game.machine.grid[row][col] = Empty()
                            self.game.logger.log_action(f"DEBUG_REMOVE: {symbol.name}")
                            return {"state": get_game_state(self.game, self.pending_choices)}
                return {
                    "error": f"Symbol '{target_name}' not found",
                    "state": get_game_state(self.game, self.pending_choices),
                }

            elif subcmd == "setcoins":
                if len(parts) < 3:
                    return {
                        "error": "Usage: debug setcoins <amount>",
                        "state": get_game_state(self.game, self.pending_choices),
                    }
                try:
                    amount = int(parts[2])
                    self.game.coins = amount
                    self.game.logger.log_action(f"DEBUG_SETCOINS: {amount}")
                    return {"state": get_game_state(self.game, self.pending_choices)}
                except ValueError:
                    return {
                        "error": "Invalid amount",
                        "state": get_game_state(self.game, self.pending_choices),
                    }

            elif subcmd == "additem":
                if len(parts) < 3:
                    return {
                        "error": "Usage: debug additem <item_name>",
                        "state": get_game_state(self.game, self.pending_choices),
                    }
                from lbal.items import ALL_ITEMS

                item_name = " ".join(parts[2:]).lower()
                for item_class in ALL_ITEMS:
                    if item_class().name.lower() == item_name:
                        self.game.items.add_item(item_class())
                        self.game.logger.log_action(f"DEBUG_ADDITEM: {item_name}")
                        return {"state": get_game_state(self.game, self.pending_choices)}
                return {
                    "error": f"Unknown item: {item_name}",
                    "state": get_game_state(self.game, self.pending_choices),
                }

            else:
                return {
                    "error": f"Unknown debug subcommand: {subcmd}",
                    "state": get_game_state(self.game, self.pending_choices),
                }

        else:
            return {
                "error": f"Unknown command: {action}",
                "state": get_game_state(self.game, self.pending_choices),
            }


def run_server(seed: int | None = None, new_log: bool = False, debug_mode: bool = False) -> None:
    """Run the game server."""
    server = GameServer(seed=seed, new_log=new_log, debug_mode=debug_mode)

    # Remove old socket file if exists
    if SOCKET_PATH.exists():
        SOCKET_PATH.unlink()

    sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    sock.bind(str(SOCKET_PATH))
    sock.listen(1)

    print(f"Game server started. Socket: {SOCKET_PATH}", file=sys.stderr)
    print(json.dumps(get_game_state(server.game)))
    sys.stdout.flush()

    try:
        while True:
            conn, _ = sock.accept()
            try:
                data = conn.recv(4096).decode("utf-8")
                if not data:
                    continue

                response = server.handle_command(data)
                conn.sendall(json.dumps(response).encode("utf-8"))

                if response.get("quit"):
                    break
                if response.get("state", {}).get("game_over"):
                    break
                if response.get("state", {}).get("game_won"):
                    break
            finally:
                conn.close()
    finally:
        server.game.logger.close()
        sock.close()
        if SOCKET_PATH.exists():
            SOCKET_PATH.unlink()


def send_command(cmd: str) -> dict:
    """Send a command to the running server."""
    if not SOCKET_PATH.exists():
        return {"error": "Server not running. Start with: lbal start"}

    sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        sock.connect(str(SOCKET_PATH))
        sock.sendall(cmd.encode("utf-8"))
        response = sock.recv(65536).decode("utf-8")
        return json.loads(response)
    finally:
        sock.close()
