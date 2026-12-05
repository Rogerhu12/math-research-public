# One fixed material foliation admits two exact convex cones for the entire angular registration and latitude radius

Let a physical annulus carry the positive first form $I$ of its actual immersion. Fix a regular annular coordinate $w$ such that $(w,u)$ is an oriented degree-one cylinder chart, and a positive radial lapse $\lambda(w)$. Consider every oriented lift $\theta(w,u+2\pi)=\theta(w,u)+2\pi$ and every positive function $z(w)=1/p(w)$. At $0<\varepsilon<1$ the two-sided material requirement is
$$
 (1-\varepsilon)g\preceq I\preceq(1+\varepsilon)g,\qquad
 g=\lambda^2dw^2+z^{-2}d\theta^2.                                      \tag{1}
$$
The admissible pairs $(\theta,z)$ form a convex set. It includes finite angular displacements and arbitrary changes of the reciprocal latitude radius. Values and derivatives of both unknowns on true open collars can be imposed by affine constraints. This construction applies at either sign of the actual Gauss curvature.

## The pointwise cones

Write $I=E\,dw^2+2F\,dw\,du+G\,du^2$, $D=EG-F^2>0$, $b=|dw|_I=\sqrt{G/D}$, and orient the Hodge star by $dw\wedge du>0$. Then
$$
 \beta=*dw=(F\,dw+G\,du)/\sqrt D,\qquad
 \xi=b(\theta_w-F\theta_u/G),\qquad \eta=\theta_u/\sqrt G .
$$
The last two entries are the components of $d\theta$ in the physical orthonormal coframe $(dw/b,\beta/b)$. Set $s=\lambda b$, $m=1/(1+\varepsilon)$, $M=1/(1-\varepsilon)$. At every point it is necessary that $m\le s^2\le M$. At an interior value of $s^2$, (1) and positive orientation are equivalent to
$$
 \left\|\left(\frac{\xi}{\sqrt{M-s^2}},\frac{\eta}{\sqrt M}\right)\right\|_2\le z,
 \qquad
 \left\|\left(\sqrt m\,z,\sqrt{\frac m{s^2-m}}\,\xi\right)\right\|_2\le\eta.       \tag{2}
$$
At either endpoint $s^2=m,M$ the conditions are $\xi=0$ and $\sqrt m\,z\le\eta\le\sqrt M\,z$. At $\varepsilon=0$ these reduce everywhere to $s=1$, $\xi=0$, $\eta=z$. In particular the orientation follows from $z>0$ and the lower cone. Integration of $\theta_u>0$ around a full period makes the angular change a global diffeomorphism on each circle, and the prescribed $w$ gives the complete annulus map.

Indeed, the normalized target differential has matrix
$$
 B=\begin{pmatrix}s&0\\ \xi/z&\eta/z\end{pmatrix}.
$$
Inequality (1) bounds both squared singular values of $B$ between $m$ and $M$. Taking the two determinants of $M I_2-BB^T$ and $BB^T-m I_2$ and retaining the orientation yields precisely (2). A zero first diagonal minor in a positive semidefinite $2\times2$ matrix forces its off-diagonal entry to vanish, yielding the endpoint formula. The expressions $\xi,\eta$ are linear in the angular lift and the two cones are convex in $(\xi,\eta,z)$. Every solution of (1) in the fixed foliation and lapse therefore enters the same system.

For a proposed lapse alone the pointwise lower bound is
$$
 \varepsilon\ \ge\ \sup |s^{-2}-1|.
$$
Even if the lapse is free, any one fixed leaf with extreme positive $b^2$ values $l,h$ requires $\varepsilon\ge(h-l)/(h+l)$. Thus a large transverse-speed variation on a true leaf already requires changing the material foliation or the physical position. Applying this test to points from different leaves requires an additional variation enclosure.

Fixing the conformal modulus $T$ imposes the affine equality $\int\lambda z\,dw=T$. The area of the comparison annulus is $2\pi\int\lambda/z\,dw$. An upper area bound is convex in $z$. A sufficient lower bound at a chosen positive $z_0$ follows by replacing $1/z$ with the affine lower tangent $2/z_0-z/z_0^2$. A finite representation may impose the exact positive-radius collar and a full angular period at each radius. Sampling (2) gives finite constraints. Enclosures on all cells, with the true material and geometric derivatives, are required for a uniform conclusion.

## A positive angular lift supplied by the actual foliation

There is also a constructive choice with a single scalar shear. Put $k(w)=2\pi/\int_0^{2\pi}\beta_u(w,v)\,dv$, $y(w)=\int k(w)\,dw$, and define
$$
 I_0(w,u)=\int_0^u k(w)\beta_u(w,v)\,dv,\qquad
 \theta=c(w)+I_0(w,u).
