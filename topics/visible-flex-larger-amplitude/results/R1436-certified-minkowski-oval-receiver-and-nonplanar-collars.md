# R1436. A certified thick Minkowski-oval receiver with a whole common-metric waist and genuine nonplanar collars

**Proved: one thick closed geometric family, its exact common-metric central cylinder, and common-metric collars of fixed positive width. The exterior common metric remains open.** On this same family D<10, reach>=1, material displacement>=2.10375, and rigid-quotient image change is positive.

## 1. One complete material sphere

Fix exact rationals
$
 L=3.1,\quad a=.03,\quad A=2.25,\quad b=3.3,\quad
 \epsilon=.065,\quad m=.56,\quad R=1.08 .
$
For $|q|\le L$, put $u=\max(0,(|q|-a)/(L-a))$ and
$
 d(q)=1-10u^3+15u^4-6u^5.
$
Let
$
 f(\theta)=\sqrt{\cos^2\theta+\epsilon^2\sin^2\theta},
 \quad g(\theta)=f(\theta-\pi/2),
\quad
 p_t(q,\theta)=b+A d(q)((1-t)f(\theta)+t g(\theta)-m),
 \qquad 0\le t\le1.
$
Write $n=(0,\cos\theta,\sin\theta)$, $T=(0,-\sin\theta,\cos\theta)$. The barrel is the actual position field
$
 X_t(q,\theta)=q e_x+p_t n+(p_t)_\theta T .
$
Its planar curvature radius is
$
 \rho=p+p_{\theta\theta}
 =b+Ad\left((1-t)\frac{\epsilon^2}{f^3}
                  +t\frac{\epsilon^2}{g^3}-m\right)
 \ge b-Am=2.04>0.
$
Every slice is a strictly convex simple oval, and different barrel slices have different axial coordinates. Its two end circles have radius b. Both derivatives $d'$ and $d''$ vanish at each end and at the central cylinder seams.

Close each end with a fixed true rotational ear. For $0\le v\le\pi/2$, define
$
 R_e(v)=R+.003\sin(v)^{-4/5}+c\sin^8v,\qquad
 c=\frac{315}{128}\left(b-R-.003\int_0^{\pi/2}\sin(v)^{1/5}\,dv\right)>0,
$
$
 x=L+R\sin v+.015\sin(v)^{1/5}+\frac c9\sin^9v,
 \qquad
 r=\int_v^{\pi/2}R_e(w)\sin w\,dw.
$
The left ear is the reflection across $x=0$. In true arclength the ear curvature tends to zero at its circular join. Thus it joins the barrel with the full two-jet of a straight cylinder. At $v=\pi/2$, its axial coordinate is even and radial coordinate odd in signed meridional arclength; the rotational pole is smooth and regular. This constructs one embedded closed C2 sphere. The coordinate family is strong spatial-C2 continuous in t, including both poles and all joins.

The perimeter
$
 P(q)=\int_0^{2\pi}\rho(q,\theta,t)\,d\theta
      =\int_0^{2\pi}p(q,\theta,t)\,d\theta
$
is exactly independent of t because f and g have the same integral. Use the common material angle
$
 \alpha=\frac{2\pi}{P(q)}\int_0^\theta\rho(q,v,t)\,dv .
$
Its inverse is regular because $\rho>0$; on the end circles it is the identity and its first two q derivatives agree with the fixed ears. Therefore this change gives a single closed material sphere and a strong-C2 family. The full angular Gram row is exactly $(P(q)/(2\pi))^2$ for all t. On $|q|\le a$, there is the exact common flat-cylinder metric
$
 dq^2+r_c^2\,d\alpha^2,\qquad r_c=P(0)/(2\pi).
$
The two other Gram rows on the remaining barrel are not claimed constant.

## 2. An exact whole-space and whole-time curvature/support certificate

All geometry can be checked in the support angle theta; no numerical inversion of the material angle is needed. Set $w=\sqrt{1+p_q^2}$. The outward unit normal is $(-p_q e_x+n)/w$, and in an orthonormal tangent frame the shape operator is
$
 S=\begin{pmatrix}
 (p_{qq}-p_{q\theta}^2/\rho)/w^3 & p_{q\theta}/(\rho w^2)\\
 p_{q\theta}/(\rho w^2)&-1/(\rho w)
 \end{pmatrix}.
$
The radial support is $\sigma=(p-q p_q)/w$. Direct expansion gives
$
 \rho w^4\det(I\pm S)
 =\rho w^4-p_{qq}\ \pm\
 w\{\rho p_{qq}-(w^2+p_{q\theta}^2)\}.
$
Thus positive $\rho$, $\rho w-1$, both displayed determinants, and $p-q p_q-w$ prove $|\kappa_i|<1$ and $\sigma>1$.

