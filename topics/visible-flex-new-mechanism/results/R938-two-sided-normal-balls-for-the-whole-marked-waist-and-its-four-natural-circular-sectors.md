# Two-sided normal balls for the complete marked waist and its four natural circular sectors

**状态：已证明。半径 .31 的结论覆盖指定真实腰与四扇的所有有序点对；完整闭面新增点对仍需处理。**

Let $P$ and $Q$ be points of the physical surface, and $\nu(P)$ a choice of its unit normal. The condition for both open balls of radius $r$ tangent at $P$ to miss $Q$ is
$$
  |Q-P|^2\ge 2r\,|\nu(P)\cdot(Q-P)|.                                      \tag{1}
$$
We establish (1) with $r=.31$ for every ordered pair from the entire true wide-waist cylinder and all four genuine upper and lower high sectors propagated to the flat cut. We also show how to reduce (1) on a complete regular ruled cone annulus to a near-pair curvature bound and scalar quadratic minima for distant generator pairs. Both results concern pairs of surface points. A completion requires (1) with points on the rest of its surface as well.

## A short path with controlled turning

Let a unit-speed $C^{1,1}$ space curve have length $l$ and curvature bounded almost everywhere by $k>0$. Suppose $kl\le\pi/2$. Its endpoint separation has norm at least $2\sin(kl/2)/k$. Indeed project its velocity onto its midpoint tangent. The spherical angular distance between these tangents is at most $k|s-l/2|$, so integrating the projection gives the bound. For every unit vector $n$ perpendicular to the initial tangent,
$$
 |n\cdot(\gamma(l)-\gamma(0))|\le\int_0^l\sin(ks)\,ds
 =(1-\cos(kl))/k .
$$
Here $ks\le\pi/2$ allows the use of the sine bound on the perpendicular component. Squaring the first bound and using $2\sin^2(kl/2)=1-\cos(kl)$ gives (1) with $r=1/k$. For $k=0$ the curve is a segment and the perpendicular component vanishes.

## The actual waist with its propagated sectors

Use the wide waist with $R=.31$, $k=1/R$, low curvature $.21$ and mollifier half-width $.15$. Let $K$ be its closed planar convex domain. Its true smooth boundary has arclength $2\pi$ and curvature between $.21$ and $1/R$. Its outward normal is denoted $n$. The entire cylinder is $\partial K\times[-.01,.01]$. Include on both sides the marked sectors $|u|<.18$ and $|u-\pi|<.18$ of the actual circular solutions up to the cut $B$. Equality of these circular solutions with the natural incoming branch on the sectors and the precise metric are established in [the cutoff and high-sector theorem](R938-two-genuine-high-circular-sectors-and-one-smooth-periodic-annulus-through-the-actual-wide-waist-cutoff.md). This construction of the two separate sector solutions also works directly, whether the natural evolution is regular elsewhere or not.

Write $p(0)=1$, $v=p'$, $v(0)=0$. The true controls on $[0,B]$ give $B<.31$, $1\le p<1.027$, $0\le v<.17$, and
$$
 0\le p''\le M=.77.                                                       \tag{2}
$$
For the last upper bound use the actual velocity law for the pre-cut piece. In the notation of the cited theorem it is $.21[(1-g)A_0+g\sin A_0]$. The data give $T>.33$, $\mathrm{peak}<.98$, $\mathrm{unit}\ge.82$ and $0\le\mathrm{law}\le1$. The gate is nondecreasing and $A_0\ge0$, so its contribution $g'(\sin A_0-A_0)$ is nonpositive and the other term is at most $.21(.98)/(.82\cdot.33)<.77$. On the shutdown piece $p''$ is its entrance acceleration multiplied by a factor in $[0,1]$. The nonnegativity in (2) was checked including the gate in the cited theorem.

