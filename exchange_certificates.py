"""Finite checks for the Helly operation and the five-cycle gap example."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def subsets(items):
    items = tuple(items)
    for size in range(len(items) + 1):
        yield from map(frozenset, combinations(items, size))


def intersection(rows, universe):
    return universe.intersection(*rows)


def minimally_inconsistent(rows, universe):
    return not intersection(rows, universe) and all(
        intersection(rows - {row}, universe) for row in rows
    )


def has_helly_bound(family, universe, k):
    return all(
        len(rows) <= k
        for rows in subsets(family)
        if minimally_inconsistent(rows, universe)
    )


def synthesize_operation(family, universe, k):
    operation = {}
    for inputs in product(sorted(universe), repeat=k + 1):
        required = [row for row in family if sum(y in row for y in inputs) >= k]
        choices = intersection(required, universe)
        if not choices:
            return None
        operation[inputs] = min(choices)
    return operation


def check_helly_operation():
    universe = frozenset(range(3))
    count = 0
    for family in subsets(subsets(universe)):
        for k in (1, 2, 3):
            operation = synthesize_operation(family, universe, k)
            assert has_helly_bound(family, universe, k) == (operation is not None)
            if operation is not None:
                assert all(
                    output in row
                    for inputs, output in operation.items()
                    for row in family
                    if sum(y in row for y in inputs) >= k
                )
            count += 1
    return count


def check_five_cycle():
    vertices = frozenset(range(5))
    edges = {frozenset((v, (v + 1) % 5)) for v in vertices}
    independent = {s for s in subsets(vertices) if not any(e <= s for e in edges)}
    nonadjacent_pairs = {s for s in independent if len(s) == 2}
    uniform_vertex = Fraction(1, len(vertices))
    uniform_pair = Fraction(1, len(nonadjacent_pairs))
    upper = max(len(s) * uniform_vertex for s in independent)
    lower = min(sum(uniform_pair for s in nonadjacent_pairs if v in s) for v in vertices)
    assert lower == upper == Fraction(2, 5)
    return 1 - upper


def check_parity_cycles():
    gaps = []
    for size in (4, 6, 8, 10):
        required = (1,) + (0,) * (size - 1)
        successes = set()
        for labels in product((0, 1), repeat=size):
            successes.add(frozenset(
                i for i in range(size)
                if labels[i] ^ labels[(i + 1) % size] == required[i]
            ))
        vertices = frozenset(range(size))
        assert vertices not in successes
        assert all(vertices - {i} in successes for i in vertices)
        gaps.append(Fraction(1, size))
    return gaps


def check_nested_binary_aggregation():
    actions = tuple(product((0, 1), repeat=2))
    for inputs in product(actions, repeat=5):
        first = Counter(a for a, _ in inputs).most_common(1)[0][0]
        second = Counter(b for a, b in inputs if a == first).most_common(1)[0][0]
        assert inputs.count((first, second)) >= 2
    for size in (4, 6, 8, 10):
        edges = [(i // 2, (i // 2 - i % 2) % (size // 2)) for i in range(size)]
        labels = [(left, 0, right) for left, right in edges]
        left_classes = {label[:2] for label in labels}
        right_classes = {label[1:] for label in labels}
        assert len(set(labels)) == size
        assert len(left_classes) == len(right_classes) == size // 2
    return len(actions) ** 5


if __name__ == '__main__':
    print(f'Helly/operation equivalences checked: {check_helly_operation()}')
    print(f'Five-cycle worst-case gap: {check_five_cycle()}')
    print('Parity-cycle gaps:', ', '.join(map(str, check_parity_cycles())))
    print(f'Nested binary aggregation cases: {check_nested_binary_aggregation()}')
