"""Numerical and finite combinatorial checks for the one-hole emission model."""

from itertools import combinations, product
from math import sqrt

import numpy as np


def close(actual, expected, label):
    np.testing.assert_allclose(
        actual, expected, atol=2e-11, rtol=2e-11, err_msg=label
    )


def fourier(n):
    return np.fft.fft(np.eye(n)) / sqrt(n)


def jump(u):
    """Rows are unordered output hole pairs. Columns are the initial holes."""
    n = len(u)
    left, right = np.triu_indices(n, k=1)
    matrix = np.zeros((len(left), n), dtype=complex)
    rows = np.arange(len(left))
    matrix[rows, left] = u[right]
    matrix[rows, right] = u[left]
    return matrix


def check_code(encoding, modes, rates, label):
    """Test every physical Kraus operator directly on the encoded space."""
    n, k = encoding.shape
    close(encoding.conj().T @ encoding, np.eye(k), label + " encoder")
    close(modes @ modes.conj().T, np.eye(n), label + " completeness")
    close(np.sum(rates), n - 1, label + " total probability")
    if modes.shape[1] != len(rates):
        raise ValueError("one rate is required for each port")
    for index, (u, rate) in enumerate(zip(modes.T, rates)):
        physical = jump(u)
        gram = physical.conj().T @ physical
        effect = (
            np.vdot(u, u).real * np.eye(n)
            - 2 * np.diag(abs(u) ** 2)
            + np.outer(u, u.conj())
        )
        close(gram, effect, f"{label}, port {index}, analytic effect")
        encoded = physical @ encoding
        close(
            encoded.conj().T @ encoded,
            rate * np.eye(k),
            f"{label}, port {index}, isometric recovery",
        )


def phase_modes(q):
    n = len(q)
    rank = round(np.trace(q).real)
    cosine = 1 - n * (n - 1) / (4 * rank * (n - rank))
    if not -1 <= cosine <= 1:
        raise ValueError("the required optical phase is infeasible")
    phase = cosine + 1j * sqrt(1 - cosine**2)
    return np.eye(n) + (phase - 1) * q


def check_constructions():
    for n in range(2, 9):
        q = np.ones((n, n)) / n
        check_code(
            fourier(n)[:, 1:], phase_modes(q),
            np.full(n, 1 - 1 / n), f"hyperplane N={n}",
        )

    # The ninth emitter is always excited, with its own unmixed detector.
    n = 9
    encoding = np.vstack([fourier(8)[:, 1:], np.zeros((1, 7))])
    modes = np.eye(n, dtype=complex)
    modes[:8, :8] = phase_modes(np.ones((8, 8)) / 8)
    check_code(encoding, modes, [7 / 8] * 8 + [1], "padded N=9 K=7")

    for pairs in (1, 2, 3, 5, 8):
        ids = np.eye(2 * pairs)
        bright = (ids[:, ::2] + ids[:, 1::2]) / sqrt(2)
        dark = (ids[:, ::2] - ids[:, 1::2]) / sqrt(2)
        modes = np.column_stack([bright, dark @ fourier(pairs)])
        rates = [1] * pairs + [1 - 1 / pairs] * pairs
        check_code(bright, modes, rates, f"paired family N={2 * pairs}")

    n = 31
    difference_set = (0, 1, 3, 8, 12, 18)
    differences = sorted((i - j) % n for i in difference_set
                         for j in difference_set if j != i)
    if differences != list(range(1, n)):
        raise AssertionError("31-site cyclic difference set")
    f = fourier(n)
    removed = f[:, difference_set]
    retained = f[:, [i for i in range(n) if i not in difference_set]]
    q = removed @ removed.conj().T
    intensities = abs(q) ** 2
    close(np.diag(q), np.full(n, 6 / 31), "31-site ETF leverage")
    close(intensities[~np.eye(n, dtype=bool)], 5 / 31**2, "31-site ETF coherence")
    modes = phase_modes(q)
    close(abs(np.diag(modes)) ** 2, 16 / 31, "31-site distinguished intensity")
    check_code(retained, modes, [30 / 31] * n, "difference set N=31 K=25")
    print("Every port passed for hyperplanes N=2..8, padded N=9, pairs and N=31 K=25.")


def projective_representative(vector):
    for coordinate in vector:
        if coordinate % 5:
            scale = pow(coordinate % 5, -1, 5)
            return tuple(scale * x % 5 for x in vector)
    raise ValueError("the zero vector has no projective point")