The pure source [minkowski_receiver_interval.js](../computations/reverse_6b811939/circle_front/minkowski_receiver_interval.js) implements these exact tests with outward-rounded BigInt intervals at scale $2^{80}$. From this topic directory, its original command is:

    node computations/reverse_6b811939/circle_front/minkowski_receiver_interval.js

The independent original run used the declared 400000-box/depth-45 allowance and completed. No external dependency or prior state is needed.

To remove every trigonometric rounding issue, the proof variables are
$
 (u,z,t)\in[0,1]^2\times[0,1/2],\quad z=\cos^2\theta.
$
Then $f^2=\epsilon^2+(1-\epsilon^2)z$, $g^2=1-(1-\epsilon^2)z$, and
$
 ((1-t)f+tg)_\theta
 =(1-\epsilon^2)\sqrt{z(1-z)}
      \left(\frac t g-\frac{1-t}f\right).
$
All remaining operations are rational arithmetic and integer square-root enclosures. The even q reflection, the two angular reflections, and interchange of the two axes extend the proof to every q, theta and t. The flat central part has $\rho\ge2.04$, $\sigma=p\ge2.18625$, and only the curvature $1/\rho$, so it needs no box subdivision.

| Full original return | Value |
|---|---:|
| Visited boxes | 135587 |
| Accepted boxes covering the entire domain | 67794 |
| Maximum depth | 29 |
| Lower bound for scaled $\det(I+S)$ | $1.7664030774\,10^{-8}$ |
| Lower bound for scaled $\det(I-S)$ | .0004038667459 |
| Lower bound for $p-q p_q-w$ | .3946440825 |
| Lower bound for $\rho$ in these interval evaluations | 1.7889328036 |
| Lower bound for $\rho w-1$ | .7889328036 |

All comparisons are integer inequalities; the decimals report conservative bounds. Closed boxes cover every boundary and the whole domain.

On either fixed ear, $R_e\ge R$ gives meridional curvature at most $1/R$, while $r\ge R\cos v$ gives azimuthal curvature at most $1/R$, including its pole limit. Its support is at least $R$: write the support as $x\sin v+r\cos v$, substitute the ear integrals, and retain the positive R contribution. Thus each ear also has $|\kappa_i|<1$ and $\sigma>1$.

## 3. Diameter, full normal tube and material amplitude on this same family

Every cross-section is the Minkowski sum of a circle of radius $b-Am d$ and nonnegative multiples of two ellipses of outer radius one. Its outer radius is at most $3.3+.99d$. For $|q|\le1.55$, this gives squared spatial radius at most $1.55^2+4.29^2<25$. For larger $|q|$, monotonicity of d and the exact rational check
$d(152/307)<.52$ give squared radius at most
$
 3.1^2+(3.3+.99\cdot.52)^2=24.16269904<25.
$
For the ear, $c\le6993/1280$. Using $s=\sin v$, $c_v=\sqrt{1-s^2}$, its radial integral is bounded by
$
 r\le R c_v+\frac{6993}{1280}
 (c_v-\tfrac43c_v^3+\tfrac65c_v^5-\tfrac47c_v^7+\tfrac19c_v^9)+.006.
$
The axial bound substitutes the same upper coefficient and $\sin^{1/5}v\le1$. The source covers the complete interval $0\le s\le1$ with 1024 rational intervals and proves squared radius at most 24.3084789862, below 25. Hence every closed image has diameter <10; in particular the required D is the actual initial diameter, not a sampled substitute.

For every signed offset $|h|<1$, the bounds $|\kappa_i|<1$ make $X+h\nu$ regular, and its support in the same normal is $\sigma+h>0$. Radial projection is therefore a local diffeomorphism of a connected sphere onto S2 and hence a one-sheeted covering. Each parallel surface is embedded and star-shaped. At a fixed radial direction its radius has derivative $1/(e_r\cdot\nu)>0$ with respect to h. Distinct offsets are strictly nested. Their combined normal map is injective; closest-point displacements to a compact C2 surface are normal. This proves reach>=1 at every time by the full normal-tube argument, not merely a focal-radius estimate.

Take the two opposite waist material labels $\alpha=0,\pi$. Symmetry fixes their support angles to $0,\pi$ at every t. Their mutual chord changes from $2(b+A(1-m))$ to $2(b+A(\epsilon-m))$ between t=0 and t=1. Under every common Euclidean rigid registration, at least one of the two material displacements is at least half the change of their separation. Therefore
$
 \delta_{\rm mat}\ge A(1-\epsilon)=1683/800=2.10375>.21D,
 \qquad \operatorname{reach}\ge1>.1D .
$

