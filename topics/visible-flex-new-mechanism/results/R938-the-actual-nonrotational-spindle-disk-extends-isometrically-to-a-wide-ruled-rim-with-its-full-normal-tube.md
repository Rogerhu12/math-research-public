# The actual nonrotational spindle disk extends isometrically from circumference coefficient .21 to .75

**已证明。** Keep the true nonrotational $h=.94$, $S=.35$ polar disk and the new full negative shoulder. Take polar height $H=1.218$. There is an exactly isometric $C^2$ enlargement of the upper disk from its original $p=.21$ to $p=.75$. It has the original material labels and both mirrors. Together with its reflected lower disk and the true waist/shoulders, the three retained pieces lie in $B(1.25)$ and have mutually disjoint, individually injective signed normal coordinates for $|d|\le .25$, with strict room. The unknown entire annulus now joins the shoulder ($p$ about $.82$) to this wide **noncircular** rim. Its two first fundamental forms, position, full frame, $C^2$ seams and every remaining ordered normal pair must still be paid on one closed surface. [Original spindle position](R938-three-genuinely-different-spatial-polar-caps-on-one-round-metric-and-their-complete-receiving-traces.md) · [True shoulder and allowable heights](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md)

## Bounds on the actual circular material rim

Use outward meridian arclength $t$ increasing from the north pole towards the waist, $T=X_t$, $e=X_u/p$ and the outward normal $N$, with positive curvature convention $dN$. Write $\ell=\langle dN(e),e\rangle$, $m=\langle dN(T),e\rangle$, $n=\langle dN(T),T\rangle$. Set $a=\sin r_b=.6$, $v=\cos r_b=.8$, $P=Sa=.21$, $x=\sin^2u$, $d^2=1-a^2x$, $b^2=1-h^2a^2x$ and $\varphi=\arg(v+ia\cos u)$. These symbols in this section refer to the original rim. In its two principal directions the normalized angular components have magnitude $v|\sin u|/d,|\cos u|/d$, and the first curvature is $b/(Shd)$, the second $hd/(Sb)$. With the sign of $T$ above, the true shear ratio is
$$
 \beta=\frac m\ell=-\frac{(1-h^2)v\sin u\cos u}{D},\qquad
 D=h^2d^2\cos^2u+b^2v^2\sin^2u=h^2(1-a^2x)^2+v^2(1-h^2)x .
$$
In particular $D>.436$ and $|D_u|<.563$ by differentiating the right hand side. Thus $|\beta|<.107$, $|\beta_u|<(1-h^2)v[1/.436+.563/(2(.436)^2)]<.353$. In particular
$$ v(1+\beta^2)-\beta_u>.44 .                                   \tag{1} $$

In the first quadrant with $|\varphi|\le r_b<.644$ one has $\cos(\varphi/h)/\cos\varphi>.96$ and $\sin\varphi\le\sin(\varphi/h)\le(\sin\varphi)/h$. These follow from the decreasing cosine ratio, $\cos(r_b/h)>.768$, and concavity of sine. The signed fields elsewhere follow from the mirrors. The rim has $N_z=b\cos(\varphi/h)\le vb/d<.83$, $|X_h|\le Sr_b<.2254$, and $.065<H-X_z<.077$ since $d\cos\varphi=v$. Differentiating the actual height gives
$$
 -T_z=[h a v\sin^2u\cos(\varphi/h)+\cos u\sin(\varphi/h)]/d,
 \qquad
 e_z=\sin u[v\sin(\varphi/h)-ha\cos u\cos(\varphi/h)]/d .
$$
Using $d^2=\cos^2u+v^2\sin^2u$ gives $.541<-T_z<.639$ and $|e_z|<.062$; indeed the bounds on $-T_z$ are $a\min(1,.96h)$ and $a/h$, and $|e_z|\le av(1/h-.96h)|\sin u\cos u|/d^2$. Thus the slope and height comparisons below refer to the actual entire rim.

## A common two-jet at the transition to zero curvature

