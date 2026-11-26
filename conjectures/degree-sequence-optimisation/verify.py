"""Cross-check the reduction on small 3-Partition instances."""

from itertools import combinations, combinations_with_replacement, product
from random import Random


def triple_partition(items, target):
    if not items:
        return True
    first, *rest = items
    for i, j in combinations(range(len(rest)), 2):
        if first + rest[i] + rest[j] == target:
            remaining = [a for k, a in enumerate(rest) if k not in (i, j)]
            if triple_partition(remaining, target):
                return True
    return False


def realize(row_degrees, column_degrees):
    remaining = list(column_degrees)
    for degree in sorted(row_degrees, reverse=True):
        columns = sorted(range(len(remaining)), key=remaining.__getitem__, reverse=True)
        for j in columns[:degree]:
            if remaining[j] == 0:
                return False
            remaining[j] -= 1
    return not any(remaining)


def audit(items, target):
    row_count = len(items)
    bin_count = row_count // 3
    baseline = [4 * target * j for j in range(bin_count, 0, -1)]
    profile = [b + off for b in baseline for off in (target, target, -target)]
    thresholds = [b + target + off for b in baseline[1:] for off in (0, 1)]
    column_count = profile[0]
    column_degrees = [sum(d >= j for d in profile) for j in range(1, column_count + 1)]
    prefix_bounds = [sum(profile[:k]) for k in range(1, row_count + 1)]
    total = sum(profile)

    def score(degrees):
        return sum(max(d - h, 0) for d in degrees for h in thresholds)

    target_score = score(profile)
    max_cost = score([column_count])
    penalty_multiplier = row_count * max_cost + 1
    found = False
    tested = 0
    for bins in product(range(bin_count), repeat=row_count):
        row_degrees = sorted((baseline[j] + a for a, j in zip(items, bins)), reverse=True)
        partial = 0
        satisfies_prefixes = True
        for d, bound in zip(row_degrees, prefix_bounds):
            partial += d
            if partial > bound:
                satisfies_prefixes = False
                break
        feasible = satisfies_prefixes and sum(row_degrees) == total
        score_value = score(row_degrees)
        is_partition = all(sum(j == k for j in bins) == 3 and
                           sum(a for a, j in zip(items, bins) if j == k) == target
                           for k in range(bin_count))
        if feasible:
            assert score_value <= target_score
            assert (score_value == target_score) == is_partition
        if is_partition:
            assert feasible and realize(row_degrees, column_degrees)
        penalty_cost = penalty_multiplier * sum(row_degrees) + row_count * max_cost - score_value
        threshold = penalty_multiplier * total + row_count * max_cost - target_score
        if sum(row_degrees) > total:
            assert penalty_cost > threshold
        if sum(row_degrees) == total:
            assert (penalty_cost <= threshold and feasible) == is_partition
        found |= feasible and score_value == target_score
        tested += 1
    expected = triple_partition(items, target)
    assert found == expected
    return expected, tested


def main():
    rng = Random(1261)
    cases = []
    for target in range(8, 27):
        values = range(target // 4 + 1, (target + 1) // 2)
        candidates = [x for x in combinations_with_replacement(values, 6) if sum(x) == 2 * target]
        cases.extend((x, target) for x in candidates)
    for target in range(14, 21):
        values = range(target // 4 + 1, (target + 1) // 2)
        candidates = [x for x in combinations_with_replacement(values, 9) if sum(x) == 3 * target]
        cases.extend((x, target) for x in rng.sample(candidates, min(3, len(candidates))))
    yes_count, assignments = 0, 0
    for items, target in cases:
        yes, tested = audit(items, target)
        yes_count += yes
        assignments += tested
    print(f'{len(cases)} instances, {yes_count} yes, {len(cases) - yes_count} no, {assignments} degree assignments')


if __name__ == "__main__":
    main()
