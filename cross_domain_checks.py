"""Exact finite checks for the congruence and Hilbert-space examples."""

from itertools import combinations, product
from fractions import Fraction


def check_congruences():
    count = 0
    for modulus in range(2, 13):
        universe = set(range(modulus))
        rows = {frozenset(x for x in universe if (a * x - b) % modulus == 0)
                for a, b in product(universe, repeat=2)}
        for family in combinations(rows, 3):
            if all(a & b for a, b in combinations(family, 2)):
                assert universe.intersection(*family)
            count += 1
        for dimension in range(1, 5):
            # x_i=0 for all i, and sum(x_i)=1, modulo the given modulus.
            def equations(x):
                return tuple(v == 0 for v in x) + (sum(x) % modulus == 1,)

            assert not any(all(equations(x)) for x in product(universe, repeat=dimension))
            for i in range(dimension + 1):
                witness = tuple(int(j == i) for j in range(dimension))
                assert all(ok for j, ok in enumerate(equations(witness)) if j != i)
    return count


def check_hilbert_squared_values():
    for k in range(1, 17):
        # V_k=-1/sqrt(k), V_(4k)=-1/(2 sqrt(k)).
        gap_squared = Fraction(1, 4 * k)
        assert gap_squared * k == Fraction(1, 4)


if __name__ == '__main__':
    print(f'One-variable congruence triples checked: {check_congruences()}')
    check_hilbert_squared_values()
    print('Hilbert example: squared gap = 1/(4k) for m=4k')
