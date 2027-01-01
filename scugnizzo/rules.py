"""Scugnizzo v2: evolve whole learning algorithms from basic math operations.

A learner is three instruction lists over registers:
  Setup()      runs once per task (e.g. initialise weights)
  Predict()    reads the input in V0, must write its prediction to S1 (class 1 if S1 > 0)
  Learn()      runs after Predict on a training example, with the label (0/1) in S0
Registers: S (scalars), V (vectors of size D), M (D x D matrices). Memory persists across examples,
so whatever the program stores is its "model". Nothing tells it to use gradients.

Every program is run on K task instances at once (vectorised), trained online in one pass over a few
examples, then scored on unseen test examples of those tasks."""
import ast, json, os, random, time
import numpy as np

D = 16
NS, NV, NM = 5, 4, 1
ROOT = os.path.join(os.path.dirname(__file__), "..")

# op -> argument kinds: s=scalar reg, v=vector reg, m=matrix reg, c=float constant. First arg is the destination.
OPS = {
    "S_ADD": "sss", "S_SUB": "sss", "S_MUL": "sss", "S_DIV": "sss", "S_MAX": "sss", "S_MIN": "sss",
    "S_CONST": "sc", "S_ABS": "ss", "S_SIG": "ss", "S_TANH": "ss", "S_SIGN": "ss", "S_HEAVI": "ss",
    "V_ADD": "vvv", "V_SUB": "vvv", "V_MUL": "vvv", "V_SCALE": "vsv", "V_DOT": "svv", "V_NORM": "sv",
    "V_MEAN": "sv", "V_RELU": "vv", "V_SIGN": "vv", "V_TANH": "vv", "V_GAUSS": "vc", "V_FILL": "vc",
    "M_MATVEC": "vmv", "M_TMATVEC": "vmv", "M_OUTER": "mvv", "M_ADD": "mmm", "M_SCALE": "msm", "M_GAUSS": "mc",
}
NREG = {"s": NS, "v": NV, "m": NM}
CONSTS = (-1.0, -0.1, -0.01, 0.01, 0.1, 0.5, 1.0, 2.0)


RANDOM_OPS = ("V_GAUSS", "M_GAUSS")


def rand_instr(rng, allow_random=False):
    op = rng.choice([o for o in OPS if allow_random or o not in RANDOM_OPS])
    args = [rng.choice(CONSTS) if k == "c" else rng.randrange(NREG[k]) for k in OPS[op]]
    return (op, *args)


def rand_program(rng):
    """Random but viable: Predict reads V0 and writes S1, Learn reads the label S0. Everything else is random."""
    setup = tuple(rand_instr(rng, True) for _ in range(rng.randint(0, 3)))
    predict = [rand_instr(rng) for _ in range(rng.randint(0, 4))]
    predict.append(rng.choice([("V_DOT", 1, rng.randrange(1, NV), 0), ("V_MEAN", 1, 0), ("V_NORM", 1, 0)]))
    if rng.random() < 0.5:
        predict.insert(rng.randint(0, len(predict) - 1), rand_instr(rng))
    learn = [rand_instr(rng) for _ in range(rng.randint(0, 5))]
    while True:
        op = rng.choice(list(OPS)); kinds = OPS[op]; srcs = [k for k in range(1, len(kinds)) if kinds[k] == "s"]
        if srcs: break
    ins = [rng.choice(CONSTS) if k == "c" else rng.randrange(NREG[k]) for k in kinds]; ins[rng.choice(srcs)] = 0
    learn.insert(rng.randint(0, len(learn)), (op, *ins))
    return (setup, tuple(predict), tuple(learn))


