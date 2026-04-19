from ex1 import HealingCreatureFactory, TransformCreatureFactory


def healing_creature_factory(healing: HealingCreatureFactory) -> None:
    base = healing.create_base()
    print('Testing Creature with healing capability')
    print(' base:')
    print(base.describe())
    print(base.attack())
    print(base.heal())
    print(' evolved:')
    evolved = healing.create_evolved()
    print(evolved.describe())
    print(evolved.attack())
    print(evolved.heal())


def transform_creature_factory(transform: TransformCreatureFactory) -> None:
    print('Testing Creature with transform capability')
    print(' base:')
    base = transform.create_base()
    print(base.describe())
    print(base.attack())
    print(base.transform())
    print(base.attack())
    print(base.revert())
    print(' evolved:')
    evolved = transform.create_evolved()
    print(evolved.describe())
    print(evolved.attack())
    print(evolved.transform())
    print(evolved.attack())
    print(evolved.revert())


if __name__ == '__main__':
    healing_creature_factory(HealingCreatureFactory())
    print()
    transform_creature_factory(TransformCreatureFactory())