The unlabelled image changes too. For a support function p, planar area is
$\tfrac12\int(p^2-p_\theta^2)d\theta$. Let $h=g-f$. It is nonzero, pi-periodic, and has mean zero, so
$\int h_\theta^2\ge4\int h^2$. The two endpoint cross-sections have equal area by a quarter-turn. Quadratic expansion consequently gives
$
 {\cal A}_t(q)-{\cal A}_0(q)
 =-\frac{A^2d(q)^2t(1-t)}2\int(h^2-h_\theta^2)\,d\theta>0
$
whenever $0<t<1$ and $d(q)>0$. Integrating over q, with the fixed ears, proves strictly larger enclosed volume at the midpoint. Thus its closed image is not congruent to the initial image. Compactness of rotations and boundedness of translations in any sequence of approximate congruences imply a strictly positive rigid-quotient Hausdorff distance. This supplies delta_E>0 on this very family; the two endpoint images being congruent causes no problem.

## 4. Genuine common-metric collars, and the remaining full-closure problem

Freeze the actual initial metric $g_0=I(X_0)$ in the common material coordinates of section 1. To the right of q=a its coefficients are real analytic, including their one-sided extension across q=a. On that circle all Christoffel coefficients and K vanish. For each t the true oval cylinder supplies actual closed positions, frames, and second form
$
 \ell=b_{qq}=0,\quad m_1=b_{q\alpha}=0,\quad
 n_1=b_{\alpha\alpha}=r_c^2/\rho_t>0
$
with the inward orientation.

In coordinates $(q,\alpha)$, set
$\ell=(K\det g_0+m_1^2)/n_1$. The two full Codazzi equations are
$
 (n_1)_q=(m_1)_\alpha+
 \Gamma^k_{q\alpha}b_{k\alpha}-\Gamma^k_{\alpha\alpha}b_{qk},
\qquad
 (m_1)_q=\ell_\alpha+
 \Gamma^k_{qq}b_{\alpha k}-\Gamma^k_{q\alpha}b_{qk}.
$
This is a first-order analytic noncharacteristic Cauchy system while $n_1\ne0$. The parameter family of actual data is analytic and compact, with $n_1$ bounded away from zero. The Cauchy–Kowalevski theorem supplies a common strictly positive width, with periodicity and continuous parameter dependence by uniqueness. This use is of the first-order Gauss–Codazzi system; it does not assert existence for a second-order spatial curve-evolution equation.

Gauss–Weingarten integration starts from each actual closed oval and its entire frame. Gauss and Codazzi are the flatness equations, so angular position/frame monodromy stays the identity. The resulting whole collar is an actual common-$g_0$ immersion, with the original full two-jet on the cylinder. Reflect across x=0 for the other side.

These collars genuinely leave the class of parallel planar material latitudes at interior t. To see the relevant obstruction directly, use the initial support angle phi on the monotone part of d. A same-g image with parallel planar latitudes can be registered as $(x(q),Y(q,\phi))$. If $Y_\phi=\rho T_1$, write
$Y_q=h n_1+p_{q\phi}T_1$, where T1 has angle beta. The three metric rows and equality of mixed derivatives give
$
 h^2=p_q^2-(x'^2-1),\qquad h\beta_\phi=p_q .
$
The turning number of a simple closed regular planar latitude is +1 or -1. If $x'^2-1<0$, then $|\beta_\phi|<1$ everywhere; if it is positive, beta_phi has one sign and magnitude >1 everywhere. Both contradict the turning number. Thus $x'^2=1$. Here $p_q=Ad'(f-m)$ has only isolated angular zeros. Continuity yields beta_phi identically +1 or -1. The remaining mixed row forces the latitude rotation and translation to be constant in q: its integrated equation is $\beta_0'\int p\,d\phi=0$, followed by $B'\cdot T_1=0$ for all phi. Therefore such a band is rigidly congruent to the initial band. At interior t the limiting waist oval has strictly different area, a contradiction. The collar inherits both fixed material mirror symmetries; a planar carrier of any of its near-waist ovals would have to be perpendicular to the x axis. Hence the collar contains actual nonplanar material latitudes.

Finally retain the true common-g collars and join them to the original free-g receiver beyond a smaller positive width. Their positions and full two-jets agree with the old field at the cylinder; their difference on the analytic side is $O(s^3)$, with first and second derivatives $O(s^2)$ and $O(s)$, uniformly in t. A fixed smooth cutoff between widths eta and 2eta changes the original receiver by $O(\eta)$ in C2. The original strict diameter, curvature and support bounds are uniform on a compact family. For sufficiently small fixed eta, the modified whole sphere retains diameter <10, $|\kappa_i|<1$, support>1, and hence reach>=1 by the same normal-tube proof. The waist marks are untouched. The strictly positive midpoint volume difference persists. Thus one full closed geometric family retains both genuine common-metric collars and all the strong motion/tube inequalities.

The collar width is qualitative; sampled propagation widths are not certified. The modified outer shoulders still have varying metric. The entire closed extension on one g, with the full README verification, remains unsolved.
