"""Entry point for v2 (learning rules): python run_rules.py --minutes 40 --workers 4"""
import argparse, os
from scugnizzo.rules import run

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=1.0)
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 2)
    a = ap.parse_args()
    n, record, base, alerts = run(a.minutes * 60, a.workers)
    print(f"learning algorithms tried: {n}")
    for f, v in record["scores"].items():
        print(f"  {f:8s} champion={v:.3f}  best baseline={max(base[f].values()):.3f}")
    print(record["readable"]); print("alerts:", alerts or "none")
