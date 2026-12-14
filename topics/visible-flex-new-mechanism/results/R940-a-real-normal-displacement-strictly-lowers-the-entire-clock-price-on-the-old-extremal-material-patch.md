# A physical normal displacement strictly lowers the full-clock price on the old extremal material patch

Let $F_t$ be the [eleven-patch sphere](R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#the-motion-with-eleven-disjoint-changes). In the material frame of its paired cell $(6,50)$ use $x\in[-1,1]$ for the angular polynomial argument and $f\in[0,1]$ for the radial fraction. Let $U$ be the closed rectangle of half-width $10^{-11}$ in both coordinates about
$$
 (x_*,f_*)=(-0.306890212,0.103048978).
$$
Write $E_F(p)$ for the least relative spectral error at $p$ over all positive comparison tensors on $T_pS^2$, taking both signs of the matrix inequality and the complete physical time interval.

**Proved.** There is a continuous family of spatially $C^2$ Cartesian displacements $\Delta_t$ on the entire material sphere with the following properties.

- On $U$, the unmodified movie has $E_F(p)>74.7472488$ ppm. At its central point the previously certified bound is $E_F(p_*)>74.74843790108$ ppm.
- For $Y_t=F_t+\Delta_t$, one constant tensor in the stated material frame gives strict error below $74.68$ ppm on every point of $U$, simultaneously for all directions and times.
- For every $0<s\le1$, the pointwise full-clock price of $F_t+s\Delta_t$ is **at least $.0672s$ ppm below $E_F(p)$ throughout $U$**. For all sufficiently small positive $s$ the *complete modified sphere* also retains reach greater than a tenth of its actual initial diameter, simultaneous material displacement greater than three tenths and positive image displacement, and a smooth global comparison of error below $74.75$ ppm.

The last global number uses the strict margin on the original whole sphere. The $74.68$ ppm certificate covers $U$. The size of a globally safe positive step is qualitative.

## The physical position and the time enclosure

At each of the 285 original quarter clocks use the Cartesian field $W_i=h_i V_i$. Here $h_i$ is the stored scalar height in piecewise radial powers and even angular cosines, and the three components of $V_i$ are stored in radial cubic B-splines and sine or cosine series. These are approximations of normal displacements expressed as genuine world positions. They need not be exactly normal to $F_i$. The archive is artifact 16802878076 from [run 49378344810](https://github.com/Rogerhu12/math-research-public/actions/runs/49378344810), with SHA-256 `9dba4c2da3edb78132c98c1215e8de711a35b53710f6ae334408e64069d0e89d`. All stored binary coefficients are interpreted as their exact dyadic values.

In the original cell and its exchanged partner use $\Delta_i=.12W_i$. In between consecutive quarter clocks interpolate the **displacement** affinely and retain the original quartic position at the true time. Extend each of the two local spatial formulas by a smooth cutoff equal to one on a neighborhood of the respective rectangle and supported strictly inside its angular, radial and normal-spline spans. Reflect this construction on the material mirror copies. The rectangles avoid the axes, the pole and the waist. The last time control has zero scalar height, so exchange and reversal join continuously at the middle. These cutoffs give a global spatially smooth displacement with compact support away from the seams. Its first derivative on $U$ agrees exactly with the tested formula.

For each side the verifier recovers both derivative columns $J$ of the exact base position from the degree-five radial Bernstein coefficients. It adds the product-rule correction
$$
 \partial_\alpha(h_i V_i)=(\partial_\alpha h_i)V_i+h_i\partial_\alpha V_i
$$
in the same physical frame. The angle on the exchanged side is $\pi/2-\theta$, including the minus sign on its angular derivative. The tested rectangle is inside both polynomial spans of the correction. The scalar and angular derivatives are divided by the same original length and position units as the base columns.

Two de Casteljau subdivisions of each of the 142 links give 568 quarter links of degree four. Adding the affine displacement changes the $l$-th tangent control on a quarter link by $((4-l)d\Delta_i+l\,d\Delta_{i+1})/4$. For the resulting controls $J_0,\ldots,J_4$ the Gram controls of index $k$ are
$$
 \sum_{a+b=k}\frac{\binom4a\binom4b}{\binom8k}J_a^T J_b.
$$
Each entry encloses the full spatial rectangle. The search proposes one symmetric matrix $H$ with entries approximately $2.45140,-.02915,1.67981$. The proof then checks both positive definite matrix slacks with interval arithmetic. A positive first diagonal entry and positive determinant for every Bernstein control imply positivity on the entire subinterval. Any unresolved subinterval is bisected. The matrix remains the same over every time, direction, side and material point tested. The original lower bound uses the generalized eigenvalues of the two *unchanged* physical forms at time $21.411285846$ and at the exchanged initial time. For generalized eigenvalues $\lambda_i$, any common comparison costs at least $\max_i|\lambda_i-1|/(\lambda_i+1)$.

## The sign for every positive small physical step

For $p\in U$, take a minimizer $h_0$ for the original pointwise price $e_0=E_F(p)$. A single positive reference form bounds all nearly minimizing tensors above and below, so the infimum is attained. Write $G_{s,t}=d(F_t+s\Delta_t)^T d(F_t+s\Delta_t)$, $D_t=d\Delta_t^T d\Delta_t$, $e_1=74.68\cdot10^{-6}$. The physical identity
$$
 G_{s,t}=(1-s)G_{0,t}+sG_{1,t}-s(1-s)D_t
$$
holds on every material tangent space. The interval test gives $D_t\preceq 8.70\cdot10^{-12}H$ on $U$. Indeed, the squared Frobenius norm of $d\Delta$ is convex between consecutive displacement controls. The enclosure bounds this norm at every control in the native material frame, and verifies $H\succ I$ there.

Compare with $h_s=(1-s)h_0+sH$. The lower slack against $(1-e_0)h_s$ dominates
$$
 s\big(e_0-e_1-(1-s)8.70\cdot10^{-12}\big)H\succ0.
$$
The upper slack against $(1+e_0)h_s$ dominates $s(e_0-e_1)H$. The two price bounds give $10^6(e_0-e_1)>.0672488$. In the $H$ frame the triangle inequality for tangent operators gives $\|dF_t\|\le\sqrt{1+e_1}+3\cdot10^{-6}$. Since $e_0<74.75\cdot10^{-6}$, it follows that
$
 h_s\preceq1.00016H,\qquad
 10^6\frac{e_0-e_1-8.70\cdot10^{-12}}{1.00016}>.0672.
$
Both matrix slacks therefore permit a decrease of $.0672s$ ppm relative to $h_s$. This argument uses only a pointwise choice of the old minimizer.

As $s\downarrow0$ these actual movies approach the original one uniformly in spatial $C^2$. To see preservation of the reach margin, fix a radius strictly between $0.1D_0$ and the old certified reach. Uniform $C^2$ control bounds the normal chord quotient near the diagonal by the principal curvature bound plus a quantity tending uniformly to zero with material separation. Off the diagonal, the old strict chord inequality persists by compactness of material pairs and time. The new initial diameter converges to $D_0$. These two estimates preserve a radius above a tenth of the new diameter and embedding. Both displacement measurements at the original witness time vary continuously under uniform changes of positions, by the triangle inequality before taking the infimum over rigid motions. Finally, the original globally smooth comparison has a strict spectral margin on compact space-time and remains admissible at $74.75$ ppm for all sufficiently small $s$.

## Reproduction

[Source at c31a1647](https://github.com/Rogerhu12/math-research-public/blob/c31a1647af724e80110286fe5e663a0d037dea26/topics/visible-flex-new-mechanism/scripts/r940_enclose_the_true_normal_update_on_every_clock_over_the_original_extremal_material_patch.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/c31a1647af724e80110286fe5e663a0d037dea26/.github/workflows/certify-the-physical-normal-update-through-the-old-maximum-on-the-entire-clock.yml) and [run 49386596467, job 151999210067](https://github.com/Rogerhu12/math-research-public/actions/runs/49386596467/job/151999210067). The output gives an original two-time lower bound $74.74724884559509$ ppm and an upper bound $8.699623\cdot10^{-12}$ on the derivative square. At $74.68$ ppm all 568 links pass in 570 terminal intervals, with no unresolved interval. The tested box uses dyadic half-width $2^{-36}>10^{-11}$. The small output is artifact 16808580617 with archive SHA-256 `0913be0772bd4a65bfd6e588bb34f8b9b3aa25c9ea5c3dbfc8dcec45befb6fe7`.

A proof of a smaller *global* price from this particular update would also require control at every other maximizer and on the transition support of the cutoff. The separate [twelve-patch physical modification](R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#actual-change-and-full-support-test) already has a $74.25$ ppm enclosure on its own 40 modified cell pairs. It changes a different time-dependent position field.
