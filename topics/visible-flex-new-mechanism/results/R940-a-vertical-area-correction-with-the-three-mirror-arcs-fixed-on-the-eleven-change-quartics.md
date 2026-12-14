# A vertical area correction with the three mirror arcs fixed on the eleven-change quartics

**Full-clock interval result with a further geometric construction.** Keep the calibrated mirror curves and change actual positions away from them to recover the initial total area at every time. The correction has size less than $.000270765$ and fixes all mirror two-jets. On these images a material registration gives one exact area form globally and the complete common metric along each mirror. There is also a further motion with the full tensor fixed on a **single open grid** of positive width, with common area form everywhere. The latter motion satisfies
$
  D_0<2.986464749,\qquad \operatorname{reach}\ge .298647>.10000017D_0
$
and at one time
$
  \delta_{\mathrm{mat}}>.300145D_0,\qquad\delta_{\mathrm E}>0.
$
The grid version preserves the six axial paths. It may change the mirror curves and their two-jets and does not inherit the global spectral estimate for the preceding three-length input.

Use the [physical three-length calibration](./R940-calibrating-the-three-complete-mirror-arcs-on-the-macroscopic-eleven-patch-motion.md) denoted by $Y_t$ and its [uniform bounds on differences from the true initial area](./R940-two-geometric-area-bounds-after-the-three-arc-calibration-of-the-eleven-change-quartics.md). Fix the target at the actual initial area. This choice keeps the initial diameter bound and all endpoint positions.

## A single vertical field on both physical halves

On the northern positive octant let $v$ run from the waist at zero to the pole at one. Write $\phi$ for the horizontal material angle increasing from the $xz$ meridian to the $yz$ meridian. Set
$$
       z=(v-.66)/.26,\qquad
       p(v)=(1-z^2)_+^3,\qquad q(\phi)=\sin^4(2\phi),\qquad
       h=pq.
$$
Consider the exact positions
$$
        Z_{t,\lambda}=Y_t+\lambda h e_z .
$$
Reflect them in the three coordinate planes. In particular the signed vertical field is odd under equatorial reflection. The field vanishes with its full two-jet on **each complete mirror**. It has spatial regularity $C^{2,1}$ because its meridian cutoffs are cubic positive parts away from the poles, with zero two-jets at the cuts. The field also commutes with the horizontal exchange of the two material and world axes. Vanishing at the mirror means that every physical mirror point of the calibrated motion is retained. It does not require vanishing in a neighborhood of each vertical meridian.

## The two-jet test

Use the [same quartic reader and the same eleven modifications](./R940-one-real-comparison-surface-and-a-certified-bridge-at-the-middle-of-the-quartic-motion.md) as in the area calculation. In every radial span meeting $.40<v<.92$ use the positive constant $\rho=1-v_{\rm mid}$ of that span. No such span reaches the pole. With $L,C$ the material units, use columns and second derivatives
$$
 \frac{Z_v}L,\quad \frac{Z_\phi}{C\rho},\quad
 \frac{Z_{vv}}{L^2},\quad
 \frac{Z_{v\phi}+Z_\phi/\rho}{LC\rho},\quad
 \frac{Z_{\phi\phi}-(1-v)Z_v}{(C\rho)^2}.
$$
The added multiples of the first derivatives have zero normal component. The reader already includes the common physical scale. Multiply its fifteen scalar entries by intervals allowing independent factors in $[e^{-.000036},e^{.000036}]$. To the five vertical entries add $\lambda$ times the corresponding scalar jets of $h$. Specifically, with $u=(1-z^2)_+$, $s=\sin(2\phi)$ and $c=\cos(2\phi)$, use
$$
 \begin{aligned}
 p'&=-6zu^2/.26,& p''&=(-6u^2+24z^2u)/.26^2,\\
 q'&=8s^3c,& q''&=48s^2c^2-16s^4 .
 \end{aligned}
$$
All formulas also hold on the two boundaries of the meridian support.

