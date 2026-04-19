from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, type: str) -> None:
        self.name = name
        self.type = type

    @abstractmethod
    def attack(self):
        pass

    def describe(self) -> str:
        return f"{self.name} is a {self.type} type Creature"


class Flameling(Creature):
    def attack(self) -> str:
        return f"{self.name} uses Ember!"


class Pyrodon(Creature):
    def attack(self) -> str:
        return f"{self.name} uses Flamethrower!"


class Aquabub(Creature):
    def attack(self) -> str:
        return f"{self.name} uses Water Gun!"


class Torragon(Creature):
    def attack(self) -> str:
        return f"{self.name} uses Hydro Pump!"


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self):
        pass

    @abstractmethod
    def create_evolved(self):
        pass


class FlameFactory(CreatureFactory):
    def create_base(self) -> Creature:
        flameling = Flameling('Flameling', 'Fire')
        return flameling

    def create_evolved(self) -> Creature:
        pyrodon = Pyrodon('Pyrodon', 'Fire/Flying')
        return pyrodon


class AquaFactory(CreatureFactory):
    def create_base(self) -> Creature:
        aquabub = Aquabub('Aquabub', 'Water')
        return aquabub

    def create_evolved(self) -> Creature:
        torragon = Torragon('Torragon', 'Water')
        return torragon
