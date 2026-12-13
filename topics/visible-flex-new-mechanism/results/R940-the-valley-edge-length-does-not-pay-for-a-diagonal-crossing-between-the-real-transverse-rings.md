# Two longer developed valleys still have a short path on the closed surface

**Proved.** The [symmetric developed valley](R940-a-longitudinal-valley-on-the-core-of-four-equal-sleeves-and-a-two-sided-rolling-rule-for-its-thickening.md) needs another change of its actual initial roof. At a single cell its two rigid end sections require common relative squared-metric error greater than $.088$. The asymmetric valley specified below requires more than $.102$. These bounds include sufficiently close smoothings of the prescribed geometries. They do not rule out the same end motion with a different initial disk.

## Path and positions

Use axial station $s\in[0,S]$, $S=2p+B+L$, $p=.017$, $b=1.01$. The limiting initial cell axis has a straight of length $p$, a circular turn of one radian at radius $B$, and a final straight of length $p+L$. The terminal cell has the two straight lengths interchanged. Let $w=h'/\sqrt{1+(h')^2}$ be the slope variable of the developed sheet and take $u=.018$, $v=S-u$. The entrance mark is at the **inner** side of the upper edge and the exit mark at its **outer** side. In the upper circular coordinate $\beta$ of the linked metric (2), follow
$$
 \beta(s)=
 \begin{cases}
 \pi& 0\le s\le u,\\
 k(v-s)&u\le s\le v,\qquad k=\pi/(v-u),\\
 0&v\le s\le S .
 \end{cases}
$$
The two steep changes of slope occur precisely where $\sin\beta$ is zero. The path passes through the true upper curved surface between them. Its terminal chord projects to the axis plane with components
$$
 X=p+L+(B+b)\sin 1+p\cos 1,\qquad
 Z=B-b-(B+b)\cos 1+p\sin 1 .
$$
The height difference is immaterial. Set $g=\sqrt{1-w^2}$ and $\kappa=B^{-1}$ on $[p,p+B]$, zero outside it. The initial path cost is
$$
 2u-\frac{b(u-p)}B+
 \int_u^v
 \sqrt{\left(\frac{1-bw'\sin\beta}{g}+b\kappa g\cos\beta\right)^2+
                b^2(k+\kappa w)^2}\,ds .                              \tag{1}
$$
In particular using the length of the developed upper edge in place of (1) misses both the transverse position and the term with $w'$.

Use first $B=2.34,L=2.12,H=.87$ and $w=(.246/.528)\sinh(.528(s-S/2))$ on $[u,v]$, as in the linked construction. Also test the different dimensions $B=2.04,L=2.16,H=1.02$ with $z=2.08$ and
$$
 w(s)=-.67820\exp(-.59(s-u))\quad (u\le s\le z),\qquad
 w(s)=w(z)+J(s-z)\quad (z\le s\le v)
$$
for $.49199\le J\le.49201$. In both cases use zero slope past the two ends. The latter range allows equal end heights. Indeed if $r=w(z)$, $d=(\arcsin(.67820)-\arcsin(-r))/.59$ and $l=v-z$, take
$$
       J=\frac{2d\sqrt{1-r^2}-2rl}{d^2+l^2}\in(.491998,.492000).
$$
This follows by integrating $h'=w/\sqrt{1-w^2}$ and squaring the resulting identity, whose two sides have positive sign. The numerical bracket follows for instance by testing the corresponding sine values for the inverse sines with Taylor bounds through degree 22. The asymmetric calculation is conditional only on using those positions and the stated initial roof. It does not require a separate embedding or reach proof.

## Uniform integration check

The [small checker](../scripts/r940_test_the_diagonal_through_each_developed_valley_between_the_two_end_rings.js) takes no arguments. Split the integral at the bend exit and additionally at $z$ in the asymmetric case. Each segment uses 256 equal intervals. The slope is increasing on each segment. Enclose its range by the two endpoint values, allowing $.00003$ on both sides for the asymmetric case. This covers the whole interval of $J$ since $.00001(v-z)<.000022$. Let $d_-,d_+$ be lower and upper bounds on $|w|$. Then $g$ is between $\sqrt{1-d_+^2}$ and $\sqrt{1-d_-^2}$. A lower bound on $w'$ is $\sqrt{.246^2+.528^2d_-^2}$ on the symmetric part and either $-.59\max w$ or $.49199$ on the asymmetric parts.

The first entry under the norm in (1) is positive since $bw'+b\kappa<1$ throughout the listed segments. For an upper bound use the minimum endpoint sine and lower derivative in its numerator, minimum $g$ in its denominator, and the larger product of either $g$ endpoint with the maximum cosine. Bound the other absolute entry by the larger endpoint value over the interval of $w$. These are simultaneous interval bounds and apply without a quadrature assumption.

The default V8 run returned cost upper integers $456006,432063$ and chord lower integers $498690,479084$ in units of $10^{-5}$ before arithmetic allowance. The single JSON line with LF has SHA-256
`4c9df7f3a9e12be5e9dc993c06b011f81dcae835c2b3d0bb403e429bb1448dcb`.
Sine, cosine and exponential use Taylor polynomials through degrees 24 or 25. The omitted tails are below $10^{-12}$ on $[0,\pi]$ for the circular functions and $[-1.3,1.3]$ for the exponential. The absolute term sums are below 24. With fewer than 100 rounded operations in a term and its summation, $10^{-10}$ covers input and binary64 rounding in these elementary evaluations. All nonconstant denominators in the interval calculation exceed $.52$. Square roots by 34 bisections from 0 to 64 have error below $10^{-8}$ here, including the rounded square comparisons. Consequently the interval entries err by less than $10^{-5}$ each (the sine range, derivative and both $g$ bounds each have errors below $10^{-7}$). A total allowance of $.0003$ covers the integration and chord calculation. In particular
$$
 \begin{array}{c|cc}
       &\text{initial cost below}&\text{terminal chord above}\\ \hline
 \text{symmetric}&4.561&4.986\\
 \text{asymmetric}&4.322&4.790 .
 \end{array}
$$

For the smooth resets of the slope, the $w'$ term has an integral over a reset window bounded by a constant times the width of that window. Indeed $g$ is bounded below, the variation of $w$ is bounded, and $\sin\beta$ vanishes at that reset. The other terms there are bounded. Ordinary smoothing of $\kappa$ changes the integral continuously by its $L^1$ convergence. The final smooth approximation of the offset surface and the optional small corrections of the integrals preserve the strict bounds. At fixed smooth axis and slope the unsmoothed offset has bounded curvature and the smooth surfaces converge in $C^1$ local graphs. The same path can therefore be transferred with arbitrarily small length change and its endpoints matched on the retained rigid profiles.

Finally an initial cost $C$ and terminal chord $D>C$ force common error at least $(D^2-C^2)/(D^2+C^2)$ by comparing the two first forms along the actual material path. This gives the stated bounds. The motion inside the candidate disk could have arbitrary labels away from the two fixed sections. The comparison uses only the initial metric and those two terminal positions.
