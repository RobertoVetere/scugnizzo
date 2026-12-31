# Scugnizzo v2: evolved learning rules

Last run: 2026-12-31 10:35 UTC, 189938 learning algorithms tried in 40.2 min on 4 workers.

Each learner sees 60 training examples once, online, then is tested on 200 unseen examples.

| task family | used in search? | champion accuracy | champion correlation | SGD (best lr) | ridge | nearest centroid |
|---|---|---|---|---|---|---|
| digits | yes | 0.770 | 0.85 | 0.908 | 0.961 | 0.932 |
| linear | yes | 0.799 | 0.65 | 0.813 | 0.828 | 0.794 |
| digits2 | no | 0.721 | 0.86 | 0.914 | 0.965 | 0.940 |
| mlp | no | 0.748 | 0.56 | 0.753 | 0.764 | 0.747 |
| xor | no | 0.499 | -0.00 | 0.505 | 0.500 | 0.500 |

## Champion learning algorithm

```
setup:
  S_SIGN 0 1
  S_HEAVI 4 1
  S_ADD 1 1 0
  S_MIN 3 1 2
  M_ADD 0 0 0
  M_TMATVEC 0 0 0
  S_MUL 2 0 4
  V_TANH 0 2
  S_ABS 3 1
predict:
  M_ADD 0 0 0
  M_ADD 0 0 0
  S_SUB 3 2 2
  M_SCALE 0 4 0
  S_CONST 4 0.01
  S_TANH 1 1
  S_HEAVI 3 3
  M_MATVEC 3 0 1
  V_DOT 1 1 0
  S_ABS 2 4
learn:
  V_ADD 1 2 1
  S_SUB 2 0 2
  M_ADD 0 0 0
  S_HEAVI 2 2
  S_ADD 0 0 0
  V_ADD 2 3 1
  V_SCALE 2 0 0
  V_SUB 2 2 0
  S_DIV 4 0 0
  M_ADD 0 0 0
  S_HEAVI 4 3
```

## Alerts this run

- none
