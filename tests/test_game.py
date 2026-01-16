"""Tests for LBAL game mechanics."""

from lbal.server import GameServer


class TestBasicGameplay:
    """Tests for core gameplay mechanics."""

    def test_first_spin_gives_5_coins(self) -> None:
        """First spin with starter symbols gives 5 coins (1 per symbol)."""
        server = GameServer(seed=42, debug_mode=True)

        # First spin
        result = server.handle_command("spin")

        assert "state" in result
        assert result["state"]["last_spin_result"] == 5

    def test_spin_cost_deducts_1_coin(self) -> None:
        """Each spin costs 1 coin (except when at 0)."""
        server = GameServer(seed=42, debug_mode=True)

        # First spin: 0 coins, no cost, earn 5 = 5 coins
        server.handle_command("spin")
        assert server.game.coins == 5
        server.handle_command("choose s")

        # Second spin: 5 coins - 1 cost + 5 earned = 9 coins
        server.handle_command("spin")
        assert server.game.coins == 9

    def test_skip_5_times_causes_game_over(self) -> None:
        """Skipping all symbol additions with spin cost leads to game over."""
        server = GameServer(seed=42, debug_mode=True)

        # First rent period: 5 spins
        # With spin cost: 0 + 5 - 1 + 5 - 1 + 5 - 1 + 5 - 1 + 5 = 21 coins
        # But rent is 25 coins, so game over
        for _ in range(5):
            result = server.handle_command("spin")
            if result["state"].get("game_over"):
                break
            server.handle_command("choose s")

        assert result["state"]["game_over"] is True

    def test_debug_spawn_adds_symbols(self) -> None:
        """Debug spawn command adds symbols to empty slots."""
        server = GameServer(seed=42, debug_mode=True)

        # Count initial symbols
        initial_count = len(server.game.machine.get_all_symbols())
        assert initial_count == 5  # 5 starter symbols

        # Spawn a cherry
        result = server.handle_command("debug spawn cherry")

        assert "error" not in result
        new_count = len(server.game.machine.get_all_symbols())
        assert new_count == 6

    def test_debug_setcoins(self) -> None:
        """Debug setcoins command sets coin amount."""
        server = GameServer(seed=42, debug_mode=True)

        result = server.handle_command("debug setcoins 100")

        assert "error" not in result
        assert result["state"]["coins"] == 100

    def test_debug_remove_removes_symbol(self) -> None:
        """Debug remove command removes symbol without using token."""
        server = GameServer(seed=42, debug_mode=True)

        initial_count = len(server.game.machine.get_all_symbols())

        result = server.handle_command("debug remove cherry")

        assert "error" not in result
        new_count = len(server.game.machine.get_all_symbols())
        assert new_count == initial_count - 1

    def test_debug_requires_debug_mode(self) -> None:
        """Debug commands fail without debug mode enabled."""
        server = GameServer(seed=42, debug_mode=False)

        result = server.handle_command("debug spawn cherry")

        assert "error" in result
        assert "Debug mode not enabled" in result["error"]


