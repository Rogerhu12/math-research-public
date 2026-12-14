# Active circular bands cost a definite fraction of their area even for a one-sided metric comparison

**Proved.** Use the smooth middle metric $g$ with the [finite jet exclusion](./R940-one-rational-polynomial-middle-excludes-the-contact-oscillator-at-every-allowed-radius.md), or any smooth metric on a compact surface $M$ with that exclusion. In particular, put $R=.2987721$ in the polynomial case. Let $F:M\to S\subset\mathbb R^3$ be a Lipschitz homeomorphism onto a closed $C^{1,1}$ surface with reach at least $0<r\le R$. Assume either

* $F$ is nonexpanding in the two intrinsic distances, or
* $F$ is a $C^2$ immersion with $G=F^*e\ge g$.

Consider a family of genuine circular contact segments of radius $r$ and lengths between $h>0$ and $\pi r$, each **active along its entire length**. This means its pullback has the very same arclength. Assume the relative interiors are pairwise disjoint and take a family that is a countable union of compact families in the segment parameters specified below. Write $U$ for the union in the material and $V=F(U)$. Then for a constant $b>0$ and a finite integer $m\ge 2$ depending only on the fixed metric and radius bound,
$$
 \big|A_g(U)-A_S(V)\big|
              \ \ge\ b\,\frac{h^{m+3}}{h^2+r^2}
                               \big(A_g(U)+A_S(V)\big).                         \tag{1}
$$
The ratio is independent of the transverse thickness, spacing and number of components. For example with $L\ge h$ fixed away from zero on these arcs, the area fraction they occupy goes to zero at least linearly in the total area discrepancy of one-sided approximations. Partial bands on measurable sets of transverse parameters work as well. The proof only needs a one-sided comparison on the differentials of the two sheets of each parametrized band and a common longitudinal geodesic clock.

A contact segment here is a shorter great arc on a supporting radius-$r$ sphere, including a semicircle when present. Every short subarc is a minimizing geodesic on $S$ by radial projection, and the length of the full arc realizes the same comparison. No control of the second derivatives of a sequence of markings enters (1).

## The one-dimensional gap

Let $\gamma$ be any unit $g$-geodesic with length $L\le\pi r$ and let $J$ solve $J''+K_g(\gamma)J=0$. For every function
$$
              Q(s)=a+b_1\cos(s/r)+b_2\sin(s/r)
$$
we claim that
$$
  \int |J-Q|\,ds\ \ge\
      b\,\frac{L^{m+3}}{L^2+r^2}\int (|J|+|Q|)\,ds .                            \tag{2}
$$
The integrals extend over the whole geodesic segment. The two widths need not have a sign in this estimate.

Write $q=r^2$, $K=K_g(\gamma)$ and $f_q=K/(1-qK)$. The assumed finite jet exclusion is a uniform gap $1-qK>0$ and a uniform lower bound on the sum of squares of a finite number of successive derivatives of $q f_q''+f_q$ starting with order zero on the whole unit tangent bundle for $0\le q\le R^2$. We may take $m$ equal to the last order in this exclusion plus two. For $J$ normalized at the midpoint by $|J|+|J'|=1$, put
$$
                    Z=J'+q J'''=((1-qK)J)' .
$$
Some derivative of $Z$ through order $m$ at the midpoint is bounded away from zero uniformly. Otherwise compactness would give simultaneous vanishing of those derivatives. Then $(1-qK)J$ agrees with a constant $B$ through order $m+1$. This constant must be nonzero by normalization. Hence $J$ agrees to that order with $B(1+q f_q)$, and $KJ$ with $B f_q$. The Jacobi equation forces vanishing of $q f_q''+f_q$ through order $m-1$, a contradiction.

Keep the normalized data and use midpoint coordinate zero. There is a finite list of smooth tests $\phi_i$ supported in $(-1/2,1/2)$ with invertible moment matrix against $1,t,\ldots,t^m$, for instance these monomials times a common nonnegative bump positive in the middle. Taylor expansion with uniform remainder gives for all small $L$
$$
          \max_i\left|\int Z(s)\phi_i(s/L)\,ds\right|\ge c_0 L^{m+1} .
$$
Indeed before the common factor $L$ the moment matrix acts on the vector of Taylor coefficients times $L^j$ with error $O(L^{m+1})$. As $Q'+q Q'''=0$, integration by parts bounds the left side by $C(L^{-1}+q L^{-3})\int|J-Q|$. Also $\int |J|\le C L$ by the Jacobi equation. This proves the lower bound relative to $\int |J|$ in (2).

For $L$ bounded below use the same argument on a centered subinterval of fixed small length, with the original normalization. All remaining factors stay uniformly bounded. By homogeneity this works at every nonzero initial pair. The triangle inequality $\int |Q|\le\int |J|+\int |J-Q|$ allows the right side of (2) after decreasing $b$, since $L^{m+3}/(L^2+r^2)$ is bounded. The zero solution is included.

## Identical geodesic clocks

