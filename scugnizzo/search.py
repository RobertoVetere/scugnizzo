"""Quality-diversity search (MAP-Elites style) over programs, with parallel islands and a persistent archive.

Archive cell = coarse behaviour on every task (score bins). Each cell keeps its best, smallest program,
so programs that behave differently survive even when they are not the best overall."""
import ast, json, multiprocessing as mp, os, random, time
import numpy as np
from .engine import random_program, mutate, size, Evaluator, score
from .tasks import TASKS, OPEN

BINS = (0.0, 0.3, 0.6, 0.9, 0.99)


def describe(scores):
    return tuple(int(sum(scores[t] >= b for b in BINS[1:])) for t in sorted(TASKS))


def build_evaluators(n, seed):
    rng = np.random.default_rng(seed); evs = {}
    for name, fn in TASKS.items():
        X, Y = fn(n, rng); evs[name] = (Evaluator(X), Y)
    return evs


def evaluate(prog, evs):
    out = {}
    for name, (ev, Y) in evs.items():
        try:
            out[name] = score(prog, ev, Y)
        except Exception:
            out[name] = 0.0
        if len(ev.cache) > 1500:
            ev.cache.clear()
    return out


def better(a, b):
    """Is elite a better than elite b? Higher total score first, then smaller program."""
    return (sum(a["scores"].values()), -a["size"]) > (sum(b["scores"].values()), -b["size"])


def island(args):
    seed, seconds, seed_progs = args
    rng = random.Random(seed); evs = build_evaluators(48, seed)
    archive, champs, n_eval = {}, {}, 0

    def insert(prog):
        nonlocal n_eval
        sc = evaluate(prog, evs); n_eval += 1
        e = {"prog": prog, "scores": sc, "size": size(prog)}
        cell = describe(sc)
        if cell not in archive or better(e, archive[cell]):
            archive[cell] = e
        for t, v in sc.items():
            c = champs.get(t)
            if c is None or (v, -e["size"]) > (c["scores"][t], -c["size"]):
                champs[t] = e

    for p in seed_progs:
        insert(p)
    for _ in range(150):
        insert(random_program("S", rng.randint(2, 6), rng))
    t_end = time.time() + seconds
    while time.time() < t_end:
        elites = list(archive.values())
        pool = list(champs.values()) if rng.random() < 0.3 else elites
        parent = rng.choice(pool)["prog"]
        others = [rng.choice(elites)["prog"] for _ in range(3)]
        child = mutate(parent, rng, others)
        if rng.random() < 0.3:
            child = mutate(child, rng, others)
        insert(child)
    return list(archive.values()), list(champs.values()), n_eval


def load(path):
    if not os.path.exists(path):
        return []
    return [ast.literal_eval(d["prog"]) for d in json.load(open(path))]


def fmt(p):
    op, args = p[0], p[1:]
    return op if not args else f"{op}(" + ", ".join(fmt(a) if isinstance(a, tuple) else str(a) for a in args) + ")"


def run(seconds, workers, root):
    os.makedirs(os.path.join(root, "results"), exist_ok=True)
    apath = os.path.join(root, "results", "archive.json"); cpath = os.path.join(root, "results", "champions.json")
    prev_champs = json.load(open(cpath)) if os.path.exists(cpath) else {}
    seeds = load(apath)
    t0 = time.time()
    jobs = [(int(time.time()) * 100 + i, seconds, seeds[i::workers]) for i in range(workers)]
    with mp.Pool(workers) as pool:
        res = pool.map(island, jobs)
    archive, champs, n_eval = {}, {}, 0
    for arch, ch, n in res:
        n_eval += n
        for e in arch:
            c = describe(e["scores"])
            if c not in archive or better(e, archive[c]):
                archive[c] = e
        for e in ch:
            for t, v in e["scores"].items():
                c = champs.get(t)
                if c is None or (v, -e["size"]) > (c["scores"][t], -c["size"]):
                    champs[t] = e
    # re-check champions on a larger held-out batch so lucky programs do not win
    val = build_evaluators(200, 12345)
    final = {}
    for t, e in champs.items():
        v = evaluate(e["prog"], val)
        final[t] = {"prog": repr(e["prog"]), "readable": fmt(e["prog"]), "val": round(v[t], 4), "size": e["size"]}
    alerts = []
    for t, f in final.items():
        if not prev_champs:
            break                                                  # first run: nothing to compare against
        old = prev_champs.get(t, {}).get("val", 0.0)
        if (t in OPEN and f["val"] >= old + 0.05) or (old < 0.99 <= f["val"]):   # open task jumps, or a task solved for the first time
            alerts.append(f"- **{t}**: {old:.3f} -> {f['val']:.3f}  `{f['readable']}`")
        if t in prev_champs and prev_champs[t]["val"] > f["val"]:
            final[t] = prev_champs[t]                              # never lose a previous champion
    json.dump([{"prog": repr(e["prog"]), "scores": e["scores"], "size": e["size"]} for e in archive.values()],
              open(apath, "w"))
    json.dump(final, open(cpath, "w"), indent=1)
    elapsed = time.time() - t0
    lines = [f"# Scugnizzo report", "", f"Last run: {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}, "
             f"{n_eval} programs evaluated in {elapsed/60:.1f} min on {workers} workers, {len(archive)} distinct behaviours kept.", "",
             "## Champions per task (held-out accuracy)", "", "| task | open? | accuracy | size | program |", "|---|---|---|---|---|"]
    for t in sorted(final):
        f = final[t]; lines.append(f"| {t} | {'yes' if t in OPEN else ''} | {f['val']:.3f} | {f['size']} | `{f['readable']}` |")
    gen = sorted(archive.values(), key=lambda e: (-sum(v >= 0.99 for v in e["scores"].values()), e["size"]))[:5]
    lines += ["", "## Most general programs (tasks solved >= 99%)", ""]
    for e in gen:
        solved = [t for t, v in e["scores"].items() if v >= 0.99]
        lines.append(f"- {len(solved)} tasks ({', '.join(sorted(solved))}): `{fmt(e['prog'])}`")
    lines += ["", "## Alerts this run", ""] + (alerts or ["- none"])
    open(os.path.join(root, "results", "REPORT.md"), "w").write("\n".join(lines) + "\n")
    with open(os.path.join(root, "results", "history.csv"), "a") as h:
        h.write(",".join([time.strftime('%Y-%m-%dT%H:%M'), str(n_eval), str(len(archive))] +
                         [f"{t}={final[t]['val']}" for t in sorted(final)]) + "\n")
    open(os.path.join(root, "results", "alerts.txt"), "w").write("\n".join(alerts))
    return n_eval, len(archive), final, alerts
