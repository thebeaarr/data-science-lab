from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(self, first_name: str, is_alive: bool = True,
                 eyes: str = "brown", hairs: str = "dark"):
        """Create a Baratheon, alive by default."""
        super().__init__(first_name=first_name, is_alive=is_alive)
        self.family_name = "Baratheon"
        self.eyes = eyes
        self.hairs = hairs

    def __repr__(self):
        """Return the family traits as 'Vector: (family, eyes, hairs)'."""
        t = (self.family_name, self.eyes, self.hairs)
        return f"Vector: {t}"

    def __str__(self):
        """Return a readable sentence about the character's state."""
        return f"{self.first_name} is {'alive' if self.is_alive else 'dead'}."

    def die(self):
        """Set is_alive from True to False."""
        self.is_alive = False


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(self, first_name: str, is_alive: bool = True,
                 eyes: str = "blue", hairs: str = "light"):
        """Create a Lannister, alive by default."""
        super().__init__(first_name=first_name, is_alive=is_alive)
        self.family_name = "Lannister"
        self.eyes = eyes
        self.hairs = hairs

    def die(self):
        """Set is_alive from True to False."""
        self.is_alive = False

    def __repr__(self):
        """Return the family traits as 'Vector: (family, eyes, hairs)'."""
        t = (self.family_name, self.eyes, self.hairs)
        return f"Vector: {t}"

    def __str__(self):
        """Return a readable sentence about the character's state."""
        return f"{self.first_name} is {'alive' if self.is_alive else 'dead'}."

    @classmethod
    def create_lannister(cls, first_name: str,
                         is_alive: bool = True) -> "Lannister":
        """Create a Lannister (or subclass) in one call."""
        return cls(first_name=first_name, is_alive=is_alive)
