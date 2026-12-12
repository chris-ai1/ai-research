"""Small exact checks for the dyadic rank construction. Uses memory freely.
Matrices are tuples of rows, least significant bit = column zero.
"""
from functools import cache
from itertools import permutations, product
from random import Random


def xor(xs):
    ans = 0
    for x in xs:
        ans ^= x
    return ans


def bit(x, j):
    return x >> j & 1


def dot(x, y):
    return (x & y).bit_count() & 1


def transpose(a, n):
    return tuple(sum(bit(row, j) << i for i, row in enumerate(a)) for j in range(n))


def pivots(rows):
    basis = {}
    for i, x in enumerate(rows):
        while x:
            j = x.bit_length() - 1
            if j not in basis:
                basis[j] = x
                yield i
                break
            x ^= basis[j]


def poly_mul(x, y):
    return xor(x << i for i in range(y.bit_length()) if bit(y, i))


def poly_det(a):
    # For small tests only. In the space argument use the determinant recurrence.
    ans = 0
    for p in permutations(range(len(a))):
        term = 1
        for i, j in enumerate(p):
            term = poly_mul(term, a[i][j])
        ans ^= term
    return ans


def compressed(a, n, k):
    return [[xor(1 << ((i+1)*u + (j+1)*v)
                 for u, row in enumerate(a) for v in range(n) if bit(row, v))
             for j in range(k)] for i in range(k)]


def rank_test(a, n, k):
    return any(poly_det(compressed(a[:s], n, k)) for s in range(k, len(a)+1))


def det_series(a):
    # Compute det(I + t A) by closed walks, truncating after t^k.
    k = len(a)
    out = [1] + [0]*k
    for h in range(k):
        walk = [int(i == h) for i in range(k)]
        f = [1]
        for length in range(1, k+1):
            nxt = [xor(poly_mul(walk[i], a[i][j]) for i in range(h, k))
                   for j in range(k)]
            f.append(nxt[h])
            walk = [v if i > h else 0 for i, v in enumerate(nxt)]
        out = [xor(poly_mul(out[j], f[i-j]) for j in range(i+1)) for i in range(k+1)]
    return out[k]


@cache
def factors(a, n):
    # Binary CUR via greedy independent rows and columns, and inverse by cofactors.
    rows = tuple(pivots(a))
    cols = tuple(pivots(transpose(a, n)))
    core = [[bit(a[i], j) for j in cols] for i in rows]
    assert poly_det(core) == 1
    terms = []
    for j, c in enumerate(cols):
        left = sum(bit(row, c) << i for i, row in enumerate(a))
        right = xor(a[u] for i, u in enumerate(rows)
                    if poly_det([row[:j] + row[j+1:] for l, row in enumerate(core) if l != i]))
        terms.append((left, right))
    assert tuple(xor(y for x, y in terms if bit(x, i)) for i in range(len(a))) == a
    return terms


def dyadic(a, x, y):
    # x^T (I+A)^(-1) y for strictly upper triangular A.
    if len(a) == 1:
        return x & y
    m = len(a)//2
    mask = (1 << m)-1
    left = tuple(v & mask for v in a[:m])
    right = tuple(v >> m for v in a[m:])
    cross = tuple(v >> m for v in a[:m])
    return (dyadic(left, x & mask, y & mask) ^ dyadic(right, x >> m, y >> m)
            ^ xor(dyadic(left, x & mask, u) & dyadic(right, v, y >> m)
                  for u, v in factors(cross, len(right))))


def direct(a, x, y):
    for i, row in enumerate(a):
        if bit(x, i):
            x ^= row
    return dot(x, y)


def apply_perm(v, p):
    return sum(bit(v, i) << j for i, j in enumerate(p))


def interactions(layers, x, y):
    # Each step sends x to xP + sum_i (x u_i) v_i.
    events = [(t, u, v) for t, (_, corrections) in enumerate(layers)
              for u, v in corrections]

    def row(t, v):
        result = 0
        for j, (s, u, _) in enumerate(events):
            if s > t:
                z = v
                for l in range(t+1, s):
                    z = apply_perm(z, layers[l][0])
                result ^= dot(z, u) << j
        for l in range(t+1, len(layers)):
            v = apply_perm(v, layers[l][0])
        return result, dot(v, y)

    b, base = row(-1, x)
    a, c =  [], 0
    for i, (t, _, v) in enumerate(events):
        r, f = row(t, v)
        a.append(r)
        c ^= f << i
    return base ^ (dyadic(tuple(a), b, c) if a else 0)


if __name__ == "__main__":
    rng = Random(53)
    for a in product(range(8), repeat=3):
        rank = len(tuple(pivots(a)))
        for k in range(1, 4):
            assert rank_test(a, 3, k) == (rank >= k)
            z = compressed(a, 3, k)
            assert det_series(z) == poly_det(z)
    print("512 binary matrices, 1536 threshold and determinant checks passed")
    for e in range(1 << 15):
        a = tuple(((e >> (i*(11-i)//2)) & ((1 << (5-i))-1)) << (i+1)
                  for i in range(6))
        assert dyadic(a, 1, 32) == direct(a, 1, 32)
    print("32768 ordered 6-vertex DAGs passed")
    for _ in range(500):
        w = rng.randrange(1, 10)
        def vec():
            return rng.randrange(1 << w)
        x, y = vec(), vec()
        layers = [(rng.sample(range(w), w), [(vec(), vec()) for _ in range(rng.randrange(4))])
                  for _ in range(rng.randrange(1, 10))]
        z = x
        for p, corrections in layers:
            z = apply_perm(z, p) ^ xor(v for u, v in corrections if dot(z, u))
        assert interactions(layers, x, y) == dot(z, y)
    print("500 permutation-plus-correction chains passed")
