"""Enumerate orientations and total dominating sets for two members of the family."""

from itertools import product


def upper_orientable_total_domination(order, edges):
    masks = sorted(range(1 << order), key=int.bit_count)
    maximum = None
    valid_count = 0
    for reversed_edges in product((False, True), repeat=len(edges)):
        incoming = [0] * order
        for (tail, head), reverse in zip(edges, reversed_edges, strict=True):
            if reverse:
                tail, head = head, tail
            incoming[head] |= 1 << tail
        if not all(incoming):
            continue
        valid_count += 1
        minimum = next(mask.bit_count() for mask in masks if all(mask & n for n in incoming))
        maximum = minimum if maximum is None else max(maximum, minimum)
    return maximum, valid_count


def family(number_of_triangles):
    # Each block labels x, y, z, p, q, b consecutively.
    leaf_a = 6 * number_of_triangles
    deleted_vertex = leaf_a + 1
    edges = []
    for block in range(number_of_triangles):
        x, y, z, p, q, b = range(6 * block, 6 * block + 6)
        edges.extend(((x, y), (x, z), (y, z), (x, p), (y, q), (z, b)))
        if block > 0:
            edges.append((y - 6, y))
    edges.append((1, leaf_a))
    new_edges = [(leaf_a, deleted_vertex)]
    new_edges.extend((deleted_vertex, 6 * block + 5) for block in range(number_of_triangles))
    return (deleted_vertex + 1, edges + new_edges), (deleted_vertex, edges)


if __name__ == "__main__":
    for m in (1, 2):
        graph, deletion = family(m)
        maximum, valid_count = upper_orientable_total_domination(*graph)
        deletion_maximum, deletion_valid_count = upper_orientable_total_domination(*deletion)
        assert maximum == 4 * m + 2
        assert deletion_maximum == 3 * m
        print(
            f"m={m}  G: {maximum} ({valid_count} valid orientations)  "
            f"G-w: {deletion_maximum} ({deletion_valid_count} valid orientations)"
        )
