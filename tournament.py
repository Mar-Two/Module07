from ex2 import NormalStrategy, AggressiveStrategy, DefensiveStrategy
from ex2 import DedicatedException
from ex0 import FlameFactory, AquaFactory
from ex1 import TransformCreatureFactory, HealingCreatureFactory


fire_factory = FlameFactory()
water_factory = AquaFactory()
trans_factory = TransformCreatureFactory()
heal_factory = HealingCreatureFactory()

normal = NormalStrategy()
aggressive = AggressiveStrategy()
defensive = DefensiveStrategy()


def battle(is_base: bool) -> None:
    lst = [(fire_factory, normal),
           (water_factory, normal),
           (trans_factory, aggressive),
           (heal_factory, defensive),
           (trans_factory, defensive),
           (trans_factory, aggressive)
           ]
    n = len(lst)
    tournement = 'base'
    if not is_base:
        tournement = 'evolved'
    print(f'Tournament of {tournement} creature (multiple)')
    print('*** Tournament ***')
    print('4 opponents involved')
    for i in range(n):
        for j in range(0, n):
            if i == j:
                continue
            try:
                print('* Battle *')
                i_factory, i_strategy = lst[i]
                j_factory, j_strategy = lst[j]
                if is_base:
                    i_creature = i_factory.create_base()
                    j_creature = j_factory.create_base()
                else:
                    i_creature = i_factory.create_evolved()
                    j_creature = j_factory.create_evolved()
                valid_i = i_strategy.is_valid(i_creature)
                valid_j = j_strategy.is_valid(j_creature)
                if not valid_i or not valid_j:
                    raise DedicatedException("Battle error, "
                                             "aborting tournament: 'is_valid' "
                                             "return False")
                print(i_creature.describe())
                print(' vs.')
                print(j_creature.describe())
                print(' now fight!')
                i_strategy.act(i_creature)
                j_strategy.act(j_creature)
                print()
            except (DedicatedException, TypeError) as e:
                print(e)
                return


if __name__ == '__main__':
    battle(True)
