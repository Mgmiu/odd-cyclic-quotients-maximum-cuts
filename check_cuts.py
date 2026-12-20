"""Python 3.12+, NumPy and SciPy. Run with assertions enabled."""

from itertools import product
from collections import Counter
from fractions import Fraction
from scipy.optimize import linprog
import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O so that assertions are active.")

stats = Counter()


def packing(T, k, mul, one, n, b):
    # Search for a distribution on closed words s^(k-2) u v.
    # Required mass is b/2, so the average count at each step is <= 2n/b.
    t = len(T)
    columns = set()
    for s, u, v in product(T, repeat=3):
        word = [s] * (k - 2) + [u, v]
        a = one
        for x in word:
            a = mul(a, x)
        if a == one:
            columns.add(tuple(word.count(x) for x in T))
    assert columns
    cols = sorted(columns)
    rows = list(zip(*cols))
    r = linprog(
        [0] * len(cols),
        A_ub=rows,
        b_ub=[2 * n / b] * t,
        A_eq=[[1] * len(cols)],
        b_eq=[1],
    )
    assert r.success
    w = [Fraction(float(x)).limit_denominator(1000000) for x in r.x]
    assert all(x >= 0 for x in w) and sum(w) == 1
    assert sum(x > 0 for x in w) <= t
    for row in rows:
        assert b * sum(a * x for a, x in zip(row, w)) <= 2 * n
    stats["packing"] += 1


def check(name, V, mul, k, phase):
    n = len(V)
    F = [x for x in V if phase(x) == 1]
    M = len(F)
    assert n == k * M and V[0] == mul(V[0], V[0])
    # Fix the identity color to zero and enumerate every other bit.
    X = np.arange(1 << (n - 1), dtype=np.uint32) * 2
    costs = []
    for s in F:
        c = np.zeros(len(X), dtype=np.uint8)
        for j, u in enumerate(V):
            i = V.index(mul(u, s))
            c += ((X >> j) ^ (X >> i)) & 1
        costs.append(n - c)
    # Restrict the candidate color masks by the homomorphism equations.
    # h(xy)=h(x)+h(y) mod 2 for every x,y. The zero map is excluded.
    homs = X[1:]
    for i, x in enumerate(V):
        for j, y in enumerate(V):
            z = V.index(mul(x, y))
            homs = homs[(((homs >> i) ^ (homs >> j) ^ (homs >> z)) & 1) == 0]
    homs = [
        int(h)
        for h in homs
        if any((int(h) >> i) & 1 for i, x in enumerate(V) if phase(x) == 0)
    ]
    for mask in range(1, 1 << M):
        J = [i for i in range(M) if mask >> i & 1]
        t = len(J)
        a = sum((costs[i] for i in J), np.zeros(len(X), dtype=np.int16))
        D = int(a.min())
        # b is twice the sharp lower bound on the number of deleted edges.
        b = max(0, min(n * (2 * t - M), 2 * M * t))
        # Corollary 6 retains the actual completions for each s.
        counts = []
        T = [F[i] for i in J]
        for s in T:
            prefix = V[0]
            for _ in range(k - 2):
                prefix = mul(prefix, s)
            counts.append(
                sum(mul(mul(prefix, u), v) == V[0] for u, v in product(T, repeat=2))
            )
        # local_b is twice e(G) B(T).
        local_b = min(n * min(counts), 2 * M * t)
        assert b <= local_b <= 2 * D <= 2 * M * t
        if local_b > b:
            stats["locally_improved"] += 1
            if local_b == 2 * M * t:
                stats["earlier_exact"] += 1
        if local_b:
            packing(T, k, mul, V[0], n, local_b)
        if b:
            stats["density_packing"] += 1
        if name == "cyclic" and n == 20 and k == 5 and T == [1, 16]:
            assert counts == [2, 1] and D == 8 and local_b == 16
            stats["pentagon_example"] += 1
        stats["instances"] += 1
        if name != "cyclic":
            stats["nonabelian"] += 1
        if M < 2 * t and 2 * (k - 1) * t < k * M:
            stats["intermediate"] += 1
            chars = [
                h // 2
                for h in homs
                if all(not ((h >> V.index(F[i])) & 1) for i in range(M) if i not in J)
            ]
            assert (2 * D == b) == bool(chars)
            if chars:
                stats["rigid"] += 1
                assert len(chars) == 1 and np.flatnonzero(a == D).tolist() == chars
        if 2 * (k - 1) * t > k * M:
            stats["strict"] += 1
            for i in J:
                assert (costs[i][a == D] == M).all()


for n in range(3, 21):
    for k in range(3, n + 1, 2):
        if n % k == 0:
            check(
                "cyclic", list(range(n)), lambda x, y: (x + y) % n, k, lambda x: x % k
            )

# A4 as the semidirect product of F2^2 by a 3-cycle on nonzero vectors.
V = list(product(range(4), range(3)))


def alt(x, y):
    v, i = x
    w, j = y
    for _ in range(i):
        w = (0, 2, 3, 1)[w]
    return (v ^ w, (i + j) % 3)


check("A4", V, alt, 3, lambda x: x[1])

# S3 x Z3, with the first two coordinates representing the dihedral group.
V = list(product(range(3), range(2), range(3)))


def direct(x, y):
    v, i, j = x
    w, a, b = y
    return ((v + (-1) ** i * w) % 3, i ^ a, (j + b) % 3)


check("S3 x Z3", V, direct, 3, lambda x: x[2])
expected = dict(
    instances=237, nonabelian=78, intermediate=43, rigid=6, strict=45, packing=165,
    density_packing=96, locally_improved=71, earlier_exact=35, pentagon_example=1
)
assert stats == expected, stats
for key in expected:
    print(key, stats[key])
