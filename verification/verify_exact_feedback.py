"""Exact finite checks for the one-hole/two-hole feedback comparison."""

from itertools import combinations, permutations, product

import numpy as np


N = 8
DIMENSION = 7
IDENTITY = np.eye(N, dtype=np.int64)
ONES = np.ones((N, N), dtype=np.int64)
PROJECTOR_NUMERATOR = N * IDENTITY - ONES
HOUSEHOLDER_NUMERATOR = 4 * IDENTITY - ONES


def one_hole_jumps():
    pairs = list(combinations(range(N), 2))
    jumps = np.zeros((N, len(pairs), N), dtype=np.int64)
    for index, (i, j) in enumerate(pairs):
        jumps[i, index, j] = 1
        jumps[j, index, i] = 1
    return jumps


def verify_cross_grams():
    # Each stored jump is 32 times the jump compressed on its input by P.
    jumps = np.einsum('ij,ipq,qk->jpk', HOUSEHOLDER_NUMERATOR, one_hole_jumps(),
                      PROJECTOR_NUMERATOR)
    grams = np.einsum('ipk,jpl->ijkl', jumps, jumps)
    for i, j in product(range(N), repeat=2):
        x = PROJECTOR_NUMERATOR[:, i]
        y = PROJECTOR_NUMERATOR[:, j]
        if i == j:
            expected = 112 * PROJECTOR_NUMERATOR
        else:
            expected = (-16 * PROJECTOR_NUMERATOR
                        + 8 * (np.outer(x, x) + np.outer(y, y))
                        + 16 * np.outer(y, x))
            assert np.any(expected != expected.T)
        np.testing.assert_array_equal(grams[i, j], expected)

    labels = list(product(range(N), repeat=2))
    projector = np.kron(PROJECTOR_NUMERATOR, PROJECTOR_NUMERATOR)
    checks = 0
    for (i, k), (j, l) in combinations(labels, 2):
        gram = np.kron(grams[i, j], grams[k, l])
        assert np.any(gram * (N * DIMENSION)**2 != np.trace(gram) * projector)
        checks += 1
    print(f'Eight diagonal Grams and {checks} distinct product cross-Grams checked exactly.')


def complementary_numerator(matrix):
    """Sixteen times the unnormalized optical output in the Householder basis."""
    diagonal = np.diag(np.diag(matrix))
    return (16 * (np.trace(matrix) * IDENTITY + matrix.T)
            - 2 * HOUSEHOLDER_NUMERATOR @ diagonal @ HOUSEHOLDER_NUMERATOR)


def verify_traceless_image(matrix):
    assert not np.any(np.diag(matrix))
    assert not np.any(matrix.sum(axis=0) != matrix.sum(axis=1))
    assert matrix.sum() == 0
    row_sums = matrix.sum(axis=1)
    # Recover 4X from the optical output M. The diagonal of X is M1/2.
    inverse = (4 * matrix - row_sums[:, None] - row_sums[None, :]).T
    np.fill_diagonal(inverse, 2 * row_sums)
    np.testing.assert_array_equal(complementary_numerator(inverse), 64 * matrix)


def verify_image_and_restrictions():
    differences = IDENTITY[:, :DIMENSION] - IDENTITY[:, [-1]]
    pivot = np.outer(differences[:, 0], differences[:, 0])
    for i, j in product(range(DIMENSION), repeat=2):
        if (i, j) == (0, 0):
            continue
        basis_matrix = np.outer(differences[:, i], differences[:, j])
        traceless = 2 * basis_matrix - np.trace(basis_matrix) * pivot
        verify_traceless_image(complementary_numerator(traceless))

    traceful = 50 * IDENTITY - ONES
    np.testing.assert_array_equal(complementary_numerator(PROJECTOR_NUMERATOR), 16 * traceful)

    units = np.array([[np.outer(IDENTITY[:, i], IDENTITY[:, j]) for j in range(N)]
                      for i in range(N)])
    count = 0
    for size in range(1, 5):
        for subset in combinations(range(N), size):
            outside_a, outside_b = sorted(set(range(N)).difference(subset))[:2]
            restriction = np.ix_(subset, subset)
            add_diagonal = 2 * traceful.copy()
            for i, j in permutations(subset, 2):
                symmetric = (units[i, j] + units[j, i]
                             - units[outside_a, outside_b] - units[outside_b, outside_a])
                skew = (units[i, j] - units[j, i] + units[j, outside_a] - units[outside_a, j]
                        + units[outside_a, i] - units[i, outside_a])
                verify_traceless_image(symmetric)
                verify_traceless_image(skew)
                np.testing.assert_array_equal((symmetric + skew)[restriction],
                                              2 * units[i, j][restriction])
                add_diagonal += symmetric + skew
            np.testing.assert_array_equal(add_diagonal[restriction],
                                          98 * IDENTITY[restriction])
            count += 1
    print(f'Traceless image identities and all {count} restrictions of sizes 1–4 checked exactly.')


def verify_affine_matching_grams():
    triples = {triple: index for index, triple in enumerate(combinations(range(N), 3))}
    branches = np.zeros((N, len(triples), DIMENSION), dtype=np.int64)
    for i in range(N):
        for d in range(1, N):
            for a in range(N):
                b = a ^ d
                if a < b and i not in (a, b):
                    branches[i, triples[tuple(sorted((i, a, b)))], d - 1] = 1

    shifts = np.array([[[int(d == (e ^ t)) for e in range(1, N)]
                        for d in range(1, N)] for t in range(N)])
    for i, j in product(range(N), repeat=2):
        expected = shifts[i ^ j] if i != j else 3 * shifts[0]
        np.testing.assert_array_equal(branches[i].T @ branches[j], expected)
    assert np.all(np.any(shifts, axis=(1, 2)))
    assert np.all(shifts.sum(axis=0) == 1)
    print('Affine matching cross-Grams and the disjoint translation supports checked exactly.')


if __name__ == '__main__':
    verify_cross_grams()
    verify_image_and_restrictions()
    verify_affine_matching_grams()