def mutate(prog, rng):
    f = rng.randrange(3); fn = list(prog[f]); r = rng.random()
    if r < 0.3 and len(fn) < 12:
        fn.insert(rng.randint(0, len(fn)), rand_instr(rng, f == 0))
    elif r < 0.5 and fn:
        fn.pop(rng.randrange(len(fn)))
    elif fn:
        i = rng.randrange(len(fn)); ins = list(fn[i]); j = rng.randrange(len(ins))
        if j == 0:
            fn[i] = rand_instr(rng, f == 0)
        else:
            k = OPS[ins[0]][j - 1]
            ins[j] = rng.choice(CONSTS) if k == "c" else rng.randrange(NREG[k]); fn[i] = tuple(ins)
    else:
        fn.append(rand_instr(rng, f == 0))
    out = list(prog); out[f] = tuple(fn); return tuple(out)


def execute(fn, S, Vr, Mr, rng):
    for ins in fn:
        op, a = ins[0], ins[1:]
        if op == "S_ADD": S[:, a[0]] = S[:, a[1]] + S[:, a[2]]
        elif op == "S_SUB": S[:, a[0]] = S[:, a[1]] - S[:, a[2]]
        elif op == "S_MUL": S[:, a[0]] = S[:, a[1]] * S[:, a[2]]
        elif op == "S_DIV": S[:, a[0]] = S[:, a[1]] / np.where(np.abs(S[:, a[2]]) < 1e-6, 1e-6, S[:, a[2]])
        elif op == "S_MAX": S[:, a[0]] = np.maximum(S[:, a[1]], S[:, a[2]])
        elif op == "S_MIN": S[:, a[0]] = np.minimum(S[:, a[1]], S[:, a[2]])
        elif op == "S_CONST": S[:, a[0]] = a[1]
        elif op == "S_ABS": S[:, a[0]] = np.abs(S[:, a[1]])
        elif op == "S_SIG": S[:, a[0]] = 1 / (1 + np.exp(-np.clip(S[:, a[1]], -30, 30)))
        elif op == "S_TANH": S[:, a[0]] = np.tanh(S[:, a[1]])
        elif op == "S_SIGN": S[:, a[0]] = np.sign(S[:, a[1]])
        elif op == "S_HEAVI": S[:, a[0]] = (S[:, a[1]] > 0).astype(np.float32)
        elif op == "V_ADD": Vr[:, a[0]] = Vr[:, a[1]] + Vr[:, a[2]]
        elif op == "V_SUB": Vr[:, a[0]] = Vr[:, a[1]] - Vr[:, a[2]]
        elif op == "V_MUL": Vr[:, a[0]] = Vr[:, a[1]] * Vr[:, a[2]]
        elif op == "V_SCALE": Vr[:, a[0]] = S[:, a[1], None] * Vr[:, a[2]]
        elif op == "V_DOT": S[:, a[0]] = (Vr[:, a[1]] * Vr[:, a[2]]).sum(1)
        elif op == "V_NORM": S[:, a[0]] = np.sqrt((Vr[:, a[1]] ** 2).sum(1))
        elif op == "V_MEAN": S[:, a[0]] = Vr[:, a[1]].mean(1)
        elif op == "V_RELU": Vr[:, a[0]] = np.maximum(Vr[:, a[1]], 0)
        elif op == "V_SIGN": Vr[:, a[0]] = np.sign(Vr[:, a[1]])
        elif op == "V_TANH": Vr[:, a[0]] = np.tanh(Vr[:, a[1]])
        elif op == "V_GAUSS": Vr[:, a[0]] = rng.normal(0, abs(a[1]), Vr[:, a[0]].shape)
        elif op == "V_FILL": Vr[:, a[0]] = a[1]
        elif op == "M_MATVEC": Vr[:, a[0]] = np.einsum("kij,kj->ki", Mr[:, a[1]], Vr[:, a[2]])
        elif op == "M_TMATVEC": Vr[:, a[0]] = np.einsum("kji,kj->ki", Mr[:, a[1]], Vr[:, a[2]])
        elif op == "M_OUTER": Mr[:, a[0]] = Vr[:, a[1], :, None] * Vr[:, a[2], None, :]
        elif op == "M_ADD": Mr[:, a[0]] = Mr[:, a[1]] + Mr[:, a[2]]
        elif op == "M_SCALE": Mr[:, a[0]] = S[:, a[1], None, None] * Mr[:, a[2]]
        elif op == "M_GAUSS": Mr[:, a[0]] = rng.normal(0, abs(a[1]), Mr[:, a[0]].shape)
    np.clip(S, -1e4, 1e4, out=S); np.clip(Vr, -1e4, 1e4, out=Vr); np.clip(Mr, -1e4, 1e4, out=Mr)
    np.nan_to_num(S, copy=False); np.nan_to_num(Vr, copy=False); np.nan_to_num(Mr, copy=False)