$$
This lift has positive angular derivative and degree one. Write $r=\partial_w I_0-k\beta_w$, $t=(c'+r)/k$, and $\sigma=1/(kb)$. Direct substitution gives
$$
 I=\sigma^2\{dy^2+(d\theta-t\,dy)^2\}.                              \tag{3}
$$
For target $p(y)^2(dy^2+d\theta^2)$ the eigenvalues are $(\sigma/p)^2 d^{\pm2}$, where $d=(\sqrt{4+t^2}+|t|)/2$. In particular, at each given $p$ and $\varepsilon$, put
$$
 d_* =\min\left(\frac{p\sqrt{1+\varepsilon}}{\sigma},
                  \frac{\sigma}{p\sqrt{1-\varepsilon}}\right).
$$
This positive lift attains (1) if $d_*\ge1$ everywhere and there is a scalar $c'(w)$ in the intersection over every point on that leaf of
$$
 [-r-k(d_*-1/d_*),\ -r+k(d_*-1/d_*)].
$$
The lift must also have the required two boundary traces. If only the relative constant phase is prescribed, its integral constraint is $\int c'\,dw=\Delta c+2\pi j$ on one common integer branch. Intersections of intervals give their full attainable integral interval for measurable selections. With smooth inputs and uniform interior slack one can smooth a selection, recover its integral by an interior bump, and retain fixed open collars.

For an exact rotational form with this radial foliation and an orientation-preserving true material angle, $d\theta=(\lambda/p)*dw$. Its period forces $k=\lambda/p$. Then $\sigma=p$ and $r$ is independent of $u$, with $c'=-r$. This also gives a positive angular initializer on a general regular foliation. To glue prescribed angular labels on the hard collars one can blend their positive angular density and $k\beta_u$ with radial weights, each of the two densities having integral $2\pi$. The full cones (2) still apply to that lift, including the transition. If only $C^2$ position is given, the initializer defined by first derivatives need only be $C^1$. On open sets with strict margins its positive density and radial primitive can be approximated in $C^1$ by smooth positive data while retaining already smooth collar data.

The two-cone result tests or fits the metric on the specified physical position. Its principal curvature, ordered normal balls, diameter and material displacement must be read on the actual surface. A simultaneous change of the radial foliation changes $E,F,G$ and gives a new problem. The uniform estimates on the final common reference and the complete time family remain separate requirements.

## The curvature of the same radial target

Let $z=z_0 d$, where $z_0=1/p_0$ and $d$ is positive. Primes below denote $w$ derivatives. Define
$$
 A=d''-\{2(\log z_0)'+(\log\lambda)'\}d'.
$$
The rotational Gauss curvature $K=-p^{-1}\lambda^{-1}(p'/\lambda)'$ satisfies
$$
 \lambda^2(K-K_0)=A/d-2(d'/d)^2.                                   \tag{4}
$$
Consequently a prescribed lower bound $K\ge K_-$ for the new target is equivalent to the affine matrix inequality
$$
 \begin{pmatrix}(K_0-K_-)\lambda^2d+A&\sqrt2\,d'\\
                 \sqrt2\,d'&d\end{pmatrix}\succeq0 .
$$
For an upper bound $K\le K_+$, fix any real field $t_0(w)$. The affine sufficient condition is
$$
 A-4t_0d'+2t_0^2d\le(K_+-K_0)\lambda^2d.
$$
Indeed, the omitted term $2(d'-t_0d)^2/d$ is nonnegative. Taking $t_0=d'_{\rm old}/d_{\rm old}$ gives equality of both the value and the first variation at a chosen positive old field. These true finite-amplitude restrictions on $d$ can be included with (2), the hard collars, and the modulus equality in a single convex calculation. They constrain the target curvature. The spatial second form and the Gauss–Codazzi compatibility of the candidate immersion on this target require their own tests.

## Every registered terminal angle attainable under a given shear bound

The fixed foliation also gives a test independent of both radial coefficients. If (1) holds, the angle between the covectors $dw,d\theta$ in the physical cometric obeys
$$
 \frac{|\langle dw,d\theta\rangle_I|}{|dw|_I|d\theta|_I}\le\varepsilon .
$$
They are orthogonal in the reference cometric. In the reference-orthonormal frame the physical cometric has condition number at most $(1+\varepsilon)/(1-\varepsilon)$. For positive eigenvalues $l,h$, the maximum absolute correlation between the two coordinate covectors is $(h-l)/(h+l)$, by rotating the eigenframe; the maximum is at a rotation by $\pi/4$. With $c=-F/G$, $d=[\varepsilon/\sqrt{1-\varepsilon^2}]\sqrt D/G$ this gives the shear condition
$$
 |\theta_w+c\theta_u|\le d\theta_u,\qquad \theta_u>0.               \tag{5}
$$

Suppose $0<\varepsilon<1$ and the cylinder coefficients have two continuous derivatives. Fix both boundary label lifts, with positive derivatives, and let $f=\theta_R^{-1}\circ\theta_L$ on a common lift. Integrate $U_\pm'=c(w,U_\pm)\pm d(w,U_\pm)$ from $U_\pm(w_L)=u_0$. Then the full endpoint condition
$$
 U_-(w_R,u_0)\le f(u_0)\le U_+(w_R,u_0)\quad\text{for every }u_0   \tag{6}
$$
is necessary and sufficient for a smooth positive angular registration satisfying (5), with regularity inherited from the data. If a constant terminal phase is free, use $\theta_R(U_-)-\theta_L(u_0)\le\delta\le\theta_R(U_+)-\theta_L(u_0)$ at every $u_0$, using the convention $\theta_R(f)=\theta_L+\delta$. The same real lift of $\delta$ must work throughout the circle. Open hard collars with prescribed angular fields are first checked directly against (5); the free strip has their induced end traces. Matching additional transverse derivatives of those traces needs its own construction or a collar with strict slack.

For necessity, $\theta$ is nonincreasing on the minus trajectory and nondecreasing on the plus trajectory. For sufficiency write $U_s'=c+s d$ for constant $s\in[-1,1]$ and the same initial condition, with the right side evaluated along the trajectory. For fixed $s$, the initial-value derivative $A=\partial_{u_0} U_s$ is positive, $A(w_L)=1$. The parameter derivative is
$$
 \partial_s U_s(w)=A(w)\int_{w_L}^w d(v,U_s(v))/A(v)\,dv .
$$
It is strictly positive at the terminal end. Condition (6) therefore determines a periodic $s(u_0)$ taking the terminal solution to $f(u_0)$. The implicit function theorem applies also at $s=\pm1$ by extending the parameter slightly for the proof. Along the chosen family the actual initial-value derivative is $A[1+s'(u_0)\int d/A]$. The bracket is monotone for each fixed $u_0$ and has positive end values $1$ and $f'(u_0)/A(w_R)$. Each interior circle is a degree-one diffeomorphism. Its inverse transports $\theta_L$ and gives (5). At zero tolerance $d=0$ and the unique transport by $c$ must match the required terminal registration.

This equivalence concerns shear. Given both complete radial profiles, (2) still checks both absolute stretches. Conditions (5) and (6) identify a radial foliation whose shear fails even when the two profiles, full angular lift and common terminal phase are all free. A read on sampled or interpolated geometry needs an enclosure on the true characteristic transport before it yields an exclusion for the continuous surface.

## Arc fractions at interior circles and a normal variation of the shear transport

Let $\alpha_i(u)$ be the true arclength angle on any interior latitude $w_i$, increasing from zero to $2\pi$. Inequality (1) on the angular tangent gives $\max(d\theta/d\alpha_i)/\min(d\theta/d\alpha_i)\le K_*=\sqrt{(1+\varepsilon)/(1-\varepsilon)}$. Since the mean of this derivative in $\alpha_i$ is one, an arc taking up a physical fraction $l$ of the latitude must take up a material angular fraction in
$$
 \left[\frac{l}{l+K_*(1-l)},\frac{K_*l}{1-l+K_*l}\right].
$$
Indeed, bound the ratio of the mean densities on the arc and its complement between $1/K_*$ and $K_*$. Optimizing the two differences from $l$ gives the bound $e=2\pi(\sqrt{K_*}-1)/(\sqrt{K_*}+1)$ for the deviation of any angular increment from its arclength increment. The oscillation of $\theta-\alpha_i$ is at most $e$, so one can choose a constant $c_i$ with $|\theta-\alpha_i-c_i|\le e/2$ everywhere on the circle.

Let $U_\pm^{ij}$ be the two flows (6) between any ordered stations $i,j$. Monotonicity along them bounds the true labels there. For the same choices of all constants one must have
$$
 \sup_u[\alpha_i(u)-\alpha_j(U_+^{ij}(u))]-e
 \ \le c_j-c_i\le\
 \inf_u[\alpha_i(u)-\alpha_j(U_-^{ij}(u))]+e .                       \tag{7}
$$
At a circle whose labels are prescribed one may instead insert the true angular labels with zero approximation error there. Use consistent lifts. All upper and lower bounds in (7) are linear difference inequalities on one set of constants; summing them around any directed cycle yields a necessary nonnegative cycle sum. The use of two different intermediate latitudes can therefore expose a registered shear mismatch even when the free terminal phase alone is compatible. This is a necessary condition for (1) on the proposed foliation. The terminal construction for (5) alone does not establish the arc fraction bounds.

For a geometric direction violating an active inequality, the endpoint of each characteristic has a simple spatial variation. Let $T=X_u/\sqrt G$, $V=(X_w+cX_u)/\sqrt{D/G}$, $h=\sqrt D/G$, $k=\varepsilon/\sqrt{1-\varepsilon^2}$, and use $S=dN$ in the induced orthonormal frame. A normal variation $fN$ at fixed material parameters has $\delta I=2f S^\flat$, hence $\delta c=-2f h S(V,T)$ and $\delta h=fh[S(V,V)-S(T,T)]$. For the flow at fixed $s$, fixed starting point and fixed coefficients of the coordinate labeling,
$$
 \delta U_s(w_R)=A(w_R)\int_{w_L}^{w_R}
 \frac{f h\{-2S(V,T)+s k[S(V,V)-S(T,T)]\}}{A(w)}\bigg|_{(w,U_s(w))}\,dw .     \tag{8}
$$
It follows by differentiating the scalar flow and using its positive integrating factor $A$. The density in (8) vanishes at an umbilic; it gives a shape derivative supported on the characteristic, using the first two spatial jets. A general Cartesian variation can instead use $\delta c=-(\delta F+c\delta G)/G$ and $\delta h=h[(G\delta E+E\delta G-2F\delta F)/(2D)-\delta G/G]$. An interior arclength trace in (7) also varies with its true arclength element and total circumference. The endpoint-only derivative is sufficient for the hard trace form (6) when both openings are fixed.

## Eliminating the lapse at a point and recovering a single radial lapse

For a given $(d\theta,z)$, temporarily allow a separate positive $\lambda$ at each point of the annulus. If $m z^2<\eta^2<M z^2$, the admissible interval is exactly
$$
 m+\frac{m\xi^2}{\eta^2-mz^2}
 \ \le (\lambda b)^2\le\
 M-\frac{M\xi^2}{Mz^2-\eta^2}.                                      \tag{9}
$$
If $\eta=\sqrt m\,z$ or $\sqrt M\,z$, one needs $\xi=0$ and then $(\lambda b)^2\in[m,M]$. This follows from the same two determinants as (2). Nonemptiness of (9), including its endpoint cases, is equivalent to existence of a positive auxiliary scalar $v$ with
$$
 \| (\xi,\eta,v)\|_2\le\sqrt{m+M}\,z,\qquad
 \eta v\ge\sqrt{mM}\,z^2,\quad \eta>0 .                            \tag{10}
$$
Indeed the least permitted $v$ is $\sqrt{mM}\,z^2/\eta$; squaring the first inequality and substituting it gives the nonempty-interval condition in (9). The second is a rotated second-order cone. Thus (10) is one convex problem in all angular labels and a shared positive reciprocal radius, without choosing a lapse. It is necessary for all rotational metrics on the specified foliation and sufficient for the relaxed angle-dependent lapse. For a strictly rotational lapse the intervals (9), divided by $b^2$, must have a common value at every point of each whole leaf. Smoothness, the boundary values and the curvature of that one radial choice remain part of reconstruction.

For fixed $\theta,z$ the recovery of a radial function also has a convex expression independent of divisions by the endpoints in (9). Set $j=(\lambda_0/\lambda)^2$ for any specified positive base lapse $\lambda_0$ and $s_0=\lambda_0 b$. The squared inverse singular-value matrix can be taken as
$$
 \frac j{s_0^2}
 \begin{pmatrix}1\\-\xi/\eta\end{pmatrix}
 \begin{pmatrix}1&-\xi/\eta\end{pmatrix}
 +\begin{pmatrix}0&0\\0&z^2/\eta^2\end{pmatrix}.                \tag{11}
$$
Its eigenvalues must lie in $[1-\varepsilon,1+\varepsilon]$. These are two affine matrix inequalities in the same scalar $j(w)$ at each station. For this now fixed $p=1/z$ the exact Gauss curvature of the recovered rotational metric is
$$
 K=j K_0-\frac{p'j'}{2p\lambda_0^2},
$$
where $K_0$ is computed for $(p,\lambda_0)$. Both Gauss bounds are affine in this recovery step. The combination of (10) and (11) gives a way to test spatial and radial-foliation changes. Failure to recover a common lapse for one solution of (10) excludes only that particular angle and radius.
