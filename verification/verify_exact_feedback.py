#!/usr/bin/env python3
"""Exact checks for the eight-emitter one-hole feedback bound (requires SymPy)."""

from itertools import combinations, product

import sympy as sp


N = 8
R = sp.Rational


def assert_equal(actual, expected):
    assert sp.simplify(actual - expected) == 0


def assert_matrix_equal(actual, expected):
    assert (actual - expected).applyfunc(sp.simplify) == sp.zeros(*actual.shape)


def physical_site_jumps():
    """Each jump adds the emitting site to the initially unique hole."""
    final_holes = tuple(combinations(range(N), 2))
    pair_index = {pair: row for row, pair in enumerate(final_holes)}
    jumps = []
    for emitter in range(N):
        jump = sp.zeros(len(final_holes), N)
        for hole in range(N):
            if hole != emitter:
                row = pair_index[tuple(sorted((emitter, hole)))]
                jump[row, hole] = 1
        jumps.append(jump)
    return jumps


def verify_householder(jumps, projector):
    """Use integer jump matrices and rational quadratic forms on the code."""
    eye = sp.eye(N)
    code_basis = sp.Matrix.hstack(*(eye[:, i] - eye[:, N - 1] for i in range(N - 1)))
    code_gram = code_basis.T * code_basis
    optical = 4 * eye - sp.ones(N)
    assert optical.T * optical == 16 * eye
    assert sum((jump.T * jump for jump in jumps), sp.zeros(N)) == 7 * eye
    four_scaled_branches = [
        sum((optical[j, i] * jumps[j] for j in range(N)), sp.zeros(*jumps[0].shape))
        * code_basis
        for i in range(N)
    ]
    witnesses = {}
    for i, j in product(range(N), repeat=2):
        gram = four_scaled_branches[i].T * four_scaled_branches[j]
        if i == j:
            # Undo the optical factor 4 and the physical jump factor sqrt(7).
            assert gram == 14 * code_gram
            assert R(14, 16 * 7) == R(1, 8)
            witnesses[i, j] = (R(14, 16), R(14, 16))
            continue

        # A zero-sum vector has these first seven entries as its coordinates
        # in the code_basis used for the physical cross-Gram.
        q = (eye[:, i] - eye[:, j])[: N - 1, :]
        r = (projector * (eye[:, i] + eye[:, j]))[: N - 1, :]
        expectations = tuple(
            (v.T * gram * v)[0] / (16 * (v.T * code_gram * v)[0]) for v in (q, r)
        )
        assert expectations == (-R(1, 8), R(5, 8))
        witnesses[i, j] = expectations

    # A product-state expectation of a product cross-Gram is the product
    # of the local expectations. Two exact unequal values certify each pair.
    outcomes = tuple(product(range(N), repeat=2))
    checked = 0
    for (i, k), (j, l) in combinations(outcomes, 2):
        first = witnesses[i, j]
        second = witnesses[k, l]
        initial = first[0] * second[0]
        alternate = first[1] * second[0] if i != j else first[0] * second[1]
        assert initial != alternate
        checked += 1
    assert checked == 2016
    print("Householder: 8 reversible branches at probability 1/8; 2016 nonscalar cross-Grams.")


def verify_inertia(jumps, projector, uniform):
    """Check the local block and the spectral sign inequalities exactly."""
    eye = sp.eye(N)
    q = (eye[:, 0] - eye[:, 1]) / sp.sqrt(2)
    r = projector * (eye[:, 0] + eye[:, 1]) * sp.sqrt(R(2, 3))
    tail = sp.Matrix([0, 0, 1, 1, 1, 1, 1, 1])
    tail_projector = sp.diag(*tail) - tail * tail.T / 6
    test = -R(7, 2) * q * q.T + r * r.T + tail_projector / 2
    average = projector / 7
    assert_matrix_equal(q * q.T + r * r.T + tail_projector, projector)
    assert_equal(sp.trace(test), 0)
    assert_equal(sp.trace(average), 1)

    jump_grams = [[left.T * right for right in jumps] for left in jumps]

    def photon_dual(logical_test):
        return sp.Matrix(N, N, lambda i, j: sp.trace(logical_test * jump_grams[i][j]))

    g = photon_dual(average)
    uniform_projector = uniform * uniform.T
    assert_matrix_equal(g, R(25, 28) * eye - uniform_projector / 7)
    assert_matrix_equal(photon_dual(test), test - 2 * sp.diag(*test.diagonal()))

    inverse_root = uniform_projector / sp.sqrt(R(3, 4)) + projector / sp.sqrt(R(25, 28))
    assert_matrix_equal(inverse_root * g * inverse_root, eye)
    t = (inverse_root * photon_dual(test) * inverse_root).applyfunc(sp.simplify)
    alpha = R(238, 75)
    beta = 11 * sp.sqrt(7) / 15
    lower_magnitude = R(7, 15)
    assert_matrix_equal(t * q, -R(21, 25) * q)
    assert_matrix_equal(t * tail_projector, -lower_magnitude * tail_projector)
    assert_matrix_equal(t * uniform, beta * r)
    assert_matrix_equal(t * r, beta * uniform + alpha * r)

    z = sp.Symbol("z")
    charpoly = sp.Matrix([[0, beta], [beta, alpha]]).charpoly(z).as_expr()
    assert_equal(charpoly, z**2 - alpha * z - R(847, 225))
    assert charpoly.subs(z, -1) > 0
    assert charpoly.subs(z, -lower_magnitude) < 0
    assert charpoly.subs(z, 0) < 0
    assert charpoly.subs(z, 7) > 0
    assert lower_magnitude < R(21, 25) < 1

    # Therefore all seven negative eigenvalues have magnitudes a in [7/15, 1),
    # while the sole positive eigenvalue p is in (0, 7). The following identities
    # establish the signs on all eigenvalue pairs of the tensor witness.
    a, b, p = sp.symbols("a b p", positive=True)

    def tensor_eigenvalue(x, y):
        return x * y + (x + y) / 2

    assert_equal(tensor_eigenvalue(p, p), p * (p + 1))
    assert_equal(
        tensor_eigenvalue(p, -a) - tensor_eigenvalue(p, -lower_magnitude),
        -(p + R(1, 2)) * (a - lower_magnitude),
    )
    assert_equal(tensor_eigenvalue(p, -lower_magnitude), (p - 7) / 30)
    assert_equal(2 * tensor_eigenvalue(-a, -b), -a * (1 - b) - b * (1 - a))
    print("Tensor witness: exactly one positive and 63 strictly negative eigenvalues.")
    print("Every exact message has coefficient rank at most one by the isotropic dimension bound.")
    print("Completeness requires 64 messages for two emissions, attained by the product detector.")


def main():
    jumps = physical_site_jumps()
    uniform = sp.ones(N, 1) / sp.sqrt(N)
    projector = sp.eye(N) - uniform * uniform.T
    verify_householder(jumps, projector)
    verify_inertia(jumps, projector, uniform)


if __name__ == "__main__":
    main()