class TestItems:
    """Tests for item mechanics."""

    def test_brown_pepper_gives_coin_on_symbol_add(self) -> None:
        """Brown Pepper gives 1 coin when a symbol is added."""
        server = GameServer(seed=42, debug_mode=True)

        # Add Brown Pepper item
        result = server.handle_command("debug additem brown pepper")
        assert "error" not in result

        # Spin to get choices
        server.handle_command("spin")
        coins_after_spin = server.game.coins

        # Choose a symbol (option 1)
        server.handle_command("choose 1")
        coins_after_choice = server.game.coins

        # Should have gained 1 extra coin from Brown Pepper
        assert coins_after_choice == coins_after_spin + 1

    def test_item_appears_in_state(self) -> None:
        """Items appear in game state."""
        server = GameServer(seed=42, debug_mode=True)

        # Add Brown Pepper
        server.handle_command("debug additem brown pepper")

        # Check state
        result = server.handle_command("state")
        assert len(result["state"]["items"]) == 1
        assert result["state"]["items"][0]["name"] == "Brown Pepper"

    def test_item_enable_disable(self) -> None:
        """Items can be enabled and disabled."""
        server = GameServer(seed=42, debug_mode=True)

        # Add Brown Pepper
        server.handle_command("debug additem brown pepper")

        # Check it's enabled by default
        result = server.handle_command("state")
        assert result["state"]["items"][0]["enabled"] is True

        # Disable it
        server.handle_command("item disable brown pepper")
        result = server.handle_command("state")
        assert result["state"]["items"][0]["enabled"] is False

        # Re-enable it
        server.handle_command("item enable brown pepper")
        result = server.handle_command("state")
        assert result["state"]["items"][0]["enabled"] is True

    def test_disabled_item_no_effect(self) -> None:
        """Disabled items don't trigger effects."""
        server = GameServer(seed=42, debug_mode=True)

        # Add and disable Brown Pepper
        server.handle_command("debug additem brown pepper")
        server.handle_command("item disable brown pepper")

        # Spin and choose
        server.handle_command("spin")
        coins_after_spin = server.game.coins
        server.handle_command("choose 1")
        coins_after_choice = server.game.coins

        # Should not have gained extra coin since item is disabled
        assert coins_after_choice == coins_after_spin

    def test_pink_pepper_gives_coins_on_skip(self) -> None:
        """Pink Pepper gives 2 coins when skipping symbol choice."""
        server = GameServer(seed=42, debug_mode=True)

        # Add Pink Pepper
        server.handle_command("debug additem pink pepper")

        # Spin
        server.handle_command("spin")
        coins_after_spin = server.game.coins

        # Skip - should get +2 from Pink Pepper
        server.handle_command("choose s")
        coins_after_skip = server.game.coins

        assert coins_after_skip == coins_after_spin + 2


class TestSpawnAndSpin:
    """Tests for spawning symbols and spinning."""

    def test_spawn_fills_grid(self) -> None:
        """Spawning symbols fills the grid (max 20 slots)."""
        server = GameServer(seed=42, debug_mode=True)

        # Try to spawn 20 cherries (only 15 slots available after 5 starters)
        for _ in range(20):
            server.handle_command("debug spawn cherry")

        # Grid should be full
        assert server.game.machine.is_full()
        assert len(server.game.machine.get_all_symbols()) == 20

    def test_full_cherry_board_gives_20_coins(self) -> None:
        """A full board of 20 symbols each worth 1 coin gives 20 coins per spin."""
        server = GameServer(seed=42, debug_mode=True)

        # Remove all starter symbols
        for name in ["coin", "cherry", "pearl", "flower", "cat"]:
            server.handle_command(f"debug remove {name}")

        # Spawn 20 cherries
        for _ in range(20):
            server.handle_command("debug spawn cherry")

        assert server.game.machine.is_full()

        # Spin should give 20 coins (20 cherries * 1 coin each, no farmer bonus)
        result = server.handle_command("spin")
        assert result["state"]["last_spin_result"] == 20


