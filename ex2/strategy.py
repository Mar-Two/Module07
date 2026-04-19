from abc import ABC, abstractmethod
from ex0.creaturefactory import Creature
from ex1.capabilities import TransformCapability, HealCapability


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass


class DedicatedException(Exception):
    pass


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise DedicatedException('Battle error, aborting tournament: '
                                     f'{creature.name} for this normal '
                                     'strategy')
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise DedicatedException('Battle error, aborting tournament:'
                                     f' {creature.name} for this aggressive'
                                     ' strategy')
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise DedicatedException('Battle error, aborting tournament:'
                                     f' {creature.name} for this defensive'
                                     ' strategy')
        if isinstance(creature, HealCapability):
            print(creature.attack())
            print(creature.heal())
