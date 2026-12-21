from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """A false king: a Baratheon by name, a Lannister by blood."""

    def __init__(self, first_name: str, is_alive: bool = True,
                 eyes: str = "brown", hairs: str = "dark"):
        """Create a King, alive by default."""
        super().__init__(first_name=first_name, is_alive=is_alive,
                         eyes=eyes, hairs=hairs)

    def get_eyes(self) -> str:
        """Return the eye color of the King."""
        return self.eyes

    def get_hairs(self) -> str:
        """Return the hair color of the King."""
        return self.hairs

    def set_eyes(self, eyes: str):
        """Set the eye color of the King."""
        self.eyes = eyes

    def set_hairs(self, hairs: str):
        """Set the hair color of the King."""
        self.hairs = hairs
