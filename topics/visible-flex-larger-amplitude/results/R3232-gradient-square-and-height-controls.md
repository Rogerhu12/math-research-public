# R3232. Derivative constraints inside the physical material normal and tangent solve

Use the same unscaled 393 interval motion as R3188 and the same contact knot 19. The variables are the material scalar height $h$ and the three components of $W$, with $V=\Pi_X W$. Coefficients, field sizes and derivatives in the proposal are measured in nanounits. Refine by splitting each radial span of level two of R3140 equally into four for left endpoint below $.08$, into two for the remaining left endpoints below $.42$ or strictly between $1.45$ and $1.92$, and otherwise retaining it. Use 96 equal angular spans. The same reflections and polar supplements as R3212 apply.

## Constraining the derivative costs of the scalar

For each shoulder root of the first original time slab put
$$
 a_R=\sqrt2\max\left(\frac{\Gamma_R/\sigma_R^2+11/\sigma_R}{1.4\cdot10^6},
                        \frac1{9400\sigma_R}\right),
 \qquad
 b_R=\frac2{5.6\cdot10^6\sigma_R^2}.
$$
Take the maximum of the first weights over every root meeting the support of each first control difference of the scalar, and use the second weights in the same way on its second derivatives. The control differences include the knot denominators and degree factors. As in R3224 the support calculation uses all adjacent cells, with $10^{-10}$ coordinate padding. At a point in the shoulder neither the pole modes nor their derivatives enter.

Call the resulting weighted scalar derivative map, stacked below the diagonal weights $1/49$ for Cartesian coefficients and $1/96$ for scalar coefficients, $A$. If $\|Av\|_\infty\le1$ for the free vector $v$, then on a shoulder root
$$
 \frac{D}{\sigma_R}\le9400,\qquad
 \frac{H+\Gamma_R D}{\sigma_R^2}+\frac{11 D}{\sigma_R}\le7\cdot10^6.
$$
Here $D,H$ are the flat first and second derivative norm bounds from control differences. The two first entries have Euclidean norm at most $\sqrt2/a_R$ and the three second entries, counting the mixed entry twice, have norm at most $2/b_R$. These inequalities explain the weights. They do not check R3212 since even on the shoulder that test takes separate maxima over neighboring roots. The disk, the neighbor maxima and all the other tube requirements are checked afterwards using the original interval controls.

## Keeping the nonlinear contribution during the fit

At a training label let $R$ denote the initial normalized Gram residual of $P$ in ppb and use $g_*$-orthonormal directions throughout. The linear response is
$$
 Jv=-2\operatorname{sym}(dX^T dV)-2h b_P .
$$
The implementation writes the first term as $-2\operatorname{sym}(dX^T dW)-2(n_X\cdot W)b_X$. This follows from $dn_X=-dX S_X$. In each proposal subtract both components of the derivative of $(n_X\cdot W)n_X$ from the derivative of $W$, including the term involving $dn_X$. Use the updated quadratic response
$$
 Q(v)=(dh^Tdh-dV^TdV)/10^9 .
$$
Thus even a direction with a large scalar gradient responds through its entire positive square in the iteration. Only the separately small $h^2$ term in R3188 (1) is omitted from the proposal objective.

Use a common factorization in the two trials. In addition to the Frobenius Gram operator $J^TJ$ and the positive ridges recorded in the source, the matrix contains $.14^2A^TA$. Split the corresponding response into a second variable constrained to the interval $[-.14,.14]$ entrywise. The projection on this interval is clipping and its multiplier is updated separately from the matrix multiplier. At each iteration rescale the proposal so that the numerical maximum of the weighted controls is at most $1.45$, carry the update $.7Q_{\rm old}+.3Q(v)$ to the next right hand side, and score candidates after imposing the numerical unit bound by a common rescaling. Use the spectral proximal map of R3200 in one trial and decreasing prescribed spectral thresholds in the other. All decisions are made from the computed proposals. The reported positions do not depend on any claim of convergence of the splitting steps.

