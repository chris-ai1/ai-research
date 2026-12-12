"""Reference implementation for ParityCheckpoint. Matrix rows are packed low bit first.
The verifier rereads input, keeping only a constant number of field and index registers.
Only the test harness and the independent reference computation store whole vectors.
"""
from itertools import product
from random import Random


def modulus(k):
    # First monic degree-k polynomial with no monic divisor of degree 1..k//2.
    for p in range(1 << k, 2 << k):
        for d in range(2, 1 << (1 + k // 2)):
            s = p
            while s.bit_length() >= d.bit_length():
                s ^= d << (s.bit_length() - d.bit_length())
            if s == 0:
                break
        else:
            return p
    raise AssertionError("no irreducible polynomial")


def solve(blocks, w, k, source, target):
    """Return one parity bit or None if no checked point exists at this k."""
    p = modulus(k)
    q = 1 << k

    def times(a, b):
        z = 0
        while b:
            if b & 1:
                z ^= a
            b >>= 1
            a <<= 1
            if a >= q:
                a ^= p
        return z

    def row_hash(t, i, a):
        z = 0
        for j in reversed(range(w)):
            z = times(z, a) ^ ((blocks[t][i] >> j) & 1)
        return z

    def decoder(t, a, j):
        for d in range(q):
            for i in range(w):
                if ((d & row_hash(t, i, a)).bit_count() & 1) != ((blocks[t][i] >> j) & 1):
                    break
            else:
                return d
        return None

    if not blocks:
        return int(source == target)
    for t in range(len(blocks)):
        for a in range(q):
            if all(decoder(t, a, j) is not None for j in range(w)):
                break
        else:
            return None
        if t == 0:
            z = row_hash(0, source, a)
        else:
            z = 0
            for i in range(w):
                d = decoder(t - 1, prev, i)
                if (d & saved).bit_count() & 1:
                    z ^= row_hash(t, i, a)
        prev, saved = a, z
    return (decoder(t, prev, target) & saved).bit_count() & 1


def direct(blocks, w, source, target):
    v = 1 << source
    for m in blocks:
        u = 0
        for i in range(w):
            if v >> i & 1:
                u ^= m[i]
        v = u
    return v >> target & 1


if __name__ == "__main__":
    count = 0
    for pair in product(product(range(4), repeat=2), repeat=2):
        for s, t in product(range(2), repeat=2):
            assert solve(pair, 2, 4, s, t) == direct(pair, 2, s, t)
            count += 1
    assert solve([(1, 2)], 2, 1, 0, 0) is None
    print(count, "exhaustive cases passed, one-bit identity rejected")
    rng = Random(53)
    for _ in range(40):
        chain = []
        for _ in range(6):
            a, b = rng.randrange(16), rng.randrange(16)
            chain.append([rng.choice((0, a, b, a ^ b)) for _ in range(4)])
        s, t = rng.randrange(4), rng.randrange(4)
        assert solve(chain, 4, 5, s, t) == direct(chain, 4, s, t)
    print("40 rank <= 2 chains passed")
    # Dense 17-bit rows, 7-bit checkpoints, exponentially many paths.
    for width in (16, 17):
        chain = [[(1 << width) - 1] * width] * 8
        assert solve(chain, width, 1 + width.bit_length(), 0, 0) == width % 2
    print("dense even and odd cases passed")
