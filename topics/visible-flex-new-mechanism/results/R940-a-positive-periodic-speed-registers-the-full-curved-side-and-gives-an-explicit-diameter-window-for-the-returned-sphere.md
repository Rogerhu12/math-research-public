# Angular registration and the diameter interval of a centrally symmetric carrier

Let $F(s,t)$ denote the nominal broad side with material circumference $P$ and $0\le t\le1$. The actual eighteenth world map is obtained by applying the seven archived Fourier fields, the eight orbit fields in the recovered parent, and the four subsequent orbit fields. The change of angular coordinate below depends on the nominal side only. It can therefore be held fixed when differentiating the actual world surface.

Let $s_j=Pj/2048$ and $h_j(t)=|F_s(s_j,t)|$. Let $b_j$ be the equally spaced, periodic cardinal cubic B-splines centered at $s_j$ and scaled to sum to one. Define
$$
 w(s,t)=1-\omega(t)+\omega(t)\sum_j b_j(s)h_j(t).
$$
Here $\omega(t)=10z^3-15z^4+6z^5$ for $z=\min(t/.17,1)$. At each $t$ where all the sampled speeds are positive, $w>0$ by the partition of unity. The definition is a single periodic function in $s$. At the original knots its value and first derivative are exactly the three-point cubic B-spline value and two-point centered derivative used by the native source. Thus its integral on each subinterval is a quartic polynomial. The displacement and first two transverse derivatives of the registration vanish at $t=0$. This gives the original angular coordinate at that seam.

With $I(s,t)=\int_0^s w(y,t)\,dy$ and $C(t)=I(P,t)$ set $u=2\pi I/C$. The inverse obeys
$$
 s_u=C/(2\pi w),\qquad
 s_t=\big[(u/2\pi)C_t-I_t\big]/w .
$$
The derivative of the sampled speed is $h'_j=F_s\cdot F_{st}/|F_s|$. The two actual material tangent vectors in the new chart are $X_s s_u$ and $X_t+X_s s_t$. Both use the same signed physical surface derivative. On the side/polar boundary the polar radius and angle and their derivatives are evaluated at this inverse label. Near the pole the angle returns smoothly to the regular polar coordinate. The material charts are used piecewise along their common curves. Inter-element coordinates need not extend smoothly across every edge to define the conforming weak first-derivative problem.

For a centrally symmetric closed surface the true diameter is $2\sup|X|$. Write $k(x)=\max_i|\kappa_i(x)|$. For the constant positive matrix $A$ and support margin $b>0$, the focal and support inequalities at an oriented regular point give the following interval for a diameter epigraph $d$ and radius $r=d/10$:
$$
 2|X|\le d,\qquad d\le 10/k,\qquad
 d\le 10\frac{N\cdot AX-b}{N\cdot AN}.
$$
At $k=0$ the focal upper bound is infinite. The physical radius is set by the actual initial diameter. The use of an epigraph $d$ also allows a larger certified radius. The first two all-point inequalities are necessary for this global choice of $d$. The third is specific to the constant-matrix normal-tube proof. A finite set determines a necessary subproblem for that proof. A strictly overlapping finite interval does not certify the unsampled surface. A strictly separated diameter lower bound and focal upper bound at independently enclosed true points would exclude that fixed world map.

The registered eighteenth computation retains the limiting world two-jets and material feet independently on the old mesh, the shifted mesh, the raw curved coordinates and the new chart, including the separate four-point quadrature. A subsequent physical trial uses one world displacement on every point. The two curved Green objective derivatives contract their world stresses against this displacement derivative; the two earlier triangular objectives use their original physical vertex loads. The four costs are repriced on a changed physical surface. Their finite test spaces, and the continuous common-metric existence problem, remain distinct.
