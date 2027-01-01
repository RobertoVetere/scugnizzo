# Scugnizzo report

Last run: 2027-01-01 10:27 UTC, 3251858 programs evaluated in 50.1 min on 4 workers, 1540 distinct behaviours kept.

## Champions per task (held-out accuracy)

| task | open? | accuracy | size | program |
|---|---|---|---|---|
| copy |  | 1.000 | 7 | `GATHER(X, OFFSET(LAST(EQ(X, X)), 1))` |
| count |  | 1.000 | 5 | `NUMTOK(COUNT(EQ(X, X)))` |
| gap |  | 1.000 | 7 | `GATHER(X, OFFSET(LAST(EQ(X, X)), 2))` |
| majority | yes | 0.671 | 16 | `GATHER(X, FIRST(EQ(NUMTOK(COUNT(EQ(SHIFT(X, 1), SHIFT(X, 1)))), NUMTOK(COUNT(EQ(X, X))))))` |
| pairkey |  | 1.000 | 13 | `GATHER(X, FIRST(AND(EQ(X, SHIFT(X, 1)), EQ(SHIFT(X, 1), SHIFT(X, 2)))))` |
| prevprev |  | 1.000 | 7 | `GATHER(X, OFFSET(LAST(EQ(X, X)), -1))` |
| recall |  | 1.000 | 7 | `GATHER(X, OFFSET(LAST(EQ(X, X)), 1))` |
| text | yes | 0.142 | 15 | `GATHER(X, OFFSET(FIRST(OR(EQ(NUMTOK(COUNT(POSMOD(3, 2))), NUMTOK(COUNT(POSMOD(3, 3)))), EQ(X, X))), 1))` |
| threehop |  | 0.328 | 19 | `GATHER(GATHER(X, OFFSET(FIRST(EQ(X, X)), 1)), OFFSET(LAST(EQ(X, GATHER(SHIFT(X, 1), LAST(EQ(X, X))))), 1))` |
| twohop |  | 0.543 | 19 | `GATHER(GATHER(GATHER(X, OFFSET(LAST(POSMOD(2, 2)), 1)), OFFSET(FIRST(EQ(SHIFT(X, 2), X)), 2)), OFFSET(LAST(EQ(X, SHIFT(X, 2))), 1))` |

## Most general programs (tasks solved >= 99%)

- 2 tasks (gap, pairkey): `GATHER(GATHER(X, OFFSET(LAST(NOT(AND(POSMOD(2, 3), POSMOD(3, 3)))), 1)), FIRST(AND(AND(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), EQ(X, SHIFT(X, 2))), NOT(POSMOD(3, 3))), AND(OR(NOT(SAMEMOD(3)), POSMOD(3, 2)), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))))))`
- 2 tasks (copy, pairkey): `GATHER(X, FIRST(AND(AND(OR(EQ(X, SHIFT(X, 1)), POSMOD(3, 2)), OR(EQ(X, SHIFT(X, 2)), EQ(X, SHIFT(X, 1)))), OR(OR(EQ(X, SHIFT(X, 2)), EQ(SHIFT(X, 1), SHIFT(X, 2))), AND(NOT(AND(POSMOD(3, 2), SAMEMOD(2))), OR(POSMOD(3, 3), POSMOD(2, 3)))))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(SHIFT(X, 1), X), AND(EQ(X, X), NOT(SAMEMOD(2))))), 1)), FIRST(AND(OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2))), OR(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), POSMOD(2, 3)), OR(POSMOD(3, 3), EQ(X, X))))))`
- 2 tasks (copy, pairkey): `GATHER(GATHER(X, OFFSET(LAST(NOT(EQ(X, X))), 1)), FIRST(AND(AND(OR(SAMEMOD(2), OR(POSMOD(3, 3), POSMOD(2, 2))), OR(POSMOD(3, 2), EQ(X, SHIFT(X, 1)))), OR(AND(EQ(X, SHIFT(X, 1)), EQ(SHIFT(X, 1), SHIFT(X, 2))), OR(EQ(X, SHIFT(X, 2)), NOT(POSMOD(3, 2)))))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(SHIFT(X, 1), X), AND(EQ(X, X), AND(SAMEMOD(3), POSMOD(2, 2))))), 1)), FIRST(AND(OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2))), OR(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), EQ(X, X)), OR(POSMOD(3, 3), POSMOD(2, 3))))))`

## Alerts this run

- none
