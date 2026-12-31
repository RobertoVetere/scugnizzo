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

## v2: evolved learning rules

`scugnizzo/rules.py` evolves whole learning algorithms (setup / predict / learn) from basic math operations on
scalar, vector and matrix registers. Nothing tells them to use gradients. Each candidate learns small tasks it has
never seen, from a few examples seen once, and is compared with classic methods on the same examples
(SGD with the best learning rate in hindsight, closed-form ridge, nearest centroid), including task families that are
never used during the search (e.g. XOR, where every classic linear method stays at chance).

- `results_rules/REPORT.md` — champion rule, its accuracy and correlation vs baselines
- `.github/workflows/rules.yml` — runs every 6 hours, offset from the circuit engine; opens an issue if a rule beats the baselines on held-out families
