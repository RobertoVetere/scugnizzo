# Scugnizzo report

Last run: 2026-12-30 23:53 UTC, 656803 programs evaluated in 5.0 min on 4 workers, 677 distinct behaviours kept.

## Champions per task (held-out accuracy)

| task | open? | accuracy | size | program |
|---|---|---|---|---|
| copy |  | 1.000 | 7 | `GATHER(X, FIRST(EQ(X, SHIFT(X, 1))))` |
| count |  | 1.000 | 5 | `NUMTOK(COUNT(EQ(X, X)))` |
| gap |  | 1.000 | 7 | `GATHER(X, OFFSET(LAST(EQ(X, X)), 2))` |
| majority | yes | 0.513 | 29 | `GATHER(X, FIRST(OR(AND(OR(EQ(SHIFT(X, 1), X), POSMOD(3, 2)), EQ(GATHER(SHIFT(X, 1), FIRST(POSMOD(3, 2))), SHIFT(X, 2))), AND(EQ(X, X), OR(EQ(X, SHIFT(X, 1)), POSMOD(3, 2))))))` |
| pairkey |  | 1.000 | 13 | `GATHER(X, FIRST(AND(EQ(SHIFT(X, 1), SHIFT(X, 2)), EQ(X, SHIFT(X, 1)))))` |
| prevprev |  | 1.000 | 7 | `GATHER(X, OFFSET(LAST(EQ(X, X)), -1))` |
| recall |  | 1.000 | 7 | `GATHER(X, FIRST(EQ(X, SHIFT(X, 1))))` |
| text | yes | 0.142 | 15 | `GATHER(X, OFFSET(FIRST(OR(EQ(NUMTOK(COUNT(POSMOD(3, 2))), NUMTOK(COUNT(POSMOD(3, 3)))), EQ(X, X))), 1))` |
| threehop |  | 0.323 | 19 | `GATHER(GATHER(X, OFFSET(FIRST(EQ(X, X)), 1)), FIRST(EQ(X, SHIFT(GATHER(SHIFT(X, 1), FIRST(EQ(X, X))), 1))))` |
| twohop |  | 0.472 | 13 | `GATHER(GATHER(X, OFFSET(FIRST(EQ(X, X)), 1)), OFFSET(LAST(EQ(X, X)), 1))` |

## Most general programs (tasks solved >= 99%)

- 2 tasks (copy, recall): `GATHER(X, OFFSET(LAST(OR(EQ(X, X), EQ(X, SHIFT(X, 2)))), -1))`
- 2 tasks (copy, pairkey): `GATHER(X, FIRST(AND(OR(OR(EQ(SHIFT(X, 1), SHIFT(X, 3)), AND(NOT(POSMOD(3, 2)), SAMEMOD(3))), OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), POSMOD(3, 3))), EQ(X, SHIFT(X, 1)))))`
- 2 tasks (copy, recall): `GATHER(X, FIRST(AND(OR(EQ(X, SHIFT(X, 1)), EQ(X, SHIFT(X, 2))), OR(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), EQ(X, X)), OR(POSMOD(3, 3), OR(POSMOD(2, 3), POSMOD(3, 3)))))))`
- 2 tasks (copy, pairkey): `GATHER(X, FIRST(AND(AND(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), AND(NOT(POSMOD(3, 2)), SAMEMOD(2))), EQ(X, SHIFT(X, 1))), OR(POSMOD(3, 3), OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), SAMEMOD(3))))))`
- 2 tasks (copy, pairkey): `GATHER(X, FIRST(AND(AND(OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), AND(NOT(POSMOD(3, 2)), POSMOD(2, 3))), EQ(X, SHIFT(X, 1))), OR(POSMOD(3, 3), OR(EQ(SHIFT(X, 1), SHIFT(X, 2)), SAMEMOD(3))))))`

## Alerts this run

- **majority**: 0.487 -> 0.513  `GATHER(X, FIRST(OR(AND(OR(EQ(SHIFT(X, 1), X), POSMOD(3, 2)), EQ(GATHER(SHIFT(X, 1), FIRST(POSMOD(3, 2))), SHIFT(X, 2))), AND(EQ(X, X), OR(EQ(X, SHIFT(X, 1)), POSMOD(3, 2))))))`