def viable(prog):
    """Predict must read the input (V0) and write S1; Learn must read the label (S0). Otherwise skip."""
    setup, predict, learn = prog
    reads_x = any(OPS[i[0]][k] == "v" and i[k + 1] == 0 for i in predict for k in range(1, len(OPS[i[0]])))
    writes_p = any(OPS[i[0]][0] == "s" and i[1] == 1 for i in predict)
    if any(i[0] in RANDOM_OPS for i in predict + learn):
        return False
    reads_y = any(OPS[i[0]][k] == "s" and i[k + 1] == 0 for i in learn for k in range(1, len(OPS[i[0]])))
    return reads_x and writes_p and reads_y


def run_learner(prog, task, seed=0, smooth=False):
    """task = (Xtr, ytr, Xte, yte) with leading dim K. Returns test accuracy per task instance."""
    Xtr, ytr, Xte, yte = task; K = Xtr.shape[0]; rng = np.random.default_rng(seed)
    S = np.zeros((K, NS), np.float32); Vr = np.zeros((K, NV, D), np.float32); Mr = np.zeros((K, NM, D, D), np.float32)
    setup, predict, learn = prog
    execute(setup, S, Vr, Mr, rng)
    for i in range(Xtr.shape[1]):
        Vr[:, 0] = Xtr[:, i]; execute(predict, S, Vr, Mr, rng)
        S[:, 0] = ytr[:, i]; execute(learn, S, Vr, Mr, rng)
    hits = np.zeros(K); preds = np.zeros((K, Xte.shape[1]))
    for i in range(Xte.shape[1]):
        Vr[:, 0] = Xte[:, i]; execute(predict, S, Vr, Mr, rng)
        hits += (S[:, 1] > 0) == (yte[:, i] > 0.5); preds[:, i] = S[:, 1]
    if smooth:   # scale-free signal: correlation between prediction and label, so tiny-but-right predictions count
        pc = preds - preds.mean(1, keepdims=True); yc = yte - yte.mean(1, keepdims=True)
        corr = (pc * yc).sum(1) / (np.sqrt((pc ** 2).sum(1) * (yc ** 2).sum(1)) + 1e-9)
        return hits / Xte.shape[1] + 0.5 * corr
    return hits / Xte.shape[1]


# ----------------------------------------------------------------------------- task families
_DIG = None


def _digits():
    global _DIG
    if _DIG is None:
        z = np.load(os.path.join(ROOT, "data", "digits.npz")); _DIG = (z["X"] / 16.0, z["y"])
    return _DIG


def _norm(X):
    X = X - X.mean(1, keepdims=True); return X / (X.std(1, keepdims=True) + 1e-6)


