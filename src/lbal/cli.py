"""Command-line interface for Luck Be A Litmus."""

import json
import sys

from lbal.game import Game
from lbal.server import run_server, send_command


def main() -> None:
    """Entry point for the game."""
    args = sys.argv[1:]

    if not args:
        # Interactive mode with no args
        game = Game()
        game.run()
        return

    command = args[0]

    # Server mode commands
    if command == "start":
        seed = None
        new_log = False
        debug_mode = False
        for arg in args[1:]:
            if arg == "-d":
                new_log = True
            elif arg == "--debug":
                debug_mode = True
            else:
                try:
                    seed = int(arg)
                except ValueError:
                    pass
        run_server(seed=seed, new_log=new_log, debug_mode=debug_mode)
        return

    if command == "spin":
        result = send_command("spin")
        print(json.dumps(result, indent=2))
        return

    if command == "choose":
        if len(args) < 2:
            print('{"error": "Usage: lbal choose <1|2|3|s>"}')
            return
        result = send_command(f"choose {args[1]}")
        print(json.dumps(result, indent=2))
        return

    if command == "state":
        result = send_command("state")
        print(json.dumps(result, indent=2))
        return

    if command == "reroll":
        result = send_command("reroll")
        print(json.dumps(result, indent=2))
        return

    if command == "remove":
        if len(args) < 2:
            print('{"error": "Usage: lbal remove <symbol_name>"}')
            return
        symbol_name = " ".join(args[1:])
        result = send_command(f"remove {symbol_name}")
        print(json.dumps(result, indent=2))
        return

    if command == "quit":
        result = send_command("quit")
        print(json.dumps(result, indent=2))
        return

    if command == "item":
        if len(args) == 1:
            result = send_command("item")
        elif args[1] == "enable" and len(args) >= 3:
            item_name = " ".join(args[2:])
            result = send_command(f"item enable {item_name}")
        elif args[1] == "disable" and len(args) >= 3:
            item_name = " ".join(args[2:])
            result = send_command(f"item disable {item_name}")
        else:
            print('{"error": "Usage: lbal item [enable|disable] <item_name>"}')
            return
        print(json.dumps(result, indent=2))
        return

    if command == "debug":
        if len(args) < 2:
            print('{"error": "Usage: lbal debug <spawn|remove|setcoins|additem> [args]"}')
            return
        subcmd = args[1]
        if subcmd == "spawn":
            if len(args) < 3:
                print('{"error": "Usage: lbal debug spawn <symbol_name>"}')
                return
            symbol_name = " ".join(args[2:])
            result = send_command(f"debug spawn {symbol_name}")
        elif subcmd == "remove":
            if len(args) < 3:
                print('{"error": "Usage: lbal debug remove <symbol_name>"}')
                return
            symbol_name = " ".join(args[2:])
            result = send_command(f"debug remove {symbol_name}")
        elif subcmd == "setcoins":
            if len(args) < 3:
                print('{"error": "Usage: lbal debug setcoins <amount>"}')
                return
            result = send_command(f"debug setcoins {args[2]}")
        elif subcmd == "additem":
            if len(args) < 3:
                print('{"error": "Usage: lbal debug additem <item_name>"}')
                return
            item_name = " ".join(args[2:])
            result = send_command(f"debug additem {item_name}")
        else:
            print(f'{{"error": "Unknown debug subcommand: {subcmd}"}}')
            return
        print(json.dumps(result, indent=2))
        return

    # Interactive mode with seed and/or -d flag
    seed = None
    new_log = False
    for arg in args:
        if arg == "-d":
            new_log = True
        else:
            try:
                seed = int(arg)
            except ValueError:
                pass

    game = Game(seed=seed, new_log=new_log)
    game.run()


if __name__ == "__main__":
    main()
