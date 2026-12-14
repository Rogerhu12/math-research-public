# All long contact arcs together cost cubic area under a single short marking

**Proved.** Let $g$ be a fixed smooth metric on a closed material sphere satisfying the [oscillator exclusion](./R940-one-rational-polynomial-middle-excludes-the-contact-oscillator-at-every-allowed-radius.md) for $0<r\le R$, with $1-r^2K_g>0$. Let $F$ be a nonexpanding homeomorphism in intrinsic distances to a closed $C^{1,1}$ surface $S$ of reach at least $r$. Put
$$
               D=F_*(dA_g)-dA_S\ge0,\qquad \Delta=D(S).
$$
For fixed $h>0$ take **all** radius-$r$ supporting centers of either sign whose contact fiber contains a great arc of length at least $h$ (using $0<h\le\pi r$). Let $A$ be the physical area of the union of **all their feet**. Then
$$
                       A^3\le C(g,R,h)\Delta.                                \tag{1}
$$
This includes spherical faces and arcs ending in antipodal pairs. A ball touching just two antipodes without a connecting arc is excluded. The excess measure also gives a bound $A+\Delta$ for the material area of the same sites. No derivative of $F^{-1}$ is assumed.

The [single-band cubic estimate](./R940-the-sharp-cubic-area-cost-of-a-compressed-contact-band-with-a-local-pressure-example.md) was local and used smooth band coordinates. Here the contacts can be split arbitrarily and need not fill any open set. In particular the constant in (1) is independent of the number, separation and transverse widths of the bands. A local cubic loss alone does not decide the best exponent on closed surfaces.

## Two consequences of the area excess

If $A>0$, then $r\ge h/\pi$, so there is a fixed positive lower bound $r_0=h/\pi$. All constants in this proof may use this bound. For a Lipschitz function $u$ on $S$ and a Borel region $E$,
$$
 0\le\int_{\mathbb R}
       \big(\mathcal H^1_g(F^{-1}E_b)-\mathcal H^1_S(E_b)\big)\,db
                              \le \operatorname{Lip}(u)D(E),
                \qquad E_b=E\cap\{u=b\}.                                      \tag{2}
$$
For the upper bound use coarea for $u\circ F$ and for $u$. At full-rank differentiability points the gradient of the composition is bounded by $|\nabla_S u|\circ F$ by nonexpansion. The preimage of the nondifferentiability set of $u$ contributes only on the rank-deficient part, up to a null set by the area formula. On this part the Lipschitz bound suffices and the Jacobian vanishes. Subtract the physical coarea integral pulled back with the Jacobian of $F$. This also proves nonnegativity of $D$ by the area formula. The lower bound in (2) holds even level by level by nonexpansion. The argument works in a chart by extension of the scalar function.

For nearby physical sites $p,q$ with chord $l$, and small $\Delta$, we have
$$
      l\le d_g(F^{-1}p,F^{-1}q)\le l+C l^3+C\sqrt\Delta .                      \tag{3}
$$
Use a uniform tangent-plane graph at $p$, whose slope is $O(\rho)$ within projected distance $\rho$. Indeed in an ambient ball of radius $r_0/8$ at $p$, the two ball inequalities give $|N(x)-N(p)|\le |x-p|/r_0$ and $|(x-y)\cdot N(x)|\le |x-y|^2/(2r_0)$. Projection onto the plane at $p$ is injective and uniformly bi-Lipschitz in this ball. Its image contains a uniform smaller disk by the local inverse theorem and compactness at the boundary. These facts give the slope bound as well.

Take $\varepsilon\ge\sqrt\Delta$ small. Around either projected point we can choose a circle of radius between $\varepsilon$ and $2\varepsilon$ whose graph lifts to a curve of material length $O(\varepsilon)$, by (2) for the planar distance and the physical graph estimate. The material preimage of its disk has area $O(\varepsilon^2)+\Delta$. Its diameter is $O(\varepsilon)$: its Jordan boundary fits in a material ball of this radius by length, the complement of a small ball is connected and has area bounded below, and the preimage disk cannot be the large side. If the projected separation is at most $5\varepsilon$, instead choose a single circle around the first point at radius between $6\varepsilon$ and $7\varepsilon$ and the result follows. Otherwise use the two smaller circles. Among the lines parallel to the projected chord and offset by at most $\varepsilon/2$, take the parts between the two disks. By (2) for the transverse coordinate one has a line segment with material length excess at most $C\Delta/\varepsilon$. Its physical length is at most $l(1+C(l+\varepsilon)^2)$ by the graph bound. Join to the preimages of the two sites using the disk diameters. This proves (3), by decreasing $\varepsilon$ to $\sqrt\Delta$ or to zero when the excess is zero.