def family(name, K, ntr, nte, seed):
    """Binary classification task instances. Each instance gets its own random projection to D dims."""
    rng = np.random.default_rng(seed); n = ntr + nte; Xs, ys = [], []
    for _ in range(K):
        if name.startswith("digits"):
            X, y = _digits(); pairs = [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9)] if name == "digits" else [(1, 7), (3, 8), (4, 9), (5, 6), (0, 6)]
            a, b = pairs[rng.integers(len(pairs))]; idx = np.nonzero((y == a) | (y == b))[0]; idx = rng.choice(idx, n, replace=False)
            P = rng.normal(0, 1 / 8, (64, D)); x = X[idx] @ P; lab = (y[idx] == b).astype(np.float32)
        elif name == "linear":
            x = rng.normal(0, 1, (n, D)); w = rng.normal(0, 1, D); lab = ((x @ w + rng.normal(0, 0.5, n)) > 0).astype(np.float32)
        elif name == "mlp":
            x = rng.normal(0, 1, (n, D)); W1 = rng.normal(0, 1, (D, 8)); w2 = rng.normal(0, 1, 8)
            h = np.maximum(x @ W1, 0) @ w2; lab = (h > np.median(h)).astype(np.float32)
        elif name == "rings":
            x = rng.normal(0, 1, (n, D)); r = x[:, 0] ** 2 + x[:, 1] ** 2; lab = (r > np.median(r)).astype(np.float32)
            x = x @ np.linalg.qr(rng.normal(0, 1, (D, D)))[0]
        elif name == "xor":
            x = rng.normal(0, 1, (n, D)); lab = ((x[:, 0] > 0) ^ (x[:, 1] > 0)).astype(np.float32)
            x = x @ np.linalg.qr(rng.normal(0, 1, (D, D)))[0]
        Xs.append(_norm(x).astype(np.float32)); ys.append(lab)
    X = np.stack(Xs); y = np.stack(ys)
    return X[:, :ntr], y[:, :ntr], X[:, ntr:], y[:, ntr:]


TRAIN_FAMILIES = ("digits", "linear", "rings")
HELDOUT_FAMILIES = ("digits2", "mlp", "xor")


# ----------------------------------------------------------------------------- baselines (one pass, same examples)
def baselines(task):
    Xtr, ytr, Xte, yte = task; out = {}
    best = 0
    for lr in (0.01, 0.03, 0.1, 0.3, 1.0):                      # logistic SGD, best learning rate in hindsight
        w = np.zeros((Xtr.shape[0], D)); b = np.zeros(Xtr.shape[0])
        for i in range(Xtr.shape[1]):
            p = 1 / (1 + np.exp(-((w * Xtr[:, i]).sum(1) + b))); g = ytr[:, i] - p
            w += lr * g[:, None] * Xtr[:, i]; b += lr * g
        best = max(best, (((Xte @ w[:, :, None])[..., 0] + b[:, None] > 0) == (yte > 0.5)).mean())
    out["sgd_logistic_best_lr"] = best
    Xa = np.concatenate([Xtr, np.ones(Xtr.shape[:2] + (1,))], 2); Xb = np.concatenate([Xte, np.ones(Xte.shape[:2] + (1,))], 2)
    A = np.einsum("kni,knj->kij", Xa, Xa) + np.eye(D + 1); w = np.linalg.solve(A, np.einsum("kni,kn->ki", Xa, 2 * ytr - 1)[..., None])[..., 0]
    out["ridge_closed_form"] = ((np.einsum("kni,ki->kn", Xb, w) > 0) == (yte > 0.5)).mean()
    m1 = (Xtr * ytr[..., None]).sum(1) / ytr.sum(1, keepdims=True).clip(1); m0 = (Xtr * (1 - ytr[..., None])).sum(1) / (1 - ytr).sum(1, keepdims=True).clip(1)
    d1 = ((Xte - m1[:, None]) ** 2).sum(2); d0 = ((Xte - m0[:, None]) ** 2).sum(2)
    out["nearest_centroid"] = ((d1 < d0) == (yte > 0.5)).mean()
    # nonlinear classics: k-nearest neighbours, RBF kernel ridge, ridge on quadratic features
    dist = ((Xte[:, :, None, :] - Xtr[:, None, :, :]) ** 2).sum(3)                     # K, nte, ntr
    best_knn = 0
    for k in (1, 3, 5, 9):
        nn = np.argsort(dist, 2)[:, :, :k]; vote = np.take_along_axis(np.broadcast_to(ytr[:, None, :], dist.shape), nn, 2).mean(2)
        best_knn = max(best_knn, ((vote > 0.5) == (yte > 0.5)).mean())
    out["knn_best_k"] = best_knn
    dtr = ((Xtr[:, :, None, :] - Xtr[:, None, :, :]) ** 2).sum(3); best_rbf = 0
    for g in (0.01, 0.03, 0.1):
        Kt = np.exp(-g * dtr); Kv = np.exp(-g * dist)
        a = np.linalg.solve(Kt + 0.1 * np.eye(Kt.shape[1]), (2 * ytr - 1)[..., None])[..., 0]
        best_rbf = max(best_rbf, ((np.einsum("kij,kj->ki", Kv, a) > 0) == (yte > 0.5)).mean())
    out["rbf_kernel_best"] = best_rbf
    q = lambda X: np.concatenate([X, (X[..., :, None] * X[..., None, :]).reshape(X.shape[0], X.shape[1], -1), np.ones(X.shape[:2] + (1,))], 2)
    Qtr, Qte = q(Xtr), q(Xte); A = np.einsum("kni,knj->kij", Qtr, Qtr) + np.eye(Qtr.shape[2])
    w = np.linalg.solve(A, np.einsum("kni,kn->ki", Qtr, 2 * ytr - 1)[..., None])[..., 0]
    out["quadratic_ridge"] = ((np.einsum("kni,ki->kn", Qte, w) > 0) == (yte > 0.5)).mean()
    return {k: float(v) for k, v in out.items()}


