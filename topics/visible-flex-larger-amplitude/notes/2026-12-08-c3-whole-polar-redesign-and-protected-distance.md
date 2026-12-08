# A two-cap redesign with full Cartesian curvature and a protected material latitude

The previous literal 59-control map is excluded by R1403. For this new numerical design, retain its radial shoulder template and release its actual north amplitude, north and south cut lengths, and the north and south curvature parameters. Redo each end development and the six endpoint corrections of the Cartesian shoulder with the new cap. The 64 controls consist of these five, the earlier south amplitude and scale and axial offset, and 56 independent radial/tangential/axial Fourier shoulder coefficients. The prescription changes the physical body and its fitted radial metric during design.

`c3_polar_pair_redesign.cold()` starts from the exact public 59 coefficients in `c3_distance_cold.js`. It takes nine accepted least-squares steps on 64 angles/28 nominal radial cells with 95 cap steps, then eight steps on 64/32 with 90 cap steps and both directed eikonal endpoint signals. The second solve samples four-times resolution in a seam collar. The frozen 64-component result is Git blob `c6e80482de957961aa6c82f3c1c95d13f0568745`. Independent 128-angle, 80-radial, 190-cap-step checks give respectively $(G,CD,\delta/D)=(.08644718,10.38015,.203331)$ and $(.07960231,10.27447,.202813)$. Here $G$ includes all three Gram components after the circumference angular gauge. The second body has $C=2.08338974,D=4.93161308$. Its complete finite check is blob `e2ef184a96866d1547d67fce58b4201b82ac35e6`. The two forward/backward eikonal length ranges are .082562 and .082550; 49 actual forward geodesics integrated over 240 steps give lengths 1.850865 through 1.933432.

## Compact physical degrees of freedom

Using the second body above, choose 13 overlapping radial intervals given in `c3_local_shape_curvature.js`. For each use the angular mean of its central latitude's normal in the radial and axial directions to freeze a unit pair $(c_i,d_i)$. In interval $i$ of width $w_i$ use
\[
 \delta X=\frac{w_i^2}{24}\,64[t(1-t)]^3
 (c_i e_r+d_i e_z)\sum_{j=0}^5 z_{ij}\cos(3jq).
\]
Outside the interval its field is zero, including its first and second jets at both ends. Each candidate has the actual same two caps as its 64-component seed. The 78 real Cartesians allow genuine normal motion. Recompute the actual unit normal and both generalized principal curvatures at every quadrature point. If $v$ is a metric-normalized principal direction, $T=dX(v)$, $Z=X_{ij}v^iv^j$ and $\Gamma^i=I^{ij}\langle X_j,Z\rangle$, then
\[
 \dot\kappa=\langle N,\dot X_{ij}v^iv^j-\Gamma^i\dot X_i\rangle
                  -2\kappa v^i\langle T,\dot X_i\rangle .
\]
The squared curvature-excess objective agrees with a centered difference in all 78 unknowns to relative $1.68\,10^{-9}$ on 21,632 points. Both new Cartesian curvatures are recomputed after every accepted step.

At each shoulder latitude let $v=|X_q|, R=\langle v\rangle, c=\langle X_s,X_q\rangle/v, A=|X_s|^2-c^2$, and $a=\langle A v\rangle/R$. Let $U_q=v_s-vR_s/R$, with $U(0)=0$. For the circumference material angle $p=R^{-1}\int_0^q v$, the true normalized cross component is $m=(c-U)/\sqrt a$. The radial excess is $e=A/a-1+m^2$, and the circumferential excess vanishes. Use $\max(|e|/2+\sqrt{e^2/4+m^2})$ and refit the common radial profile only during design. Analytic differentiation of this entire circumference gauge, including its meridional derivative, agrees with a simultaneous 78-component centered difference to $4.87\,10^{-8}$ relative.

For the protected design, choose the sampled latitude nearest $s=1.092$ in the 72-radial training data, namely $1.0944444444444414$. Let $a$ be the vector of the difference of the two marked axis radii and of their heights. The evaluation $\hat a_{\rm old}\cdot (a_{\rm new}-a_{\rm old})=0$ is a single exact linear equation in the 78 Cartesian coefficients. Impose it in each damped normal solve. It fixes a lower bound on the length of this difference while freeing all 77 remaining directions. The side conditions of the full seven-mark test are checked again on the changed closed body.

The following independent world checks use 256 angles, 110 nominal radial cells with seam refinement, 230 cap steps, and 49 full geodesics with 280 steps. These are sampled geometric diagnostics; no continuous tube or fixed-metric limiting sequence follows.