## Capture the area by nonintersecting short arcs

Work with one sign having at least half of $A$. For every selected center choose two anchors, feet at spherical distance
$$
                           d=\min(h,\pi r/4),
$$
measured on the radius-$r$ sphere. These pairs exist by the definition. Any nonantipodal pair of feet contains its shorter great arc in the fiber. In fact radial projection gives the matching lower length, while the short chord estimate gives the upper length, as in [the positive-radius comparison](./R940-the-pressure-price-at-every-polynomial-tube-radius-and-two-integrated-bounds.md).

The chosen centers form a compact set by recording the arc starting point and direction in the defining condition. Anchor choices can be made Borel. One direct construction uses the nonempty compact sets of anchor pairs in a fixed compact metric space. Hitting a fixed closed set is a closed condition on centers. Choose successively the first ball in a finite closed cover of mesh $2^{-j}$ that meets the allowed pairs in all previously chosen balls. The choices are Borel and their nested intersections give one pair.

Every foot in the fiber is at spherical distance between $d/3$ and $\pi r-d/3$ from at least one anchor by the triangle inequality, applied also at the antipode of the first anchor. Thus one anchor index covers at least $A/4$ of physical area. Use just that index. The covered set is Borel since center and anchor are determined measurably by the site. From the anchor toward each covered point keep the **first** $d/3$ of its radial great arc. This is a contact piece of fixed length. The covered point can later be recovered by extending the same circle up to at most $\pi r$. Keep identical pieces only once. Distinct kept pieces have disjoint interiors: on one sphere they start from the same pole and different spheres of the same sign have disjoint contact fibers.

We may take a compact family of such data still accounting for at least $A/8$. Indeed the map from each covered point to its directed piece data is Borel. Restrict the point set to a compact subset of the stated area on which the map is continuous by Lusin's theorem. In particular the family is recorded by physical positions and unit tangents at the midpoints. The common sign and the oriented surface normal there determine the circle. No assertion is made that the extension all the way to $\pi r$ always stays on $S$.

## Uniform crossing coordinates

Translate one site to the origin, so the images stay in a fixed ball by nonexpansion. Divide the compact piece data into a bounded number of small closed boxes in midpoint and tangent coordinates. In one box at least a fixed fraction of $A$ is still accounted for. We give details of the uniform choice. At a representative midpoint use the tangent chart above with horizontal axis the representative tangent. Every piece in a sufficiently small box crosses the vertical transversal at horizontal coordinate zero with velocity of horizontal component at least $1/2$. Use time zero at the crossing. All pieces stay graphs of bounded slopes on a common horizontal interval $[-b,b]$ about the crossing and contain a common arclength interval $I=[-a,a]$ in that chart, because $d\ge h/4$, $r\ge r_0$, and the velocity varies at speed $1/r$. Both constants can be decreased, still uniformly, and the box size is taken small compared with this interval.

Index the distinct pieces in the box by their vertical crossing coordinate $y$. Duplicate radial pieces already have the same starting point, so distinct pieces cannot share this interior point. The parameter set $Y$ is compact. The projected graph directions at the crossings are Lipschitz in $y$ with a uniform constant. To see this, in arclength the ambient curves satisfy
$$
                    X''=\sigma N(X)/r.
$$
The graph second derivative in horizontal coordinate is a Lipschitz function of graph position and graph slope with a uniform bound. Indeed if $T_1,T_2$ are the planar components of the unit velocity then the slope is $T_2/T_1$, the graph second derivative is $\sigma(N_2 T_1-N_1 T_2)/(r T_1^3)$, and $T_1>0$ is fixed by the slope and the tangent plane. Use the graph chart and the Lipschitz bound for $N$. Thus graph differences with initial value $D_0$ and initial derivative $D_1$ have values
$$
          D_0\pm b D_1+O(b^2)(|D_0|+|D_1|)
$$
at the ends of the common interval by the differential inequality for differences. Their sign is constant by nonintersection and injectivity of projection. Taking $b$ sufficiently small gives $|D_1|\le C|D_0|$. On a smaller common interval the graph difference is therefore between half and twice its initial magnitude in absolute value.

