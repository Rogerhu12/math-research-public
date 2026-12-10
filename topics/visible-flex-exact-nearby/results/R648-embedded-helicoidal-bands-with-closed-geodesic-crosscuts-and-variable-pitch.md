# Embedded helicoidal bands with closed geodesic crosscuts and variable pitch

**R648.** There is one smooth metric on a compact annulus and a smooth interval of pairwise noncongruent isometric embeddings into three-space, including noncongruence under reflections. Each crosscut transverse to the screw motion is an embedded closed geodesic. Its closure in space holds for the whole interval, although the geometric pitch of the screw changes. Both longitudinal ends are still free. We give the construction directly.

## Screw parameters at fixed metric

Write the fixed metric as $ds^2+G(s)dv^2$, where $s$ is periodic of length $4\pi$ and $v$ lies in a short interval. Seek
$$
 X_b(s,v)=\big(R_b(s)\cos(\phi_b(s)+a_b v),
 R_b(s)\sin(\phi_b(s)+a_b v),Z_b(s)+bv\big)
$$
with $b>0$. The $(vv),(sv),(ss)$ identities in succession reduce to
$$
 R_b=\frac{\sqrt{G-b^2}}{a_b},\qquad
 \phi_b'=-\frac{a_bb Z_b'}{G-b^2},\qquad
 (Z_b')^2=U_b(s):=\frac{G-b^2}{G}-\frac{(G')^2}{4a_b^2G}.       \tag{1}