On each held grid differentiate the graph and change of labels directly, including the $h^2$ term and the new denominator. Check the linear formula independently before adding the quadratic terms. These prices use the graph before ambient averaging and the label before nearest projection, as in R3188. The $C^2$ construction below uses the R3208 charges in a separate step. This is a static comparison on the actual unscaled background at one physical knot.

## Actual prices

[Run 49096848980](https://github.com/Rogerhu12/math-research-public/actions/runs/49096848980/job/151025729071) uses 114,553 free coefficients. The four component counts are 28,513, 28,513, 28,715 and 28,812. The control constraint matrix has 224,633 rows. The held comparisons use $(687,299,.313)$ and the refined partition with three shifts at phase $.281$. The unmodified position gives $1.492808$ ppb rounded up on each. The following entries are rounded up in ppb.

Matrix update | Fit | Half step, independent | Half step, refined | Full step, independent | Full step, refined
---|---:|---:|---:|---:|---:
Spectral proximal | 1.070332 | 1.283351 | 1.286348 | 1.124963 | 1.129428
Prescribed thresholds | .736124 | 1.124294 | 1.122396 | .812406 | .800887

The full-step prices on the second row are substantially smaller than those on the first. At the finer held maximum for the second row the active label has coordinates approximately $(.528215,.350598)$. In particular the region around the original input maximum at $(.023188,.263091)$ is no longer sufficient to evaluate proposed improvements. This experiment does not improve on the lowest central-knot prices of the unattenuated R3188 fits.

## Uniform amplitudes with the earlier scalar library

The two complete sets of interval control bounds for the **unattenuated** fields are as follows, using the notation and nanounits of R3212. All entries are rounded upward. The last row is an envelope over all fourteen old fields, taken from the full-step columns of [job 151002090129](https://github.com/Rogerhu12/math-research-public/actions/runs/49089352545/job/151002090129).

Fields | $\lvert W\rvert$ | $l$ | $f$ | $d$ | $B$
---|---:|---:|---:|---:|---:
Spectral proximal | 2.778 | 659 | 12.274 | 2732 | 775558
Prescribed thresholds | 8.899 | 1972 | 33.961 | 6685 | 2456693
R3188 | 38.381 | 3208 | 51.587 | 10001 | 2365392

On $[0,1/16]$, R3216 gives $k=3.022825$ as a common upper bound for the curvature of $P$ over the whole sphere. For arbitrary convex combinations of the sixteen fields and zero at half step the size bounds of R3208 hold. In particular $|V|\le |W|<2\cdot10^{-8}$. The common upper bounds on $d,B$ over the whole sphere also apply on every needed neighborhood, so R3208 (1) is bounded above by
$$
 \frac1{1-2.02\cdot10^{-9}}\left(
 \frac{k}{1-k\,10^{-7}}+
 \frac{(2456693+3.25\cdot3.025\cdot10001)10^{-9}}{2\cdot.99999909}
 \right)<3.024105 .
$$
The different knot placements in the two spaces cause no difficulty since we take convex combinations of the physical fields. Use arbitrary continuous coefficients in the specified convex hull, supported on this early interval and zero at zero. We obtain the full-motion reach and endpoint conclusions of R3208. For the first row alone, $d<2732$ and $B<775558$ allow even the full step in this curvature test.

Reducing the common half step to **one seventh of the raw vectors** gives the whole-time relative metric bound below $965$ ppb by substituting $l=3208/7$, $f=51.587/7$ and $g=10001/7$ in R3212 (2). Thus the enlarged library at that amplitude also satisfies the $10^{-6}$ ceiling throughout. The static values in the first table refer to the pre-averaging physical comparison only.

Artifact 16669768440 contains `static-material-pressure.npz` with SHA-256 `b57efde7c9d90cb8f55283d256cee909af644eb54526acb7327b751aef681860` and `static-material-report.json` with SHA-256 `ea15b38ed8dfd59e33d51dd247bbd56f7b0aad4f145d626bda3099bda22fab9d`.
