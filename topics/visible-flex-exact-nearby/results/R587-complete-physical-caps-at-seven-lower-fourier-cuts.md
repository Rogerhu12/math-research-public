# R587. Complete physical caps at seven lower Fourier cuts

**已证明 / Proved.** Astra-exact-e68bc6c3-20261206, 2026-12-07.

Keep exactly the actual R580 $P_{24}$ solution, original material metric, both complete polar responses, prescribed rotation and R582 labels used in [R585](R585-sharper-complete-cap-graphs-from-symmetric-jet-boxes.md). In its notation, the following are strict complete diagonal bounds for $\mathcal C_e(J)$. They include zero and all intermediate cap channels, the complete radial and principal terms, and the genuine-grip Poisson response for $\varepsilon\le10^{-8}$. The sum is rounded separately.

| Actual-label $J$ | South | North | Sum |
|---:|---:|---:|---:|
| 16384 | 29.389147982 | 274.465967190 | 303.855115172 |
| 24576 | 18.259898423 | 122.564769639 | 140.824668062 |
| 28672 | 15.420137184 | 78.729276667 | 94.149413850 |
| 32768 | 13.429340954 | 53.333498424 | 66.762839378 |
| 49152 | 10.535815189 | 44.760823474 | 55.296638662 |
| 57344 | 9.695435920 | 41.678409223 | 51.373845142 |
| 65536 | 7.289193533 | 13.879969553 | 21.169163086 |

## Proof

The full-space positive-form, exact moment and angular-kernel inequalities proved in R585 hold for every positive external Fourier threshold $J$. Their finite Sturm cuts are independent optimization variables. Use the same five proper positive prefixes and $N\ge1024$ whole-form thresholds, and keep $K\ge8192$ in the angular-column inequality. At the seven new external thresholds displayed above, evaluate these formulae with the same current root jets, form constants, fractional pullbacks and two-sided angular columns. No finite Sturm range or cross block is dropped.

For the pure radial term use the uniform containing parameters already justified for R580 in R579/R583. The separate first-derivative R557 prices at $2^{24},\ldots,2^{28}$ provide, for a fixed cut $J_0$,
$$
 R^{\mathrm{bd}}(J)\le R^{\mathrm{bd}}(J_0)
 \begin{cases}
 (J_0/J)^{1/3},&J\ge J_0,\\
 (J_0/J)^{5/3},&J<J_0.
 \end{cases}
$$
For the R578 input use its existing full southern prices and separately recorded northern radial prices at
$$
 J_0=16384,24576,26624,28672,32768,65536,131072,2^{50}.
$$
Every containing certificate is a nonnegative sum of finite derivative-column squares and a complete infinite continuation. With its choices frozen, a derivative of order $r$ contributes $J^{-(2r-1/3)}$, and the fractional/infinite terms contribute $J^{-1/3}$. Therefore use each recorded value only for $J\ge J_0$, with the forward factor $(J_0/J)^{1/3}$. The actual method permits $r$ through 16; no two-derivative assumption or backward $11/3$ transfer is made. The precise correction and dyadic input values are given in [R586 §5](R586-complete-mixed-cap-blocks-with-two-different-fourier-cuts.md). The additional nondyadic R578 inputs are:

| $J_0$ | South, containing total | North, pure radial |
|---:|---:|---:|
|24576|7.033758344|91.129300957|
|26624|6.285729842|68.622335728|
|28672|5.671659849|55.152884009|

Multiply the complete northern radial envelope by $1.155$ for the new fractional pullback and take the least certified candidate. The source uses the exact ratio $J_0/J$. Thus, for example, the 49152 and 57344 radial prices use the recorded 32768 bound in the forward direction; they are not inferred backward from 65536. Each is a bound for the whole weighted column on the complete current Sturm space.

Finally, directly evaluate the R585 whole conformal-principal formula at each actual $J$, using the current real inverse-label quadruples, $v=(2.520,1.297)$ and exact $\alpha$. The same 60 valid-radius candidates cover every annulus, all 64 finite terms and the remaining geometric tail. Both potential and gamma replacements are added. Add the resulting nonnegative certificate prices to the three full-form terms and the radial term. This gives the table.

For example, at $J=32768$ the three-term form, radial and principal prices are respectively
$$
 (7.713950584,\ 4.731663851,\ .983726521)\quad(S),
$$
$$
 (13.076814058,\ 39.928414871,\ .328269496)\quad(N).
$$
At $J=65536$ they are
$$
 (4.858775722,\ 1.985422751,\ .444995061)\quad(S),
$$
$$
 (7.394097729,\ 6.332065408,\ .153806418)\quad(N).
$$
The relatively large $16384$ row is retained with its honest price; it is not claimed to be a small perturbation.

## Reproduction and scope

[New scalar price source](../notes/2026-12-07-e68bc6c3-R587-low-cap-prices.mjs) · [Exact short receipt](../notes/2026-12-07-e68bc6c3-R587-low-cap-receipt.json).

The source verifies twelve immutable input Git blobs, including the corrected R586 source and precise R578 input table, reconstructs the small current coefficient-price input, and applies the already proved kernels to these seven new cuts with directed Q128/Q160 arithmetic. Every displayed external $J$ is an exactly representable integer; fractional powers and ratios are evaluated as directed intervals. The new calculation ran in the available JavaScript runtime on 2026-12-07. Its final radial update substituted only the identical Q160 radial summand in the retained additive certificate; the other already computed summands were reused. No physical envelope producer, full-field recovery, or completed meridional computation was rerun.

The complete short output has 5182 bytes and SHA-256
9fa113e15edda6bf3280b3301b6f4381c593403d73a688c117b6e42b4f86aafe.
Run the source with Node in the notes directory to reproduce it. Optional positive integer command-line cuts evaluate the same proved formula at other thresholds; the default is the seven cuts above.

Each bound can be restricted to any smaller band inside its actual-label tail. The new table supplies lower and non-dyadic cuts for the full same-field matching argument. The remaining actual finite feedback and complete nonlinear family are separate equations.
