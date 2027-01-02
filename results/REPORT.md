# Scugnizzo report

Last run: 2027-01-02 06:41 UTC, 2239277 programs evaluated in 50.1 min on 4 workers, 1612 distinct behaviours kept.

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
| threehop |  | 0.328 | 26 | `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(X, SHIFT(X, 1)), AND(EQ(X, X), POSMOD(2, 2)))), 1)), OFFSET(LAST(EQ(X, GATHER(SHIFT(X, 1), LAST(EQ(X, X))))), 1))` |
| twohop |  | 0.543 | 19 | `GATHER(GATHER(GATHER(X, OFFSET(LAST(POSMOD(2, 2)), 1)), OFFSET(FIRST(EQ(SHIFT(X, 2), X)), 2)), OFFSET(LAST(EQ(X, SHIFT(X, 2))), 1))` |

## Most general programs (tasks solved >= 99%)

- 2 tasks (copy, recall): `GATHER(X, FIRST(AND(AND(NOT(EQ(SHIFT(X, 3), X)), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))), OR(AND(SAMEMOD(2), EQ(X, SHIFT(X, 2))), OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), OR(POSMOD(2, 3), EQ(X, X)))))))`
- 2 tasks (copy, recall): `GATHER(X, FIRST(AND(AND(OR(EQ(X, SHIFT(X, 1)), OR(POSMOD(3, 2), EQ(X, X))), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))), OR(OR(EQ(X, X), EQ(SHIFT(X, 1), SHIFT(X, 2))), OR(POSMOD(3, 3), NOT(POSMOD(2, 2)))))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(SHIFT(X, 1), X), AND(EQ(X, X), POSMOD(2, 2)))), 1)), FIRST(OR(EQ(NUMTOK(COUNT(POSMOD(3, 3))), NUMTOK(COUNT(POSMOD(2, 2)))), AND(OR(OR(POSMOD(3, 2), SAMEMOD(3)), OR(POSMOD(2, 3), POSMOD(2, 3))), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))))))`
- 2 tasks (copy, recall): `GATHER(X, FIRST(AND(AND(OR(EQ(X, SHIFT(X, 1)), OR(AND(SAMEMOD(2), POSMOD(3, 2)), EQ(X, X))), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))), OR(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), EQ(X, X)), AND(OR(OR(POSMOD(3, 3), POSMOD(2, 3)), POSMOD(2, 3)), OR(SAMEMOD(3), NOT(SAMEMOD(3))))))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(SHIFT(X, 1), X), AND(EQ(X, X), NOT(SAMEMOD(2))))), 1)), FIRST(OR(AND(EQ(SHIFT(X, 1), SHIFT(X, 2)), EQ(SHIFT(X, 1), X)), AND(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), OR(POSMOD(2, 3), POSMOD(3, 3))), OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2)))))))`

## Alerts this run

- none
