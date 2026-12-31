# Scugnizzo report

Last run: 2026-12-31 07:26 UTC, 2232832 programs evaluated in 40.1 min on 4 workers, 981 distinct behaviours kept.

## Champions per task (held-out accuracy)

| task | open? | accuracy | size | program |
|---|---|---|---|---|
| copy |  | 1.000 | 7 | `GATHER(X, FIRST(EQ(X, SHIFT(X, 1))))` |
| count |  | 1.000 | 5 | `NUMTOK(COUNT(EQ(X, X)))` |
| gap |  | 1.000 | 7 | `GATHER(X, OFFSET(LAST(EQ(X, X)), 2))` |
| majority | yes | 0.547 | 33 | `GATHER(X, FIRST(OR(AND(OR(EQ(SHIFT(X, 3), X), OR(POSMOD(3, 2), POSMOD(2, 3))), EQ(SHIFT(X, 1), X)), OR(EQ(SHIFT(SHIFT(X, 2), 3), SHIFT(X, 2)), OR(EQ(SHIFT(X, 2), SHIFT(X, 2)), EQ(X, X))))))` |
| pairkey |  | 1.000 | 13 | `GATHER(X, FIRST(AND(EQ(SHIFT(X, 1), SHIFT(X, 2)), EQ(X, SHIFT(X, 1)))))` |
| prevprev |  | 1.000 | 7 | `GATHER(X, OFFSET(LAST(EQ(X, X)), -1))` |
| recall |  | 1.000 | 7 | `GATHER(X, FIRST(EQ(X, SHIFT(X, 1))))` |
| text | yes | 0.142 | 15 | `GATHER(X, OFFSET(FIRST(OR(EQ(NUMTOK(COUNT(POSMOD(3, 2))), NUMTOK(COUNT(POSMOD(3, 3)))), EQ(X, X))), 1))` |
| threehop |  | 0.327 | 19 | `GATHER(GATHER(X, LAST(EQ(X, SHIFT(X, 1)))), OFFSET(LAST(EQ(X, GATHER(SHIFT(X, 1), FIRST(EQ(X, X))))), 1))` |
| twohop |  | 0.472 | 13 | `GATHER(GATHER(X, OFFSET(FIRST(EQ(X, X)), 1)), OFFSET(LAST(EQ(X, X)), 1))` |

## Most general programs (tasks solved >= 99%)

- 2 tasks (copy, recall): `GATHER(GATHER(X, LAST(OR(SAMEMOD(2), EQ(SHIFT(X, 1), SHIFT(X, 3))))), OFFSET(LAST(OR(AND(OR(POSMOD(2, 2), NOT(SAMEMOD(2))), EQ(X, SHIFT(X, 2))), EQ(X, X))), 1))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, LAST(AND(SAMEMOD(2), NOT(EQ(SHIFT(X, 1), X))))), OFFSET(LAST(OR(AND(OR(POSMOD(2, 2), NOT(SAMEMOD(2))), EQ(X, SHIFT(X, 2))), EQ(X, X))), 1))`
- 2 tasks (copy, pairkey): `GATHER(X, FIRST(AND(AND(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), NOT(AND(SAMEMOD(2), POSMOD(3, 2)))), EQ(X, SHIFT(X, 1))), OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), NOT(OR(POSMOD(2, 2), EQ(X, X)))))))`
- 2 tasks (copy, recall): `GATHER(X, FIRST(AND(AND(OR(EQ(X, SHIFT(X, 1)), POSMOD(3, 2)), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))), OR(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), NOT(OR(POSMOD(3, 2), SAMEMOD(2)))), OR(POSMOD(3, 3), POSMOD(2, 3))))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(SHIFT(X, 1), X), AND(EQ(X, X), POSMOD(2, 2)))), 1)), FIRST(AND(OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2))), OR(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), POSMOD(3, 2)), OR(POSMOD(3, 3), OR(POSMOD(2, 3), EQ(X, X)))))))`

## Alerts this run

- none
