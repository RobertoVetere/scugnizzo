# Scugnizzo report

Last run: 2026-12-30 23:46 UTC, 75413 programs evaluated in 1.0 min on 2 workers, 290 distinct behaviours kept.

## Champions per task (held-out accuracy)

| task | open? | accuracy | size | program |
|---|---|---|---|---|
| copy |  | 1.000 | 7 | `GATHER(X, OFFSET(FIRST(EQ(X, X)), 1))` |
| count |  | 1.000 | 5 | `NUMTOK(COUNT(EQ(X, X)))` |
| gap |  | 1.000 | 7 | `GATHER(X, OFFSET(FIRST(EQ(X, X)), 2))` |
| majority | yes | 0.487 | 23 | `GATHER(GATHER(X, FIRST(OR(AND(SAMEMOD(2), EQ(SHIFT(X, 2), X)), EQ(X, X)))), OFFSET(FIRST(OR(AND(POSMOD(2, 3), SAMEMOD(3)), EQ(X, X))), 2))` |
| pairkey |  | 1.000 | 13 | `GATHER(X, FIRST(AND(EQ(SHIFT(X, 1), SHIFT(X, 2)), EQ(X, SHIFT(X, 1)))))` |
| prevprev |  | 1.000 | 7 | `GATHER(X, OFFSET(LAST(EQ(X, X)), -1))` |
| recall |  | 1.000 | 7 | `GATHER(X, OFFSET(FIRST(EQ(X, X)), 1))` |
| text | yes | 0.140 | 15 | `GATHER(X, OFFSET(FIRST(OR(EQ(NUMTOK(COUNT(POSMOD(2, 3))), NUMTOK(COUNT(POSMOD(2, 2)))), EQ(X, X))), 1))` |
| threehop |  | 0.075 | 11 | `GATHER(X, OFFSET(FIRST(EQ(NUMTOK(COUNT(POSMOD(3, 2))), NUMTOK(COUNT(POSMOD(2, 3))))), -1))` |
| twohop |  | 0.472 | 13 | `GATHER(GATHER(X, OFFSET(FIRST(EQ(X, X)), 1)), OFFSET(LAST(EQ(X, X)), 1))` |

## Most general programs (tasks solved >= 99%)

- 2 tasks (copy, recall): `GATHER(X, FIRST(OR(AND(OR(EQ(SHIFT(X, 3), SHIFT(X, 2)), EQ(X, X)), EQ(SHIFT(X, 3), X)), EQ(X, SHIFT(X, 1)))))`
- 2 tasks (copy, recall): `GATHER(X, FIRST(AND(OR(AND(OR(SAMEMOD(2), NOT(SAMEMOD(2))), EQ(X, SHIFT(X, 1))), EQ(X, SHIFT(X, 2))), OR(POSMOD(3, 2), OR(SAMEMOD(3), POSMOD(2, 3))))))`
- 2 tasks (copy, recall): `GATHER(X, FIRST(AND(OR(AND(NOT(EQ(X, X)), EQ(X, SHIFT(X, 1))), EQ(X, SHIFT(X, 2))), OR(POSMOD(3, 2), OR(NOT(POSMOD(2, 2)), SAMEMOD(2))))))`
- 2 tasks (copy, recall): `GATHER(X, FIRST(AND(OR(AND(NOT(EQ(X, X)), EQ(X, SHIFT(X, 1))), EQ(X, SHIFT(X, 2))), OR(SAMEMOD(3), OR(NOT(POSMOD(2, 2)), POSMOD(3, 3))))))`
- 2 tasks (copy, recall): `GATHER(X, FIRST(AND(AND(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), POSMOD(2, 3)), EQ(X, SHIFT(X, 1))), OR(NOT(SAMEMOD(3)), NOT(AND(EQ(X, X), NOT(POSMOD(3, 3))))))))`

## Alerts this run

- **copy**: 0.000 -> 1.000  `GATHER(X, OFFSET(FIRST(EQ(X, X)), 1))`
- **recall**: 0.000 -> 1.000  `GATHER(X, OFFSET(FIRST(EQ(X, X)), 1))`
- **gap**: 0.000 -> 1.000  `GATHER(X, OFFSET(FIRST(EQ(X, X)), 2))`
- **pairkey**: 0.000 -> 1.000  `GATHER(X, FIRST(AND(EQ(SHIFT(X, 1), SHIFT(X, 2)), EQ(X, SHIFT(X, 1)))))`
- **count**: 0.000 -> 1.000  `NUMTOK(COUNT(EQ(X, X)))`
- **prevprev**: 0.000 -> 1.000  `GATHER(X, OFFSET(LAST(EQ(X, X)), -1))`
- **majority**: 0.000 -> 0.487  `GATHER(GATHER(X, FIRST(OR(AND(SAMEMOD(2), EQ(SHIFT(X, 2), X)), EQ(X, X)))), OFFSET(FIRST(OR(AND(POSMOD(2, 3), SAMEMOD(3)), EQ(X, X))), 2))`
- **text**: 0.000 -> 0.140  `GATHER(X, OFFSET(FIRST(OR(EQ(NUMTOK(COUNT(POSMOD(2, 3))), NUMTOK(COUNT(POSMOD(2, 2)))), EQ(X, X))), 1))`
