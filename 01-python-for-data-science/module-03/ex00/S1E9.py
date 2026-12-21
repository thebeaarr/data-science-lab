from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base for every character: a first name and a life state."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Create a character, alive by default."""
        self.first_name = first_name
        self.is_alive = is_alive

    @abstractmethod
    def die(self):
        """Kill the character; each subclass must implement it."""
        pass


class Stark(Character):
    """A character of the Stark family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Create a Stark, alive by default."""
        super().__init__(first_name=first_name, is_alive=is_alive)

    def die(self):
        """Set is_alive from True to False."""
        self.is_alive = False