Set $w=\sqrt{1-R^2v^2}>.998$, $d=R(p-1)$, $z=.01+\int_0^t w$. If $x_i$ and $n_i$ are a waist point and its planar outward normal on a high arc, its true upper-sector point is $(x_i+d n_i,z)$. Its outward unit normal is $(w n_i,-Rv)$. Reflection gives the lower sector. The velocity is unit, so the radial material variable is length. From (2),
$$
 0\le d\le RM t^2/2,\quad 0\le v\le Mt,\quad
 v^2=2\int_0^t v\,p''\le 2M(p-1),\quad z-.01\ge.998t.                \tag{3}
$$

The planar waist rolls an inside disk of radius $R$ at each point. For completeness let $h(\vartheta)$ be its support function in the unit outward normal direction. The radius $h+h''\ge R$ implies that $h-R$ is the support function of a possibly nonsmooth convex set: the parametrized support point $x-Rn$ has differential $(h+h''-R)n^\perp d\vartheta$ and supports in direction $n(\vartheta)$ (integrate its projection up to any other angle along the shorter angle). Consequently $K=(K\mathbin{\ominus}\overline B_R)+\overline B_R$, and the inside tangent disk lies in $K$. The outward tangent ball misses $K$ by the support line. These facts establish (1) for two cylinder points even at different heights.

**Pairs on sectors about one center.** Combine the upper and lower meridians and the intervening straight cylinder meridian into a single $C^2$ plane curve $(r(s),z(s))$. Its radial distance from the high circle center is $r=Rp$ on each shoulder and $R$ on the cylinder. Its meridian curvature is at most $RM/.998<.24$ and its total length is $2B+.02<.64$. The short-path argument proves the meridional version of (1) with radius $1/.24$, hence with $R$. For longitudes separated by azimuth $\psi$ about this same center, the spatial squared chord equals the squared meridian chord plus $2r_i r_j(1-\cos\psi)$. Its scalar product with the initial normal changes, in absolute value, by at most $|z'_i| r_j(1-\cos\psi)$. Since $r_i\ge R|z'_i|$, the meridian inequality implies (1) for every pair of these sectors.

**A waist point and a shoulder point.** First center the two tangent balls at a waist point $(x_P,z_P)$. Its inward planar center $x_P-Rn_P$ has distance at least $R$ from the exterior of $K$, while the shoulder projection $x_i+dn_i$ is outside or on $K$. Its outward center has distance $R$ from $K$, hence distance at least $R-d$ from the parallel body $K+\overline B_d$ containing the shoulder projection. By (3), $(z-|z_P|)^2\ge(.998t)^2\ge2Rd$, so the vertical gap gives distance at least $R$ from either center.

For the reverse order take the balls based at the upper shoulder point. The outward center projects to $x_i+(d+Rw)n_i$. Here $d+Rw\ge R$, since $1-w=R^2v^2/(1+w)\le 2R^2M(p-1)/(1+w)\le p-1$. Thus its horizontal distance to any waist point is at least $R$. The inward center projects to $x_i-(Rw-d)n_i$. We have $0<Rw-d\le R$. The inside rolling disk shows that this center has distance at least $Rw-d$ from the planar waist boundary. Its height is $z+R^2v$, so its squared distance to every actual cylinder point is at least $(Rw-d)^2+(.998t)^2\ge R^2$, because
$$
 R^2-(Rw-d)^2\le R^4v^2+2Rd
 \le (R^4M^2+R^2M)t^2<.09t^2.
$$
The lower side follows by the actual reflection. This checks both orders and all signs.

**Opposite centers.** In the first quadrant of the waist the curvature is nonincreasing: convolution of the symmetric step with the symmetric mollifier decreases across the unique high-to-low transition, and is constant elsewhere. Its turning angle $\alpha(u)$ is concave with endpoints $0,\pi/2$ on $[0,\pi/2]$. Hence the high horizontal semi-axis $a=\int_0^{\pi/2}\sin\alpha(u)\,du\ge1$. The positive high center has $x$ coordinate $a-R$ and its sector lies at
$x=a-R+Rp\cos(ku)\ge1-R+R\cos(.18/R)>.94$. The half-turn gives $x<-.94$ for the other center. Their separation exceeds $2R$, which implies (1). This proves the claimed two-sided radius for the entire specified set of ordered points. Its best possible radius is $R$, already realized as a limiting tangent quotient on an open high arc of the initial cylinder.