For the nonexpanding marking, the active segments pull back to unit $g$-geodesics. In fact equality of total lengths gives equality on every subinterval by additivity and nonexpansion. Each material subarc has length at least its intrinsic endpoint distance, which is at least the physical distance and therefore the full common length. For the reverse comparison with a smooth marking, length equality also gives unit speed for both metrics. Along the common path the difference of the two energies is zero and is nonnegative for every nearby path. The physical energy has zero first variation. Hence so does the material energy, and the path is a $g$-geodesic. The same first variation argument works with $C^1$ metric coefficients and a regular $C^1$ pulled-back curve.

Thus every segment has data consisting of the material initial point and unit direction, its length, and the direction of traversal chosen once. These are the compact-family parameters in the assertion. In particular the physical arclength coordinates of an active band are also material arclength coordinates. The endpoint set of each family has area zero by the parametrizations below.

## Transverse widths without an open foliation

Here are details allowing arbitrarily thin sets of nearby arcs. Work first on a compact family in which all initial data are close to those of a single segment. Fix a smooth material chart near an interior subarc so that the central geodesic is horizontal there. After reducing the data neighborhood, each arc crosses a fixed vertical transversal exactly once on this subarc, at ordinate $y$. Use this point as arclength zero, and write $J_y^{\rm dom}$ for the full interval of arclength under consideration. The relative interiors are disjoint, so the data depend continuously on $y$ on its compact range.

The unit direction at the crossing is Lipschitz in $y$. To verify this, write the subarcs as graphs on a common short horizontal interval about zero. Their graph equations for the smooth metric form a smooth scalar second-order ODE on a fixed compact set. The difference of two graphs satisfies a linear ODE with uniformly bounded coefficients by averaging the derivatives in the right side. If its value is positive at zero it stays positive to both sides by disjointness. At two opposite small abscissas $\pm d$ its value is
$$
           A\pm d B+O(d^2)(|A|+|B|)
$$
for initial difference and slope difference $A,B$. Fixing $d$ sufficiently small yields $|B|\le C A$. This proves the Lipschitz claim. Therefore the material geodesics $\gamma_y(s)$ and their $s$ derivatives depend Lipschitzly on $y$ on the full bounded interval by the geodesic flow. For derivatives in $y$ one can extend the initial data locally from the closed parameter set by Lipschitz extension of the direction angle. For a.e. $y$ the transverse derivative is a Jacobi field along the full geodesic. Its scalar component $J$ perpendicular to the velocity thus solves the equation of (2). Choose the perpendicular parallel field so $J>0$ at the transversal. The scalar stays nonnegative in the interior. Indeed at each interior time, crossing by nearby geodesics is excluded, so a signed transverse separation cannot change sign from the transversal. More explicitly, follow a thin material normal chart along any compact interior subarc from the transversal to the time in question. The reference is embedded and nearby geodesics are graphs there. Their ordering at the transversal continues throughout the common interior portion. Differentiating at a density point in the parameter set gives the asserted sign. It follows from the Jacobi equation that $J>0$ throughout the interior.

Write the physical circles as
$$
              X_y(s)=a(y)+b(y)\cos(s/r)+d(y)\sin(s/r) .
$$
All three vector coefficients are Lipschitz functions of $y$, as follows by evaluating $F(\gamma_y(s))$ at three fixed distinct times near zero and solving a fixed nonsingular system. The unit binormal $e(y)$ of the circle is constant in $s$. It lies in the surface tangent plane because the surface normal is radial on the arc. At a.e. $y$ choose its sign consistently with the ordering at the transversal. Then the transverse width
$$
                            Q(s)=e(y)\cdot\partial_y X_y(s)
$$
has the trigonometric form in (2). It too is nonnegative on the interior by the same graph ordering argument in local surface coordinates. Equivalently, the sign of the sheet orientation is fixed by the homeomorphism, and at differential points with nonzero Jacobian the derivative respects this orientation. These arguments use only an orientation along the family of arcs in the chosen chart.

In these common coordinates the area elements are $J\,ds\,dy$ and $Q\,ds\,dy$. They are ordered by the metric comparison. In the nonexpanding case this follows also by differentiating the distance inequality for pairs of points of the parametrized set at its density points. The differential is nonexpanding on every linear combination of the two parameter directions, so the physical area factor is no larger. In the smooth reverse case the corresponding inequality reverses. Both area formulas hold on the variable intervals by the Lipschitz area formula, extending the vector coefficients locally to a full parameter interval if necessary. The two endpoints form graphs over $y$, of zero parameter area, and hence have zero surface area.

A compact family can be covered by finitely many such data neighborhoods and split into disjoint Borel subfamilies. Projection to the transversal on compact subfamilies is a homeomorphism to its image, so Borel restrictions are allowed. Take a countable partition for a countable union of compact families. Integrate (2) on the individual segments. The common order allows the absolute area difference to be summed with no cancellation, and $L^{m+3}/(L^2+r^2)$ increases with $L$. This gives (1).

The estimate does not show that the active segments carry all of a one-sided obstacle stress. It does not control a compressed segment whose longitudinal lengths differ in the two metrics. Isolated arcs without transverse area give no area lower bound.
