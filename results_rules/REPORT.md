# Scugnizzo v2: evolved learning rules

Last run: 2026-12-31 00:34 UTC, 28102 learning algorithms tried in 5.2 min on 4 workers.

Each learner sees 60 training examples once, online, then is tested on 200 unseen examples.

| task family | used in search? | champion accuracy | champion correlation | SGD (best lr) | ridge | nearest centroid |
|---|---|---|---|---|---|---|
| digits | yes | 0.496 | 0.17 | 0.908 | 0.961 | 0.932 |
| linear | yes | 0.527 | 0.07 | 0.813 | 0.828 | 0.794 |
| digits2 | no | 0.504 | 0.23 | 0.914 | 0.965 | 0.940 |
| mlp | no | 0.525 | 0.07 | 0.753 | 0.764 | 0.747 |
| xor | no | 0.494 | 0.01 | 0.505 | 0.500 | 0.500 |

## Champion learning algorithm

```
setup:
  S_HEAVI 3 2
  S_SIG 0 4
  V_FILL 1 0.01
  V_FILL 0 -0.01
  S_MUL 3 1 1
  V_ADD 3 0 3
  M_MATVEC 3 0 1
  M_MATVEC 1 0 1
  V_SIGN 2 2
  V_SUB 3 2 2
predict:
  V_FILL 1 0.5
  S_MUL 1 4 3
  S_HEAVI 3 4
  S_CONST 2 0.5
  M_SCALE 0 1 0
  S_SIGN 3 3
  S_ADD 2 0 4
  S_SIGN 1 1
  S_ADD 2 4 1
  V_DOT 1 2 0
  S_SIGN 2 0
learn:
  V_TANH 1 1
  S_SIGN 4 0
  S_MAX 1 2 1
  V_SCALE 2 0 0
  S_SUB 2 2 1
  S_MAX 1 0 3
  S_HEAVI 4 2
  S_MUL 1 0 3
  S_HEAVI 4 3
```

## Alerts this run

- none
