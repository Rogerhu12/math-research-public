# Moving both physical endpoints while solving the three mirror-length constraints

Take the [three-length calibration of the eleven-patch motion](R940-calibrating-the-three-complete-mirror-arcs-on-the-macroscopic-eleven-patch-motion.md). Its physical surfaces are closed embedded spheres. The Cartesian reflections extend the positive octant, and the second half of the path is obtained by exchanging the horizontal axes and reversing the first half. The two marked waist feet have Gaussian curvatures differing by more than $7.39$ in the original calibrated first pose. An [endpoint exchange isometry](R940-a-continuous-symmetric-shape-path-forces-an-exact-exchange-isometry-of-its-endpoint-metric.md) would have to match those curvatures.

There is a continuous family of actual $C^2$ positions with these properties:

* Both marked waist feet have Gaussian curvature zero in every pose, including the initial surface and its exchange. Their complete vertical mirror arcs retain the prescribed length $2.286702$ and the complete waist quarter retains length $1.534398$.
* The true initial diameter is less than $2.98647$. The full-time reach exceeds $.298648$. One time has material displacement greater than $.3D_0$ and positive Euclidean-registration image distance.
* The physical first and terminal surfaces and the common metric on the complete material surface can be varied. On the original labels, the old smooth comparison still gives a full-time error below $137$ ppm for a sufficiently small perturbation. This construction matches the two marked curvatures and the three lengths. The full intrinsic exchange and the $1$ ppm metric remain open.

## Changing the axial curvatures

Write $v=0$ at the waist and let $p$ be the angle on a quadrant. At the $i$th marked foot the two reflections force the normal to be $e_i$ up to sign and the meridional and angular directions to be principal. Write $X^i$ for the corresponding coordinate of the actual embedding. It is bounded away from zero at these feet, uniformly in time. Choose $\chi(x)=(1-x^2)_+^3$, a radial width $h$, an angular width $w$, and $0<e\ll h$. Let $H=2h$ and

$$
 B={e(h-e)\over H(H-h)},\qquad A=-{e+BH\over h},\qquad
 L''(v)={\chi(v/e)+A\chi(v/h)+B\chi(v/H)\over 1+A+B}.
$$

Set $L(0)=L'(0)=0$ and reflect evenly through the waist. The identities $e+Ah+BH=0$ and $e^2+Ah^2+BH^2=0$ cancel both moments of $L''$ on the positive half-line. Consequently $L=L'=0$ for $v\ge H$. Also $L''(0)=1$, $\|L'\|_\infty=O(e)$ and $\|L\|_\infty=O(eh)$.

In the wedge at the $i$th foot multiply $X^i$ by

$$
 1-\frac{X^i_{vv}(0,p_i)}{X^i(0,p_i)}L(v)\chi((p-p_i)/w).
$$

Use disjoint wedges for the two feet. This changes the actual positions on a full sphere and preserves the two reflections at each foot. The indicated coordinate has zero second meridional derivative at the foot. Thus its meridional normal curvature, and therefore $K$, vanishes there. This identity commutes with every nonsingular positive diagonal rescaling in world coordinates. Further factors $1+B_i(v,p)$ can be put on **all three** coordinates over the whole cap, with $B_i$ even under the corresponding material reflections and $B_{i,v}=B_{i,vv}=0$ at $v=0$. Such factors allow angular shape changes and nonzero axial values while keeping the two prescribed curvatures. Choose the factors consistently at the exchange time and extend them by the same exchange to the other half.

For the geometric existence claim take $w=h$, $e=h^3$ and let $h$ decrease. The positions converge uniformly in $C^1$. The only second derivative that need not tend to zero in the wedge is its $vv$ component. At the shrinking foot, this multiplies the old meridional normal curvature by $1-\chi(v/e)\chi((p-p_i)/w)+o(1)$. The other diagonal entry is the old angular normal curvature up to $o(1)$. The mixed component tends to zero in this principal frame. Indeed the extra mixed and angular derivatives are $O(e/w)$ and $O(eh/w^2)$, and both the old tangent planes and their two-jets are uniformly continuous on the compact family. Both principal curvature magnitudes are therefore bounded by the old curvature bound plus $o(1)$.

The old strict reach bound exceeds $.298649301$. To transfer it with a small loss, use the normal-chord criterion on pairs a fixed material distance apart, where compactness and $C^1$ convergence preserve its strict slack at a smaller radius. For near pairs join them by an intrinsic minimizing arc of length $\ell$ on the new surface. A uniform principal curvature bound $k$ gives $2|N\cdot(X_2-X_1)|\le k\ell^2$ and $|X_2-X_1|\ge \ell(1-O(k^2\ell^2))$. The material and intrinsic local distances remain uniformly comparable by $C^1$ convergence. These bounds prove reach greater than $.298648$ after taking $h$ small enough and decreasing the size of any extra factors. The three lengths change by $o(1)$. The original length Jacobian is invertible with a uniform inverse, so a further physical diagonal scaling tending to the identity restores all three exactly and preserves this strict geometry. The first diameter, marked displacement, positive image distance at the witnessing time, and strict original-label $137$ ppm bound pass by uniform convergence with their original strict margins.