It follows that the crossing label $y$ on this central portion of the family is a Lipschitz function of physical position. Indeed compare the graphs at equal horizontal coordinate first, then use the slope bound. Conversely the initial ambient positions, tangents and normals are Lipschitz functions of $y$. Hence the explicit spatial circles $X_y(s)$ starting at these data are uniformly Lipschitz in $(y,s)$ on $Y\times[-2\pi R,2\pi R]$. This bounded parameter range covers the original sites of the box by extension. The area estimate for Lipschitz maps gives
$$
                             |Y|\ge c_1 A .                                    \tag{4}
$$
In the central portion restrict all pieces to $I$, decreasing $a$ so that the graph separation estimate holds. Use (2) on their compact union with a Lipschitz extension of the label. Then
$$
              \int_Y \big(\operatorname{length}_g(F^{-1}X_y|_I)-2a\big)\,dy
                                      \le C\Delta.                              \tag{5}
$$
The integrand is nonnegative. This step works even if the inverse marking is singular on many curves.

## Two chosen pieces

Suppose $\Delta=o(A^3)$ along a sequence with $A>0$. Choose a positive $b_*$ with $b_*=o(A)$ and $\Delta=o(b_*^3)$ along the sequence. By (4)–(5) the labels with pullback length excess at most $b_*^2$ have measure at least $c_1 A/2$ eventually. Two such labels can be chosen with separation $\delta\ge b_*$ tending to zero. For example partition the bounded label range into intervals of length $\sqrt{b_*/A}$. If each part of the good set has diameter at most $b_*$, its total measure is $O(\sqrt{b_* A})=o(A)$. In fact we can insist that $\delta/b_*\to\infty$ by the same estimate with a factor tending to infinity sufficiently slowly.

Write $X_i$, $i=1,2$, for these physical arcs. The material curves at the same parameters are uniformly within $o(\delta)$ of constant-speed material minimizing geodesics $\gamma_i$, with speeds $1+o(\delta^2)$. Use the [squared-distance argument](./R940-the-sharp-cubic-area-cost-of-a-compressed-contact-band-with-a-local-pressure-example.md): every sublength in the material is at least its physical counterpart and the excess on the whole interval is $o(\delta^2)$. In particular each point has the two endpoint distances bounded by the respective physical sublengths plus $o(\delta^2)$. The weighted sum of their squares has a uniform positive Hessian in a sufficiently small convex normal ball and is minimized at the corresponding geodesic interpolation. Choose $2a$ small enough for these uniform material bounds. This argument uses length and distance, without a speed assumption on the material curves.

Pass to a subsequence on which the radii tend to $r_*>0$, the arcs converge smoothly to the same physical circle $X$, and
$$
             Z(s)=\lim (X_2(s)-X_1(s))/\delta
$$
exists smoothly. Indeed the three vector coefficients of the circle are uniformly Lipschitz in the label. The limit $Z$ has the trigonometric form with radius $r_*$. The rolling inequalities show $Z$ is tangent to the limiting surface plane along the circle, meaning perpendicular to the radial vector there. The plane is determined by $X$ alone. Thus its component along the fixed binormal $e$ is trigonometric. Moreover $e\cdot Z(0)\ne0$: the initial difference has zero horizontal component and vertical graph component of magnitude $\delta$, while the common tangent has horizontal component bounded away from zero. Take convergent chart frames as well.

By (3), $\sqrt{\Delta}=o(\delta)$ and the physical pair distances at equal parameters being $O(\delta)$, the same is true of the material geodesic separations. The geodesic initial data differ by $O(\delta)$ using the smooth inverse from pairs of endpoints on a fixed short interval. Hence along a subsequence $\gamma_i$ converge to a common unit speed $\gamma$, and their differences divided by $\delta$ give a Jacobi field $Y_0$ along $\gamma$. For every interior $s$ and each fixed real $u$ compare the sites at $s$ on the first and at $s+u\delta$ on the second. Dividing (3) by $\delta$ and using the $o(\delta)$ geodesic approximation gives
$$
                    |Y_0(s)+u\gamma'(s)|_g=|Z(s)+uX'(s)|.
$$
The constant and linear terms of the squares imply that the transverse scalar Jacobi field has absolute value $|e\cdot Z(s)|$. On a neighborhood of zero this is nonzero and the sign is fixed. Consequently a nonzero transverse Jacobi field agrees with a trigonometric width on a whole interval. This contradicts [the width gap](./R940-active-circular-bands-cost-a-definite-fraction-of-their-area-even-for-a-one-sided-metric-comparison.md), proving (1).

The argument only uses the contacts of the particular radius and the comparison to $g$. It does not bound the area of contacts of arbitrarily short length with a constant uniform in $h$, or control the mass of a pressure singular with respect to physical area.
