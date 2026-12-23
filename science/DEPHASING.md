# How often can a noisy star deliver a useful GHZ state?

[Star model](MODEL.md) · [Exact heralding](OPTIMALITY.md) · [Worked examples](TRADEOFF.md)

A useful herald can tolerate some amplitude imbalance. For three links with smaller Schmidt probability $`0.4`$ and independent phase flips of probability $`0.1`$, demand a mean fidelity of at least $`0.75275`$ on accepted trials. The best acceptance probability is **0.8369373** to seven decimal places. If the same device must also produce perfect GHZ on every accepted label when noise is switched off, the optimum falls to **0.7509333**. The [certificates](TRADEOFF.md#three-leaves) give both values without a numerical solver.

## Operational question

Use the [calibrated star](MODEL.md) with one joint hub instrument, one broadcast and local unitary corrections. The broadcast can include as many bits as needed for the correction label. Charge every input star. An unobserved, fixed dephasing channel acts on the leaves in the Schmidt basis before correction, independently of the label. Its action on a matrix $`X`$ is entrywise multiplication,

```math
\begin{aligned}
\mathcal D_R(X)_{xy}&=R_{xy}X_{xy},\\
R&\succeq0,\quad R_{xx}=1.
\end{aligned}
```

Such a channel is called a Schur channel. A Gram factorization of $`R`$ gives diagonal Kraus operators, and the unit diagonal makes the channel trace preserving. This includes correlated random phases. The channel commutes with operations on the hub, so it may already have acted on the input links. The hub sees no noise record.

Let $`P`$ be the total acceptance probability and $`J`$ the probability of acceptance **and** passing a hypothetical projection onto GHZ after correction. At a specified $`0\le F\le1`$, maximize $`P`$ subject to $`J\ge FP`$. For $`P\gt0`$, the accepted ensemble has squared fidelity $`J/P`$. A zero optimum means no positive rate is feasible. The requirement pools labels. There is no extra projection in the actual protocol.

## A finite optimization over correction choices

Write $`p`$ for the input distribution on Schmidt strings. Form a list of distributions $`g`$.

- Include the uniform distribution on each pair of complementary strings.
- For odd $`N`$, also include the uniform distributions on the even and odd strings separately.

For each $`g`$ the ket with entries $`\sqrt{g_x}`$ is a locally rotated GHZ state. Bit flips give the pairs. Hadamards on all qubits, with a possible initial sign change, give the parity states. Conversely, any locally rotated GHZ ket has a population vector $`a`$ in the convex hull of the list. Indeed, the [diagonal identity](OPTIMALITY.md#the-computational-diagonal-of-a-corrected-success-state) gives equal complementary populations for even stars. For odd stars subtract the common excess on the favored parity, then split the symmetric remainder into pairs.

**Theorem.** For each distribution use one positive semidefinite matrix $`X_g`$ supported on its strings. For any distribution $`a`$, write $`S_a=\mathrm{diag}(\sqrt{a_x})`$. Set $`B_g=S_g R^{\mathsf T}S_g`$. The exact optimum is the maximum of $`P`$ in this semidefinite program, with a separate budget for each string $`x`$.

```math
\begin{aligned}
P&=\sum_g\mathrm{Tr}(X_g),\\
J&=\sum_g\mathrm{Tr}(B_g X_g),\\
X_g&\succeq0,\quad J\ge FP,\\
\sum_g(X_g)_{xx}&\le p_x.
\end{aligned}
```

One can instead fix $`P`$ and maximize $`J`$. The matrices describe populations and coherences **before** noise. They can represent arbitrary mixed states on their supports. The correction tests the ket $`\sqrt g`$ even when the prepared state differs from it. The transpose matters for complex phases, as is seen by expanding the overlap

```math
\sum_{x,y}\sqrt{g_xg_y}\, R_{xy}(X_g)_{xy}.
```

### Implementing every feasible point

For each $`g`$ and binary string $`s`$, prescribe the conditional leaf operator

```math
2^{-N}Z^s X_g Z^s,\qquad
Z^s=\bigotimes_i Z^{s_i}.
```

These are the desired operators when noise is switched off. Summing over the signs cancels every off-diagonal entry. By the population constraints, the sum over all accepted operators is at most $`\mathrm{diag}(p)`$. Complete the ensemble with its positive residual as failure. For each operator $`Y`$ in the ensemble the hub can use the [steering effect](MODEL.md#conditional-states)

```math
(D_p^{-1/2}Y D_p^{-1/2})^{\mathsf T}.
```

Here $`D_p=\mathrm{diag}(p)`$, so $`D_p^{-1/2}=S_p^{-1}`$. Use the inverse only on the support and assign its orthogonal complement to failure. The hub sends $`(g,s)`$ on acceptance. The leaves undo $`Z^s`$, which commutes through dephasing, then rotate $`\sqrt g`$ to GHZ. This realizes both $`P`$ and $`J`$.

The sign labels can be compressed. On a complementary pair only their relative sign matters, so two words per pair suffice. On a parity sector, the sign patterns $`s`$ and its complement act identically up to a global sign. Use at most $`2^{N-1}`$ words per parity sector. With one common failure word, at most $`N+1`$ broadcast bits suffice on even stars and $`N+2`$ on odd stars.

There are $`2^{N-1}`$ pair blocks of order two and, for odd stars, two extra blocks of order $`2^{N-1}`$. The optimization and the explicit measurement table can grow exponentially. The construction can increase the number of labels, so it does not settle the [limited broadcast problem](COMMUNICATION.md).

### Why arbitrary local corrections cannot improve the result

Consider one accepted label. Its inverse correction maps GHZ to a test ket with entries $`e^{i\phi_x}\sqrt{a_x}`$. Remove these phases from the corresponding pre-noise state in the calculation. This diagonal change of variables preserves populations and commutes with the Schur channel. It requires no physical multiqubit operation at the leaves. By linearity take the state to be an unnormalized ket $`\psi`$.

Decompose $`a=\sum_g\theta_g g`$ with nonnegative weights summing to one. For $`a_x\gt0`$, split the input amplitudes into

```math
(\psi_g)_x=\frac{\sqrt{\theta_g g_x}}{\sqrt{a_x}}\,\psi_x.
```

The squared moduli sum to the old population at every such string. They also satisfy

```math
S_a\psi=\sum_g\sqrt{\theta_g}\,S_g\psi_g.
```

Set the split amplitudes to zero when $`a_x=0`$. Those coordinates make no contribution to the old overlap. Restore their populations as separate diagonal terms in the covering pair blocks, which can only increase the new overlap.

The contribution of the original label to $`J`$ is the squared seminorm of $`S_a\psi`$ for the positive matrix $`R^{\mathsf T}`$. By Cauchy–Schwarz,

```math
\lVert S_a\psi\rVert_{R^{\mathsf T}}^2
\le \sum_g\lVert S_g\psi_g\rVert_{R^{\mathsf T}}^2.
```

Here $`\lVert v\rVert_A^2=v^\dagger A v`$. Sum the outer products of the split kets and the restored diagonal terms into the corresponding $`X_g`$. The original steering constraint implies the population caps. Total mass is unchanged and overlap yield can only rise. This proves the converse, including for mixed inputs to the channel by summing their pure components. The same split works simultaneously for every $`R`$.

## Requiring perfect heralds when noise is absent

Suppose each accepted label must also give exact GHZ with the same correction if the channel is removed. The pre-noise state on that label is then proportional to its test projector. Its conditional noisy fidelity is $`a^{\mathsf T}R a`$. This quadratic form is convex on real vectors because $`R\succeq0`$. Replacing $`a`$ by its mixture of generators preserves the average populations and weakly improves the overlap by Jensen's inequality. The sign construction above implements the replacement using only perfect noiseless heralds.

Thus the exact optimum under this extra requirement is a **linear program**. Use nonnegative masses $`w_g`$ and maximize $`P=\sum_g w_g`$ subject to

```math
\begin{aligned}
\sum_g w_g g&\le p,\\
\sum_g w_g\,g^{\mathsf T}R g&\ge FP.
\end{aligned}
```

At zero noise every entry of $`R`$ is one. This recovers [exact heralding](OPTIMALITY.md). The larger semidefinite program recovers it at zero noise and $`F=1`$, since every accepted state then passes the GHZ projection with certainty.

For independent phase flips see the [even-star formula and odd-star separation](TRADEOFF.md). Noise that changes Schmidt populations, a fidelity floor on each label, and general leaf filtering are outside these conclusions.