## A complete test on a regular ruled annulus

Assume a regular $C^2$ isometric immersion with $p=p_0+vs$, $p_0,v>0$, $0\le s\le W$, $y$ periodic modulo $2\pi$, metric $ds^2+p^2dy^2$. Suppose its two principal curvature magnitudes are everywhere bounded by $k$. The following near-pair test also works without the ruled representation. Join the two material points by an actual path of length at most $l_0$ and retain its relative homotopy class. Put $R_0=p_0/v$, $k_*=\sqrt{k^2+1/R_0^2}$. If $k_*l_0\le\pi/2$, then this ordered pair satisfies (1) with radius $1/k_*$.

To verify the path assertion, lift the given annulus path to its angular cover and develop by $\rho=p/v,\ \varphi=vy$. The endpoints have unwrapped angular difference at most $l_0/R_0\le\pi/2$, since every element of length is at least $R_0|d\varphi|$. For this lift a shortest path exists and is the straight chord if the chord misses the inner open disk; otherwise it consists of its two tangents from the endpoints to the inner circle and the intervening near-side circle arc, with any zero pieces removed. Indeed a minimizing path outside the disk exists by properness (restrict to length at most that of the given path). It is straight off its contact set by local replacement, and cannot have a straight excursion between two distinct contact points since the chord crosses the open disk. Its intervening boundary trace is a monotone circle arc, since a backtrack shortens. A non-tangent junction shortens by moving its contact along the arc, or, at an isolated contact, by a chord on the exterior side. The two tangent choices are fixed by the sign of the prescribed unwrapped angular displacement. The segments and boundary arc all lie within the outer radius since the outer closed disk is convex. They have the same unwrapped endpoint angles (the near-side route runs monotonically in angle between them), and therefore lift to the required material homotopy class. This path has length at most $l_0$, is $C^{1,1}$, and has intrinsic geodesic curvature at most $1/R_0$. Its developed spatial image has curvature at most $k_*$ by the orthogonality of geodesic and normal curvature. Apply the short-path bound. For coincident developed endpoints in this short class, the material points coincide.

In a straight-generator representation write $Y(x,\lambda)=C(x)+\lambda d(x)$ with $|d|=1$, $0\le\lambda\le H(x)$, $|C_x|=p_0$, fixed unit surface normal $N(x)$ along each ruling, and a unit tangent $b(x)$ orthogonal to $d(x)$. The parameter $x$ is the registered angular label at $s=0$. A trial path for two points goes down the first ruling, follows the shorter initial latitude arc, and goes up the second ruling. Its length is at most
$$
 l_0=H(x_1)+H(x_2)+p_0\,\operatorname{dist}_{S^1}(x_1,x_2).
$$
This gives a uniform near-pair cover using true material paths and the corresponding shortest lifts.

For a remaining ordered pair of generator labels $i,j$ and $\mu\in[0,H_j]$ set $P=C_j-C_i+\mu d_j$. Put $a=N_i\cdot P,\ b=b_i\cdot P,\ c=d_i\cdot P$. For a proposed radius $r$ the following is necessary and sufficient for (1) for all points on these two generators with the normal based at $i$:
$$
 a^2+b^2+\operatorname{dist}(c,[0,H_i])^2\ \pm 2ra\ge0
 \quad \text{throughout }0\le\mu\le H_j. 
$$
Indeed the normal chord component is $a$ and minimization of $(c-\lambda)^2$ eliminates the whole first generator. The three components depend affinely on $\mu$. Split the second interval at the preimages of $c=0,H_i$; a constant $c$ requires no split. On each resulting subinterval both sign polynomials are convex quadratics. Test their endpoints and any interior stationary point of a strictly quadratic piece. Thus a global directed calculation may subdivide only the two angular labels and rigorously evaluate these scalar tests; when a stationary point meets an endpoint the encompassing polynomial minimum also works. Both orders are needed. If all pairs of a connected embedded closed surface satisfy (1), the usual tangent-ball characterization gives its reach bound. Establishing (1) only within an annulus still requires testing the additional pairs introduced by a completion.