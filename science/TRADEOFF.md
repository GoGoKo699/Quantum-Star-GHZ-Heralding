# Solving the noisy heralding tradeoff

[Dephasing theorem](DEPHASING.md) · [Independent phase flips](ROBUSTNESS.md#independent-phase-flips-on-leaf-links) · [Verification](../verification/README.md)

Assume independent phase flips on the leaves with probabilities $`0\le e_i\le1/2`$. Let $`P`$ be the accepted mass and $`J`$ the overlap yield. An off-diagonal element between strings $`x,y`$ is multiplied by the product of $`1-2e_i`$ over positions where they differ. Every complementary pair therefore has the same coherence factor

```math
\lambda=\prod_i(1-2e_i).
```

## Even stars

Only the pair blocks of the [semidefinite program](DEPHASING.md) are needed. Let $`m_C\le M_C`$ be the two input probabilities in pair $`C`$. Allocating populations $`u,v`$ gives at most

```math
J_C=(u+v)/2+\lambda\sqrt{uv}.
```

Positivity bounds the coherence by the geometric mean. A pure state with nonnegative amplitudes attains it. At fixed mass $`t=u+v`$, split evenly until the smaller cap binds. The largest coherence is

```math
\begin{cases}
t/2 & t\le2m_C,\\
\sqrt{m_C(t-m_C)} & t\ge2m_C,
\end{cases}
```

on the interval from zero to $`m_C+M_C`$. In particular a zero smaller cap allows only zero coherence.

**Optimal allocation for full support.** Set $`P_0=2\sum_C m_C`$. For $`P\le P_0`$, balanced pairs give $`J_{\max}(P)=(1+\lambda)P/2`$. Above that point choose $`r\ge1`$ such that

```math
\begin{aligned}
r_C&=\min\{r,\sqrt{M_C/m_C}\},\\
P&=\sum_C m_C(1+r_C^2).
\end{aligned}
```

The right side increases continuously from $`P_0`$ to one. The exact frontier is

```math
J_{\max}(P)=P/2+\lambda\sum_C m_C r_C.
```

To prove it, use $`u=m_C`$ and $`v=m_C r_C^2`$. Each coherence curve is concave, with derivative $`1/2`$ up to balance and $`1/(2r_C)`$ at the chosen point. An uncapped pair has slope $`1/(2r)`$. A capped pair has slope at least this large and can only give up mass. The tangent bound summed over all pairs shows that no redistribution of the fixed mass increases the total coherence. This also explains why all capped pairs must be accounted for in choosing $`r`$. With zero smaller caps, fill the positive smaller-cap pairs first and put any remaining mass on the zero-coherence pairs. When $`\lambda=0`$ every allocation has yield $`P/2`$.

For a fidelity target $`F`$, take the largest $`P`$ with $`J_{\max}(P)\ge FP`$. The yield curve is concave and starts at zero, so conditional fidelity is nonincreasing.

**Four-link check.** At $`q_i=1/3`$ the capacities, measured in units of $`1/81`$, are

| Smaller | Larger | Pairs | Mass per pair at $`r=3`$ | Coherence per pair |
|---:|---:|---:|---:|---:|
| 1 | 16 | 1 | 10 | 3 |
| 2 | 8 | 4 | 10 | 4 |
| 4 | 4 | 3 | 8 | 4 |

Hence $`P=74/81`$ and $`J=P/2+31\lambda/81`$. Without the cap, matching this mass by a common squared ratio of $`53/21`$ would overfill every equal pair.

## Three leaves

Take $`q_i=2/5`$, $`e_i=1/10`$ and $`F=0.75275`$. All terminating decimals below are exact unless marked as approximations. The input probabilities per string in order of increasing Hamming weight are $`0.216,0.144,0.096,0.064`$. The smaller members of the four pairs have total mass $`s=0.352`$. Here $`\lambda=0.512`$.

### Perfect output required in the absence of noise

A complementary cat survives an even number of phase flips. A uniform parity ket survives either zero flips or three flips. Their fidelities are respectively $`0.756`$ and $`0.730`$. The chosen target lies one eighth of the way from the former to the latter. The [linear program](DEPHASING.md#requiring-perfect-heralds-when-noise-is-absent) therefore limits the parity fraction to $`1/8`$.

Let $`u,v`$ be the even and odd parity masses. They consume $`(3u+v)/4`$ of the smaller entries, since three of these strings have weight two and one has weight three. Balanced pairs use equal masses on both sides. Consequently

```math
P\le 2s+(v-u)/2\le 2s+P/16.
```

Equality is feasible. Set $`u=0`$ and $`v=P/8`$. Subtract $`v/4`$ from each odd string and balance the remaining pairs. This subtraction is below $`0.048`$, so the smaller side of every pair stays the same. The optimum is

```math
P=\frac{1408}{1875}\approx 0.7509333.
```

### Allowing approximate output

Let $`r`$ be the larger solution of

```math
\begin{aligned}
\frac{1}{2}+\frac{0.512r}{1+r^2}&=F,\\
r&=\frac{1024+\sqrt{26455}}{1011}.
\end{aligned}
```

In each pair spend all of its smaller mass $`m_C`$ and $`r^2 m_C`$ of its larger mass. This fits since $`r^2\lt 1.5`$. The pure pair kets with this amplitude ratio, twirled with a recorded sign, attain the required fidelity on every label. Their total acceptance probability is

```math
P=s(1+r^2)\approx 0.8369373.
```

**Certificate against every competing correction.** Assign a diagonal weight $`h`$ to each larger string and $`l`$ to each smaller one, where

```math
\begin{aligned}
h&=0.5+0.256/r,\\
l&=0.5+0.256r.
\end{aligned}
```

On each pair, subtract its payoff matrix from the diagonal weights. The result has diagonal $`h-0.5,l-0.5`$ and off-diagonal $`-0.256`$. It is positive semidefinite with determinant zero.

Within either parity block, any two distinct strings differ at two sites. The payoff matrix is therefore $`0.09 I+0.16\,\mathbf{1}\mathbf{1}^{\mathsf T}`$, with $`\mathbf{1}`$ the vector of four ones. Subtract the identity term from the diagonal weights and conjugate by the inverse square root of what remains. The rank-one term has largest eigenvalue at most

```math
0.16\left(\frac{3}{h-0.09}+\frac{1}{l-0.09}\right)\lt1.
```

Indeed the odd block contains three larger strings and the even block only one. The bound follows already from $`1.173\lt r\lt1.174`$, which gives $`h\gt0.718`$ and $`l\gt0.800`$.

Taking traces against the positive blocks and using the smaller-side budget gives the upper bound

```math
FP\le J\le hP+(l-h)s.
```

As $`F\gt h`$, this bounds $`P`$ from above. The proposed pair allocation attains equality by exhausting the smaller entries and using the null direction $`(r,1)`$ in every pair. This certifies the optimum even with the two additional parity choices.

Retaining amplitude imbalance increases the number of accepted trials at the same fidelity target. The [leaf cut bound](MODEL.md#benchmarks) of $`0.8`$ only applies when success requires exact GHZ. Here even the state before dephasing can fall short of perfect GHZ.
