# Scugnizzo report

Last run: 2027-01-02 00:18 UTC, 2165483 programs evaluated in 50.1 min on 4 workers, 1588 distinct behaviours kept.

## Champions per task (held-out accuracy)

| task | open? | accuracy | size | program |
|---|---|---|---|---|
| copy |  | 1.000 | 5 | `SHIFT(SHIFT(SHIFT(SHIFT(X, 3), 3), 3), 3)` |
| count |  | 1.000 | 5 | `NUMTOK(COUNT(EQ(X, X)))` |
| gap |  | 1.000 | 7 | `GATHER(X, LAST(EQ(X, SHIFT(X, 2))))` |
| majority | yes | 0.671 | 16 | `GATHER(X, FIRST(EQ(NUMTOK(COUNT(EQ(SHIFT(X, 1), SHIFT(X, 1)))), NUMTOK(COUNT(EQ(X, X))))))` |
| pairkey |  | 1.000 | 13 | `GATHER(X, FIRST(AND(EQ(X, SHIFT(X, 1)), EQ(SHIFT(X, 1), SHIFT(X, 2)))))` |
| prevprev |  | 1.000 | 7 | `GATHER(SHIFT(X, 1), LAST(EQ(X, X)))` |
| recall |  | 1.000 | 7 | `GATHER(X, LAST(EQ(X, SHIFT(X, 1))))` |
| text | yes | 0.142 | 15 | `GATHER(X, OFFSET(FIRST(OR(EQ(NUMTOK(COUNT(POSMOD(3, 2))), NUMTOK(COUNT(POSMOD(3, 3)))), EQ(X, X))), 1))` |
| threehop |  | 0.328 | 26 | `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(X, SHIFT(X, 1)), AND(EQ(X, X), POSMOD(2, 2)))), 1)), OFFSET(LAST(EQ(X, GATHER(SHIFT(X, 1), LAST(EQ(X, X))))), 1))` |
| twohop |  | 0.543 | 23 | `GATHER(GATHER(GATHER(X, OFFSET(LAST(POSMOD(2, 2)), 1)), OFFSET(FIRST(OR(EQ(SHIFT(X, 2), X), AND(POSMOD(3, 2), POSMOD(3, 3)))), 2)), OFFSET(LAST(EQ(X, SHIFT(X, 2))), 1))` |

## Most general programs (tasks solved >= 99%)

- 2 tasks (copy, recall): `GATHER(X, FIRST(AND(AND(NOT(EQ(SHIFT(X, 1), X)), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))), OR(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), POSMOD(3, 2)), POSMOD(2, 3)))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(SHIFT(X, 1), X), AND(EQ(X, X), POSMOD(2, 2)))), 1)), FIRST(OR(EQ(NUMTOK(COUNT(POSMOD(3, 3))), NUMTOK(COUNT(POSMOD(2, 2)))), AND(OR(OR(POSMOD(3, 2), SAMEMOD(3)), OR(POSMOD(2, 3), POSMOD(3, 3))), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(LAST(NOT(EQ(X, X))), 1)), FIRST(AND(AND(OR(NOT(POSMOD(3, 3)), EQ(X, SHIFT(X, 1))), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))), OR(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), EQ(SHIFT(X, 1), SHIFT(X, 3))), OR(OR(POSMOD(2, 3), POSMOD(2, 3)), SAMEMOD(2))))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(SHIFT(X, 1), X), AND(NOT(SAMEMOD(2)), EQ(X, X)))), 1)), FIRST(AND(AND(OR(OR(SAMEMOD(2), POSMOD(3, 2)), POSMOD(2, 3)), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))), AND(NOT(EQ(X, X)), OR(OR(SAMEMOD(3), SAMEMOD(3)), OR(POSMOD(3, 2), POSMOD(2, 3)))))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(SHIFT(X, 1), X), AND(AND(POSMOD(2, 2), POSMOD(3, 3)), EQ(X, X)))), 1)), FIRST(AND(AND(OR(OR(SAMEMOD(2), POSMOD(3, 2)), POSMOD(2, 3)), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))), AND(NOT(EQ(X, X)), OR(OR(SAMEMOD(3), SAMEMOD(3)), OR(POSMOD(3, 2), POSMOD(2, 3)))))))`

## Alerts this run

- none