def fmt(prog):
    names = ("setup", "predict", "learn"); lines = []
    for n, fn in zip(names, prog):
        lines.append(f"{n}:"); lines += [f"  {i[0]} " + " ".join(str(x) for x in i[1:]) for i in fn] or ["  (empty)"]
    return "\n".join(lines)


# ----------------------------------------------------------------------------- evolution
def evolve_island(args):
    seed, seconds, seeds = args
    rng = random.Random(seed); K, NTR, NTE = 24, 40, 60
    # a pool of task draws; every evaluation sees a fresh random pair, so luck on fixed tasks cannot be exploited
    pool_tasks = [family(f, K, NTR, NTE, seed * 100 + i) for i in range(30) for f in TRAIN_FAMILIES]

    def fitness(p):
        if not viable(p):
            return 0.0
        try:
            return float(np.mean([run_learner(p, t, rng.randrange(1 << 30), smooth=True).mean()
                                  for t in rng.sample(pool_tasks, 3)]))
        except Exception:
            return 0.0
    pop = [(p, fitness(p)) for p in seeds]
    while len(pop) < 120:
        p = rand_program(rng); pop.append((p, fitness(p)))
    best = max(pop, key=lambda e: e[1]); n = len(pop); t_end = time.time() + seconds; log = []
    while time.time() < t_end:
        parent = max(rng.sample(pop, 8), key=lambda e: e[1])[0]
        child = mutate(parent, rng)
        if rng.random() < 0.5: child = mutate(child, rng)
        e = (child, fitness(child)); n += 1; pop.append(e); pop.pop(0)       # regularised evolution: drop the oldest
        if e[1] > best[1]: best = e
    # re-score survivors on fresh draws to remove lucky ones
    top = sorted(pop, key=lambda e: -e[1])[:40]
    top = sorted(((p, fitness(p) + fitness(p)) for p, _ in top), key=lambda e: -e[1])[:20]
    print(f'island {seed % 10}: tried={n} best_search_fitness={best[1]:.3f} rescored_top={top[0][1]/2:.3f}', flush=True)
    return best, top, n


