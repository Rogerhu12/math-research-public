# A convex set of whole-sphere shapes with certified reach, fixed waist and free angular cap deformations

**Status: proved sufficient geometric conditions; the intrinsic circle equation remains open.**

A single pair of differential inequalities on the horizontal sections guarantees a global two-sided tube. The horizontal section is a spatial coordinate. The intrinsic circle sought on the sphere may send its points to different physical heights. This distinction permits the negative-curvature shoulder and both polar regions to change together. The area and harmonic coordinate of each proposed physical shape come from the same support. The remaining existence question is whether any feasible shape has angularly constant density in its normalized spherical chart.

## A global tube from sectional supports

Let $z_-<z_+$ and $0<2r<z_+-z_-$. Put $n=(\cos\theta,\sin\theta)$ and $t=n'$. At each $z_-<z<z_+$ prescribe a $2\pi$-periodic support $h(\theta,z)$ with $a=h+h_{\theta\theta}>0$. The physical map is
$$
 X=(h n+h_\theta t,z),\qquad q=(1+h_z^2)^{1/2}.
$$
Assume adequate interior differentiability for the displayed derivatives, for example $C^3$ support. At each end the closed sections shrink uniformly to a single point, and the resulting surface has a regular $C^2$ polar chart with outward normal $-e_z$ below and $+e_z$ above. In particular its normals tend uniformly to those two vectors. Prescribing these physical end charts matters. Positivity of a sectional matrix alone gives no polar regularity. Each original intermediate section is the strictly convex embedded support curve, and different heights are disjoint. With the two regular poles this already gives an embedded sphere.

A sufficient pointwise condition, at every nonpolar $(\theta,z)$, is
$$
 |h_{zz}|\le q^3/r,\qquad
 B_r(q)=\begin{pmatrix}
 a-r/q & h_{\theta z}\\[2pt] h_{\theta z} & q^3/r+h_{zz}
 \end{pmatrix}\succeq0.                                                \tag{1}
$$
Then $\operatorname{reach}(X)\ge r$, including interactions between the upper and lower hemispheres, far-apart angles and the two poles.

Indeed $X_\theta=(a t,0)$ and $X_z=(h_z n+h_{\theta z}t,1)$ give outward $N=(n,-h_z)/q$. A signed offset $X+dN$ has height
$$
 Z=z-dh_z/q,\qquad Z_z=1-dh_{zz}/q^3>0 \quad (|d|<r).
$$
For each fixed $\theta$ its exact open height range is $(z_- -d,z_+ +d)$ by the two polar normal limits. Hence $z=z(\theta,Z,d)$ exists uniquely. In the horizontal frame its section has components $(H,h_\theta)$, where $H=h+d/q$ and all quantities on the right are evaluated at this unique $z$. Differentiation at fixed $Z$ gives
$$
 z_\theta={d h_{z\theta}\over q^3-d h_{zz}},\quad
 H_\theta=h_\theta,\quad H+H_{\theta\theta}
   =a+d/q+{d h_{\theta z}^{\,2}\over q^3-d h_{zz}},\quad
 (\partial_d H)_{\theta,Z}=q.                                         \tag{2}
$$
For the first angular derivative, the terms left after $h_\theta$ are $h_z[z_\theta-d(h_{z\theta}+h_{zz}z_\theta)/q^3]=0$. For the last identity, $z_d=(h_z/q)/(1-d h_{zz}/q^3)$, so $H_d=1/q+h_z(1-dh_{zz}/q^3)z_d=q$.

For $d\ge0$ the angular radius in (2) is positive. For $d=-b$ with $0<b<r$, the matrix $B_b(q)$ is the sum of $B_r(q)$ and the positive diagonal matrix with entries $(r-b)/q$ and $q^3(1/b-1/r)$. Its Schur complement is precisely the radius in (2). Consequently, at fixed $Z,d$, the offset section is a genuine strictly convex support curve with support $H$. Its projection in any direction $n(\theta_0)$ has its unique maximum at $\theta_0$, as follows by differentiating the projection and using positive radius and one turn. In particular the section is embedded and the support describes its convex interior.

If $d_1<d_2$, every interior height available to both is also available to all intermediate offsets. By (2), $H(d_2)-H(d_1)\ge d_2-d_1$ in every horizontal direction at that height. Thus the entire inner section lies strictly in the outer convex section. At a polar endpoint height of the inner offset, the same inequality follows by taking the adjacent interior height limit. The inner section shrinks there to the offset pole, since the original positions and normals converge uniformly to their polar values. The outer offset is at an interior height there. No two points of distinct signed offsets therefore meet. At a fixed $d$, uniqueness on every intermediate convex section and the two distinct polar heights imply unique foot labels as well. Any nearest point on a compact regular closed surface is met by its signed normal, so both uniqueness and the claimed reach hold throughout the open $r$-neighborhood. This argument proves global normal injectivity directly and includes the case of a semidefinite matrix at the excluded distance $r$.