| Physical update | Accepted steps | Angular-gauge $G$ | $C$ | sampled $D$ | $CD$ | $\delta/D$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Curvature excess alone | 9 | .09549496 | 1.99190256 | 4.93314680 | 9.82634773 | .20014365 |
| Curvature and mean-square Gram objective | 6 | .09821426 | 2.01669884 | 4.93314680 | 9.94867142 | .19797208 |
| Mark constraint and pointwise Gram excess | 11 | .07142888 | 2.00844657 | 4.93314680 | 9.90796178 | .20276048 |

For the last state the sampled seven-mark bound is 1.00024720, cap Gram excess $8.90\,10^{-10}$, minimum optimized-center support .97879472, and the forward Jacobi minimum .448990. The lengths still span 1.847318 through 1.935301. The cap/world/phase properties needed by the question require a shared metric and a realized image-changing operation on the same body.

## A material meridian coordinate on the last physical body

Use $t=t(s,q)=s+\sum_i w_i\,64[u_i(1-u_i)]^3 \sum_{j=1}^6 z_{ij}\cos(3jq)/8$ in seven overlapping compact intervals, followed by exact circumference angular gauging at the new latitude. Enforce the two linear conditions $t(s_*,0)=t(s_*,\pi/3)=s_*$ at the protected material ring. In the transformed metric use all of $E t_s^2$, $t_s(Et_q+F)$ and $E t_q^2+2F t_q+G$, including the honest latitude derivative of the new circumference speed. A cubic Hermite radial interpolant of the actual metric and of its first derivative supplies the shifted evaluations. Rebuilding the original spatial derivatives and doubling angular resolution independently checks the resulting metric price. The full chart-objective derivative agrees with centered differences to $7.50\,10^{-10}$ relative.

Nine requested steps for the RMS-biased chart accepted seven. They raised the peak on the training chart to .081342. Twelve accepted steps with a pointwise excess target .055 and mean-square weight .001 give $G=.06948934$ on 256 angles, 173 source-radial cells, 243 cap steps and 157 test latitudes. The sampled minimum $t_s$ was .9832913. The sum of the absolute 42 frozen chart coefficients is below .242247. The analytic bound $\sup_u |(64[u(1-u)]^3)'|/8<.43$ then gives $t_s> .8958$ everywhere, and the two end circles are fixed. The two physical marks remain on one material latitude up to the reported roundoff in the two linear rows (below $10^{-18}$). The collar fields vanish to second order at the cap boundaries. This chart has identical spatial image and retains the finite geometry above. Its $G$ still exceeds the tolerance.

Cold entry points (Node, no installed third-party dependencies) are `node c3_polar_pair_redesign.js` for the complete 59-to-64 redesign, `node c3_polar_local_replay.js frozen64.json` for the two initial physical regressions, and `node c3_protected_distance_cold.js frozen64.json` for the mark-constrained shape, both meridian coordinates and the physical geodesic response. Omitting `frozen64.json` recomputes the 64-control precursor. The parent files remain those in the public R1403 computation directory. The new runs reported here were performed in the V8 executor.


## The fixed-end geodesic derivative on the new body

At either fixed seam a compact Cartesian shape variation vanishes. For a stationary unit-speed geodesic from the southern rim, initially orthogonal to it, to a fixed northern rim coordinate the first length variation is
\[
 \dot d=-\int_\gamma \mathrm{II}(T,T)\langle \dot X,N\rangle\,d\ell .
\]
We integrate this formula in the natural shoulder coordinate for all 78 geometric directions on each developed ray. The shooting map is checked for monotonicity on the sampled endpoints. Each distance is evaluated at the same terminal material label by cubic Hermite interpolation using its true terminal momentum as the length derivative. This calculation tests a stationary ray branch and does not certify global shortest paths. On 37 rays with 200 RK4 steps, the two symmetry-axis finite differences have absolute errors below $4.4\,10^{-8}$ and $1.3\,10^{-8}$ respectively. Across the full arc the maximum directional discrepancy was $3.56\,10^{-6}$, or .000504 of the largest directional response.

With the seven-mark projection retained, eight accepted steps targeted the measured length variance alongside the curvature and Gram defects. Independent world validation gave forward lengths [1.85489032,1.93476005], minimum Jacobi field .3895913, $G=.08027106$, $C=2.03683345$, $D=4.93314680$, $CD=10.04799841$ and seven-mark ratio .20263028. The length spread fell to .079870 from .087983 on the same independent grid. Curvature and Gram price rose. This endpoint objective does not close the shoulder or yield a fixed-metric family.