def run(seconds, workers):
    import multiprocessing as mp
    rdir = os.path.join(ROOT, "results_rules"); os.makedirs(rdir, exist_ok=True)
    ppath = os.path.join(rdir, "population.json"); cpath = os.path.join(rdir, "champion.json")
    seeds = [ast.literal_eval(s) for s in json.load(open(ppath))] if os.path.exists(ppath) else []
    prev = json.load(open(cpath)) if os.path.exists(cpath) else None
    t0 = time.time(); jobs = [(int(time.time()) * 10 + i, seconds, seeds[i::workers]) for i in range(workers)]
    with mp.Pool(workers) as pool:
        res = pool.map(evolve_island, jobs)
    n = sum(r[2] for r in res); pool_top = [e for r in res for e in r[1]]
    # judge the best candidates on fresh tasks, including families never used for search
    cands = sorted(pool_top, key=lambda e: -e[1])[:10]
    evalt = {f: family(f, 64, 60, 200, 999 + i) for i, f in enumerate(TRAIN_FAMILIES + HELDOUT_FAMILIES)}
    def judge(p):
        return {f: float(run_learner(p, t, 7).mean()) for f, t in evalt.items()}

    def corr(p):   # how strongly predictions track the label, even if the decision threshold is still off
        return {f: float((run_learner(p, t, 7, smooth=True) - run_learner(p, t, 7)).mean() * 2) for f, t in evalt.items()}
    judged = sorted(((judge(p), p) for p, _ in cands), key=lambda x: -np.mean(list(x[0].values())))
    sc, champ = judged[0]
    base = {f: baselines(t) for f, t in evalt.items()}
    margin = {f: sc[f] - max(base[f].values()) for f in sc}
    held_margin = float(np.mean([margin[f] for f in HELDOUT_FAMILIES]))
    record = {"program": repr(champ), "readable": fmt(champ), "scores": sc, "corr": corr(champ), "margin_vs_best_baseline": margin,
              "heldout_margin": held_margin, "time": time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}
    alerts = []
    if held_margin > 0.0 and (prev is None or held_margin > prev.get("heldout_margin", -1) + 0.01):
        alerts.append(f"- learning rule beats the best classic baseline on held-out task families by {held_margin*100:.1f} points on average")
    if prev is not None and set(prev["scores"]) != set(sc):   # task families changed: re-judge the old champion
        old = ast.literal_eval(prev["program"]); prev = dict(prev, scores=judge(old), corr=corr(old))
    if prev is None or np.mean(list(sc.values())) >= np.mean(list(prev["scores"].values())):
        json.dump(record, open(cpath, "w"), indent=1)
    else:
        record = prev
    json.dump([repr(p) for p, _ in sorted(pool_top, key=lambda e: -e[1])[:200]], open(ppath, "w"))
    lines = ["# Scugnizzo v2: evolved learning rules", "",
             f"Last run: {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}, {n} learning algorithms tried in {(time.time()-t0)/60:.1f} min on {workers} workers.", "",
             "Each learner sees 60 training examples once, online, then is tested on 200 unseen examples.", "",
             "| task family | used in search? | champion accuracy | champion correlation | SGD (best lr) | ridge | nearest centroid | kNN | RBF kernel | quadratic ridge |", "|---|---|---|---|---|---|---|---|---|---|"]
    for f in TRAIN_FAMILIES + HELDOUT_FAMILIES:
        b = base[f]; lines.append(f"| {f} | {'yes' if f in TRAIN_FAMILIES else 'no'} | {record['scores'][f]:.3f} | {record.get('corr', {}).get(f, 0):.2f} | {b['sgd_logistic_best_lr']:.3f} | {b['ridge_closed_form']:.3f} | {b['nearest_centroid']:.3f} | {b['knn_best_k']:.3f} | {b['rbf_kernel_best']:.3f} | {b['quadratic_ridge']:.3f} |")
    lines += ["", "## Champion learning algorithm", "", "```", record["readable"], "```", "", "## Alerts this run", ""] + (alerts or ["- none"])
    open(os.path.join(rdir, "REPORT.md"), "w").write("\n".join(lines) + "\n")
    open(os.path.join(rdir, "alerts.txt"), "w").write("\n".join(alerts))
    return n, record, base, alerts