## Convex constraints on the free shape

Choose fixed height-dependent or angle-dependent slope bounds $m_-\le h_z\le m_+$, and set $Q=(1+\operatorname{dist}(0,[m_-,m_+])^2)^{1/2}$. At each point impose
$$
 -Q^3/r\le h_{zz}\le Q^3/r,\qquad B_r(Q)\succeq0.                    \tag{3}
$$
Both $Q$ and the class of allowed slope intervals are selected before the shape. Since $q\ge Q$, $B_r(q)-B_r(Q)$ is positive semidefinite diagonal and (3) implies (1). The slope box, two scalar inequalities and all matrix inequalities in (3) are convex in the unknown function $h$. So are equality of given waist jets, the three spatial reflections, and an upper support bound. Arbitrary convex combinations retain all these requirements. If some $C^2$ polar ends are fixed on open polar disks, the interpolated maps have those same ends. More generally one must also keep the ends inside an appropriate common regularity class. Minkowski interpolation of two distinct quadratic pole ellipses does not by itself prove a $C^2$ pole.

For example fix a pole center $c$ and one centered nondegenerate ellipse with support $\sigma(\theta)$ and equation $y^\top A y=1$. Write $s=\sqrt{|z-z_\pm|}$ at this end. A linear polar condition allowing changes arbitrarily close to it is
$$
 h(\theta,z_\pm\mp s^2)=c\cdot n+s\sigma(\theta)+s^2 b(\theta,s)
