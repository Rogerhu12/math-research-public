# R1640. One marked conformal class for the whole broad torus motion

The gap in [R1632](R1632-a-conformal-gap-on-the-thick-torus-with-any-material-registration.md) persists through arbitrary material maps and scalar changes of the original broad metrics. Change the **spatial curve of centers**, keeping the actual moving cross sections of [R1607](R1607-two-macroscopic-quarter-screw-torus-families.md). There is a single continuously differentiable choice of the center multiplier starting at one for which the following assertions hold.

* The entire closed motion consists of embeddings, continuous in strong spatial $C^2$.
* After a uniform scale and a continuous material registration the initial metric is multiplied at each point by a time-dependent positive function with spatial mean one in the initial area measure. In particular all angles are exactly preserved, including at both seams. The total area stays fixed.
* The marked motion exceeds $.411D_0$ modulo all Euclidean motions. The unmarked images separate by more than $.0186D_0$ in the corresponding Hausdorff distance. The initial surface itself is unchanged.
* No choice of continuous registration starting at the identity and uniform scale realizes the exact fixed metric throughout this center-corrected motion.

Here and below the R1607 data including $.08$ have their original binary values. The [whole-surface bounds and physical trials](../notes/2026-12-10-r1640-continuous-energy-level-and-material-harmonic-charts.md) distinguish this construction from the exact material **area form** in [R1628](R1628-exact-material-area-form-on-the-thick-broad-quarter-screw.md). The scalar is still uncontrolled in sup norm. Also, the original quantitative reach in [R1625](R1625-the-full-broad-quarter-screw-torus-has-a-uniform-two-sided-reach.md) is needed in the embedding proof and does not automatically transfer to the new movie.

## One energy equation in the physical center speed

Take the same material coordinates $x=q/(2\pi),\,y=r/2$ modulo one. Denote by $E(h,u)$ the minimum Dirichlet energy of $dx+df$ over periodic real $f$, in the metric of
$$
 X_{h,u}=(1+u)\Gamma_h+(T_h,H_h,B_h)U_h .
$$
We use the actual centered, closed R1607 centerline and its actual frame. The meridian speed remains exact before a common rescaling or any change of coordinates. The section can change shape with $h$. Only the centerline is changed by the extra variable $u$, which is constant in space. The map thus has the same quarter reflection and genuine spatial closure.

In any smooth segment chart $(t,q)$ preserving the longitudinal coordinate, express $V=X_t,W=X_q$ in this frame. Write $v=V/|V|$, $a=v\cdot W$, $P=W-av$, $p=|P|$ and $d=v\cdot e_1$. We have $V_u=0,\,W_u=e_1$, so
$$
 a_u=d,\qquad p_u=P_1/p,\qquad
 p_{uu}=(1-d^2-p_u^2)/p\ge0.
$$
A one-form $\omega=f_tdt+f_qdq$ has orthonormal components
$$
 z_1=f_t/|V|,\qquad z_2=(f_q-a z_1)/p .
$$
Its energy is $\int |z|^2\,dA$ for $dA=p|V|\,dt\,dq$. The derivative at a **fixed form** has integrand $z^\top Bz$ against this same area, with
$$
 B=\frac1p\begin{pmatrix}p_u&-d\\-d&-p_u\end{pmatrix},\qquad
 \|B\|\le1/p .
$$

Write $Z$ for the orthonormal components of the minimizing form and $X$ here for those of $dx$. The weak equation for the minimizing corrector is uniformly coercive on mean-zero $H^1$ on compact parameter regions with positive metric. The solution depends differentiably on $u$ by inversion of bounded invertible operators, with fixed coordinate mean normalization. Its derivative contributes zero to the energy derivative by stationarity. In the area inner product,
$$
 \langle X,Z\rangle=E,\qquad \langle BZ,Z\rangle=E_u .
$$
Fix $\mu=1.7$. Where $\mu p>1$, $I-B/\mu$ is positive definite. Cauchy–Schwarz in this weighted norm gives the useful one-sided estimate
$$
 E^2\ \le\ \langle X,(I-B/\mu)^{-1}X\rangle\ (E-E_u/\mu).
