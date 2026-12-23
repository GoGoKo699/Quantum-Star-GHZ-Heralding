# Verification

Run from the repository root with Python 3.10 or later. The script uses the standard library.

```sh
python3 verification/check.py
```

The checks use a fixed random seed and cover four parts of the calculation.

| Check | What the script verifies |
| --- | --- |
| Closed form | Exact rational arithmetic on 105 product-link examples with two to eight leaves, including product edges, Bell edges and heterogeneous links. Each example obeys the weakest-link cut bound. The two- and three-link cases also match their separate closed forms. |
| Packing and construction | An exact rational simplex solver maximizes the total occupied diagonal weight over the complementary and, for odd stars, parity generators. It agrees with the formula on 80 examples with up to five leaves, including nonproduct input diagonals. For each example, the script builds explicit hub measurement effects, checks that they can be completed to a POVM and checks every successful leaf state after correction. |
| Local-unitary diagonals | Direct complex-amplitude evaluation in 84 randomly chosen local basis configurations checks complement symmetry for even stars and constant even-to-odd excess for odd stars. |
| Honeycomb thresholds | An exact rational grid check verifies both homogeneous three-link probability polynomials. Bisection against triangular site occupation probability $1/2$ gives $q=0.3045468489842$ with the parity-adjusted hub instrument and $q=0.3263518223331$ with complementary concentration. The latter also equals the link-weight threshold obtained by filtering links independently and applying the honeycomb bond threshold. |

The rational simplex check uses the generators directly and does not use the median formula. The numerical amplitude checks use an absolute tolerance of $10^{-12}$. The verification concerns the ideal finite-star model and the resulting analytic percolation thresholds.

## Four accepted labels

```sh
python3 verification/check_four_labels.py
```

This exact rational certificate constructs the four rotated GHZ kets at $q=2/5$. It bounds each absolute row sum of the whitened Gram matrix by one using a rational upper bound for the square roots of products of outcome weights. The bound certifies that the four hub effects fit one POVM. Their traces on the input sum to $22979693/50000000$. The analytical strict upper bound and complementary-basis optimum are proved in [the broadcast analysis](../science/COMMUNICATION.md#four-accepted-labels-at-the-same-calibration).

## Heralding under dephasing

```sh
python3 verification/check_dephasing.py
```

The [worked examples](../science/TRADEOFF.md) have short optimality certificates. This script builds each payoff matrix by enumerating physical phase-flip patterns. It uses only the Python standard library.

- For three links, exact rational arithmetic checks all six constraints of a dual bound and a matching feasible allocation for the linear program. For approximate heralding the script derives the quadratic from each pair, brackets the larger root with rationals, and checks positive pivots in both parity blocks at conservative lower bounds on the dual weights. The decimal output uses floating point only for display.
- For four links, the script matches the proposed allocation against a diagonal upper bound at accepted mass $`74/81`$. This calculation uses no derivative or allocation search.
- In 48 seeded tests with complex local rotations and correlated diagonal phases, it compares a direct ket overlap with the trace formula, checks that splitting preserves every population and verifies the overlap inequality to absolute tolerance $`10^{-12}`$. These small tests complement the [general proof](../science/DEPHASING.md).
