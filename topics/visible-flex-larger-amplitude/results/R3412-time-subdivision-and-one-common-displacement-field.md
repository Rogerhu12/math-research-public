# R3412. Time subdivision and one common displacement field

[Run 49159240939](https://github.com/Rogerhu12/math-research-public/actions/runs/49159240939) keeps the unscaled positions of R3396. For 125 combinations of strip and exterior interval, run R3380 on both charts, retaining the R3184 allowance on the disk. Group the 32 time cells into eight successive groups of four. Every active block of the R3184 refinement belongs to just one group. Untouched cells passed the stopping test. Keep the lesser of the old and new upper estimates per sign. Use R3328 on the resulting groups with squared-scale increments affine in physical time and pinned as in R3396. This yields $1.076529687$ ppb on the exterior.

In the last band interval use the actual remaining-strip bound $1.034322$ from the final run in R3396 in place of $1.04$. Thus
$$
 .75(1.034322)+.25(1.170501)+3(.0292)/16<1.073842.
$$
The new motion $B_2$ has whole error below $1.076529687$.

The first run's printed node lower estimates omitted the subtraction of the stopping comparison. Discard them. [Run 49161626934](https://github.com/Rogerhu12/math-research-public/actions/runs/49161626934) corrects this separately. With $\sigma=\pm1$, Gram difference $H$ and reference $I+C$ in the R3184 frame, use the top eigenvalue of $\sigma H-\tau C$ less its error **and** $\tau$, then the R3184 sign rule for a lower bound and restore $\tau$. At the last time node of interval 189, shoulder strip 7, radial Lobatto node 3 of order 64 and angular node 43 of order 384, contraction exceeds $1.08640113$ ppb for R3396's $B$ and $1.07150743$ for $B_2$. Since the Gram is affine in the squared-scale increment,
$$
 E(B_s)<E(B)-.0098714s\qquad (0<s\le1)
$$
for linear interpolation of those increments. This compares actual suprema.

## Repeating a single correction

Add the same $D$ to every pose of $B$, including time zero. In shoulder strip 8 at radial node 42 of order 42 and angular node 43 as above, take the meridian direction. Write $w_i$ for its old images and $z$ for the common increment. Put $M=|w_0+z|/|w_0|$, $c_i=|w_i|^2-|w_0|^2$. A price of $.01$ ppb measured against the **changed** initial metric requires
$$
 |c_i+2(w_i-w_0)\cdot z|\le 10^{-11}M^2|w_0|^2.
$$
Use record 0 in the second run with the first run's `copy[0]` weights normalized to unit absolute sum. Taking the weighted sum gives
$$
 .01M^2\ge10^9\frac{|\sum\lambda_i c_i|}{|w_0|^2}
 -2\cdot10^9(1+M)\frac{|\sum\lambda_i(w_i-w_0)|}{|w_0|}
 >.989108-.000376(1+M).
$$
Hence $M>2$. Stack rows $w_i-w_0$ for knots 61, 221 and 392 in $R$. Since $10^9 |c_i|/|w_0|^2<1.083207$, the same inequalities give
$$
 M-1\le\frac{\sqrt3}{2}10^{-9}|w_0|\|R^{-1}\|_\infty(1.083207+.01M^2)
 < .00009075(1.083207+.01M^2).
$$
The resulting inequality fails at both ends of $[2,1100000]$ and hence throughout by convexity. Thus $M>1100000$ is necessary.

For verification, apply the R3184 shoulder evaluation at the listed knots, allowing $2.5\cdot10^{-15}$ times Fourier mass plus $5\cdot10^{-15}$ after the body dot. Use $1+q/2$ with radius $q^2/6$ for the length scale. For entry radii $e_i$ and computed vectors $b_i$, allow $2e_i|b_i|_1+3e_i^2$ on each square. For the nominal inverse norm $m$ from cofactors use $m/(1-3m(\max e_i+e_0))$ for the actual inverse.

SHA-256 for `fine-clock.json` (use `full.qnum`), `outside-samples.json` and `initial-repetition.json` respectively

* `b228a21de20e066028e9e413d3f0b2c125e0ae58ab0c8a8cc9ce8aa87ef5d920`
* `3a02b312101299f412cd749b9bd644d542bdf8d074118d571f65d87128c13fb6`
* `0c16818f941adc9888cd5d7a9773bde57b43c728f7195eebd8c0a7531dfb9596`