The focal test acts on each of 71 links through all five time controls, six meridian controls and four angular Bernstein enclosures. Its first branch uses the two columns $V,Q$ and $W=V\times Q$. Require $|W|>0$ and positive definiteness of the two matrices $|W|G\pm b\langle W,H\rangle$ where $G$ is the two-column Gram tensor and $H$ the displayed second derivative triple. The other sufficient branch is the [affine Gram and normal-rotation test](../scripts/r940_preserve_the_principal_curvatures_of_the_moving_joint_trajectory_with_an_affine_lower_bound.py) on each control. Here is why its scalar allowances still suffice. Freeze a midpoint pair $L_0$ and its oriented unit normal $N_0$. If $D=(V,Q)$ and $\delta$ is an upper bound on $\|D-L_0\|_{\rm F}/\sigma_{\min}(L_0)$ less than one, then
$$
 \|N-N_0\|\le \sqrt2\,\delta,\qquad |1-N\cdot N_0|\le\delta^2.
$$
Projection of $N$ on the frozen plane gives the sine bound, and the segment of first jets stays regular. For each second derivative $H_i$, subtract $D w_i$ with any frozen coefficients $w_i$ and write $H_i-Dw_i=a_i N_0+e_i$ using a fixed scalar $a_i$. The error from testing the remaining vector with $N_0$ is bounded by $\sqrt2\,\delta\|e_i\|+\delta^2|a_i|$. Use these same bounds over the current hull and the Gram lower support $D^\top L_0+L_0^\top D-L_0^\top L_0$. Both curvature inequalities then follow from positive definiteness of their interval controls. Inconclusive boxes are bisected by de Casteljau subdivision.

## Derivative of the physical area on the full parameter range

Use an independent enclosure of the first derivatives on $8\times 2$ subdivisions of each spatial cell. For a fixed spatial point, the five true temporal controls lie in the respective subcell hulls, so the time subdivision into four equal parts may be done directly on these hull intervals. On each subcell add the vertical velocities $\lambda(d,e)$ with
$$
       d=h_v/L,\qquad e=h_\phi/(C\rho).
$$
For the resulting columns, $W=V\times Q$ has
$$
       W'=\partial_\lambda W=(V_y e-Q_y d,Q_x d-V_x e,0).
$$
This gives the actual integrand $W\cdot W'/|W|$ of the area derivative. Check $W\cdot W>0$ on every subbox. Average the 16 equal-measure spatial hulls separately on each quarter-link and sum with factor $16h_0LC\rho\,\Delta v$, where $2h_0$ is the angular panel width, $\Delta v$ the radial span width and the eight octants are included. All factors are in physical units. Every contribution off the chosen support is zero. The bounds hold simultaneously for every indicated $\lambda$, without replacing the full parameter range by a derivative at zero.

## Closing the common area and restoring the geometry

Write $a_t(\lambda)=\operatorname{area}(Z_{t,\lambda})$. $A_t=a_t(0)$ for the calibrated motion. Given a positive uniform lower bound $c$ on $a_t'$ and $p_0>0$ with $\max|A_t-A_0|<p_0 c$, there is a unique $\lambda_t\in(-p_0,p_0)$ with $a_t(\lambda_t)=A_0$. The preceding area bound gives $|A_t-A_0|<.000519300$, while the derivative test below gives $c=1.9179$ for $p_0=.00034$. Therefore $|\lambda_t|<.000519300/1.9179<.000270765$. It depends continuously on time by strict monotonicity and compactness. The horizontal exchange and reversal act on these positions as on the old motion by uniqueness. In particular $\lambda_0=0$ and $\lambda_{142}=0$. This solves the **total area** equation before any change to material coordinates.

