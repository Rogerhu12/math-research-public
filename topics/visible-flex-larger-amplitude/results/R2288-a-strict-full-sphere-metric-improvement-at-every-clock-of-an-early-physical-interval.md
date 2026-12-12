# R2288. A strict full-sphere metric improvement at every clock of an early physical interval

Fix the actual R2151 initial metric $g_*=F_0^*e$. Let $I=[.015225383132953851,5/256]$, let $P_t$ be the degree-six position interpolation of the seven original R2151 poses specified below, and write $E(Z)=\sup_{p,v\ne0}|(Z^*e-g_*)(v,v)|/g_*(v,v)$. There is a single continuous family $Y_t$ of closed $C^2$ material immersions on $I$ such that
$$
  E(P_t)>2.41775297\ {\rm ppb},\qquad E(Y_t)<2.38009604\ {\rm ppb}
  \quad(t\in I).
$$
The improvement at each individual clock exceeds .0376569 ppb. The decrease of the maximum over the entire closed interval exceeds .2093568 ppb, since $\max_I E(P_t)>2.58945291$ ppb. Both comparisons include the complete shoulder, both caps, the two poles, the seams, and every tangent direction.

**One family of positions.** Put $a=\min I,b=\max I,u=(t-a)/(b-a)$. For $j=0,\ldots,6$, use the original physical position at the binary64 clock printed by the frozen program, with endpoints set exactly to $a,b$ and interiors computed by $(1-j/6)a+(j/6)b$. Evaluate their Lagrange interpolant at $u$ using nodes $j/6$. Let $D_a,D_b$ be the two frozen full-sphere R2280 position corrections, including the exact material two-jet matching at the cap rims. The map measured here is
$$
       Y_t=P_t+(1-u)D_a+uD_b.
$$
All three coordinates are interpolated before taking any metric. The raw and corrected endpoint maps match, respectively, the original R2151 movie and the corrected R2284 movie at the two interfaces. Regularity of each material map and its $C^2$ dependence on time follow from the fixed finite sums. The reference map at clock zero can be kept exactly when the indicated outer movies are attached.

**Continuum verification.** On the shoulder the verifier uses 256 radial Lobatto intervals per common polynomial cell, 768 longitude intervals per quadrant and 56 time-angle intervals. A low-degree matrix approximation to the local inverse square root of the initial Gram tensor gives the frame. The spectral norm of the signed polynomial residual is bounded by radial and angular norming applied separately to a fitted polynomial and its remainder. The degree-12 time residual is priced both by temporal norming and by its own enclosed second derivative. To obtain a lower bound at *every* clock, the verifier evaluates identified true tangent tests on 2048 time-angle intervals. The nearest-node derivative loss is bounded by $6\pi/2048$ times that cell's previously certified maximum. Short products use at most eight binary64 terms per block followed by an extended-precision accumulation. The independently verified polar enclosures use the regular center form and the physical-radius quintics. Both caps have corrected upper bound 1.730333 ppb. The material metric error bound implies immersion throughout this interval.

[Compensated shoulder program](https://github.com/Rogerhu12/math-research-public/blob/7f1396b20f97404e8fe055182a88c988ae3697e5/.github/workflows/larger-6b811939-osc-frozen-metric.yml) · [Shoulder calculation and reduction](https://github.com/Rogerhu12/math-research-public/actions/runs/48966824048) · [Polar and original comparison program](https://github.com/Rogerhu12/math-research-public/blob/6ab90eb17f0d5d79b1093b760a942026d62ad5e8/.github/workflows/larger-6b811939-osc-frozen-metric.yml) · [Polar calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48959824506)

| Part | Public job | SHA-256 of the JSON enclosure |
|---|---:|---|
| Shoulder 0 | 150608388724 | `68c8ca892b3cdab84e89f3037c7b8632c5ad164992dfd63b7488869ab13debd9` |
| Shoulder 1 | 150608388872 | `b68a79ae39dcdadddf5eedc02f8f764a08209f5c67c351c2867607dda1654f9e` |
| Shoulder 2 | 150608388610 | `e8e3acbcd90c3c66c72123d9a18f9d4be19bbdad6a36039ae988bc78581a3e28` |
| Shoulder 3 | 150608388756 | `0b8035b694fd355035c627b8fbad238b3fc5ccbfc8d4a0475616385184647c90` |
| Polar 4 | 150586211141 | `85e430c663d8b78f73297f82072d5b3dabec030b193a9f8898892451d9f7b93c` |
| Polar 5 | 150586211087 | `1a99784162c743c08815ca62b801888314669031de8e8cd3f2a98582576202ff` |
| Polar 6 | 150586211108 | `f340de61d1330646b003e79253b74f8a3675abb8c36132d14527e1d16ac03a8e` |
| Polar 7 | 150586211216 | `adfb40bcfcb013d359a5b9a90327e99b878d7896843a358b0f7da94c6917a871` |

The proved comparison concerns the stated seven-pose interpolation with the same physical initial metric. A corresponding inequality for the original rational time law, an independent reach bound for the interpolated interval, and global solver-tolerance convergence remain open.