## Eliminating the calibration variables inside a full-surface fit

Let $d(s)\in\mathbb R^3$ be the tangent along one mirror arc after applying the physical shape coefficients $c$ but before the three log-scales $\alpha$. Put $T_i=e^{\alpha_i}d_i$ and $s_T=|T|$. The derivatives of the three arc lengths have rows

$$
 J_i=\int \frac{T_i^2}{s_T}\,ds,\qquad
 P_j=\int\sum_i \frac{e^{\alpha_i}T_i}{s_T}\,\partial_{c_j}d_i\,ds .
$$

Thus $S=-J^{-1}P$ is the full derivative of the true recalibrating diagonal with respect to the shape coefficients, expressed in log-scales. If $K$ and $E$ are the derivative matrices of the measured Gram tensor with respect to $c$ and $\alpha$ at the calibrated pose, the constrained physical derivative is $K+ES$. For any positive row weights $W$ one can form its normal matrix by adding the three terms
$K^\top WES+(K^\top WES)^\top+S^\top E^\top WES$ to $K^\top WK$. Every accepted time step can then be evaluated on the actual proposed positions by solving the three nonlinear length equations again. The comparison used below is the real induced metric of the modified middle pose. This elimination fixes three lengths across the full trial disk while leaving the interior Cartesian coefficients and the material map available jointly.

The [physical implementation](../scripts/r940_open_the_initial_and_terminal_shapes_and_recalibrate_the_three_arc_lengths_inside_the_full_metric_solve.py) used $e=10^{-5},h=.014,w=.034$, 429 independent Cartesian coefficients per clock and 1,099 coefficients of a two-component material map. The initial physical coefficients were allowed to vary and the symmetric middle was pinned after the axial operation and length calibration. The calculation integrated along every mirror arc by seven-point quadrature on subintervals splitting at the physical knots and all three new widths. The four sampled clocks $0,21.411285846,38.5,71$ gave absolute axial Gaussian curvatures below $4.1\times10^{-16}$.

The fixed-middle training error was $148.9271$ ppm before the update and $119.0296$ ppm after it. At 61 independently specified sites and 46 physical poses, evaluation at the genuinely displaced material feet gave fixed-middle errors $148.7339$ and $133.5939$ ppm. The largest updated value occurred at the waist at angle $.0610865238$ and clock $26.5$. On the same sample the free-target price changed from $124.0416$–$124.0490$ to $115.0075$–$115.0149$ ppm, while the largest measured absolute principal curvature after the update was $3.342688$. None of these numerical samples certifies a global spectral bound or the true reach of these particular finite parameter values. Coefficient archive 16812563680 has SHA-256 `db8a76f0d9282421e3a7f1ebcc6a3cbf0bb50d04a5c8c4c73ccf40698f9017ea`. [Run 49398334174](https://github.com/Rogerhu12/math-research-public/actions/runs/49398334174)

## Solving for the actual comparison surface

A second calculation also varied the middle embedding itself. In addition to the 429 physical coefficients and both coordinate fields of each moving cap, use 220 coefficients of the middle in the subspace satisfying coordinate interchange. If $D$ is the derivative of the metric of that real calibrated surface and $A_t$ is the derivative of the calibrated physical position at time $t$, the joint least-squares equations have blocks $A_t^\top W A_t$, $A_t^\top W D$ and $D^\top W D$. Eliminating each pose leaves one system for the 220 shared coefficients. The code uses the rank-three formula above in all cross products, including $A_t^\top W D$. Both the new reference and all the other shapes are then evaluated by the same actual length calibration. At each tested amplitude the reference for all times is the metric induced by that amplitude's one symmetric middle surface.

The largest absolute middle-position coefficient was $1.161\times10^{-6}$; the two new middle axial curvatures were equal to within $4\times10^{-34}$ in the floating-point check. The training maximum declined from $148.9271$ to $102.6608$ ppm. On 61 independent material sites and 46 true poses the fixed-real-middle maximum fell from $148.7339$ to $113.7372$ ppm. The largest was still the waist point at angle $.0610865238$ and clock $26.5$. The free comparison on the same finite sample had price $99.0412$–$99.0484$ ppm, with sampled absolute principal curvature at most $3.342686$. These quantities concern the recomputed immersion and the true displaced feet. The coefficient archive is 16813308073, SHA-256 `47db12e02b791b93453abed8384b25f33144cb8ef557fd8cc2019aa1961a1ffb`. [Actual-position Schur solve](../scripts/r940_move_the_symmetric_physical_comparison_and_both_endpoint_surfaces_in_one_calibrated_schur_step.py) and [run 49401784586](https://github.com/Rogerhu12/math-research-public/actions/runs/49401784586)