For the global tube take the [one-sided transfer by a monotone vertical field](./R940-a-short-chord-growth-bound-and-a-425-millionths-position-window-through-the-whole-motion.md#a-larger-cone-from-a-monotone-vertical-field). Before all calibrations the displacement from its older 106 ppm reference at the same time is at most $.00014$ throughout, including the compact changes. The radii of the uncalibrated positions are below two. Thus
$$
   \sup_{t,p}\operatorname{dist}(Z_{t,\lambda_t}(p),X^{106}_t)
        \le .00014+2(e^{.000036}-1)+p_0<.001764 .
$$
Off the support, the original calibrated focal radius already exceeds $.298649301$. Together with the certified in-support bound this proves embedding and reach at least $.298648$ on the entire closed motion. The initial diameter remains $D_0<2.986464748$. The original two marked points are unchanged and the diameter at the initial time is unchanged. Use the critical-value argument of the calibrated motion, since each axial point is still a critical point of squared distance from the center of inversion, the initial sphere is unchanged, and the attained axial half-chords are identical to the original ones. Hence at a common time the two displacement tests still hold.

## From physical areas to one density everywhere

Apply the [mirror prescription under equality of physical area](./R940-an-exact-area-form-and-the-sharp-transverse-mirror-comparison-by-material-Hamiltonian-flows.md) to these sphere positions. The $C^{2,1}$ regularity bounds are uniform, the total area is the same, the complete mirror lengths remain identical, and all axes are retained. Thus there are continuous equivariant material maps of spatial class $C^2$ giving a single area form everywhere and one common full tensor on all three mirrors, with a smooth reference metric having this area form.

The [flat-grid construction preserving area](./R940-a-flat-open-grid-on-one-thick-macro-motion-with-all-six-axis-feet-preserved.md#keeping-the-area-form-on-the-entire-sphere) then gives a further motion with the full tensor fixed throughout a common positive-width open neighborhood of all three circles, the same area form across its poses and the same total area. Here one can use $K=1/.298648$ and choose $\tau=10^{-8}$ in the turn profiles. The second-derivative price below $.000004$ is strictly less than $1/.298647-1/.298648$. Make every further smoothing and scalar correction small enough in $C^2$ and keep the position changes below $4\cdot10^{-10}$. The same one-sided radius argument still applies, with $b=.298647$. This gives $D_0<2.986464749$, reach $>.10000017D_0$ after allowing this slight loss, and the unchanged axial path still gives marked gain $>.300145D_0$ with positive registered image change by applying the same critical-value argument to the resulting initial sphere. The comparison may now be taken as the **actual** metric of any designated pose. The width and any higher derivative bounds depend on the construction chosen once. Full control of shear on the remaining eight disks and refinement of the metric error at fixed input are still missing.

## Full verification and replay

[Source](https://github.com/Rogerhu12/math-research-public/blob/5ca61b57d92bb3a57f8657c0b96bb4a6f69fa073/topics/visible-flex-new-mechanism/scripts/r940_the_vertical_area_adjustment_and_both_true_curvatures_over_all_calibrated_quartics.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/5ca61b57d92bb3a57f8657c0b96bb4a6f69fa073/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49398491527, job 152041491452](https://github.com/Rogerhu12/math-research-public/actions/runs/49398491527/job/152041491452). Archive 16814780571 SHA-256 dda824764fa873ebd46dd53be184b087f864913ad0511334db3a942696e6ed04. The vertical.json SHA-256 is 1290ceb9cfc0aefa784b8fa3a3a57165741545da3588a3cc23c5e42afb714da5.

The run uses the following fixed inputs
$$
           b=.298648,\qquad p_0=.00034.
$$
The script reads all 240 angular panels and all 14 meridian spans numbered 85 through 98, enclosing the support in $[.398,.948]$. The eleven compact changes have empty intersection with all these cells. It verifies both principal curvature signs on all $3360\cdot71$ input boxes, using 349,351 leaves with no unresolved boxes. The integrated derivative over every quarter-link and over the whole interval $|\lambda|\le p_0$ satisfies
$$
        1.91790633732<a_t'(\lambda)<3.19517498978 .
$$
Thus $c=1.9179$ suffices and $p_0 c=.000652086$. The correction equation can be solved by bisection at any clock. Each new evaluation can use ordinary interval integration of the area density with convergent spatial subdivisions, since the poles have already been divided out and the resulting integrands are bounded on each closed cell. With an interval of uncertainty around the requested area, a residual upper bound $\epsilon$ supplies the rigorous parameter tolerance $\epsilon/c$ even at an exact hit. This part concerns the scalar equation. It supplies no rate for the spectral error on the interiors of the disks.