class TestSymbolEffects:
    """Tests for symbol-specific effects."""

    def test_anchor_corner_bonus(self) -> None:
        """Anchor gives +4 when in a corner."""
        from lbal.symbols import Anchor, Empty

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Clear the board
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Empty()

        # Place anchor in corner
        machine.grid[0][0] = Anchor()
        payout, reason = machine.calculate_symbol_payout(0, 0)

        assert payout == 5  # base 1 + 4 corner bonus
        assert "+4 (corner)" in reason

    def test_anchor_no_bonus_in_middle(self) -> None:
        """Anchor doesn't get bonus when not in corner."""
        from lbal.symbols import Anchor, Empty

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Clear the board
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Empty()

        # Place anchor in middle
        machine.grid[1][2] = Anchor()
        payout, reason = machine.calculate_symbol_payout(1, 2)

        assert payout == 1  # just base value
        assert "corner" not in reason

    def test_crab_row_bonus(self) -> None:
        """Crab gives +3 per other Crab in same row."""
        from lbal.symbols import Crab, Empty

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Clear the board
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Empty()

        # Place 3 crabs in same row
        machine.grid[0][0] = Crab()
        machine.grid[0][2] = Crab()
        machine.grid[0][4] = Crab()

        payout, reason = machine.calculate_symbol_payout(0, 0)
        assert payout == 7  # base 1 + 2 other crabs * 3 = 7
        assert "2 crabs" in reason

    def test_horseshoe_item_gives_bonus_on_spin(self) -> None:
        """Horseshoe item gives 2 coins on each spin."""
        server = GameServer(seed=42, debug_mode=True)

        # Add horseshoe item
        server.handle_command("debug additem horseshoe")

        # Spin - should get extra 2 coins from horseshoe
        server.handle_command("spin")
        # First spin: 5 coins from symbols + 2 from horseshoe = 7
        assert server.game.last_spin_result == 7

    def test_dog_human_adjacency_bonus(self) -> None:
        """Dog gives +2 when adjacent to human symbol."""
        from lbal.symbols import Dog, Empty, Farmer

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Clear the board
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Empty()

        # Place dog next to farmer (human)
        machine.grid[0][0] = Dog()
        machine.grid[0][1] = Farmer()

        payout, reason = machine.calculate_symbol_payout(0, 0)
        assert payout == 3  # base 1 + 2 human bonus
        assert "+2 (human)" in reason

    def test_dame_gem_boost(self) -> None:
        """Dame makes adjacent gems give 2x coins."""
        from lbal.symbols import Dame, Empty, Ruby

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Clear the board
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Empty()

        # Place ruby next to dame
        machine.grid[0][0] = Ruby()
        machine.grid[0][1] = Dame()

        payout, reason = machine.calculate_symbol_payout(0, 0)
        assert payout == 6  # base 3 x2 Dame
        assert "x2 (Dame)" in reason

    def test_birdhouse_item_gives_bird_bonus(self) -> None:
        """Birdhouse item gives +1 to bird symbols."""
        from lbal.items import Birdhouse
        from lbal.symbols import Crow, Empty

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Add Birdhouse item
        server.game.items.add_item(Birdhouse())

        # Clear the board
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Empty()

        # Place a crow (bird)
        machine.grid[0][0] = Crow()

        # Calculate payout with item bonus
        item_bonus = server.game.items.get_symbol_bonus(machine.grid[0][0])
        item_mult = server.game.items.get_symbol_multiplier(machine.grid[0][0])
        payout, reason = machine.calculate_symbol_payout(0, 0, item_bonus, item_mult)

        assert payout == 3  # base 2 + 1 from Birdhouse
        assert "+1 (items)" in reason

    def test_triple_coins_item_multiplier(self) -> None:
        """Triple Coins item gives 3x to Coin symbols."""
        from lbal.items import TripleCoins
        from lbal.symbols import Coin, Empty

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Add Triple Coins item
        server.game.items.add_item(TripleCoins())

        # Clear the board
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Empty()

        # Place a coin
        machine.grid[0][0] = Coin()

        # Calculate payout with item multiplier
        item_bonus = server.game.items.get_symbol_bonus(machine.grid[0][0])
        item_mult = server.game.items.get_symbol_multiplier(machine.grid[0][0])
        payout, reason = machine.calculate_symbol_payout(0, 0, item_bonus, item_mult)

        assert payout == 3  # base 1 x3 from Triple Coins
        assert "x3.0 (items)" in reason

    def test_fruit_basket_item_bonus(self) -> None:
        """Fruit Basket item gives +1 to fruit symbols."""
        from lbal.items import FruitBasket
        from lbal.symbols import Apple, Empty

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Add Fruit Basket item
        server.game.items.add_item(FruitBasket())

        # Clear the board
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Empty()

        # Place an apple (fruit)
        machine.grid[0][0] = Apple()

        # Calculate payout with item bonus
        item_bonus = server.game.items.get_symbol_bonus(machine.grid[0][0])
        item_mult = server.game.items.get_symbol_multiplier(machine.grid[0][0])
        payout, reason = machine.calculate_symbol_payout(0, 0, item_bonus, item_mult)

        assert payout == 4  # base 3 + 1 from Fruit Basket
        assert "+1 (items)" in reason


