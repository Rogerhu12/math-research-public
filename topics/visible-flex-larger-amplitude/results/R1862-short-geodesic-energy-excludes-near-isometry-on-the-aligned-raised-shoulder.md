# R1862. A quantitative obstruction to near isometry on the aligned raised shoulder

## Statement

Keep the actual aligned belt and disk material data of [R1845](R1845-an-initial-mirror-meridian-of-the-raised-saddle-body-is-too-short-for-any-isometric-terminal-image.md) at the initial and terminal times. Put $r=D_0/10$ for the actual initial diameter. Require reach at least $r$ at both times, so $.903<r\le1$ by the hard data. The upper belt plate at $q=\pi/2$ and the upper saddle radius at the same angle must have their given hard material registrations.

Suppose the initial shoulder has the indicated geodesic from the belt point $P$ to the disk point $Q$, of length $L$. Its initial and final tangents continue the plate meridian and the inward disk radius. A positive mirror meridian as in R1845 is such a geodesic. The **terminal** shoulder has no assumed symmetry or star condition. If in every material direction the ratio of terminal to initial lengths lies in
$$
 [1/K,K],\qquad K=1.000003 ,
$$
then necessarily
$$
 L>7.86+1.37r. \tag{1}
$$
In particular this contradicts the R1845 upper bound $7.933r+1.252$. The stronger [R1849](R1849-the-initial-mirror-bound-needs-no-symmetry-of-the-opposite-shoulder.md) bound $L<7.86+1.349r$ excludes even the single positively ordered initial mirror meridian without any opposite-shoulder symmetry. Positive radial ordering enters the initial upper bound only.

One sufficient condition for the ratio hypothesis is relative operator error at most $10^{-6}$ from a common metric at each end. Even component errors at most $10^{-6}$ in a common orthonormal frame give operator error at most $2\cdot10^{-6}$, and $\sqrt{(1+2\cdot10^{-6})/(1-2\cdot10^{-6})}<K$. For measurements in an oblique frame the conversion to a directional bound must be included. The argument needs no bounds on derivatives of the metric error. In particular it does not treat the transported curve as a terminal geodesic.

## Short geodesics and the energy of an arbitrary competitor

On a closed embedded $C^2$ surface of reach at least $r$, the two tangent balls give
$$
 |N(X)\cdot(Y-X)|\le |Y-X|^2/(2r)
$$
for every same-surface pair. If $\gamma$ is a constant-speed geodesic of speed $v$ on a parameter interval of length $l$, its acceleration is normal and $|\gamma''|\le v^2/r$. The latter follows also by taking a second-order limit in the ball inequality.

For any absolutely continuous competitor $Z$ on this surface with the same endpoints and square-integrable velocity, write $w=Z-\gamma$. Integration by parts gives
$$
 \int |Z'|^2-v^2 l
 =\int |w'|^2-2\int\gamma''\cdot w
 \ge \left(1-\frac{v^2l^2}{\pi^2 r^2}\right)\int|w'|^2. \tag{2}
$$
Here the last step uses the Dirichlet inequality for $w$ with zero values at both ends. In particular any geodesic of length below $\pi r$ is minimizing, by applying (2) to constant-speed competitors. No injectivity assumption is used. A length minimizer exists on the compact surface. In local coordinates a constant-speed minimizer satisfies the weak Euler equation for the $C^1$ induced metric. Its momentum first has bounded derivative, whence the velocity is continuous and then the equation gives a $C^2$ geodesic. No higher smoothness is needed.

Take an initial unit-speed geodesic segment of length $l<\pi r$. Its material image $Z$ has speed in $[1/K,K]$. The terminal minimizing geodesic $\gamma$ between its images, parametrized on the original interval, has speed $1/K\le v\le K$. The lower bound follows by pulling any competitor back to the initial surface and using initial minimality. Therefore, for $Kl<\pi r$,
$$
 \int|Z'-\gamma'|^2\le
 \frac{(K^2-K^{-2})l}{1-(Kl/(\pi r))^2}. \tag{3}
$$

## Recover a launch direction from each physical hard interval

Use coordinates running from each endpoint into the shoulder, reversing the entire curve at the disk end. At each start also take an interval of length $h$ going backwards into the actual hard piece. The central flat plate line is a unit-speed straight line. On the disk the radial line in the mirror section is a geodesic with the same arclength coordinate at both times, by the common disk metric. The prescribed intervals lie strictly within those pieces except at their mouths. The initial continuation across each mouth is geodesic because the tangent agrees there and both one-sided accelerations are determined by the same second fundamental form. Both hard continuations are unit speed on the terminal surface.

