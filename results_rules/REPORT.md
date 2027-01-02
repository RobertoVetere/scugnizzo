# Scugnizzo v2: evolved learning rules

Last run: 2027-01-02 00:57 UTC, 151393 learning algorithms tried in 50.3 min on 4 workers.

Each learner sees 60 training examples once, online, then is tested on 200 unseen examples.

| task family | used in search? | champion accuracy | champion correlation | SGD (best lr) | ridge | nearest centroid | kNN | RBF kernel | quadratic ridge |
|---|---|---|---|---|---|---|---|---|---|
| digits | yes | 0.906 | 0.85 | 0.908 | 0.961 | 0.932 | 0.963 | 0.973 | 0.961 |
| linear | yes | 0.740 | 0.55 | 0.813 | 0.828 | 0.794 | 0.728 | 0.823 | 0.596 |
| rings | yes | 0.500 | -0.01 | 0.496 | 0.495 | 0.494 | 0.576 | 0.571 | 0.611 |
| digits2 | no | 0.933 | 0.87 | 0.934 | 0.974 | 0.950 | 0.973 | 0.981 | 0.971 |
| mlp | no | 0.689 | 0.45 | 0.748 | 0.754 | 0.742 | 0.703 | 0.764 | 0.601 |
| xor | no | 0.501 | -0.01 | 0.503 | 0.502 | 0.498 | 0.555 | 0.555 | 0.583 |

## Champion learning algorithm

```
setup:
  V_SUB 1 3 0
  S_ADD 2 1 3
  V_TANH 1 0
  V_MUL 2 3 1
  M_GAUSS 0 0.1
  S_MAX 3 1 2
  V_MUL 3 3 1
  M_GAUSS 0 -1.0
  S_SIGN 1 1
  S_MAX 4 2 2
  V_MUL 3 1 0
predict:
  S_SIGN 3 2
  S_ADD 1 4 2
  V_ADD 2 1 2
  V_FILL 1 0.01
  S_ABS 1 3
  V_DOT 1 2 0
  S_ABS 3 2
  S_TANH 0 4
  V_MEAN 4 2
learn:
  S_SIGN 1 0
  S_MIN 4 2 1
  S_MAX 0 2 0
  V_TANH 1 2
  V_MEAN 0 1
  V_ADD 2 0 3
  V_MEAN 3 0
  S_SIGN 1 4
  V_SCALE 2 4 2
  S_CONST 2 0.01
  V_SUB 3 2 0
  M_OUTER 0 2 2
```

## Alerts this run

- none