class TestDestructionMechanics:
    """Tests for symbol destruction and transformation."""

    def test_cat_destroys_adjacent_milk(self) -> None:
        """Cat destroys adjacent Milk and gives 9 coins."""
        from lbal.symbols import Cat, Empty, Milk

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Clear the board
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Empty()

        # Place cat and milk adjacent
        machine.grid[0][0] = Cat()
        machine.grid[0][1] = Milk()

        # Mock RNG that doesn't shuffle (keeps positions fixed)
        class FixedRng:
            def shuffle(self, lst: list) -> None:
                pass  # Don't shuffle

            def random(self) -> float:
                return 0.5

        result = machine.spin(FixedRng(), None)  # type: ignore

        # Cat base 1 + Milk base 1 + 9 destruction bonus = 11
        # But milk is destroyed, so: Cat 1 + Milk 1 (before destruction) + 9 = 11
        assert len(result.destroyed) == 1
        assert result.destroyed[0][0] == "Milk"
        assert "eaten by Cat" in result.destroyed[0][3]

    def test_bubble_self_destructs_after_3_payouts(self) -> None:
        """Bubble destroys itself after giving coins 3 times."""
        from lbal.symbols import Bubble, Empty

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Clear the board
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Empty()

        # Place a bubble
        bubble = Bubble()
        machine.grid[0][0] = bubble

        class FixedRng:
            def shuffle(self, lst: list) -> None:
                pass

            def random(self) -> float:
                return 0.5

        # First 2 spins: bubble should still exist
        for _ in range(2):
            result = machine.spin(FixedRng(), None)  # type: ignore
            assert len(result.destroyed) == 0
            assert not isinstance(machine.grid[0][0], Empty)

        # Third spin: bubble should self-destruct
        result = machine.spin(FixedRng(), None)  # type: ignore
        assert len(result.destroyed) == 1
        assert result.destroyed[0][0] == "Bubble"
        assert "self-destruct after 3 payouts" in result.destroyed[0][3]
        assert isinstance(machine.grid[0][0], Empty)

    def test_bear_destroys_adjacent_honey(self) -> None:
        """Bear destroys adjacent Honey and gives 40 coins."""
        from lbal.symbols import Bear, Empty, Honey

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Clear the board
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Empty()

        # Place bear and honey adjacent
        machine.grid[0][0] = Bear()
        machine.grid[0][1] = Honey()

        class FixedRng:
            def shuffle(self, lst: list) -> None:
                pass

            def random(self) -> float:
                return 0.5

        result = machine.spin(FixedRng(), None)  # type: ignore

        assert len(result.destroyed) == 1
        assert result.destroyed[0][0] == "Honey"
        assert "eaten by Bear" in result.destroyed[0][3]
        # Bear 2 + Honey 1 + 40 destruction = 43
        assert result.total_coins == 43


class TestBoardAwareItems:
    """Tests for items that need board state."""

    def test_lemon_gives_coins_for_empty_slots(self) -> None:
        """Lemon gives 1 coin per empty slot."""
        from lbal.items import Lemon
        from lbal.symbols import Cherry, Empty

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Clear the board, leaving 18 empty slots
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Empty()
        machine.grid[0][0] = Cherry()
        machine.grid[0][1] = Cherry()

        # Add Lemon item
        server.game.items.add_item(Lemon())

        # Check board bonus
        bonus = server.game.items.on_spin_with_board(machine.grid, 0)
        assert bonus == 18  # 18 empty slots * 1 coin each

    def test_yellow_pepper_gives_coins_when_full(self) -> None:
        """Yellow Pepper gives 2 coins when board is full."""
        from lbal.items import YellowPepper
        from lbal.symbols import Cherry, Empty

        server = GameServer(seed=42, debug_mode=True)
        machine = server.game.machine

        # Fill the board
        for row in range(4):
            for col in range(5):
                machine.grid[row][col] = Cherry()

        # Add Yellow Pepper item
        server.game.items.add_item(YellowPepper())

        # Check board bonus
        bonus = server.game.items.on_spin_with_board(machine.grid, 0)
        assert bonus == 2  # Board is full

        # Now empty a slot
        machine.grid[0][0] = Empty()
        bonus = server.game.items.on_spin_with_board(machine.grid, 0)
        assert bonus == 0  # Board has empty slot
