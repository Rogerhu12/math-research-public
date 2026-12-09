# A compact flat torus in the round three-sphere cannot give a flexible Euclidean torus by stereographic projection

Let $X_t:T^2\to\mathbb R^3$ be a continuous family in the spatial $C^2$ topology, with a single **exact** induced Euclidean metric $g$. Suppose that for each $t$ there exist $c_t\in\mathbb R^3$ and $s_t>0$ for which
$$g_t^f=(s_t^2+|X_t-c_t|^2)^{-2}g$$
is intrinsically flat. Then every $X_t$ is Euclidean-congruent to $X_0$ with the original material registration. The same conclusion holds if each $g_t^f$ is a spatially constant multiple of one fixed spherical pullback metric, of arbitrary intrinsic curvature. Consequently a Euclidean isometric movie cannot be obtained even from a nonflat round-$S^3$ isometric torus movie by freely choosing projection poles, spherical radii, and Euclidean similarities at every time. Intrinsically flat spherical tori need only be flat individually. The formula is the stereographic conformal factor up to a spatial constant. No rate or bound for C⁰ errors in $g$ follows here.

For the special Hopf-fibered class, the [earlier two-class theorem](R939-a-fixed-marked-torus-metric-has-at-most-two-euclidean-classes-of-mobius-images-of-spherical-hopf-tori.md) also controls disconnected endpoint choices. The argument here handles general immersed flat tori and simultaneous nonflat spherical and Euclidean common metrics without a fiber direction; it only classifies continuous families.

### A scalar can take only finitely many values

Put $u_t=|X_t-c_t|^2/2$. Two conformally equivalent flat metrics on a compact surface differ by a constant factor: the logarithm of the conformal factor is weakly harmonic, hence constant by integration against itself. In the second case spatial proportionality is an assumption. In either case there are $a_t>0,b_t\in\mathbb R$ with $u_t=a_tu_0+b_t$ and $2b_t=a_ts_0^2-s_t^2$.

The parameters are continuous even if no regularity of their initial choice is imposed. The five functions $1,X_t^1,X_t^2,X_t^3,|X_t|^2$ are linearly independent. A nontrivial relation would place the immersed compact torus in a plane or a round two-sphere. A proper immersion of equal dimensions would be a covering of its open and closed image, impossible in both cases. Since $a_t>0$, replacing the last function by $s_0^2+2u_0$ preserves independence. Select five fixed evaluations with invertible matrix at the time in question. In a time neighborhood the same five evaluations uniquely solve
$$|X_t|^2=2c_t\cdot X_t-(|c_t|^2+s_t^2)+a_t(s_0^2+2u_0).$$
Their coefficients vary continuously, as do $c_t,a_t,b_t$.

Choose the unit normal $N_t$ from the material orientation and let $p_t=(X_t-c_t)\cdot N_t$. Then
$$\nabla^2u_t=g+p_t\,\mathrm{II}_t,\qquad
p_t^2=2u_t-|du_t|_g^2,\qquad
\det_g(\nabla^2u_t-g)=Kp_t^2.$$
The common $C^1$ metric has a common continuous curvature function $K$. One way to justify this at spatial $C^2$ is to use oriented orthonormal material frames: the distributional exterior derivative of their metric connection form agrees with the continuous Gauss curvature times area, by local $C^2$ approximation. This also gives the weak conformal-flat identity above.

At a farthest point from $c_0$, the positive radius has vanishing gradient, $p_0\ne0$, and $p_0\mathrm{II}_0\preceq-g$, so $K>0$. Gauss–Bonnet on the torus supplies a point $q$ with $K(q)=0$. At this one fixed material
$$\det_g(a_t\nabla^2u_0(q)-g)=0.$$
Its constant term is $1$, so the real variable $a_t$ lies in a fixed set of at most two values. Continuity and $a_0=1$ give $a_t=1$ throughout. At the farthest point the same determinant identity, now with $K>0$, gives $p_t^2=p_0^2$. The gradient identity gives $2b_t=0$. Hence a single function $u$ describes the squared distances at every material and phase.

### Recovering the transverse second fundamental form on the support-zero region

The square $p_t^2=2u-|du|_g^2$ is fixed. Wherever it is positive, orientation and time continuity keep its sign fixed, and $\mathrm{II}_t=(\nabla^2u-g)/p_t$ is fixed. This equality extends to the closure of that set.

In an open part of the remaining zero set with $r=\sqrt{2u}>0$, the intrinsic vector $\xi=\operatorname{grad}_g r$ has length one. In each world $dX_t(\xi)=(X_t-c_t)/r$. The identity $d[(X_t-c_t)\cdot N_t]=0$ gives $S_t\xi=0$. Along an outward integral curve, $r$ increases at speed one, $N_t$ is constant, and $X_t-c_t$ scales by the ratio $r/r_0$. Every maximal outward segment in this open set reaches its boundary at finite length: $r$ is bounded on the compact torus and a finite unit-speed segment has a limit. Its limiting radius is positive. If that limit were interior, the $C^1$ field $\xi$ would extend the segment.

For an intrinsic level tangent $v\perp\xi$, transport it by the differential of this same outward flow along any compact subsegment. Differentiation of the radial scaling at a common starting level shows that $dX_t(v)$ scales by $r/r_0$. Differentiation of normal constancy shows that $dN_t(v)$ is transported without change. Thus $r$ times the transverse principal curvature is constant along the ray. The boundary value is already fixed by continuity from the nonzero support set, so $S_t$ is fixed also on the interior. The points $r=0$ are isolated locally by immersion and follow by continuity. All spatial derivatives used here exist for $C^2$ immersions; no derivative in $t$ is required.

On the universal cover, identical first and second fundamental forms determine the immersion up to one Euclidean rigid motion by the frame equations. This identity descends to the same registered torus. In particular link rotations, nontrivial changes of the flat immersion in $S^3$, and changes of stereographic normalization cannot supply a nonrigid exact Euclidean movie while this flatness condition holds.