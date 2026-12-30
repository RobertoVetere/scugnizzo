"""Task battery. Each task returns (X, Y): X tokens (B, T), Y targets (B, T) with -1 where unscored.
Y[b, t] is what the program must output at position t (usually the next token).

Known-solvable tasks anchor the search; 'open' tasks have no known solution in this primitive set."""
import os
import numpy as np

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "input.txt")


def copy(n, rng):
    X, Y = [], []
    for _ in range(n):
        s = list(rng.choice(60, 12, replace=False)); seq = s + [99] + s
        y = [-1] * 13 + s[1:] + [-1]
        X.append(seq); Y.append(y)
    return np.array(X), np.array(Y)


def recall(n, rng, gap=False):
    X, Y = [], []
    for _ in range(n):
        k = rng.choice(64, 8, replace=False); v = rng.integers(64, 128, 8); seq = []
        for a, b in zip(k, v):
            seq += [a, int(rng.integers(128, 144)), b] if gap else [a, b]
        seq += list(rng.integers(128, 144, 8)); y = [-1] * len(seq)
        for i in rng.choice(8, 6, replace=False):
            seq.append(k[i]); y.append(v[i])
        X.append(seq); Y.append(y)
    return np.array(X), np.array(Y)


def pairkey(n, rng):
    X, Y = [], []
    for _ in range(n):
        a = rng.choice(64, 4, replace=False); b = rng.choice(64, 2, replace=False)
        keys = [(x, z) for x in a for z in b]; rng.shuffle(keys); v = rng.integers(64, 128, 8); seq = []
        for (x, z), val in zip(keys, v):
            seq += [x, z, val]
        seq += list(rng.integers(128, 144, 6)); y = [-1] * len(seq)
        for i in rng.choice(8, 5, replace=False):
            seq += [keys[i][0], keys[i][1]]; y += [-1, v[i]]
        X.append(seq); Y.append(y)
    return np.array(X), np.array(Y)


def hops(n, rng, k=2):
    """k-hop chains a0->a1->...->ak given as shuffled premise pairs, with dead-end distractors."""
    X, Y = [], []
    for _ in range(n):
        chains = [list(rng.permutation(np.arange(64)))[:k + 1] for _ in range(3)]
        chains = [[int(c[j]) + 64 * j for j in range(k + 1)] for c in chains]
        prem = [(c[j], c[j + 1]) for c in chains for j in range(k)]
        prem += [(int(rng.integers(0, 64)) + 64 * int(rng.integers(0, k)), 300 + int(rng.integers(0, 6))) for _ in range(3)]
        rng.shuffle(prem); seq = [t for p in prem for t in p]; y = [-1] * len(seq)
        for c in chains:
            seq.append(c[0]); y.append(c[-1])
        X.append(seq); Y.append(y)
    return np.array(X), np.array(Y)


def count(n, rng):
    X = rng.integers(0, 5, (n, 30)); Y = np.zeros_like(X)
    for b in range(n):
        seen = {}
        for t in range(30):
            Y[b, t] = 1000 + seen.get(X[b, t], 0); seen[X[b, t]] = seen.get(X[b, t], 0) + 1
    Y[:, :5] = -1
    return X, Y


def prevprev(n, rng):
    """Target: the token that came right BEFORE the previous occurrence of the current token."""
    X = rng.integers(0, 12, (n, 40)); Y = np.full_like(X, -1)
    for b in range(n):
        last = {}
        for t in range(40):
            p = last.get(X[b, t])
            if p is not None and p > 0:
                Y[b, t] = X[b, p - 1]
            last[X[b, t]] = t
    return X, Y


def majority(n, rng):
    """OPEN: most frequent token so far (ties -> most recent)."""
    X = rng.integers(0, 4, (n, 30)); Y = np.full_like(X, -1)
    for b in range(n):
        c = {}
        for t in range(30):
            c[X[b, t]] = c.get(X[b, t], 0) + 1
            if t >= 6:
                best = max(c.values()); cands = [k for k, v in c.items() if v == best]
                Y[b, t] = max(cands, key=lambda k: max(i for i in range(t + 1) if X[b, i] == k))
    return X, Y


_TEXT = None


def text(n, rng):
    """OPEN: real text (Shakespeare), predict the next character. Scored on the second half of each window."""
    global _TEXT
    if _TEXT is None:
        raw = open(DATA).read(); chars = sorted(set(raw))
        _TEXT = np.array([chars.index(c) for c in raw], dtype=np.int64)
    L = 96; ix = rng.integers(0, len(_TEXT) - L - 1, n)
    X = np.stack([_TEXT[i:i + L] for i in ix]); Y = np.stack([_TEXT[i + 1:i + L + 1] for i in ix])
    Y[:, :L // 2] = -1
    return X, Y


TASKS = {
    "copy": copy,
    "recall": recall,
    "gap": lambda n, r: recall(n, r, gap=True),
    "pairkey": pairkey,
    "twohop": lambda n, r: hops(n, r, 2),
    "threehop": lambda n, r: hops(n, r, 3),
    "count": count,
    "prevprev": prevprev,
    "majority": majority,
    "text": text,
}
OPEN = {"majority", "text"}
