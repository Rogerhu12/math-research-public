# Propagation through the whole circular seat on a new negative shoulder

The [earlier shoulder](R940-the-chiral-seat-admits-a-complete-regular-negative-cauchy-strip-with-strict-local-normal-geometry-and-position-jet-gluing.md) kept an open rotational subarc at its outer end. Here the developed negative strip starts on a modified waist carrying exactly the required quarter sweep. Its full characteristic and geometry estimates reach past the depth at which that initial constant interval ceases to force a rotational subarc.

## The initial-interval test

Write the radial metric as $d\ell^2+J^2du^2$ with $J(0)=1$, $J'(0)=0$, and $d=\sqrt{-K}$. On a cylindrical circle of curvature $k_0$ the homogeneous second-form solution has $m=0$ and $k=\sqrt{k_0^2-J'^2}/J$. Its two characteristic slopes in the original waist arclength are $\pm d/\sqrt{k_0^2-J'^2}$. For an initial constant interval with center $u_*$ and half-width $h$, uniqueness gives its rotational solution on
$$
 |u-u_*|<h-S_{k_0}(\ell),\qquad
 S_{k_0}(\ell)=\int_0^\ell\frac{d(v)}{\sqrt{k_0^2-J'(v)^2}}\,dv .
$$
Indeed the lateral edges are characteristics of the homogeneous solution. On a smaller truncated trapezoid compare the two transport equations there. At a first outgoing contact the speed is its homogeneous value. Equivalently their difference has the actual characteristic speeds and the usual comparison on a slightly narrower inward boundary. Up to each positive time, uniqueness and continuity propagate equality from deeper interiors to the two lateral boundary traces. At zero the opposite-field singular exchange has the nonpositive maximum-norm sign as in the [periodic Cauchy proof](R940-a-curvature-mass-coordinate-develops-the-entire-nonconstant-waist-through-an-explicit-negative-area-law-shoulder.md). The positive part of $h-S$ measures this guaranteed interval. Accidental agreement outside it is a separate property of the solution.

For the old profile the longest constant strong arc has $k_0=14/5$ and $h=(L+.03)/2>.24599$, where $L=3\pi/[8(2.8-.25)]$. It runs from $\pi-L+.02$ to $\pi+.05$ modulo $\pi$. Suppose a negative strip remains in the global existence range $J'<.25$ of the earlier scalar comparison. Since $J\ge1$ and $J''=Jd^2$, Cauchy–Schwarz gives
$$
 S_{k_0}^2\le\ell J'(\ell)/(k_0^2-.25^2).
$$
Eliminating that strong interval within this range requires $\ell>1.88$. Its central meridian remains rotational up to that first time, with axial speed at least $\sqrt{1-(.25/2.8)^2}$. On the reflected closed candidate the axial pair then exceeds $3.79$, outside the present $2.84$ diameter budget. The [finite-type positive continuation theorem](R940-a-smooth-finite-type-positive-curvature-exit-at-a-true-circular-seat-forces-the-entire-waist-to-be-round.md) explains the significance of surviving circle data at the beginning of a smooth, finite even-order, positive band. For this half-arc the intrinsic period would even require $k_0\in\mathbb Z$ to continue its rotational immersion around a complete latitude of period $2\pi$.

## Actual new curve and exact development

In each half period $\pi$ retain the old tangent angle unchanged on $I=[\pi/2-1-.01,\pi-1+.01]$. On the complementary connected arc add $2^{-14}1024 t^5(1-t)^5$ with $t$ affine from zero to one along that arc. Extend by the same angle addition every half period. The tangent reverses each half period and its centered primitive closes. The curvature has two continuous derivatives, is at least $.249$ and is less than $3.135$ by the previous complete curvature bound and $|\partial_u(2^{-14}1024 t^5(1-t)^5)|\le 20\,2^{-14}/(\pi-|I|)$. On the complement the derivative of the added angle has degree nine with nonzero leading coefficient. All original angular pieces have degree at most eight in arclength, so every open interval of constant curvature is contained in $I$ or a translate. On $I$ it is exactly $1/4$. The original dent of radius $1/256$ therefore has its entire quarter sweep inside the preserved circular patch.

Take $d(\ell)=.7(1-e^{-125\ell})$ and solve $J''=d^2J$ from the cylinder. The whole-waist Cauchy existence proof cited above applies with this prescribed $d$. In meridian time the exchange coefficient $d'/(2d)$ is nonnegative, and is $1/(2\ell)+O(1)$ at zero. The bounded angular derivative, second derivative and moving-period estimates use that sign. Subtraction of the two transport equations near zero has integrating factor $d$ and bounded $O(\ell)$ right-hand side, giving difference $O(\ell^2)$ and the same estimate for its first angular derivative. This supplies the classical birth with $r=s=1/\kappa$ and uniqueness as before. The scalar lower and upper comparison functions for a curvature interval $[a,b]$ are $J/\sqrt{b^2-J'^2}$ and $J/\sqrt{a^2-J'^2}$. They solve the homogeneous equations by $J''=Jd^2$. The resulting position, frame and two-jet are periodic, and both second principal curvatures at the cylinder agree with the original cylindrical Cauchy data. At positive time the two principal curvatures satisfy $\kappa_+\le\max\kappa$ and $|\kappa_-|\le d^2J/\sqrt{a^2-J'^2}$.

## Enclosing the position and offset support without approximating the Cauchy field

Use the outward normal $N$ and write $T,V$ for the angular and meridian unit tangents. In the signed second form of the inward frame $n=-d^2(2rs/(r+s))$ and $m=d(r-s)/(r+s)$. If $p_-,p_+$ bound both positive characteristic variables in the backward domain of a cell, then
$$
 d^2 p_-\le |n|\le d^2 p_+,\qquad
 |m|\le d(p_+-p_-)/(p_++p_-).
$$
Each backward domain is contained in the initial arclength neighborhood of radius $\int_0^\ell d/\sqrt{.249^2-J'^2}$. The original-coordinate speeds are $d s/J$ and $-d r/J$. Scalar comparison on that full dependence cone uses its own minimum and maximum of initial curvature. This retains location information even when the whole-waist scalar bound would be too large for the position test.

Set $A=X\cdot V$, $B=X\cdot T$, $S=X\cdot N$. Then $A'=1+|n|S$, $B'=-mS$, $S'=mB-|n|A$ and $(|X|^2)'=2A$. Initially $A=1/40$ and the other values follow from the true tangent and centered primitive. For vertical control let $v=\int |n|$ and $b_1=\int |m|v$. The meridian turns by at most $v$ from the upward direction, giving $|N_z|\le v$, $V_z\ge\cos v$ and $|T_z|\le b_1$. With $M=J/\sqrt{.249^2-J'^2}$ bounded by its final value and $d$ monotone,
$$
 N_z'\le d^2(M d^2\ell^2/2-\cos(v)/3.135)<0\quad(\ell>0).
$$
Here $v\le M d^2\ell$. Thus $N_z\le0$ and $V_z>0$ throughout. The asserted upper evolution of $S$ uses $A\ge0$ while $S>0$. The horizontal equations below also work before any first vanishing of the full $S$: positivity of horizontal support alone would not prove that full positivity. A uniform alternative for the full $A$ suffices: $A'=1+|n|S$ and $S=S_h+X_zN_z\ge S_h-(1/40+\ell)$ while $S_h$ has the independent positive enclosure below. Its lower bound $>.3414>1/40+.282$ yields $S>0$, and hence $A\ge0$.

For horizontal projections use $A_h=X_h\cdot V_h$, $B_h=X_h\cdot T_h$, $S_h=X_h\cdot N_h$. The exact equations give
$$
 0\le A_h'\le v^2+|n| S_h,\qquad
 (|B_h|)'\le |m| S_h+b_1,\qquad
 -|m B_h|-|n|A_h\le S_h'\le v+|m B_h|.
$$
They follow from $N_h\cdot V_h=-N_z V_z$, $T_h\cdot V_h=-T_zV_z$, and hold while $S_h\ge0$. Its lower enclosure stays positive, closing this continuation argument. The whole-cell derivative enlargements for $S,S_h,B,B_h$ in the numerical integration use $|X|<2$ from the original radius plus the unit meridian length. They majorize each needed upper variation by four or three length units per unit step, respectively, using the signs just established. For the upper $S_h$ evolution and the absolute $B_h$ derivative these bounds also apply in the independent horizontal bootstrap.

The [directed source](../scripts/r940_enclose_the_characteristics_curvatures_and_whole_position_of_a_redesigned_chiral_negative_shoulder.py) encloses the true waist by interval integration on 8,192 cells in each half-period. It evolves upper and lower $(J,J')$ by the exact constant-coefficient hyperbolic flows for each endpoint value of $d$ on 1,024 depth cells. These flows bound the variable-coefficient equation by positivity. Scalar transcendental computations use Arb at 160 bits. Every binary64 arithmetic step in the angular array bounds is rounded outwards, including the additional angular cells on either side of the full backward domain. With $P=\mathrm{diag}(1,1,1/100)$ and $\rho=.284$, the true waist, cylinder, and both reflected strips through $\ell=.282$ satisfy
$$
 S_{.25}(.282)>.8076870116>\pi/4+.01,\quad
 J'(.282)<.133160219,\quad
 2|X|<2.819549852,\quad
 N\cdot P(X-\rho N)>.0543968473 .
$$
Indeed $N\cdot P(X-\rho N)\ge S_h-.01(1/40+\ell)-\rho$. The positive curvature is smaller than $3.135$ and the negative principal curvature magnitude smaller than $2.370674$, giving $\rho\|S_X\|<1$. The waist quarter-phase marked half-chord difference exceeds $.8591146804>.3\,(2.84)$. This last quantity uses the actual new waist. The old centered radius perturbation estimate changes by at most $\pi2^{-14}/2$ for either radius, and by the same amount for the radius-four center. Thus the strict centered-moment test and the complete swept-dent collar from the [quarter-phase proof](R940-a-chiral-cylindrical-seat-admits-an-explicit-simultaneous-quarter-phase-panel-and-a-new-physical-cap-with-winding-meridians.md) retain positive margin for a future compatible closed carrier. Under the present $P$ the horizontal cylinder contributes the original horizontal support, and the small dent changes its normal and support by the same tiny explicit gradient and depth bounds as there.

Run `48425862798`, job `148739189524`, artifact `16345200650`, SHA-256 `e9fbc82fc6309d60671d84fee1845e04f123a4c5172c5484befb3bf5c3e69274`. The exact characteristic interval generated solely by the designated constant initial data has disappeared. Existence of an entire complementary disk with the same radial metric and this actual tilted terminal two-jet is still required. The three geometry bounds here hold on the newly developed region. A closed-sphere normal tube needs the entire complementary disk as well.


## The actual terminal frame and its unprotected waist response

The [whole periodic development and physical extension](../scripts/r940_develop_the_long_chiral_terminal_curve_and_its_free_waist_variations_before_filling_the_complete_polar_cap.py) retains the true swept arc and evaluates eight genuine waist-angle controls on its complement. In the same half-period coordinate they are $1024t^5(1-t)^5P_i(2t-1)$, $0\le i<8$. Each field moves the actual waist primitive, frame and full Cauchy solution. At depth $.282$ the numerical $J,J'$ are $1.01793364861551,.133091537077927$. The terminal artifact contains periodic positions, the three frame vectors, the three second-form entries, the six ordered position jets and all eight terminal derivatives. For a mixed waist direction, independent two-sided real differences agree with the complex directional calculation to relative $5.75\,10^{-6}$ on the coarser grid. The 1536/3072 grids disagree by $.000120$ in terminal position and $1.108$ in its second angular derivative. On the finer grid the angular tangent/frame discrepancy is $.0000764$ and the angular second derivative/frame discrepancy is $.12645$. These finite position interpolants do not inherit the exact strip certificate.

Nine continuously twice differentiable position extensions join the developed seam to the previous physical inner cap, which stays fixed near the pole. The least deficient trial has hard-edge/outer cutoff values $y=.55,.96$. The independent $139\times254$ grid has whole Gram defect $.787573$, full $\rho\max|\kappa|=14.2961$, centered point diameter $2.836563$ and inner support $.0114534$. The hard strip Gram on this particular interpolant is $9.55\,10^{-5}$. The outer transition at $y=.7591$ produces the worst curvature. No complementary cap passes both the geometry and common metric tests yet. The nonprotected waist controls and exterior radial metric must remain free together in the boundary problem. Run `48431027600`, job `148757392767`, artifact `16346203393`, SHA-256 `530e11a50b91aeab9f5a2ad5c6b2b340a37952a5a1b04e10a05a322938cf8bdc`.
