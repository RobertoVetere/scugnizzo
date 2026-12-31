# Scugnizzo report

Last run: 2026-12-31 20:38 UTC, 3928962 programs evaluated in 40.0 min on 4 workers, 1279 distinct behaviours kept.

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
| threehop |  | 0.327 | 21 | `GATHER(GATHER(X, LAST(AND(POSMOD(2, 3), EQ(X, SHIFT(X, 1))))), OFFSET(LAST(EQ(X, GATHER(SHIFT(X, 1), FIRST(EQ(X, X))))), 1))` |
| twohop |  | 0.535 | 28 | `GATHER(GATHER(GATHER(X, OFFSET(LAST(POSMOD(2, 2)), 1)), OFFSET(FIRST(OR(EQ(SHIFT(X, 2), SHIFT(X, 1)), AND(POSMOD(3, 2), POSMOD(3, 3)))), 1)), OFFSET(LAST(OR(EQ(X, SHIFT(X, 2)), EQ(X, X))), 1))` |

## Most general programs (tasks solved >= 99%)

- 2 tasks (copy, pairkey): `GATHER(X, FIRST(AND(AND(NOT(EQ(X, X)), OR(EQ(X, SHIFT(X, 1)), EQ(X, X))), OR(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), POSMOD(3, 3)), AND(POSMOD(2, 3), NOT(AND(SAMEMOD(2), POSMOD(3, 2))))))))`
- 2 tasks (copy, recall): `GATHER(SHIFT(X, 1), LAST(OR(OR(AND(EQ(SHIFT(X, 1), SHIFT(X, 3)), EQ(X, SHIFT(X, 2))), AND(AND(SAMEMOD(2), POSMOD(2, 2)), EQ(X, X))), OR(AND(POSMOD(2, 2), EQ(X, SHIFT(X, 2))), AND(EQ(X, X), POSMOD(3, 2))))))`
- 2 tasks (copy, recall): `GATHER(SHIFT(X, 1), LAST(OR(OR(AND(EQ(SHIFT(X, 1), SHIFT(X, 3)), EQ(X, SHIFT(X, 2))), AND(AND(AND(POSMOD(2, 2), POSMOD(3, 3)), NOT(SAMEMOD(2))), EQ(X, SHIFT(X, 3)))), OR(AND(POSMOD(2, 2), EQ(X, SHIFT(X, 2))), EQ(X, X)))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, OFFSET(FIRST(OR(EQ(SHIFT(X, 1), X), AND(EQ(X, X), NOT(SAMEMOD(2))))), 1)), FIRST(AND(OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2))), OR(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), POSMOD(3, 3)), OR(POSMOD(2, 3), POSMOD(3, 2))))))`
- 2 tasks (copy, recall): `GATHER(GATHER(X, LAST(NOT(OR(EQ(X, SHIFT(X, 2)), AND(SAMEMOD(2), POSMOD(2, 2)))))), LAST(OR(OR(AND(NOT(NOT(POSMOD(2, 2))), EQ(X, SHIFT(X, 2))), EQ(X, X)), OR(AND(EQ(X, SHIFT(X, 2)), EQ(SHIFT(X, 1), SHIFT(X, 3))), EQ(X, X)))))`

## Alerts this run

- **majority**: 0.547 -> 0.671  `GATHER(X, FIRST(EQ(NUMTOK(COUNT(EQ(SHIFT(X, 1), SHIFT(X, 1)))), NUMTOK(COUNT(EQ(X, X))))))`