Use the following two intervals $[-h,b]$. The free portions $[0,b]$ are disjoint since $KL$ is at least the terminal chord, which exceeds 7.86.

| Mouth | $h/r$ | $b/r$ | $l/r$ | Upper bound on $\int|Z'-\gamma'|^2/r$ |
|---|---|---|---|---|
| Belt | .035 | 2 | 2.035 | .000044 |
| Disk | .025 | 1.5 | 1.525 | .000025 |

These strict estimates follow from (3) using $\pi>3.1415$ and $K^2-K^{-2}<.000012$. Denote the unscaled energy bound by $e$. Let $U$ be the unit tangent of the hard image at zero and $T=\gamma'/v$. The hard image's curvature is bounded by $c/r$, with $c=0$ on the belt and $c=1$ sufficient on the disk. On the entire hard interval,
$$
 |Z'-vT|^2=(v-1)^2+v|Z'-T|^2 .
$$
Average the triangle inequality comparing $T(0)$ with $T(s)$, $Z'(s)$ and $Z'(0)$ for $-h\le s\le0$. Since $|T'|\le v/r$,
$$
 |T(0)-U|\le (K+c)\frac{h}{2r}+\sqrt{Ke/h}.
$$
The resulting angular errors are below $.054$ and $.058$ radians respectively, using $|T-U|=2\sin(\angle(T,U)/2)$. The displacement of $\gamma(0)$ from $Z(0)$ is at most $\sqrt{he}$ by integrating from $-h$, where they coincide. They coincide also at $b$. This last observation avoids paying an estimate for the derivative error over the entire free segment.

## The two projected displacements

The terminal points are $(4.31,0,-M)$ and $(I,0,6.21)$ with $.99999998<M<1.00000002$ and
$$
 I=\int_0^{6/5}\sqrt{1-(25/324)s^2}\,ds .
$$
Using $\sqrt{1-u}\le1-u/2$ gives $I\le1.2-1/45$. Consequently the chord length $D>\sqrt{3.1322^2+7.2099^2}>7.86$. Put $d$ along the chord, from belt to disk. The hard launch angles to $d$ at the belt and to $-d$ at the reversed disk end satisfy
$$
 \beta_0=\pi/2+\arctan\frac{4.31-I}{6.21+M},\qquad
 \beta_0+\beta_1=\pi+\arctan(\sqrt2/5).
$$
Indeed the belt tangent is $+e_x$ and the inward terminal disk tangent has the direction $(-2\sqrt2/3,0,-4/15)$. The ratio in the first arctangent is between .43 and .442, using also $I\ge(6/5)(2\sqrt2/3)$. With $x-x^3/3\le\arctan x\le x$ and $3.14159<\pi<3.142$ these give
$$
 1.97<\beta_0<2.014,\qquad
 3.416<\beta_0+\beta_1<3.425,\qquad
 1.402<\beta_1<1.455 .
$$
Set $\theta_0=\beta_0-.054$ and $\theta_1=\beta_1-.058$. Both are positive, and $r\theta_i<b_i/K$ at their respective ends. Also
$\sin\theta_0<.943$ and $\sin\theta_1<.987$.
For instance use $\theta_0>1.916$ and $\theta_1<1.397$ on opposite sides of $\pi/2$, then $\cos x\le1-x^2/2+x^4/24$ at their nearest angular offsets from $\pi/2$.

On the free portion of each comparison geodesic the tangent angle from the corresponding directed chord is at least $\max(0,\theta_i-sv/r)$ at parameter $s$. Thus its directed chord projection is at most
$$
 vb_i-r(\theta_i-\sin\theta_i).
$$
The actual free portion has projection at most this amount plus $\sqrt{h_i e_i}$. Use the elementary length bound $K(L-b_0-b_1)$ on the remaining portion, with no hypothesis on its curvature. Adding the projections from the two ends in their respective directions yields
$$
 \begin{aligned}
 KL-D
 &\ge r\sum_{i=0}^1(\theta_i-\sin\theta_i)
       -\sum_{i=0}^1\sqrt{h_i e_i}\\
 &> r(3.416-.112-.943-.987-.0021)
   =1.3719r .
 \end{aligned}
$$
Here $\sqrt{.035\cdot.000044}+\sqrt{.025\cdot.000025}<.0021$. Since $.903<r\le1$, division by $K$ proves (1). Finally $7.86+1.37r-(7.933r+1.252)=6.608-6.563r>0$.

This obstruction is specific to the registered initial geodesic and its available length. In particular, changing the initial hard incidence, or using a genuinely different nonsymmetric initial surface without this short geodesic, requires new estimates. No finite numerical optimization or artifact replay is used in this argument.
