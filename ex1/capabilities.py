from abc import ABC, abstractmethod
from ex0.creaturefactory import Creature, CreatureFactory


class HealCapability(ABC):
    @abstractmethod
    def heal(self) -> str:
        pass


class TransformCapability(ABC):
    @abstractmethod
    def transform(self) -> str:
        pass

    @abstractmethod
    def revert(self) -> str:
        pass


class Sproutling(Creature, HealCapability):
    def describe(self) -> str:
        return f'{self.name} is a {self.type} type Creature'

    def attack(self) -> str:
        return f'{self.name} uses Vine Whip!'

    def heal(self) -> str:
        return f'{self.name} heals itself for a small amount'


class Bloomelle(Creature, HealCapability):
    def describe(self) -> str:
        return f'{self.name} is a {self.type} type Creature'

    def attack(self) -> str:
        return f'{self.name} uses Petal Dance'

    def heal(self) -> str:
        return f'{self.name} heals itself and others for a large amount'


class Shiftling(Creature, TransformCapability):
    def __init__(self, name, type):
        super().__init__(name, type)
        self.is_tranform = False

    def describe(self) -> str:
        return f'{self.name} is a {self.type} type Creature'

    def transform(self):
        self.is_tranform = True
        return f'{self.name} shifts into a sharper form!'

    def attack(self):
        if self.is_tranform is True:
            return f'{self.name} performs a boosted strike!'
        else:
            return f'{self.name} attacks normally.'

    def revert(self):
        self.is_tranform = False
        return f'{self.name} returns to normal.'


class Morphagon(Creature, TransformCapability):
    def __init__(self, name, type):
        super().__init__(name, type)
        self.is_tranform = False

    def describe(self) -> str:
        return f'{self.name} is a {self.type} type Creature'

    def attack(self):
        if self.is_tranform:
            return f'{self.name} unleashes a devastating morph strike!'
        else:
            return f'{self.name} attacks normally.'

    def transform(self):
        self.is_tranform = True
        return f'{self.name} morphs into a dragonic battle form!'

    def revert(self):
        self.is_tranform = False
        return f'{self.name} stabilizes its form.'


class HealingCreatureFactory(CreatureFactory):
    def create_base(self):
        sproutling = Sproutling('Sproutling', 'Grass')
        return sproutling

    def create_evolved(self):
        bloomelle = Bloomelle('Bloomelle', 'Grass/Fairy')
        return bloomelle


class TransformCreatureFactory(CreatureFactory):
    def create_base(self):
        shiftling = Shiftling('Shiftling', 'Normal')
        return shiftling

    def create_evolved(self):
        morphagon = Morphagon('Morphagon', 'Normal/Dragon')
        return morphagon
