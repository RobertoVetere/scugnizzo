# Scugnizzo report

Last run: 2027-01-01 18:55 UTC, 3111340 programs evaluated in 50.1 min on 4 workers, 1527 distinct behaviours kept.

## Champions per task (held-out accuracy)

| task | open? | accuracy | size | program |
|---|---|---|---|---|
| copy |  | 1.000 | 7 | `GATHER(X, OFFSET(FIRST(EQ(X, X)), 1))` |
| count |  | 1.000 | 5 | `NUMTOK(COUNT(EQ(X, X)))` |
| gap |  | 1.000 | 7 | `GATHER(X, OFFSET(FIRST(EQ(X, X)), 2))` |
| majority | yes | 0.671 | 16 | `GATHER(X, FIRST(EQ(NUMTOK(COUNT(EQ(SHIFT(X, 1), SHIFT(X, 1)))), NUMTOK(COUNT(EQ(X, X))))))` |
| pairkey |  | 1.000 | 13 | `GATHER(X, FIRST(AND(EQ(SHIFT(X, 1), SHIFT(X, 2)), EQ(X, SHIFT(X, 1)))))` |
| prevprev |  | 1.000 | 7 | `GATHER(SHIFT(X, 1), LAST(EQ(X, X)))` |
| recall |  | 1.000 | 7 | `GATHER(X, OFFSET(FIRST(EQ(X, X)), 1))` |
| text | yes | 0.142 | 15 | `GATHER(X, OFFSET(FIRST(OR(EQ(NUMTOK(COUNT(POSMOD(3, 2))), NUMTOK(COUNT(POSMOD(3, 3)))), EQ(X, X))), 1))` |
| threehop |  | 0.328 | 26 | `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(X, SHIFT(X, 1)), AND(EQ(X, X), POSMOD(2, 2)))), 1)), OFFSET(LAST(EQ(X, GATHER(SHIFT(X, 1), LAST(EQ(X, X))))), 1))` |
| twohop |  | 0.543 | 19 | `GATHER(GATHER(GATHER(X, OFFSET(LAST(POSMOD(2, 2)), 1)), OFFSET(FIRST(EQ(SHIFT(X, 2), X)), 2)), OFFSET(LAST(EQ(X, SHIFT(X, 2))), 1))` |

## Most general programs (tasks solved >= 99%)

- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(LAST(NOT(OR(SAMEMOD(3), EQ(X, X)))), 1)), FIRST(AND(AND(OR(POSMOD(3, 2), EQ(X, SHIFT(X, 1))), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))), OR(AND(POSMOD(2, 2), EQ(SHIFT(X, 1), SHIFT(X, 2))), POSMOD(2, 3)))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(SHIFT(X, 1), X), AND(EQ(X, X), AND(POSMOD(2, 2), SAMEMOD(3))))), 1)), FIRST(AND(AND(NOT(EQ(X, X)), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))), OR(OR(SAMEMOD(3), SAMEMOD(3)), OR(POSMOD(2, 3), POSMOD(3, 2))))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(SHIFT(X, 1), X), AND(EQ(X, X), AND(SAMEMOD(3), POSMOD(2, 2))))), 1)), FIRST(AND(OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2))), OR(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), EQ(SHIFT(X, 2), X)), OR(POSMOD(2, 3), POSMOD(3, 2))))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(SHIFT(X, 1), X), AND(EQ(X, X), NOT(SAMEMOD(2))))), 1)), FIRST(OR(AND(POSMOD(2, 3), EQ(NUMTOK(COUNT(SAMEMOD(3))), NUMTOK(COUNT(POSMOD(2, 3))))), AND(OR(POSMOD(3, 2), OR(SAMEMOD(3), POSMOD(2, 3))), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, LAST(NOT(OR(EQ(SHIFT(X, 3), SHIFT(X, 1)), EQ(SHIFT(X, 1), SHIFT(X, 3)))))), LAST(OR(OR(AND(EQ(SHIFT(X, 1), SHIFT(X, 3)), EQ(X, SHIFT(X, 2))), AND(POSMOD(3, 2), POSMOD(3, 3))), OR(AND(POSMOD(2, 2), EQ(X, SHIFT(X, 2))), EQ(X, X)))))`

## Alerts this run

- none
