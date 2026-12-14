"""Enumerate the possible sets of false statements, numbered 1 through 8."""

from itertools import combinations, product


def failures(a, b):
    """Type 0 is zero, 1 tends to zero positively, 2 stays in an annulus,
    and 3 tends to infinity. Non-base points always have a > 0.
    """
    conditions = (
        a == 1 and b >= 2,
        a <= 2 and b == 3,
        b == 0 or (a >= 2 and b == 1),
        a == 3 and b <= 2,
        b == 3,
        a == 1 and b >= 1,
        a == 3,
        b <= 1,
    )
    return frozenset(i for i, fails in enumerate(conditions, 1) if fails)


def spectrum(input_types):
    generators = {failures(a, b) for a, b in product(input_types, range(4))}
    return union_closure(generators)


def union_closure(generators):
    generators = set(map(frozenset, generators))
    generators.discard(frozenset())
    closed = {frozenset()}
    for generator in generators:
        closed |= {entry | generator for entry in closed}
    direct = {
        frozenset().union(*subset)
        for size in range(len(generators) + 1)
        for subset in combinations(generators, size)
    }
    assert closed == direct
    return closed


def horn_models():
    clauses = (
        ({6}, 1), ({5}, 2), ({8}, 3), ({7}, 4),
        ({2, 7}, 5), ({1, 8}, 6), ({4, 5}, 7), ({3, 6}, 8),
    )
    all_indices = frozenset(range(1, 9))
    models = set()
    for mask in product((False, True), repeat=8):
        true = {i for i, enabled in enumerate(mask, 1) if enabled}
        if all(not premise <= true or head in true for premise, head in clauses):
            models.add(all_indices - true)
    return models


def binary_relation_spectrum(m, n):
    patterns = set()
    for bits in product((0, 1), repeat=m * n):
        rows = [bits[i:i + n] for i in range(0, len(bits), n)]
        columns = list(zip(*rows))
        patterns.add((all(bits), any(bits), all(map(any, rows)), any(map(all, columns)),
                      all(map(any, columns)), any(map(all, rows))))
    return patterns


def real_pair_upper_bound():
    return {
        bad for bad in spectrum((1, 2, 3))
        if (2 not in bad or 1 in bad) and (4 not in bad or 3 in bad)
        and (not bad or 5 in bad or 8 in bad)
        and (7 in bad or 6 in bad or 5 not in bad)
    }


if __name__ == '__main__':
    assert horn_models() == spectrum((1, 2, 3))
    for label, types, expected in (
        ('Arbitrary domain', (1, 2, 3), 49),
        ('Bounded domain', (1, 2), 14),
    ):
        entries = spectrum(types)
        assert len(entries) == expected
        print(f'{label}: {len(entries)}')
        for entry in sorted(tuple(sorted(entry)) for entry in entries):
            print(''.join(map(str, entry)) or '(none)')

    sequence = union_closure(({3, 8}, {6, 8}, {1, 6}, {1, 2, 5, 6}))
    assert len(sequence) == 10
    print(f'Sequence spectrum: {len(sequence)}')

    upper = real_pair_upper_bound()
    assert len(upper) == 26
    print(f'Real pair spectrum upper bound: {len(upper)}')

    for m, n, expected in ((2, 2, 7), (2, 3, 9), (3, 3, 11)):
        count = len(binary_relation_spectrum(m, n))
        assert count == expected
        print(f'Binary relations on {m} x {n}: {count}')
