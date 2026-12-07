# Physical Fourier coefficients for the 355-mode meridian system

**Proved at the R497 reference field.** For the scalar principal coefficient
$D=B_{\theta\theta}/W^{3/2}$, every meridian time in
$[4.9485,4.9495]$ satisfies
$$
 .00010481070<\sum_{j=97}^{708}|\widehat D_j|<.00010512937 .
$$
Here $\phi=3\theta$ and the hat uses complex Fourier coefficients, normalized
by the circle length. The corresponding sum for
$-2[w^2(B_{\tau\tau}+B_{\theta\theta})+2kv]/W^{3/2}$ is
between .00022588593 and .00022819710. These frequencies occur in products
of physical modes $0,\ldots,354$.

The local checker uses the exact endpoint-jet field, the two integrated
moment corrections and all its physical angular derivatives. The R498
southern Q160 root differs from the dyadic starting time by less than
$4.37\,10^{-16}$. The initial log-radius padding $3\,10^{-15}$ covers
transport to this time. Integrate $u=(\log w)'$ with the R487 directed
sixth-degree metric coefficients on their own smooth pieces. The 495
closed steps to 4.975 give $1.043438457865750<w<1.043438457865765$ there.
The three common scalar/metric elements covering the displayed subinterval
use outward cubic models in their normalized local time.

At 4096 physical angles the Möbius pullback and its first two derivatives
use Q160 roots of unity. On the material strip .017 the Möbius argument lies
in the balanced strip .045 of R496. For a symbol bounded there by $M$ the
alias per retained coefficient is at most
$M(e^{-.017(4096-j)}+e^{-.017(4096+j)})/(1-e^{-.017\,4096})$,
hence below $9.692\,10^{-26}M$ for $0\le j\le708$.
For the compressed multiplication matrix the pointwise spatial remainder
acts on the exact grid isometry with norm at most its supremum.
Radix-two FFT roundoff on the four polynomial coefficients costs at most
$54\cdot 128\cdot 2^{-53}\cdot13$ times the sum of their grid suprema,
by the unitary butterfly bound followed by Cauchy–Schwarz on the retained
signed modes. The full compression error for $D$ is below $4.169\,10^{-11}$
on the displayed interval. Over the whole interval [4.925,4.975], 1156
closed children of 136 common parents give $9.04015\\,10^{-5}<\\sum_{97}^{708}|\\widehat D_j|<.0001067410$
at every time and a $D$ compression error below $6.611\\,10^{-10}$. Angular
derivatives in a weak row apply after this multiplier bound.

Reproduce with `r508_physical_material_integral/material_terminal_local_metric.mjs`
(meta, R498 narrow physical turning means receipt, clock output, 4.925,
4.975), then `material_terminal_slab.py AREA CLOCK --left 4.9485 --right
4.9495`. The coefficient and Fourier check in run 47915678981, job
146964764574, additionally examined 81 individual times and all eight
symbols through order 708. All 97 earlier enclosures overlap at those times.

**Numerical evidence for the bordered terminal matrix.** On the same input,
jobs 146964764976 and 146964765046 condensed the two physical trace
directions, all 355 angular coordinates and the two border parameters.
The least singular values on 1362 and 2605 quadratic radial elements are
$6.37302509\,10^{-5}$ and $.000225059681$. The field-only values are
$7.60870694\,10^{-6}$ and $2.55292629\,10^{-6}$. A continuous radial
gap still requires error control for the complete terminal matrix and the
actual boundary graphs. These designs use the R581 reference form and principal polar comparison.
