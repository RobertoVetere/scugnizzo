# Scugnizzo v2: evolved learning rules

Last run: 2027-01-01 11:02 UTC, 309674 learning algorithms tried in 50.2 min on 4 workers.

Each learner sees 60 training examples once, online, then is tested on 200 unseen examples.

| task family | used in search? | champion accuracy | champion correlation | SGD (best lr) | ridge | nearest centroid | kNN | RBF kernel | quadratic ridge |
|---|---|---|---|---|---|---|---|---|---|
| digits | yes | 0.906 | 0.85 | 0.908 | 0.961 | 0.932 | 0.963 | 0.973 | 0.961 |
| linear | yes | 0.739 | 0.54 | 0.813 | 0.828 | 0.794 | 0.728 | 0.823 | 0.596 |
| rings | yes | 0.499 | -0.01 | 0.496 | 0.495 | 0.494 | 0.576 | 0.571 | 0.611 |
| digits2 | no | 0.931 | 0.87 | 0.934 | 0.974 | 0.950 | 0.973 | 0.981 | 0.971 |
| mlp | no | 0.690 | 0.45 | 0.748 | 0.754 | 0.742 | 0.703 | 0.764 | 0.601 |
| xor | no | 0.502 | -0.01 | 0.503 | 0.502 | 0.498 | 0.555 | 0.555 | 0.583 |

## Champion learning algorithm

```
setup:
  M_SCALE 0 3 0
  V_ADD 0 1 0
  S_TANH 3 4
  S_TANH 1 1
  S_SUB 3 2 1
  V_FILL 1 0.01
predict:
  S_ABS 1 0
  V_ADD 2 1 2
  V_NORM 3 0
  V_MUL 1 1 1
  V_MEAN 3 3
  V_DOT 1 2 0
  S_SIG 4 3
  M_SCALE 0 1 0
learn:
  S_MIN 4 3 0
  V_TANH 1 2
  M_SCALE 0 1 0
  V_ADD 2 0 3
  V_DOT 2 0 2
  V_SCALE 2 4 2
  V_MUL 3 2 3
  S_CONST 0 -0.1
  V_SUB 3 1 0
  V_NORM 4 2
  V_SCALE 0 0 0
  M_SCALE 0 4 0
```

## Alerts this run

- none
