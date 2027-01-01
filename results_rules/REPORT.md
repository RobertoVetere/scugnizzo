# Scugnizzo v2: evolved learning rules

Last run: 2027-01-01 01:13 UTC, 142285 learning algorithms tried in 40.3 min on 4 workers.

Each learner sees 60 training examples once, online, then is tested on 200 unseen examples.

| task family | used in search? | champion accuracy | champion correlation | SGD (best lr) | ridge | nearest centroid |
|---|---|---|---|---|---|---|
| digits | yes | 0.906 | 0.85 | 0.908 | 0.961 | 0.932 |
| linear | yes | 0.736 | 0.54 | 0.813 | 0.828 | 0.794 |
| rings | yes | 0.499 | -0.01 | 0.496 | 0.495 | 0.494 |
| digits2 | no | 0.930 | 0.87 | 0.934 | 0.974 | 0.950 |
| mlp | no | 0.690 | 0.45 | 0.748 | 0.754 | 0.742 |
| xor | no | 0.502 | -0.01 | 0.503 | 0.502 | 0.498 |

## Champion learning algorithm

```
setup:
  V_NORM 1 0
  S_MUL 3 1 4
  V_SIGN 0 1
  V_SUB 2 2 3
  V_SIGN 0 2
  V_TANH 3 3
  V_TANH 1 2
  S_SIGN 4 3
  S_ABS 2 1
predict:
  V_DOT 1 0 0
  S_ADD 1 2 1
  M_SCALE 0 4 0
  S_MAX 4 3 3
  S_TANH 0 3
  S_DIV 2 4 0
  V_ADD 2 1 2
  V_DOT 1 2 0
  M_SCALE 0 3 0
  V_MUL 1 1 1
learn:
  S_MIN 4 3 0
  V_ADD 1 2 0
  S_MAX 0 4 1
  V_TANH 1 2
  V_ADD 2 0 3
  V_SCALE 2 4 2
  V_FILL 3 1.0
  S_CONST 3 0.01
  S_CONST 0 1.0
  M_SCALE 0 2 0
  V_SUB 3 1 0
```

## Alerts this run

- none
