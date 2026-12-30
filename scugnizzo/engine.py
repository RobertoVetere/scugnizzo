"""Scugnizzo engine: random programs over low-level sequence primitives.

Types
  S  token sequence      (B, T) int, -1 = null
  M  relation matrix     (B, T, T) bool, M[b, t, s]: relation between query position t and key position s
  I  index sequence      (B, T) int, -1 = invalid
  N  number sequence     (B, T) int

A program is a nested tuple (op, *args). Leaves and integer parameters are plain values.
Causality: selections only look at key positions s < t, reads never go past t.
"""
import random
import numpy as np

SHIFTS = (1, 2, 3)
OFFSETS = (-2, -1, 1, 2)
MODS = (2, 3)

# op name -> (return type, argument types). 'k:<tuple>' means an integer parameter drawn from that tuple.
OPS = {
    "X": ("S", ()),
    "SHIFT": ("S", ("S", "k:SHIFTS")),
    "GATHER": ("S", ("S", "I")),
    "NUMTOK": ("S", ("N",)),
    "EQ": ("M", ("S", "S")),
    "AND": ("M", ("M", "M")),
    "OR": ("M", ("M", "M")),
    "NOT": ("M", ("M",)),
    "POSMOD": ("M", ("k:MODS", "k:MODS")),          # s % m == r
    "SAMEMOD": ("M", ("k:MODS",)),                  # s % m == t % m
    "FIRST": ("I", ("M",)),
    "LAST": ("I", ("M",)),
    "SELF": ("I", ()),
    "OFFSET": ("I", ("I", "k:OFFSETS")),
    "COUNT": ("N", ("M",)),
}
PARAMS = {"SHIFTS": SHIFTS, "OFFSETS": OFFSETS, "MODS": MODS}
BY_TYPE = {}
for _op, (_rt, _args) in OPS.items():
    BY_TYPE.setdefault(_rt, []).append(_op)
LEAVES = {"S": ["X"], "I": ["SELF"], "M": ["SAMEMOD", "POSMOD"], "N": []}


def random_program(rtype, depth, rng):
    """Grow a random typed program; near the depth limit prefer leaves."""
    choices = BY_TYPE[rtype]
    if depth <= 1 and LEAVES[rtype]:
        choices = LEAVES[rtype]
    op = rng.choice(choices)
    args = []
    for a in OPS[op][1]:
        if a.startswith("k:"):
            args.append(rng.choice(PARAMS[a[2:]]))
        else:
            args.append(random_program(a, depth - 1, rng))
    return (op, *args)


def nodes(prog, path=()):
    """Yield (path, subprogram, type) for every program node."""
    op = prog[0]
    yield path, prog, OPS[op][0]
    for i, (a, at) in enumerate(zip(prog[1:], OPS[op][1])):
        if not at.startswith("k:"):
            yield from nodes(a, path + (i + 1,))


def replace(prog, path, new):
    if not path:
        return new
    i = path[0]
    lst = list(prog)
    lst[i] = replace(prog[i], path[1:], new)
    return tuple(lst)


def size(prog):
    return sum(1 for _ in nodes(prog))


def depth(prog):
    return 1 + max((depth(a) for a, at in zip(prog[1:], OPS[prog[0]][1]) if not at.startswith("k:")), default=0)


def mutate(prog, rng, others=()):
    """Subtree replacement, parameter tweak, or crossover with another program."""
    r = rng.random()
    all_nodes = list(nodes(prog))
    if r < 0.2:  # tweak an integer parameter
        params = []
        for path, sub, _ in all_nodes:
            for i, at in enumerate(OPS[sub[0]][1]):
                if at.startswith("k:"):
                    params.append((path, i + 1, at[2:]))
        if params:
            path, i, kind = rng.choice(params)
            sub = dict(((p, s) for p, s, _ in all_nodes))[path]
            lst = list(sub); lst[i] = rng.choice(PARAMS[kind])
            return replace(prog, path, tuple(lst))
    if r < 0.45 and others:  # crossover: graft a same-typed subtree from another program
        path, sub, t = rng.choice(all_nodes)
        donor = [s for _, s, dt in nodes(rng.choice(others)) if dt == t]
        if donor:
            new = replace(prog, path, rng.choice(donor))
            if depth(new) <= 8:
                return new
    path, sub, t = rng.choice(all_nodes)
    new = replace(prog, path, random_program(t, rng.randint(1, 4), rng))
    return new if depth(new) <= 8 else prog


# ----------------------------------------------------------------------------- evaluation
class Evaluator:
    """Evaluates programs on one batch of sequences, caching shared subprograms."""

    def __init__(self, X):
        self.X = X
        self.B, self.T = X.shape
        t = np.arange(self.T)
        self.causal = (t[None, :] < t[:, None])[None]            # s < t
        self.pos = t
        self.cache = {}

    def run(self, prog):
        key = prog
        if key in self.cache:
            return self.cache[key]
        op = prog[0]; a = prog[1:]; B, T = self.B, self.T
        if op == "X":
            out = self.X
        elif op == "SHIFT":
            s = self.run(a[0]); k = a[1]
            out = np.full_like(s, -1); out[:, k:] = s[:, :-k]
        elif op == "GATHER":
            s = self.run(a[0]); idx = self.run(a[1])
            ok = (idx >= 0) & (idx <= self.pos[None])
            out = np.where(ok, np.take_along_axis(s, np.clip(idx, 0, T - 1), 1), -1)
        elif op == "NUMTOK":
            out = 1000 + self.run(a[0])
        elif op == "EQ":
            p, q = self.run(a[0]), self.run(a[1])
            out = (p[:, :, None] == q[:, None, :]) & (p[:, :, None] >= 0)
        elif op == "AND":
            out = self.run(a[0]) & self.run(a[1])
        elif op == "OR":
            out = self.run(a[0]) | self.run(a[1])
        elif op == "NOT":
            out = ~self.run(a[0])
        elif op == "POSMOD":
            m, r = a[0], a[1] % a[0]
            out = np.broadcast_to((self.pos % m == r)[None, None, :], (B, T, T))
        elif op == "SAMEMOD":
            m = a[0]
            out = np.broadcast_to((self.pos[:, None] % m == self.pos[None, :] % m)[None], (B, T, T))
        elif op in ("FIRST", "LAST"):
            m = self.run(a[0]) & self.causal
            has = m.any(2)
            if op == "FIRST":
                idx = m.argmax(2)
            else:
                idx = T - 1 - m[:, :, ::-1].argmax(2)
            out = np.where(has, idx, -1)
        elif op == "SELF":
            out = np.broadcast_to(self.pos[None], (B, T))
        elif op == "OFFSET":
            idx = self.run(a[0]); k = a[1]
            out = np.where(idx >= 0, idx + k, -1)
            out = np.where((out >= 0) & (out <= self.pos[None]), out, -1)
        elif op == "COUNT":
            out = (self.run(a[0]) & self.causal).sum(2)
        else:
            raise ValueError(op)
        self.cache[key] = out
        return out


def score(prog, ev, Y):
    """Accuracy of the program's output on target positions (Y >= 0)."""
    out = ev.run(prog)
    mask = Y >= 0
    return float((out[mask] == Y[mask]).mean())
