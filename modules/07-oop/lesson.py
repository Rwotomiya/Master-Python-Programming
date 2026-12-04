"""Module 07 lesson: classes, methods, self, __str__, inheritance.

Run with:  python lesson.py
"""


# ---------------------------------------------------------------------------
# 1. The smallest useful class
# ---------------------------------------------------------------------------

class Student:
    """A student with a name and a score.

    'self' is the instance being worked on. Python passes it automatically:
    Student("Amina", 87) calls __init__(new_instance, "Amina", 87).
    """

    def __init__(self, name: str, score: int) -> None:
        self.name = name        # attributes hang off self
        self.score = score

    def passed(self, pass_mark: int = 50) -> bool:
        """True if the score reaches the pass mark."""
        return self.score >= pass_mark

    def __str__(self) -> str:
        return f"{self.name} ({self.score}%)"


amina = Student("Amina", 87)
ocen = Student("Ocen", 42)

print(amina)                    # __str__ runs
print(amina.name, amina.passed(), ocen.passed())

# COMMON MISTAKE: forgetting self in the definition:
#   def passed(self, pass_mark=50):   correct
#   def passed(pass_mark=50):         the instance gets bound to pass_mark -
#                                     calls fail confusingly. self is not a
#                                     keyword, but convention is law: name
#                                     it self.


# ---------------------------------------------------------------------------
# 2. State that changes: the mobile-money wallet
# ---------------------------------------------------------------------------
# The original course practice task was "a class for a bank account" - here
# is the same idea in a context you use every week.

class Wallet:
    """A mobile-money wallet that never lies about its balance.

    INVARIANT: balance >= 0 at all times. The methods enforce it, so no
    outside code can make a wallet lie.
    """

    def __init__(self, owner: str, balance: int = 0) -> None:
        if balance < 0:
            raise ValueError("opening balance cannot be negative")
        self.owner = owner
        self.balance = balance
        self.history: list[str] = []

    def deposit(self, amount: int) -> None:
        """Add money to the wallet."""
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        self.history.append(f"+{amount:,}")

    def withdraw(self, amount: int) -> None:
        """Remove money; refuses overdrafts and silly amounts."""
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self.balance:
            raise ValueError(
                f"insufficient funds: balance {self.balance:,}, "
                f"tried to withdraw {amount:,}"
            )
        self.balance -= amount
        self.history.append(f"-{amount:,}")

    def __str__(self) -> str:
        return f"{self.owner}'s wallet: {self.balance:,} shillings"


wallet = Wallet("Amina", 1000)
wallet.deposit(500)
wallet.withdraw(300)
print(wallet)
print(wallet.history)

# COMMON MISTAKE: `balance = balance + amount` inside deposit. That creates
# a LOCAL variable and leaves the attribute untouched. It must be
# self.balance - reading and writing through self.

# COMMON MISTAKE: editing the attribute directly and skipping the rules:
#   wallet.balance = -99999        # Python allows it; invariants do not
# Team convention: a single leading underscore (self._balance) signals
# "internal - use the methods". Python does not enforce it; discipline does.

# ---------------------------------------------------------------------------
# 3. Inheritance: a SavingsWallet IS-A Wallet
# ---------------------------------------------------------------------------

class SavingsWallet(Wallet):
    """A wallet that pays interest on the balance."""

    def __init__(self, owner: str, balance: int = 0, rate: float = 0.05) -> None:
        super().__init__(owner, balance)   # let the parent do its setup
        self.rate = rate

    def add_interest(self) -> int:
        """Credit interest and return the amount added."""
        interest = int(self.balance * self.rate)
        if interest > 0:
            self.deposit(interest)         # reuse the parent's method
        return interest


savings = SavingsWallet("Ocen", 10_000, rate=0.10)
interest = savings.add_interest()
print(f"Interest: {interest:,} -> {savings}")   # __str__ inherited too

# super().__init__ runs the parent's __init__ so owner/balance/history are
# set once, in one place. Forgetting it is the classic inheritance bug: the
# subclass 'forgets' the parent's attributes.
# Notice add_interest() calls self.deposit() - even though deposit() was
# defined on Wallet, self is a SavingsWallet, so the inherited method works.

# ---------------------------------------------------------------------------
# 4. Class vs dict+functions: when do you actually need a class?
# ---------------------------------------------------------------------------

# The same wallet as plain data + functions (Module 03-06 style):
def deposit_v2(balance: int, amount: int) -> int:
    """Return the new balance."""
    if amount <= 0:
        raise ValueError("deposit must be positive")
    return balance + amount


# The dict version is perfectly fine for small scripts. Choose a CLASS when:
# - several pieces of data always travel together (owner, balance, history);
# - the data has RULES that must hold (invariants);
# - you want the compiler-readable bundle: type hints, help(), autocompletion.
# Choose data+functions when a class would be a box around one value.

# ---------------------------------------------------------------------------
# 5. COMMON MISTAKE: mutable class attributes
# ---------------------------------------------------------------------------

class BuggyBasket:
    """The class attribute is SHARED by every instance. Never do this."""

    items: list[str] = []          # one list for ALL baskets!


a = BuggyBasket()
b = BuggyBasket()
a.items.append("mango")
print(b.items)        # ['mango'] - b got a mango it never bought!

class FixedBasket:
    """Each instance builds its own list in __init__. Correct."""

    def __init__(self) -> None:
        self.items: list[str] = []


x = FixedBasket()
y = FixedBasket()
x.items.append("mango")
print(y.items)        # [] - as it should be
