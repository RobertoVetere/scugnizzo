"""Entry point: python run.py --minutes 40 --workers 4"""
import argparse, os
from scugnizzo.search import run

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=1.0)
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 2)
    a = ap.parse_args()
    n, cells, final, alerts = run(a.minutes * 60, a.workers, os.path.dirname(os.path.abspath(__file__)))
    print(f"evaluated={n} behaviours={cells}")
    for t in sorted(final):
        print(f"  {t:10s} {final[t]['val']:.3f}  {final[t]['readable']}")
    print("alerts:", alerts or "none")