def check_steiner_geometry():
    # The scalable family only requires the incidence and Fourier identities.
    # Checking them avoids constructing a dense 4992 x 4992 projector.
    points = sorted({
        projective_representative(vector)
        for vector in product(range(5), repeat=4) if any(vector)
    })
    lines = set()
    for x, y in combinations(points, 2):
        line = {y}
        for coefficient in range(5):
            line.add(projective_representative(
                [xi + coefficient * yi for xi, yi in zip(x, y)]
            ))
        lines.add(frozenset(line))

    counts = dict.fromkeys(points, 0)
    pair_counts = {}
    for line in lines:
        if len(line) != 6:
            raise AssertionError("each projective line contains 6 points")
        for point in line:
            counts[point] += 1
        for pair in combinations(sorted(line), 2):
            pair_counts[pair] = pair_counts.get(pair, 0) + 1
    if (len(points), len(lines), set(counts.values())) != (156, 806, {31}):
        raise AssertionError("PG(3,5) incidence parameters")
    if len(pair_counts) != 156 * 155 // 2 or set(pair_counts.values()) != {1}:
        raise AssertionError("each pair of projective points must determine one line")

    local = sqrt(32 / 31) * fourier(32)[1:, :]
    close(local @ local.conj().T, (32 / 31) * np.eye(31), "Steiner Fourier rows")
    close(local.conj().T @ local, (32 * np.eye(32) - 1) / 31, "Steiner simplex")
    n, rank = len(points) * 32, len(lines)
    if n - rank != 4186 or 8 * rank * (n - rank) < n * (n - 1):
        raise AssertionError("scalable example parameters or phase feasibility")
    print("PG(3,5) incidence and Fourier simplex passed for N=4992 K=4186.")


def port_fidelity(encoding, modes):
    """Evaluate maximally entangled fidelity from physical singular values."""
    n, k = encoding.shape
    score = 0.0
    for u in modes.T:
        singular = np.linalg.svd(jump(u) @ encoding, compute_uv=False)
        score += singular.sum() ** 2
    return score / (k * k * (n - 1))


def check_accuracy():
    rng = np.random.default_rng(34199)
    for n in (2, 3, 4, 8, 9, 16, 31):
        sites = np.eye(n)
        modes = fourier(n)
        a, b = 2 - 2 / n, 1 - 2 / n
        epsilon = 1 / (n * (sqrt(a) + sqrt(b)) ** 2)
        close(1 - port_fidelity(sites, modes), epsilon, "full Fourier fidelity")
        close(1 - port_fidelity(sites, sites), 1 / n, "full site fidelity")

        # Two independently read copies of each mode model a nonprojective
        # measurement with the same fine-grained statistics up to relabelling.
        refined = np.column_stack([modes, modes]) / sqrt(2)
        close(1 - port_fidelity(sites, refined), epsilon, "refined Fourier POVM")

        random = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
        alternative, _ = np.linalg.qr(random)
        if port_fidelity(sites, alternative) > 1 - epsilon + 2e-11:
            raise AssertionError("random interferometer exceeded fidelity bound")
        for k in sorted({1, 2, n // 2, n - 1, n}):
            error = (k - 1) / (n * (n - 1) * (1 + sqrt(1 - k / n)) ** 2)
            close(1 - port_fidelity(modes[:, :k], sites), error, "uniform site code")
            if port_fidelity(alternative[:, :k], sites) > 1 - error + 2e-11:
                raise AssertionError("random site code exceeded fidelity bound")

        # Verify the corrected channel on an independent coherent density
        # matrix. Positive square roots come from the physical jump SVD.
        psi = rng.standard_normal(n) + 1j * rng.standard_normal(n)
        psi /= np.linalg.norm(psi)
        rho = np.outer(psi, psi.conj())
        for detectors, mixing in ((sites, 1 / (n - 1)),
                                  (modes, (sqrt(a) - sqrt(b)) ** 2 / (n - 1))):
            corrected = np.zeros_like(rho)
            for u in detectors.T:
                _, singular, right = np.linalg.svd(jump(u), full_matrices=False)
                polar = (right.conj().T * singular) @ right / sqrt(n - 1)
                corrected += polar @ rho @ polar.conj().T
            diagonal = np.diag(np.diag(detectors.conj().T @ rho @ detectors))
            pinched = detectors @ diagonal @ detectors.conj().T
            close(corrected, (1 - mixing) * rho + mixing * pinched, "pinching")
    print("Polar recovery, site-code fidelities, Fourier optimum and pinching passed.")


if __name__ == "__main__":
    check_constructions()
    check_steiner_geometry()
    check_accuracy()