$$
with sufficiently many uniform bounds on derivatives of $b$ through the closure, for example a bounded $C^3$ norm. In horizontal position measured from $c$, take $y=s(\sigma n+\sigma' t)$. The map from $y$ to the true horizontal point is $x=y+O(|y|^2)$ with $D x=I+O(|y|)$ and bounded $D^2x$ off $0$. These estimates follow by taking angular and radial derivatives of the $s^2$ remainder in elliptical polar coordinates. It has a local inverse with the same estimates. The polar height is $z_\pm\mp y(x)^\top A y(x)$. Its gradient extends with value zero, and its Hessian tends to $\mp2A$ because all terms involving $D^2 y$ also contain a factor $y$. It defines a regular $C^2$ graph. A fixed ellipse and uniform bounds preserve this condition under interpolation without freezing an open patch. A genuinely flat pole has a different leading germ and must be treated in its own chart.

Fix the pole heights of a reference sphere $X_0$. If $h\le h_0+w$ everywhere, its solid horizontal sections are all inside the corresponding reference sections plus the horizontal disk of radius $w$. Thus every point of the new solid lies within $w$ of the original solid. The diameter of a compact body is the diameter of its boundary, as the endpoints of a maximal chord cannot be interior points. Consequently $D(X)\le D(X_0)+2w$, even for large inward changes. Fixed waist labels at the two long and two short axes remain available. Taking the [proved near-stadium reference](R938-one-near-stadium-carrier-with-five-phase-marks-and-a-static-rotational-cap-equation.md), $r=.32$ and $w=.05$ permits $D<3.15$, $r>.1D$, and its true half-chord difference $A-B>1.0009>.3D$. These are geometric bounds on the candidate class. The four labels are moved as required when the normalized angular motion is used; an isometric motion of the whole metric still needs the density condition below.

The original near-stadium ring has $h=h_K+b(z)$, $b=.0025\sin^4(\pi z/.24)$, $a\ge .36$, and $h_{\theta z}=0$. The displayed curvature bound $|b''|<1.72$ verifies (1) at $r=.32$. The polar pieces are the upper and lower halves of a convex body plus a ball of radius $.34$. Their principal curvatures have absolute value at most $1/.34$ at all smooth points, by the actual nested convex parallels. For any fixed horizontal $n$, its projection on the vertical plane spanned by $n,e_z$ is a convex planar body plus the disk of radius $.34$. Its right graph at height $z$ is exactly $h(\theta,z)$, so $|h_{zz}|/q^3\le1/.34$ there. Each offset with $|d|<.34$ remains a convex parallel, is regular at nonpolar points, and its strictly positive sectional radius follows from (2) and its nonvanishing surface Jacobian: in the $(\theta,Z)$ coordinates the determinant vanishes when $H+H_{\theta\theta}=0$, and it is positive in sign at $d=0$. Thus (1) is strict at every nonpolar point with $r=.32$. On any compact subannulus sufficiently tight preselected slope boxes retain strictness by continuity. On the full open interval variable boxes may shrink towards the poles. The original flat poles are covered by the original physical cap charts. This gives a nonempty geometrically admissible class around a true seed. The size of its global inverse for the intrinsic equations has not been bounded.

There is also a regular polar variant if a common nondegenerate ellipse is desired. In the original planar core $P=K\ominus .34B_2$, use its gauge $p_P$, smooth convex function $f$ and vertical scale $t_0$ from the reference. Replace $f(p_P(x))$ by a smooth convex maximum $G$ of this function and $a_0+c_0|x|^2$ with $a_0,c_0>0$ small. One may take $(u+v+(\eta_\epsilon*|\cdot|)(u-v))/2$ with a nonnegative even unit-mass kernel supported in $[-\epsilon,\epsilon]$ and $0<\epsilon<a_0/4$. It equals the ordinary maximum whenever the two arguments differ by more than $\epsilon$ and is convex nondecreasing in each argument. Choose $a_0,c_0,\epsilon$ so it is exactly the quadratic on a neighborhood of zero and exactly the original gauge term near $\partial P$. It is at least $f(p_P)$ everywhere. Since it equals the original there and its sublevel is convex, the complete equatorial section stays $P$. Form the core $G(x)+f(|v|/\widehat t_0)\le f(1)$. With $f'=1$ on the interval near 1 and $a_0$ small, choosing $\widehat t_0=t_0/(1-a_0)$ preserves the physical pole height $t_0$. Near the pole the upper core is exactly $v=\widehat t_0(1-a_0-c_0|x|^2)$, a rotational nondegenerate paraboloid. Its outer $.34$-parallel likewise has a nondegenerate round polar leading ellipse. The equatorial neighborhood agrees through its cylindrical two-jets by flatness of the vertical term. The planar projection remains $P$, both horizontal and vertical extents stay as before, and the same signed-parallel argument proves the identical whole reach and diameter bounds after assembling the rings. This optional change is a different physically defined sphere with a regular round cap germ. It supplies no measurement on the original $f$ choice.

## The analytic target on precisely this geometry

In coordinates $(\theta,z)$ the metric and area density are
$$
 g=\begin{pmatrix}a^2 & a h_{\theta z}\\ a h_{\theta z}&q^2+h_{\theta z}^2\end{pmatrix},
 \qquad dA=a q\,d\theta\,dz.
$$
The entries of $N\cdot D^2 X$ are $-a/q,0,h_{zz}/q$ in the same order, so $K=-h_{zz}/(a q^4)$. The weak Dirichlet energy of the true harmonic phase coordinate has coefficient
$$
 \sqrt{\det g}\,g^{-1}
 =\begin{pmatrix}
 (q^2+h_{\theta z}^2)/(aq)&-h_{\theta z}/q\\
 -h_{\theta z}/q&a/q
 \end{pmatrix}.                                                       \tag{4}
$$
Its determinant is one. Under the three mirrors and normalized poles and waist, take the logarithmic harmonic coordinate $H=\log|\zeta|$ of the [normalized spherical chart](three-mirrors-select-the-only-conformal-waist-circle-and-preserve-four-true-material-marks.md), normalized by its true $2\pi$ flux and zero value on the equator. For the spherical conformal factor, $\lambda=\cosh^2(H)/|\nabla_g H|^2$. Thus the angular logarithmic oscillation on every $H$-level or the sequence of [full spherical area moments](finite-global-area-moments-in-the-three-mirror-chart-are-physically-controllable-and-detect-all-latitudes.md) acts directly on this same sphere. Equation (4) imposes no horizontal constraint on these intrinsic levels.

In particular the unmodified noncircular parallel ring cannot supply a fixed full shoulder for an exact circle. In waist arclength $s$ its metric is $(1+b k(s))^2ds^2+(1+b'^2)dz^2$ with vanishing cross coefficient. Starting from the waist, $v=\int\sqrt{1+b'^2}\,dz$ is unit-speed inward distance on each initial normal geodesic $s=\mathrm{constant}$. An intrinsic shift preserving the waist and its upper side must send each such normal geodesic to its shifted normal geodesic with the same parameter. This follows equally by geodesic uniqueness on the smooth ring. At a positive $b$, invariance of $(1+b k(s))^2$ under the full circle would make $k$ constant. The prescribed waist has two different curvature plateaus. One must therefore change this ring or change the mechanism. Conversely putting $b=0$ and preserving both convex parallel caps gives a single convex body, the convex cap body Minkowski-added to the vertical segment accounting for the intervening cylinder. [Global rigidity of closed convex surfaces](R938-the-fixed-true-oval-outlet-forces-global-convex-cap-symmetry-and-rules-out-the-unchanged-positive-tail.md) would make every intrinsic isometry an ambient congruence; the marked long and short opposite chords cannot be interchanged by one. The point of (1)–(4) is that neither special form of the ring is required by the geometric constraints. Full isometry, or a uniformly controlled sequence solving all its angular moments, remains open.