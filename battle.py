from ex0 import CreatureFactory, FlameFactory, AquaFactory


def testing_factory(creature_factory: CreatureFactory) -> None:
    print('Testing factory')
    create_base = creature_factory.create_base()
    print(create_base.describe())
    print(create_base.attack())
    print('Testing factory')
    create_evol = creature_factory.create_evolved()
    print(create_evol.describe())
    print(create_evol.attack())


def battle_factory(flame_factory: FlameFactory,
                   aqua_factory: AquaFactory) -> None:
    print('Testing battle')
    flameling = flame_factory.create_base()
    pyrodon = flame_factory.create_evolved()
    aquabub = aqua_factory.create_base()
    torragon = aqua_factory.create_evolved()

    print(flameling.describe())
    print(' vs.')
    print(aquabub.describe())
    print(' fight!')
    print(flameling.attack())
    print(aquabub.attack())
    print()
    print(pyrodon.describe())
    print(' vs.')
    print(torragon.describe())
    print(' fight!')
    print(pyrodon.attack())
    print(torragon.attack())


if __name__ == '__main__':
    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()
    testing_factory(FlameFactory())
    print()
    testing_factory(AquaFactory())
    print()
    battle_factory(FlameFactory(), AquaFactory())