Let $\delta>0$ be sufficiently small, fixed once as part of the new material. Write $t=0$ at the original rim in this paragraph. On $0\le t\le\delta$ use $K=S^{-2}[1-\chi(t/\delta)]$ where $\chi$ is smooth, flat at the endpoints, $\chi(0)=0,\chi(1)=1$ and $0<\chi<1$ inside. Solve $p''=-Kp$, $p(0)=P,\ p'(0)=v$. Continue into the original disk on the left and linearly on the right. This is one smooth rotational metric. Starting with the original full periodic traces, advance
$$
 \ell_t=p^{-1}\{m_u+p'(n-\ell)\},\qquad
 m_t=p^{-1}\{n_u-2p'm\},\qquad n=(K+m^2)/\ell .                 \tag{2}
$$
The sign convention on all three shape entries is the same, so the two Codazzi equations and Gauss give exactly (2).

Here is the regularity point in using a short transition with a steep $K'$. The true rim data extend holomorphically to a complex $u$ strip where $\ell$ stays separated from zero. On a ball around these initial functions in the sup norm of the strip algebra, the undifferentiated rational functions in (2) are bounded and Lipschitz, uniformly for $0\le K\le S^{-2}$, $p$ bounded away from zero and $p'$ bounded. One angular derivative costs at most $1/(\rho-\rho')$ on a narrower strip. Subtracting the initial data gives zero initial value, the uniform one-strip-loss Lipschitz bound and the same bound on the forcing at zero. One may extend $K$ as a continuous function, constant on either side of its short changing interval, on a common small time interval, then solve the same scalar ODE for $p$ there. The real-time analytic-scale existence theorem therefore supplies a common positive time and a common bounded smaller strip, independent of $\delta$; it requires continuity in time and no bound on $K'$. On a further smaller strip (2) is uniformly bounded. Hence $(\ell,m)$ differ from the original rim by $O(\delta)$ there, also with any fixed number of real angular derivatives by Cauchy's inequality. This does not assert that $n$ stays close to its original value while $K$ changes. [Nishida, *Nonlinear Hyperbolic Equations and Related Topics in Fluid Dynamics*, Ch. III §2, Hypothesis 2.1 and Theorem 2.1, pp. 64–65](https://bibliotheque.imo.universite-paris-saclay.fr/media/filer_public/bb/b2/bbb2303a-1e17-4807-a319-290a5b030b2f/n_nishida-102.pdf#page=70)

Develop the Gauss–Weingarten system from the original position and frame. The initial angular loop has trivial rigid holonomy as it is the actual closed donor; (2) makes the connection flat and retains this holonomy. Periodicity, both specified mirrors and the one fixed placement follow; the frame, position and their needed angular derivatives stay close to their original rim values. At $t=0$ the full original two-jet agrees. At each transition ring the true shape has positive eigenvalues for $K>0$ and is positive semidefinite at $K=0$. Uniformly it differs by $O(\delta)$ from the original matrix with just its radial diagonal entry replaced by $(K+m(0,u)^2)/\ell(0,u)$. That matrix lies between a positive semidefinite rank-one matrix and the original true positive matrix. The original principal curvatures are strictly below $3.68$; shrinking $\delta$ preserves a common bound $\kappa_*<3.69$ for the core and transition. In particular $1/\kappa_*>.27$.

At the end set $\gamma=X(\delta,\cdot)$, $P_0=p(\delta)>.21$, $v_0=p'(\delta)>.798$, $\beta=m/\ell$ and $V=T-\beta e$. Shrink $\delta$ so that (1) stays positive throughout the transition, $|V_z|$ has the signed bounds $-.648<V_z<-.532$, $|V_h|<.856$, $N_z<.831$, $|\gamma_h|<.226$ and $.065<H-\gamma_z<.077$. These statements follow with strict room from the original bounds, $|V|^2=1+\beta^2$, and continuity.

## The exact developed annulus

Beyond this ring take $p=P_0+v_0 s$ where $s$ is outward meridian arclength from the end of the transition. The [marked cone transfer, R884 §1](R884-a-full-marked-cone-transfer-and-two-complete-shoulders.md), supplies a particularly simple exact continuation. In ruling coordinates put
$$
             X(\alpha,\sigma)=\gamma(\alpha)+\sigma V(\alpha),
             \qquad \sigma\ge0 .
$$
Since $N_u=P_0(mT+\ell e)$, $N$ remains the normal on each line. In the frame $T,e$, $V_u=v_0\beta T+(v_0-\beta_u)e$. The two physical derivatives are the same linear combinations of this orthonormal pair as for rays issuing from a planar circle of radius $r_0=P_0/v_0$ at plane angle $v_0\alpha$, with initial vector $e_r-\beta e_\varphi$. Their full Gram matrices coincide. At material radius $\rho=p/v_0$ and material angle $u$ the explicit inversion is
$$
 \sigma={\rho^2-r_0^2\over r_0+\sqrt{(1+\beta^2)\rho^2-\beta^2 r_0^2}},
 \qquad u=\alpha+v_0^{-1}\arg(r_0+\sigma-i\beta\sigma).
$$
The ruling Jacobian is $P_0+\sigma[v_0(1+\beta^2)-\beta_\alpha]>0$. At fixed $\alpha$ the developed radius has positive derivative at least one in $\sigma$ (differentiate its squared length). Consequently $0\le\sigma\le(p-P_0)/v_0$, and the angular change at fixed $p$ has positive derivative and winding one on the marked material circle. Its single inverse restores the true $u$. For all $p$ through $.75$, the three Gram entries in $(s,u)$ are exactly $(1,0,p^2)$. At $\sigma=0$ the circumferential and mixed shape entries are the prescribed $\ell,m$; the ruling kernel fixes the radial one to $m^2/\ell$, exactly the terminal value of (2). The first metric jets match; the position and frame match in the same marked chart. Hence the join is $C^2$ across its entire circle. All derivatives at $p=.75$ follow from these formulas. Toward the pole the arriving $p'$ is $-v_0$; reversing $T$ also reverses the mixed entry.

## Global normals, including chords between the three parts of this larger disk

Every transition ring has $N_z>0$ and $v(1+\beta^2)-\beta_u>0$ with $v=p'(t)$. In its normal sphere the tangent is proportional to $e+\beta T$, and its outward conormal is proportional to $V=T-\beta e$. Differentiating the tangent gives signed outward curvature numerator $\beta_u-v(1+\beta^2)<0$. The designation “outward” follows on the positive side because $N_t\cdot V=n-\beta m=K/\ell>0$. Gnomonic projection sends these normals to a strictly locally convex plane curve. Its tangent winding is one: at the original circle the positive Gauss map extends across the regular material disk and the derivative frames contract to one at the pole; the winding persists through the transition. Thus every such curve, including the limit ring at $\delta$, is a simple strictly convex boundary of a geodesically convex Gauss domain in the upper hemisphere. For any truncated disk ending before $\delta$, positivity of the interior Jacobian and degree one give one preimage per interior normal. This argument is the [convex Gauss-image proof](R938-a-convex-Gauss-image-and-a-rolling-ball-completion-of-each-true-shallow-polar-disk.md) applied to the actual rim just verified.

On each truncated disk the inverse Gauss map integrated along a short great circle therefore gives, for any points $A,B$,
$$
 (X_A-X_B)\cdot N_A\ \ge\ (1-N_A\cdot N_B)/\kappa_* .             \tag{3}
$$
This uses $S_{\rm shape}^{-1}\succeq\kappa_*^{-1}I$ and integration of the positive sine weight along the arc. Taking limits proves (3) also on the taper's final ring without an inverse of its rank-one shape operator. The final rim's Gauss domain contains all earlier normals by the positive outward speed, or by degree on the full disk interior and its final simple boundary. No interior normal lies on the final boundary since its Gauss map is open there. At each final rim normal $N_A$ the entire domain lies in $\{N:N\cdot V_A\le0\}$, the limiting inward side of the supporting great circle. Hence adding any nonnegative ruling lengths at $A$ or $B$ preserves (3): its left side gains $-\sigma_B V_B\cdot N_A\ge0$, and $V_A\cdot N_A=0$ whenever the first point is extended.

For completeness, fix $r_1$ with $.25<r_1<1/\kappa_*$. The convex hull of all material $X_B-r_1N_B$ on the compact enlarged disk has $X_A-r_1 N_A$ as a support point with normal $N_A$ by (3). Its parallel body at radius $r_1$ contains the whole material image on its boundary with the prescribed normal. The convex core has unique metric projection; the elementary parallel-body nearest-point proof in the cited rolling-ball result gives injectivity of all its signed normals for $|d|<r_1$. There is also no multiple covering with the same normal: in the original disk and open taper the Gauss map is injective, the final Gauss boundary is simple, and a fixed boundary normal occurs on only one physical straight ruling, whose affine parameter is injective. Thus this is a statement for the **material fibers** of the entire enlarged disk, including the cap-to-ruling chords.

## Diameter and separation at the wide receiving rim

Fix $p\le .75$. Since $\sigma<.54/.798<.677$, the ruled positions satisfy
$$
 |X|^2 < (.226+.856\sigma)^2+(1.218-.065-.532\sigma)^2.
$$
The vertical coordinate is positive by the following lower bound. The displayed convex quadratic is below $1.25^2$ at both $0$ and $.677$. The core is in $B(1.241)$ by the original donor estimate; shrinking the taper places it inside $B(1.25)$ too. For every $|d|\le .25$ on a ruling, its entire signed offset has height
$$
       (X+dN)_z>1.218-.077-.648(.677)-.25(.831)>.494 .
$$
On the original core and taper the corresponding inequality follows already from their height $>1.218-.103$ and $|N_z|\le1$. All offset points of the new shoulders and the waist have $|z|\le.49$, and the reflected disk offsets land below $-.494$. All three individually controlled pieces are therefore disjoint for every combination of their normal parameters. The bounds are strict and the original shoulder has a strict individual margin, so they persist for some radius above $.25$. This does not include any chords to a yet unbuilt middle ring.

A solver can now take the real rim at **any** $p\in[P_0,.75]$, its explicit developed two-jet in the original $u$, and its full cap fixed behind it. One sufficient new input freezes the chosen taper width, receiving $p=.75$, the resulting linear piece, polar height and the true left shoulder. The remaining transition has to turn the shoulder heading, recover this entire new rim with one physical bridge, maintain $B(1.25)$ and all remaining normal fibers, and have a common fixed metric under refinement. The old receiver at $.21$ remains available as a distinct design. Increasing the known isometric, thick region does not by itself solve the turn between its two prescribed spatial ends.