$$
It will be enough to have a bound on the first factor which is strictly below the **one target value** $E_*=E(0,0)$.

In fact $X=(0,1/(2\pi p))$. Inverting this two-by-two matrix shows that the first factor is the integral with respect to $dt\,dq$ of
$$
 \frac{|V|}{4\pi^2}
 \left(p+\frac{p_u}{\mu}-\frac{d^2}{\mu(\mu p-p_u)}\right)^{-1}.
$$
For $u$ between the two walls let $p_L,p'_L$ be the values of $p,p_u$ at the lower wall. With $p'_L>0$ and $\mu p_L>1$, the bracket is at least
$$
 D_L=p_L+\frac{p'_L}{\mu}-\frac{d^2}{\mu(\mu p_L-1)} .
$$
Only one wall has to be resolved in space. This is a consequence of convexity and $p_u\le1$.

## Crossing and uniqueness

Use lower and upper speeds
$$
 u_L=-.14+.09h,\qquad u_R=.266 .
$$
For the meridian class use the closed trial form $Y_h=dy+d[(1-h)v_0+h v_1]$ with the dyadic endpoint corrections of word 2 in [R1632](R1632-a-conformal-gap-on-the-thick-torus-with-any-material-registration.md). Each pairs to one with any representative of the $dx$ class, up to the orientation sign. The full-surface directed estimates for these precise physical maps are
$$
 \mathcal D_{0,0}(Y_0)<3.70,\qquad
 \mathcal D_{h,u_L}(Y_h)<3.64 ,
$$
$$
 \int\frac{|V|\,dt\,dq}{4\pi^2[p_L+p'_L(u_R-u_L)]}<.27,\qquad
 \int\frac{|V|\,dt\,dq}{4\pi^2 D_L}<.27 .
$$
All denominators are strictly positive, as are $p'_L,\mu p_L-1$. This proves immersion throughout the whole speed interval at each time.

By the wedge estimate and the initial angular trial from R1632,
$$
 .27<1/3.70<E_*<.274430684<1/3.64 .
$$
Consequently $E(h,u_L)>E_*$. The bare $dx$ test on the right has energy at most the first of the two displayed integrals by the tangent-line inequality for $p$. Thus $E(h,u_R)<E_*$. The other integral shows that at **every** possible equality with $E_*$ we have $E_u<0$, by the weighted Cauchy–Schwarz inequality above. Hence there is exactly one root, and it is simple. In particular $u(0)=0$. The implicit function theorem gives a single continuous, indeed differentiable, function of $h$ on the whole stroke. No assumption on the number of critical points away from the target is required.

## A common material conformal class

For clarity, identify the marked conformal class directly. On each torus with metric $I$ flatten by solving $\Delta_I f=K_I$ with zero mean and using $e^{2f}I$ where $\Delta=\operatorname{div}\nabla$. The curvature integral vanishes by Gauss–Bonnet. The conformal curvature formula gives a flat metric, which we rescale to area one. On its Euclidean universal cover an orientation-preserving deck transformation is a translation, since any nontrivial rotation with translation has a fixed point. Thus we have a flat torus and the harmonic representatives of $dx,dy$ are constant covectors in its Euclidean coordinates. The Dirichlet form on one-forms is invariant under the conformal change. Integrating the two harmonic representatives modulo one therefore produces a diffeomorphism $H_h$ to the unit coordinate torus. Its periods give the identity on the marked integral basis.

The quarter reflection is an intrinsic isometry with action $(dx,dy)\mapsto(dx,-dy)$ on classes. Its signed action makes the harmonic energy matrix diagonal. Its determinant is one by the oriented unit periods and area normalization. Thus the matrix is precisely $\operatorname{diag}(E_*,E_*^{-1})$. In the $H_h$ coordinates the flat metric is the inverse matrix. Choose lift constants continuously by fixing the images of a single base point. The representatives and these maps vary continuously in spatial $C^2$ by elliptic regularity of the periodic potential equations and the available spatial regularity of the ramps. The re-registration $H_h^{-1}H_0$ starts at the identity. It gives an induced metric $\rho_h I_0$ for a positive scalar function $\rho_h$.

Finally one positive spatial scale at each time normalizes total area, without changing this conformal conclusion. After scaling $\rho_h$ has mean one in the initial area measure. In this registration the entire spectral metric error is exactly $\sup|\rho_h-1|$. The construction proves no small upper bound on it.

## Embedding throughout the entire speed interval

The relevant speed walls are within $|u|\le.266$. The centered quarter operation is an orthogonal map $J$ with spectrum $(-1,i,-i)$. In particular $|\Gamma(q+L)-\Gamma(q)|^2=2\rho^2+4z^2\le L^2$ by unit speed over the original quarter, using cylindrical radius and height. Thus $|\Gamma|\le L/\sqrt2$ and the center curve has diameter at most $\pi/\sqrt2$. This bound is uniform in time.

For two original image points at chord distance $d\ge2R$, $R=.2985$ as in R1625, the changed chord is at least
$$
 d-.266\pi/\sqrt2>0.
$$
For $d<2R$, project the entire chord onto the original surface by nearest points. Every point on the chord has distance at most $d/2$ to the surface and its projection has distance at most $d$ to the starting image point, using the nearer endpoint. The projected path is continuous. Along this path intrinsic distance to the starting point cannot first reach $\pi R$. Indeed a minimizing geodesic of length $s\le\pi R$ has space curvature at most $1/R$ and chord length at least $2R\sin(s/(2R))$, by projecting the unit tangent onto its midpoint direction and integrating. At $\pi R$ this would give a chord of at least $2R$. A minimizing geodesic between our two points therefore has length at most $(\pi/2)d$.

At $u=0$ the metric norm of the covector $dq$ is $1/p<\mu$ by the entire speed interval bound. The Euclidean difference of the two centerline positions is at most $\mu(\pi/2)d$ along this geodesic. Hence even in this case the changed chord is at least
$$
 (1-.266\mu\pi/2)d>0.
$$
This proves injectivity and therefore embedding for every intermediate speed. The later positive scaling and re-registration preserve embedding. Compactness and strong spatial $C^2$ continuity give a positive uniform normal radius, without giving the required quantitative lower bound.

## Two actual chords with freedom of harmonic translation

At the terminal time the original metric has minimum angular energy at least $1/3.461240810$ by R1632. This exceeds $E_*$, so the unique crossing has $u(1)>0$. If $A_{h,u}$ is the new area before scaling, the pointwise triangle inequality gives
$$
 A_{1,u(1)}\le A_{1,0}+.266(4\pi\cdot1.33)< A_{0,0}+4.23
$$
using R1628's half-meridian bound and area loss. Since $A_{0,0}>17$, the terminal spatial scale is greater than $.894$.

The [physical chord check](../notes/2026-12-10-r1640-continuous-energy-level-and-material-harmonic-charts.md) selects an initial point $P$ and a final point $Q$ at fixed unregistered labels. It gives
$$
 \rho_0(P)<.318492,\qquad \rho_{1,0}(Q)>1.726075,\qquad
 X_{1,0}(Q)_{\rm hor}\cdot\Gamma_1(q_Q)_{\rm hor}>0 .
$$
Here the subscript denotes the orthogonal projection perpendicular to the quarter axis. The last inequality ensures that the unscaled radius at $Q$ can only increase when the positive center correction is made.

The square of the quarter action is the material half-shift $\iota:(x,y)\mapsto(x+1/2,y)$. In either harmonic chart it is this same translation. Its differentials are invariant, and the period vector for the double lift is $(1,0)$. We may translate the target harmonic coordinates along a continuous path starting at zero so that the terminal re-registration sends $P$ to $Q$. This does not change the conformal conclusion. It sends $\iota P$ to $\iota Q$ as well. The half-shift is spatial rotation by $\pi$ about the respective axis. Thus the two chord lengths are twice the two physical radii. For every Euclidean placement the material sup discrepancy is at least their half difference.

In particular $D_1>2(.894)(1.726075)>3.086$ while [R1617](R1617-the-broad-quarter-screw-torus-has-a-uniform-focal-radius.md) gives $D_0<2.974995$. Any Hausdorff distance of the two images is at least half the diameter difference, hence greater than $.0555>.0186D_0$. For the material comparison the lower bound is
$$
 .894(1.726075)-.318492 > 1.2246>.411D_0 .
$$
The image difference holds for all registrations. The stronger material estimate uses the specified freedom of translation.

## Why a mere center correction still misses the entire fixed metric

Here the comparison allows **any continuous registration** starting from the initial one, independent of the harmonic convention. Let the physical surface be $X_{h,u(h)}$ times a positive scalar $\lambda(h)$ starting at one. Its straight front face is
$$
 (1+u)\Gamma_h(q)+zB_h(q),\qquad |z|\le b,\qquad b=.08
$$
before scaling. Its two boundary curves are intrinsic features, as can be seen from the first nonsmooth derivative of the Gaussian curvature.

Take the physical pre-density coordinate $t$ along a first ramp, with $t=0$ at the edge, positive on the ramp. The straight face has its analytic continuation as a ruled surface across the edge. In this chart the difference between the actual position and that continuation starts with
$$
 \xi(q)t_+^5(H_h+\eta T_h)+O(t_+^6),\qquad \xi(q)\ne0 .
$$
This follows by integrating the turning law with leading term $5t^4/(2d^3R)$, since the angle rotation begins in the cube of the small angle. The speed factor changes only at order eight. Here the analytic continuation in the pre-density coordinate includes the factor $1+e$ in the straight speed. At the other edge the same assertion holds with an appropriate sign and a reversed coordinate. The expansions are analytic on their separate sides.

The face normal has direction $(z\tau,1+u,0)$ in the moving frame. Its dot product with $H_h+\eta T_h$ is nonzero because $|z\tau\eta|<.011$ while $1+u\ge .86$. Thus the jump in the second meridian derivative has a nonzero normal coefficient at order three. The other second derivatives change only at order four or higher. The axial second derivative paired with the unnormalized normal on the edge is
$$
 \kappa_h\big((1+u)^2+z^2\tau^2\big)-(1+u)z\tau' .
$$
It cannot vanish identically. The first term is quarter-periodic and the second changes sign after a quarter. The first term has positive mean if $\kappa_h>0$, and in any case cannot vanish identically because $\kappa_h$ has nonzero mean.

Consequently the Gaussian curvature has a genuine one-sided cubic term at a dense open subset of each of these two edges. Indeed the cubic coefficient in the determinant of the second form is the nonzero meridian coefficient times the axial normal coefficient just computed, and the Gram determinant and normal have changed only at higher orders. Every edge point belongs to the set where curvature has no $C^3$ neighborhood. The complement near each edge is smooth. The seam coordinates in the material torus are independent of time and of the center correction, since they depend only on the fixed pre-density lengths.

An isometry between these $C^3$ metrics preserves this singular locus. For a $C^2$ change of coordinates this follows also directly from the transformation of the Christoffel symbols, which expresses every second derivative of the change through the two connections and its first derivatives, giving at least $C^3$ regularity. No regularity in time beyond continuity of the registrations is needed. The inverse image of either entire edge under such an isometry to the fixed original metric must remain its original edge, since those circles are isolated components of the original singular locus. The registered intervening annulus remains the same intervening annulus by continuity.

The induced metric on the unscaled annulus is
$$
 dz^2+\big((1+u)^2+z^2\tau(q)^2\big)\,dq^2 .
$$
The intrinsic distance between its two boundary components **within the annulus** is $2b$, attained by the straight generators. Thus a common metric forces $\lambda=1$. The boundary length is strictly increasing with $u$ in our range, so it also forces $u=0$. But the angular energy of the original terminal surface is strictly larger than the initial energy, and R1632 excludes even unrestricted re-registration. This proves that all three Gram entries cannot stay fixed on this restricted family. In particular the remaining scalar in the harmonic chart cannot be identically one throughout the movie.
