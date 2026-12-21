# class BankAccount:
#     interest_rate = 0.02


#     def __init__(self, owner : str , balance : float = 0.0):
#         """ Create an accoutn for owner with an optional balance."""
#         self.owner = owner 
#         self._balance = balance

#     def apply_interest(self) -> None:
#         """Instance method: needs THIS account's balance"""
#         self._balance += self._balance * self.interest_rate 

#     @classmethod
#     def from_csv_line(cls , line : str) -> "BankAccount":
#         """Class method: an alternative consructor, 'Ana,250' -> account"""
#         owner  , balance = line.split(",")

#         return cls(owner, float(balance)) # cls, NOT BankAccount ( why? see below)

#     @staticmethod
#     def is_vaild_owner(name: str) -> bool:
#         """Static method: needs neither self nor cls."""
#         return bool(name) and name.replace(" " , "").isalpha()

#     def __repr__(self):
#         """Developer view."""
#         return f"BankAccount(owner={self.owner!r}, balance={self._balance!r})"

#     def __str__(self):
#         """User view."""
#         return f"{self.owner}: {self._balance:.2f} DH"

# acc = BankAccount.from_csv_line("Ana,250")
# print(BankAccount.is_vaild_owner("Ana"))

# print(acc.__dict__)

# print(repr(acc))
# print(acc)



# class Inventory:
#     """A stock of items, each with its own quantity."""

#     def __init__(self):
#         """Create an empty inventory with a total quantity of 0."""
#         self.items = {}
#         self.total = 0

#     def add(  self, name, qty):
#         """Add qty units of name, keeping the total in sync."""
#         self.items[name] = self.items.get(name , 0) +  qty
#         self.total += qty

#     def __str__(self):
#         """Return the items and their quantities as a string."""
#         return f"{self.items}"

#     @classmethod
#     def from_list( cls ,pairs):
#         """Build an inventory (or subclass) from (name, qty) pairs."""
#         inv = cls()
#         for name, qty in pairs:
#             inv.add(name, qty)
#         return inv

# inv = Inventory()
# inv.add("pen", 3)

# print(inv)

# class Trace : 


#     def __new__(cls, *args):

#         """Allocate the object."""
#         print("1. __new__ : creating")
#         return super().__new__(cls)

#     def __init__(self , name):
#         """Initialize the object."""
#         print("2. __init__: initializing")
#         self.name = name


# t = Trace("x")



# class Items:
#     def __init__(self, name, tags: list = None):
#         self.name = name
#         self.tags = tags if tags is not None else []

# a = Items("a")
# a.tags.append("tag1")

# b = Items("b")
# print(a.tags)
# print(b.tags)


# class Account : 
#     """Base account. """

#     def __init__(self, owner : str):
#         """set the owner"""
#         self.owner = owner


# class SavingsAccount(Account):
#     """Account that earns interest."""

#     def __init__(self,  owner : str , interest_rate : float = 0.02):
#         """set the owner and interest rate"""
#         super().__init__(owner)
#         self.interest_rate = interest_rate

# class Resource :

#     def __init__(self, name):
#         self.name = name 

#     def __del__(self):
#         print(f"{self.name} destroyed")


# a = Resource("A")
# b = a 
# del a 
# b = None

# with open("file.txt") as f :
#     data = f.read()
#     print(data)


# class A:
#     def __new__(cls , *args):
#         print("new" , args)
#         return super().__new__(cls)

#     def __init__(self  , x):
#         print("init" , x)
#         self.x  = x

# a = A(5)

# print(a.x)



# import time

# class Timer:
#     """Measurehow long a with-block takes"""

#     def __init__(self , label : str):
#         """store the label to the display"""
        
#         self.label = label


#     def __enter__(self):
#         self.start = time.perf_counter()
#         return self

#     def __exit__(self, exc_type, exc , tb):
#         """stop the clock and print the duration , even on error"""
#         elapsed = time.perf_counter() - self.start
#         print(f"{self.label} took {elapsed:.2f}s")
#         return False

# def main():
#     with Timer("loading"):
#         sum(range(10_000_000))
#     try:
#         with Timer("crash"):
#             raise ValueError("boom")
#     except ValueError as e :
#         print("caught:" ,e)


# if __name__ == "__main__":
#     try:
#         main()
#     except ValueError as e :
#         print("ValueError: {e}")


# class BankAccount : 
#     """An account with shared limits and a per-account balance."""


#     MAX_WITHDRAWAL = 5000
#     _next_number = 1

#     def __init__(self , owner :str):
#         """Give each account its own number and balance."""
#         self.owner = owner
#         self.balance = 0.0
#         self.number = BankAccount._next_number
#         BankAccount._next_number +1

#     def withdraw(self , amount : float) -> None:
#         """Withdraw within the shared limit."""
#         if amount > self.MAX_WITHDRAWAL:
#             raise ValueError("above the limit")
#         self.balance -= amount


# from abc import ABC , abstractmethod

# class Shape(ABC):
#     """A shape: can't be created directly."""

#     @abstractmethod
#     def area(self):
#         """Every subclass MUST implement this."""
#         pass



# class M(Shape):
#     def __init__(self, name : str):
#         self.name = name

# a = M("mohamed")

# print(a.area())
