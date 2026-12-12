"""Small-instance oracle for cancellation depth. Not a space-efficient simulator.
Layers are 0-1 matrices. Each entry is one edge. Labels inside a layer are 0..w-1.
"""
from functools import lru_cache
from itertools import product
from math import comb
from random import Random


def eye(w):
    return tuple(tuple(int(i == j) for j in range(w)) for i in range(w))


def mul(x, y, binary=False):
    return tuple(tuple(sum(a*b for a, b in zip(row, col)) % 2 if binary
                       else sum(a*b for a, b in zip(row, col)) for col in zip(*y))
                 for row in x)


def prod(ms, binary=False):
    z = eye(len(ms[0]))
    for m in ms:
        z = mul(z, m, binary)
    return z


def depth(layers, k):
    """Minimum height for equal-size chunks (last may be shorter)."""
    @lru_cache(None)
    def interval(a, b):
        if b == a+1:
            return 0, layers[a]
        best = b-a
        answer = None
        for stride in range(1, b-a):
            cost = 1
            q = eye(len(layers[0]))
            for start in range(a, b, stride):
                h, block = interval(start, min(start+stride, b))
                cost = max(cost, h+1)
                if cost >= best:
                    break
                q = mul(q, block)
            else:
                if max(map(max, q)) <= k:
                    best = cost
                    answer = tuple(tuple(a % 2 for a in row) for row in q)
        assert answer is not None
        return best, answer
    return interval(0, len(layers))


def paths(layers, s, t):
    for mid in product(range(len(layers[0])), repeat=len(layers)-1):
        p = (s,) + mid + (t,)
        if all(m[p[i]][p[i+1]] for i, m in enumerate(layers)):
            yield mid


def trial_hash(layers, s, t, k):
    # For small examples test by exact sets rather than NL reachability.
    w = len(layers[0])
    length = max(1, (w-1).bit_length()) * (len(layers)-1)
    strings = list(paths(layers, s, t))
    if len(strings) > k:
        # Exercise the over-budget branch as well.
        strings = strings[:k+1]
    codes = [sum(x << (j*max(1, (w-1).bit_length())) for j, x in enumerate(p)) for p in strings]
    b = 1 + comb(k, 2)*length
    primes = []
    m = 1
    while len(primes) < b:
        m += 1
        if any(m % p == 0 for p in primes):
            continue
        primes.append(m)
        residues = set(x % m for x in codes)
        if len(residues) > k:
            return None
        if len(residues) == len(codes):
            return len(residues)
    return None


if __name__ == '__main__':
    matrices = [tuple(zip(bits[:2], bits[2:])) for bits in product(range(2), repeat=4)]
    for ms in product(matrices, repeat=3):
        h, ans = depth(ms, 2)
        assert ans == prod(ms, True)
        q = prod(ms)
        for s, t in product(range(2), repeat=2):
            assert trial_hash(ms, s, t, 2) == (q[s][t] if q[s][t] <= 2 else None)
    print("4096 exhaustive chains and 16384 threshold tests passed")
    rng = Random(53)
    for _ in range(100):
        w = rng.randrange(2, 6)
        ms = [tuple(tuple(rng.randrange(2) for _ in range(w)) for _ in range(w))
              for _ in range(rng.randrange(2, 11))]
        h, ans = depth(ms, w)
        assert ans == prod(ms, True)
    print("100 random chains passed")
    w = 8
    M = tuple(tuple(int(i != j) for j in range(w)) for i in range(w))
    C = tuple(tuple(int(i == j or (i, j) == (0, 1)) for j in range(w)) for i in range(w))
    assert mul(M, M, True) == eye(w)
    ms = [M, mul(M, C, True)]*31
    h, ans = depth(ms, 32)
    assert h == 2 and ans == C
    print("62 invertible layers, K=32, paths(0,1) =",prod(ms)[0][1], "height =", h)
    for t in (2, 4, 8, 16, 32, 64):
        w = 5
        ms = [((1,)*w,)*w]*t
        h, ans = depth(ms, w)
        assert h == t.bit_length()-1 and ans == ms[0]
        print("all-ones, K=5, T =", t, "height =", h)


def lift(a):
    n = len(a)
    w = 4*n+1
    return tuple(tuple(1 ^ int(i < 4*n and j < 4*n and i%4 in (0, 1)
                               and j%4 in (1, 2) and a[i//4][j//4])
                       for j in range(w)) for i in range(w))


if __name__ == '__main__':
    for a, b in product(matrices, repeat=2):
        assert mul(lift(a), lift(b), True) == lift(mul(a, b, True))
    for ms in product(matrices, repeat=3):
        q = mul(mul(lift(ms[0]), lift(ms[1])), lift(ms[2]))
        assert min(map(min, q)) >= 3**2
        expected = prod(ms, True)
        for i,j in product(range(2), repeat=2):
            assert q[4*i][4*j+1] % 2 == 1-expected[i][j]
    print("256 lifted product identities and 4096 dense chain checks passed")


def sparse(a):
    w = len(a)
    k = (w-1).bit_length()
    safe = [i for i in range(w) if i%4 == 3 or i == w-1]
    # Internal vertex (root, binary-tree label); (i,0) on a private chain.
    start = [(i,) for i in range(w)]
    rows = [[(i,j) for i in range(w) for j in range(1 << d, 2 << d)]
            + [(i,0) for i in safe] for d in range(k+1)]
    layers = [start]+rows+list(reversed(rows))+[start]
    edges = []
    for t, layer in enumerate(layers[:-1]):
        def nexts(v):
            if t == 0:
                return [(v[0],1)] + ([(v[0],0)] if v[0] in safe else [])
            i,j = v
            if t == len(layers)-2:
                return [(i,)]
            if j == 0:
                return [v]
            if t <= k:
                return [(i,2*j),(i,2*j+1)]
            if t == k+1:
                b = j-(1 << k)
                if b < w and a[i][b] and not (i == b and i in safe):
                    return [(b,(1 << k)+i)]
                return []
            return [(i,j//2)]
        e = {v:nexts(v) for v in layer}
        incoming = {u:0 for u in layers[t+1]}
        for vs in e.values():
            assert len(vs) <= 2
            for u in vs:
                incoming[u] += 1
        assert max(incoming.values()) <= 2
        edges.append(e)
    return edges, safe


if __name__ == '__main__':
    for a in matrices:
        b = lift(a)
        edges, safe = sparse(b)
        g = len(edges)
        for i in range(len(b)):
            counts = {(i,):1}
            for e in edges:
                nxt = {}
                for v,c in counts.items():
                    for u in e[v]:
                        nxt[u] = nxt.get(u,0)+c
                counts = nxt
            assert tuple(counts.get((j,),0) for j in range(len(b))) == b[i]
        long = edges + sparse(lift(matrices[7]))[0] + sparse(lift(matrices[13]))[0]
        for t in range(g+1):
            for i in safe:
                active = {(i,0) if t%g else (i,)}
                for s in range(t, 3*g):
                    nxt = set()
                    for v in active:
                        nxt.symmetric_difference_update(long[s][v])
                    active = nxt
                    if s+1-t >= 2*g:
                        assert all(((j,0) if (s+1)%g else (j,)) in active for j in safe)
    print("16 degree-two gadgets, exact counts, degrees and marked pairs passed")
