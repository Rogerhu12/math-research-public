# Two new reciprocal lapses pass whole-latitude curvature and mean gates on the two retained small-core images

**Proved scalar bounds and numerical target selection.** The old frozen target is excluded by the [outer positive-latitude mean obstruction](../results/R938-the-outer-positive-latitude-excludes-the-frozen-small-core-clock-and-admits-a-convex-lapse-repair.md). This run replaces that target while retaining each of two separately saved complete Cartesian images. Both replacements satisfy exact all-radius polynomial curvature and one-sided mean bounds, directed analytic core-mean endpoint windows, and the new finite mean and tilted-end screens. Neither retained image is an isometric or sufficiently thick carrier for its new target.

## The two retained worlds and the changed variable

[Run 47290750958](https://github.com/Rogerhu12/math-research-public/actions/runs/47290750958), job 144898293580, restored the complete twelve-step world 32e0efdeb4cb368aba4c7c82371be91aae34648efb561d1f32c3f37f77a92ac3 and the complete ten-Gauss-step world f566f6b7844a3898eb32414292a0eacb24f3ca685f9e7bbaadcf8faa333b446f. The first has the smaller error on the retired target; the second has the smaller sampled curvature. Their positions, normals, principal curvatures, physical diameters and ordered-pair penetrations are unchanged in this calculation.

The scalar $q$ and its two endpoint jets are unchanged. The genuinely new unknown is a clamped cubic spline
$$
j(x)=1/h(x)>0,\qquad
g_j={1\over j(r^2)q(r^2)^2}\,dr^2+{r^2\over q(r^2)^2}\,du^2.
$$
There are fourteen free coefficients for $j-1$, with the first and last three full spline coefficients fixed at zero. Thus the two-jets of $j$ equal those of 1 at both hard endpoints, and $j=1$ on the complete analytic core. The new input uses the design curvature bound $B=4$, appropriate to a proposed diameter upper bound 2.5 and tube radius .25. These are construction targets, not bounds already established for either physical world.

For fixed $q$, define $v_0=1-2xq_x/q$ and $K_q=4[q(q_x+xq_{xx})-xq_x^2]$. Then
$$
K_j=jK_q-q^2v_0j_x
$$
is affine in every new coefficient. Evaluation through the independent reciprocal $h$ formula agreed to $2.67\,10^{-15}$ and $3.56\,10^{-15}$ on the two returned targets.

## Whole-radius constraints, with exact returned-coefficient checks

The code divides the common $q,j$ polynomial partition into 68 cells. On each cell it constructs the exact rational polynomial $K_j$ in a local coordinate. Converting to degree-16 Bernstein coefficients gives 2,312 linear inequalities. The original binary64 input numbers and returned coefficients are treated as their exact dyadic values. A $10^{-6}$ interior allowance is included in the floating LP rows; the final coefficients are then substituted back into the rational inequalities.

For a cell, exact Bernstein bounds on $q$ and rational outward square roots give $P_{\min}\le P=r/q\le P_{\max}$. With $P_{\rm out}=1/q(1)$, put
$$
T_{\min}=.00418+\operatorname{dist}
 \bigl([P_{\min},P_{\max}],P_{\rm out}\bigr).
$$
The true shoulder's increase in $P$ is greater than .00418. Total variation along the remaining path is at least the difference of its endpoints. Thus $T_{\min}$ is a lower bound on the relevant variation for every circle in the cell. The imposed upper bound
$$
K_j\le \min\left\{B^2,\,
 {B(1+BT_{\min})\over P_{\max}}\right\}
$$
is stronger than the required waist-mean inequality on that entire cell. The lower bound is $K_j\ge-B^2$. This is a sufficient way to pass that **necessary** mean test; it does not solve the Gauss–Codazzi system.

Both returned targets passed the exact rational checks. The largest upper Bernstein excess was below $-9.99999999\,10^{-7}$. The lower-curvature world's positive $j$ lower bound is .24657185695211892; the other world's is .23762026928119317. Both have $j\le1$ by the coefficient convex-hull property. The regular constant-curvature core remains the already defined exact core.

These exact scalar statements refer to the archived dyadic $q$ coefficients. Transferring their strict margins to the nearby coefficients defined by the true smooth shoulder requires the corresponding coefficient-enclosure calculation. The new target selection does not by itself finish that donor transfer.

## The full angular metric fit and both hard mean windows

Every saved angular label on both complete grids of a given world enters the two-by-two Loewner inequalities. First the old normalization is removed: the radial Gram entry is multiplied by the old $h$, and the mixed entry by $\sqrt h$. At a prescribed relative error, the lower and upper matrix inequalities give one interval for $h$ at each radius. Intersection over the full angular ring and reciprocal conversion gives linear lower and upper bounds for $j$.

The same LP also has 52 auxiliary values of $J=-P\langle\ell\rangle$. It uses the coherent branch $J\ge0$ throughout this design search. This is an extra restriction on the trial class on negative-curvature regions, not a theorem that every possible completion must obey it. Its failure would not exclude all metrics.

The analytic positive core gives the directed endpoint window
$$
.6296001143389698\le J_{\rm core}\le .6317348475636952.
$$
It follows from the explicit pinching expression in [the true positive-core mean theorem](../results/R938-the-pinching-of-a-registered-positive-core-bounds-its-true-latitude-mean-and-normal-image-at-every-rim.md), using rational arithmetic and outward square roots. The waist and the true shoulder variation bound give $.964\le J_{\rm shoulder}\le1.036$ for $B=4$.

On each node interval the LP includes the three integrated budgets
$$
|\Delta J|\le B\,\operatorname{TV}(P),\qquad
|\Delta(PJ)|\le\int P|P'|(B+K_j/B)\,dr,
$$
$$
|\Delta(J/P)|\le\int {|P'|\over P}(B-K_j/B)\,dr.
$$
They follow respectively from mean Codazzi, the trace bound and the deviator bound for principal curvatures in $[-B,B]$. The pointwise node inequality $PK_j\le BJ$ is included as well. The two independent quadrature orders were 48 and 96; the largest difference among these scalar/matrix integrals was $6.05\,10^{-7}$. The interior quadratures and auxiliary-node feasibility are numerical screens. They are not a continuous mean-feasibility certificate.

Each world used one initial LP and fourteen new bisection LPs. The finite feasible brackets were
$[.7241007958,.7242612399]$ and $[.6999307132,.7000866712]$. No old lapse fit, spatial direction, amplitude, PDE or FFT was repeated.

## The selected targets and their actual costs

| Measurement | Target on the twelve-step world | Target on the ten-Gauss-step world |
|---|---:|---:|
| Maximum relative Gram error on either retained grid | .724261239849 | .700086671241 |
| Retained angular-error floor | .371284274695 | .444783347131 |
| Meridian length from shoulder to core | 1.470414523605 | 1.445418784665 |
| Signed curvature at largest sampled absolute $K_j$ | -5.916978463533 | -5.796591650264 |
| Exact lower bound for $j$ | .237620269281 | .246571856952 |
| Exact maximum lower-bound excess, $-16-\min K_j$ | -10.0764461393 | -10.1984837193 |
| Largest sampled tilted-end excess | -.407531159232 | -.387461471297 |

The old selected lapse had meridian length 1.0327077437. Enforcing the new necessary constraints substantially lengthens the radial metric. The resulting Gram errors are larger than those of the same images on the now-excluded target. This is not a physical improvement or a fixed-target refinement.

There were eight genuinely new tilted geodesic solves, at offsets $+24,-48,+80,-112$ in the 512-angle convention, followed by distinct independent quadrature checks. The first target's lengths were 1.4871448394, 1.5361591393, 1.6460295562 and 1.7969708186; the second's were 1.4624230695, 1.5122003891, 1.6235856670 and 1.7762234801. Both 96- and 192-node clocks agree to ordinary roundoff. All four tested endpoint comparisons have negative excess for each target. This says nothing about untested continuous geodesic directions or global normal tubes.

The target on f566f6b7844a is the preferred new small-core input because its retained whole image has both the smaller new-target Gram error and the smaller sampled curvature. The alternative a9ac72be0b5d target is separately retained. The proposed continuation releases actual whole-core pose and annular position, or uses the clamped harmonic reconstruction to alter the full physical image; merely changing an angular label cannot remove the remaining physical Gauss discrepancies.

## Pinned artifacts and execution

- Trigger: 8e996e6b02d1dbe637a027148e30436309f32cf3.
- Source blob: 05b2a50ecec77dc38cf03e0706ed9e896099433d; SHA256 eeeb0453d9e3fbfb7e4c3c8f32e150fb5b271f1860b7fc8efc67784a850bf820.
- Configuration blob: 0703934c3fdcb775d0e7fae1a94ca30e225185d0; SHA256 b2098d65b6a5c1ae110bb372968b218edcf7fc2875b3c79166ef3045928d2adb.
- Workflow blob: 8470bb364da4dbdd04bdcf0dd74b145582ecd141.
- Summary: 53102 bytes, SHA256 06cd21f884d4ea055f58999776c9864d6bced2fcae87ba00a535770691d159d1.
- Artifact 15818449192: 13149050 bytes, SHA256 551b998e3111453af2e1c2e316a3a2adf6fb1c584a9a4eac6523aa0ea2e3820b.
- Actual outer time 4126693523 ns **includes** inner science time 3577227569 ns.

| Saved target or complete held object | Bytes | SHA256 |
|---|---:|---|
| new-reciprocal-lapse-on-whole-world-0.npz | 6785 | a9ac72be0b5d3a151dbee5183a617566c1a88570f5137644eb22ee2df39fff2d |
| same-whole-image-new-reciprocal-target-0-0.npz | 1892133 | 1324ecb4d770bd03d8333ca4ad825d9bed9684b97d89595938ac14fff34e5fed |
| same-whole-image-new-reciprocal-target-0-1.npz | 3545164 | 552a55f91d9eb69cd4690aea8e9cc8c617d98a151f888e8e0663a14106ac2a29 |
| new-reciprocal-lapse-on-whole-world-1.npz | 6783 | 59903ff80f277e1b5fbdb4a91233ce6e44af311067cdf37cca16006f4a4416f3 |
| same-whole-image-new-reciprocal-target-1-0.npz | 2698007 | 3147f26b957b1bc8b0bdd685daffa920b058ba1b5e1910075a8c774e43f13bf8 |
| same-whole-image-new-reciprocal-target-1-1.npz | 4999665 | 05477c161bebe56e290c86383cd7aa820ff87180d9215132a017286fa9620cdc |

The state explicitly stores inverse_lapse_knots and inverse_lapse_control. The retired lapse keys are renamed prior_lapse_knots and prior_lapse_control, so a later caller cannot silently use the excluded target. The root read the official logs, every new LP decision, both exact returned-coefficient certificates, all eight endpoint readings, the receipt and artifact metadata. The task remains the construction of one complete thick fixed-metric carrier and its convergent full family.
