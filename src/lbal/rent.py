"""Rent tracking and schedule for Floor 1."""

# Floor 1 rent schedule: (rent_amount, spins_for_this_payment)
RENT_SCHEDULE = [
    (25, 5),  # Payment 1
    (50, 5),  # Payment 2
    (100, 5),  # Payment 3
    (150, 6),  # Payment 4
    (200, 6),  # Payment 5
    (300, 7),  # Payment 6
    (400, 7),  # Payment 7
    (450, 8),  # Payment 8
    (500, 8),  # Payment 9
    (600, 9),  # Payment 10
    (650, 10),  # Payment 11
    (777, 10),  # Payment 12 (final)
]

TOTAL_PAYMENTS = len(RENT_SCHEDULE)


class RentTracker:
    """Tracks rent payments and spins remaining."""

    def __init__(self) -> None:
        self.current_payment = 1
        self.spins_remaining = RENT_SCHEDULE[0][1]

    def get_rent_amount(self) -> int:
        """Return coins needed for current rent payment."""
        if self.current_payment > TOTAL_PAYMENTS:
            return 0
        return RENT_SCHEDULE[self.current_payment - 1][0]

    def use_spin(self) -> None:
        """Decrement spins remaining."""
        self.spins_remaining -= 1

    def is_rent_due(self) -> bool:
        """Check if all spins for this payment are used."""
        return self.spins_remaining <= 0

    def advance(self) -> None:
        """Move to next rent payment, reset spins."""
        self.current_payment += 1
        if self.current_payment <= TOTAL_PAYMENTS:
            self.spins_remaining = RENT_SCHEDULE[self.current_payment - 1][1]

    def is_game_won(self) -> bool:
        """Check if all rent payments are complete."""
        return self.current_payment > TOTAL_PAYMENTS
