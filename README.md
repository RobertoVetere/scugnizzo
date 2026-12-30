# scugnizzo

A search engine for new ways to compute and learn.

It builds thousands of random programs from low-level sequence operations (compare, shift, find first/last,
read neighbour, count, combine), mutates and crosses them, and keeps every program that behaves *differently*
on a battery of tasks, not only the best one (quality-diversity search). No gradients, no human-designed
architecture: whatever it finds, it finds by itself.

- `scugnizzo/engine.py` — typed primitives, random programs, mutation, crossover, evaluator
- `scugnizzo/tasks.py` — task battery: known-solvable anchors and **open** tasks with no known solution in this primitive set
- `scugnizzo/search.py` — MAP-Elites archive, parallel islands, held-out validation, reports and alerts
- `results/REPORT.md` — latest champions, most general programs, alerts
- `.github/workflows/engine.yml` — runs every 6 hours; opens an issue when something promising appears

Run locally: `pip install numpy && python run.py --minutes 2`