$$
These are exact: the squared meridian speed before eliminating $\phi_b'$ is $(R_b')^2+R_b^2(\phi_b')^2+(Z_b')^2$. A necessary condition for the periodic function $Z_b$ to turn at all while $G>b^2$ is
$$
 a_b=\max_s \frac{|G'(s)|}{2\sqrt{G(s)-b^2}},
$$
where we take the positive branch. This value will also be sufficient for our chosen $G$.

## One profile for all pitches

Choose $A\in(2,5/2)$ for which $\int_0^{2\pi}\cos(A\sin(s/2))\,ds=0$. For completeness, the integral divided by $2\pi$ is $\sum_{j\ge0}(-A^2/4)^j/(j!)^2$, by the cosine series and elementary even sine moments. At $A=2$ the terms through $j=3$ give a positive lower bound. At $A=5/2$ the terms through $j=4$ give a negative upper bound by alternating tails. Set
$$
 r(s)=10+\int_0^s\cos(A\sin(t/2))\,dt,\qquad G(s)=r(s)^2.
$$
The positive $r$ and $G$ have period $2\pi$. At $b=0$, $a_0=1$. The function $|r'|$ on this period has its sole global maximum $1$ at $s=0$ modulo $2\pi$, since $0<A<\pi$; it is smooth with negative second derivative there. Hence for sufficiently small $|b|$ the maximum in (1) is unique modulo $2\pi$, nondegenerate, and attained at $s_b$ close to zero. Indeed the function is smooth and has a unique critical point in a fixed small neighborhood there by strict concavity and the implicit function theorem; compactness gives a uniform strict gap outside the neighborhood. The functions $s_b,a_b$ are smooth and even in $b$, and $a_b=1+O(b^2)$. Representatives of $s_b$ near zero are fixed.

Consequently $U_b$ is positive off $s_b$ modulo $2\pi$ and has a quadratic zero with positive leading coefficient there. Choose $Z_b'$ equal to $+\sqrt{U_b}$ on $(s_b,s_b+2\pi)$ and extend by $Z_b'(s+2\pi)=-Z_b'(s)$. This is jointly smooth, since near each quadratic zero $U_b=(s-s_b-2j\pi)^2 u_b(s)$ with a smooth strictly positive factor, and the chosen branches change sign. Set $Z_b(s_b)=\phi_b(s_b)=0$ and integrate (1). The two derivatives are both antiperiodic over $2\pi$, so $Z_b$ and $\phi_b$ close as real functions over $4\pi$. The material circle is thus genuinely closed; no screw displacement has been suppressed. Formula (1) proves all three metric identities on the whole band. The intrinsic metric has $\Gamma^v_{ss}=\Gamma^s_{ss}=0$, so its $v$-constant circles parametrized by $s$ are geodesics.

## Separation of the two spatial halves

Let $D_b=Z_b(s_b+2\pi)>0$. On the rising first half use its height $z\in[0,D_b]$ and denote the corresponding radius and angle by $P_b(z)$ and $\Phi_b(z)$. Although this inverse coordinate is singular at the endpoints, it is continuous there. We claim that after reducing the $b$ interval,
$$
          P_b(z)>P_b(D_b-z),\qquad 0<z<D_b/2 .                \tag{2}
$$
At zero, $Z_0'(s)=\sin(A\sin(s/2))>0$ on the open first half. It is symmetric about $s=\pi$ and $r(2\pi-s)=20-r(s)$. On $(0,\pi)$ the function $r'$ strictly decreases from $1$ to $\cos A<0$, and $\int_0^\pi r'=0$ by symmetry. Thus $r(s)>10$ there. This proves (2) at zero. At $z=D_0/2$, the derivative of $P_0(z)-P_0(D_0-z)$ is $2\cos A/\sin A<0$. It stays negative on a common neighborhood of the moving midpoint by smooth inversion on the interior. Near $z=0$ write $s=s_b+t$ and, on the opposite end of the first half, $s=s_b+2\pi-t'$. The quantities $z$ and the height deficit from $D_b$ there are positive quadratic functions of $t,t'$ to leading order, with coefficients uniformly bounded above and below away from zero. The derivative $R_b'(s_b)$ stays positive near its value $1$ at zero. Periodicity therefore gives $P_b(z)>R_b(s_b)>P_b(D_b-z)$ uniformly near this endpoint. On the remaining compact subset of $0<z/D_b<1/2$ strictness persists by continuity. This proves the claim.

At the same height $z$, the decreasing second half has radius $P_b(D_b-z)$ and azimuth $\Phi_b(D_b)-\Phi_b(D_b-z)$, by antiperiodicity. The first azimuth minus the second is
$$
 -a_b b\int_0^z \left[
 \frac{1}{G(s(t))-b^2}-\frac{1}{G(s(D_b-t))-b^2}
 \right]\,dt,                                                  \tag{3}
$$
where $s(t)$ is the first-half inverse of the height. By (1) the denominators equal $a_b^2 P_b^2$ at the corresponding heights. Thus (2) gives one strict sign to (3) on $0<z\le D_b/2$ when $b>0$; the angle difference at $D_b-z$ equals the one at $z$. Its absolute value stays uniformly below $\pi$ when $b$ is sufficiently small, since $D_b,a_b$ are bounded and $G-b^2$ is bounded below. There are no double points between the interiors of the two halves. Each half is embedded by strict height monotonicity. Its endpoint identifications are just the two required smooth joins of the material circle. In particular the would-be crossing at the middle height of the zero-pitch profile is separated at every positive pitch in this interval.

Freeze a compact nontrivial $b$ interval inside this positive range. The closed curve $X_b(s,0)$ is uniformly an immersion and $X_{b,v}$ is transverse to it by the positive definite metric. Each such embedded curve has an embedded two-sided strip of positive width. A common width follows by compactness: near any parameter the local immersion neighborhoods and the separation of images away from the material diagonal persist on a smaller fixed strip. A finite cover of the compact parameter interval gives the claimed family of embedded annuli.

## Distinguishing their images

The intrinsic Gauss curvature is $K(s)=-r''(s)/r(s)$, a nonconstant smooth periodic function taking both signs. Nonconstancy also follows since a positive nonconstant periodic $r$ cannot solve $r''+K_0r=0$ for any constant $K_0$. At an interior point where $K'\ne0$ the actual Gauss-curvature level curve is a segment of the circular helix $v\mapsto X_b(s,v)$. A regular circular helix of radius $P$ and signed rise $p$ per radian has curvature $P/(P^2+p^2)$ and torsion $p/(P^2+p^2)$. The absolute value of the ratio of its torsion to the sum of squared curvature and squared torsion is therefore $|p|$. Here that invariant is $b/a_b$, independent of the particular level. An ambient congruence would carry a regular Gauss-curvature level to another and would preserve this absolute invariant even for a reflection. Since $(b/a_b)'=1+O(b^2)>0$ after shrinking the positive interval, no two distinct members have congruent images.

The screw evolution does not identify the two ends of the short band. A closed surface with a pointwise stationary open set and the required diameter-normalized movement and reach remains to be constructed.
