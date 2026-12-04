# A reciprocal-radius tensor and one intersection of balls give a closed normal tube with registered hard patches

**Proved.** The tensor bound controls both ordered tangent-ball inequalities for the whole positive radial graph. The jet interpolation equivalence holds within the stated tensor-bounded class. The final section rules out that particular global certificate on the retained wide waist at every choice of origin.

Fix a world origin $O$. Write a complete positive radial hypersurface in $\mathbb R^{d+1}$ as $X(s)=O+s/q(s)$, with $s\in S^d$. Use $d=2$ for a closed surface and $d=1$ for a horizontal plane curve. Write $g$ for the unit sphere metric, $C(s)=q(s)s+\nabla q(s)$ and $J(q)=\nabla^2 q+qg$. All derivatives in this section are spherical derivatives. The outward Euclidean unit normal is $N=C/|C|$.

## A single linear tensor bound controls every ordered point pair

Suppose that $q$ is positive and $C^{1,1}$ and that, for a constant $B>0$,
$$
-Bg\ \le J(q)\ \le Bg. \tag{1}
$$
For smooth functions these inequalities are pointwise. In the $C^{1,1}$ case they may be imposed weakly. Then the two-sided reach of the complete radial graph is at least $1/B$. If $q\ge B/5$, its diameter is at most $10/B$, so it satisfies $\mathrm{reach}\ge\mathrm{diam}/10$.

Indeed for $s,t\in S^d$ separated by $\theta\le\pi$, integrate $u''+u$ along a unit-speed great circle from $s$ to $t$. The initial homogeneous solution at its endpoint is $C(s)\cdot t$. The sine kernel is nonnegative on $[0,\theta]$. Thus
$$
|q(t)-C(s)\cdot t|\le B(1-\cos\theta).
$$
For $C^{1,1}$ functions one can first convolve by rotations with a nonnegative smooth approximate identity. The operator $J$ commutes with rotations, the two tensor bounds persist, and convolution tends to $q$ in $C^1$. This argument includes every great circle and both antipodal labels. The two exact identities are
$$
 N(s)\cdot(X(t)-X(s))=\frac{C(s)\cdot t-q(t)}{|C(s)|q(t)},\qquad
 |X(t)-X(s)|^2=\left(q(s)^{-1}-q(t)^{-1}\right)^2+
 \frac{2(1-\cos\theta)}{q(s)q(t)}.
$$
Since $|C(s)|\ge q(s)$, they give the ordered tangent-ball inequality at both signs. For $|a|<1/B$, the squared distance from $X(s)+aN(s)$ to any different $X(t)$ is strictly greater than $a^2$. Compactness supplies nearest points; first variation puts each nearest-point displacement on the normal. The diameter estimate follows from the world ball of radius $5/B$.

For a known surface $X$ one needs a one-to-one spherical radial projection $s=(X-O)/r$ with $r=|X-O|$ and strict radial support $h=(X-O)\cdot N>0$. Then $q=1/r$ and the full spherical first jet is recovered from $C=N/h$. With the sign $\mathrm{II}_{ij}=X_i\cdot N_j$, the pullback of $J(q)$ is $\mathrm{II}_{ij}/(rh)$. Indeed $dC_i$ is tangent to $S^d$ at $s$, and $ds_j\cdot dC_i=X_j\cdot dC_i/r=\mathrm{II}_{ji}/(rh)$. The pullback of $g$ is $(I_{ij}-r_i r_j)/r^2$. Both tensors can therefore be read in the original material coordinates. Condition (1) is a sufficient design condition on the physical surface.

For a complete horizontal section $R(z,\phi)>0$, use $q=1/R$ at fixed physical height $z$. The linear numerator is $q+\partial_\phi^2 q$. Its absolute value bounds the absolute spatial normal curvature of this section because its divisor is
$$
 [1+(q_\phi/q)^2]\sqrt{1+(q_\phi/q)^2+(q_z/q^2)^2}.
$$
In addition the one-dimensional argument gives the two ordered ball inequalities for every two points at that height. The horizontal projection of the full surface normal is a scalar of magnitude at most one times the unit normal of the planar section. Pairs at different heights require their own bound unless a complete spherical construction is available.

## An exact interpolation test within the tensor-bounded design class

Let $E$ be a nonempty compact set of sphere directions with continuous prescribed jets $q_i,C_i$ and $C_i\cdot s_i=q_i$. Put
$$
 c_i=C_i+B s_i,\qquad o_i=C_i-B s_i .
$$
There exists a $C^{1,1}$ function with exactly those first jets and (1) if and only if
$$
 |c_j-o_i|\le 2B\quad(i,j\in E). \tag{2}
$$
Positivity outside the prescribed charts is a separate condition. With a specified lower bound $q\ge m>0$, the necessary and sufficient test adds
$$
 |o_i|\le B-m\quad(i\in E). \tag{3}
$$
Here $0<m\le B$ is necessary, as follows by integrating (1) over the sphere. The interpolation equivalence concerns precisely the design class (1).

For necessity, $B+q$ and $B-q$ have positive semidefinite radius tensors and are support functions of compact convex sets $K,L$. This follows by taking the one-homogeneous extensions. Their Euclidean Hessians away from the origin are positive semidefinite; on lines through zero, convexity follows from the nonnegative sine-kernel integral between antipodes. The same proof by positive convolution gives the weak version. The Minkowski sum $K+L$ is the centered ball of radius $2B$. Its support points split as $c_i$ and $-o_i$, hence $K\subseteq\overline B(o_i,2B)$. If $q\ge m$, $K$ contains the centered ball of radius $B+m$, giving (3).

Conversely take $K=\bigcap_i \overline B(o_i,2B)$. By (2) this compact convex intersection contains every $c_j$. At $c_i$ it has the supporting unit normal $s_i$. It is strictly convex when it has more than one point: the midpoint of any nontrivial segment in the intersection is uniformly inside every defining ball by the squared-norm identity. For every boundary point $x$ and exterior normal $n$ it satisfies
$$
 |y-x|^2\le -4B n\cdot(y-x)\quad(y\in K).
$$
Each active ball gives this inequality for its normal. The active normals generate the normal cone: the constraint function is the maximum of the squared distances to the compact center set, minus $(2B)^2$. Its subdifferential is the convex hull of the active gradients and the nontrivial intersection has an interior point. A nonnegative combination equal to a unit normal has total weight at least one, so summing the ball inequalities gives the displayed assertion. A singleton obeys it directly.

Write $p(n)$ for the unique support point. Applying the last inequality at both ends yields
$$
 |p(n)-p(n')|^2\le 2B(n-n')\cdot[p(n)-p(n')].
$$
Thus $p$ is $2B$-Lipschitz. The support $h_K$ is $C^{1,1}$ and its radius tensor has eigenvalues in $[0,2B]$ almost everywhere because $p=h_K n+\nabla h_K$ and convexity gives the lower bound. Taking $q=h_K-B$ gives (1) and all original jets. Condition (3) ensures that every defining ball contains the centered $(B+m)$-ball. The preceding argument proves the interpolation claim directly. For background on intersections of congruent Euclidean balls, see Károly Bezdek, *On the intrinsic volumes of intersections of congruent balls*, Discrete Optimization 44, Part 1 (2022), article 100539. [Published article](https://doi.org/10.1016/j.disopt.2019.03.002)

In particular the pair budget has an explicit value. For $s_i\ne s_j$ let $d=|s_i-s_j|$, $a=|(s_i+s_j)\cdot(C_j-C_i)|$, $v=|C_j-C_i|$. Both orders of (2) hold precisely when
$$
 B\ge (a+\sqrt{a^2+d^2v^2})/d^2 .
$$
Coincident labels must have equal jets. Condition (3) with $m=B/5$ becomes the quadratic inequality $9B^2/25-2Bq_i+|C_i|^2\le0$. For a given fixed origin the necessary pointwise discriminant already requires $q_i/|C_i|\ge3/5$ at every prescribed label. Finite violations exclude this design class at that origin. A finite set of successful tests covers only its prescribed jets.

## Exact retained open patches and smooth transition

When the complete prescribed jets come from smooth hard graphs on neighborhoods of the desired retained sets, use a smaller compact retained set inside each neighborhood. The constructed $q$ agrees with the smooth hard functions on the prescribed open neighborhoods. If (2) has been obtained at a budget $B_0<B$, smooth $q$ globally by nonnegative rotation convolution. On compact subcollars where the original $q$ is smooth, this tends to it in $C^2$. There a fixed smooth cutoff restores the hard function exactly; on the rest of the sphere it leaves the smooth convolution or the original smooth hard pieces. The transition error in $J$ tends uniformly to zero, so (1) survives at $B$. If the original construction had $q\ge m$, both functions and their pointwise convex blend satisfy that bound. To use $B$ in the final diameter estimate one must have paid $m\ge B/5$ in the original construction. Symmetric data and a symmetry-invariant index set permit invariant cutoffs and rotation averaging.

This produces a global spatial carrier with a two-sided tube whenever the complete true hard jets satisfy the hypotheses. Matching one rotational intrinsic metric over every free patch, retaining the material symmetry for the motion and providing the requested refinements are further obligations.

## The retained wide waist rules out this global budget at every center

For the original wide cylindrical waist the preceding global sufficient construction cannot by itself pay the target reach, for any choice of $O$. The high circular arc has radius $R=.31$ and length greater than $.52$. The long half-axis $A$ exceeds $1.37$. At signed arclength $.25$ from the long-axis point on that high arc, choose the equatorial height and its centrally opposite point. If $\theta=.25/.31$, their positions and normals are $\pm X,\pm N$, where
$$
 X=(A-R(1-\cos\theta),R\sin\theta,0),\qquad N=(\cos\theta,\sin\theta,0).
$$
Since $.806<\theta<.807$, the elementary cosine bounds give $.69<\cos\theta<.694$. With $a=R(1-\cos\theta)/A<.071$ this yields $N\cdot X/|X|\le(\cos\theta+a)/(1-a)<.824$. [Original wide arc and axis bound](R938-a-short-exact-wide-shoulder-and-a-positive-polar-cap-form-a-closed-thick-sphere-with-the-full-material-sweep.md)

At a point with spherical radial direction $s$ from any proposed center, use the true unit circumferential tangent $T$ of the cylinder. The material tensor identity gives
$$
 {1\over R}\le B (N\cdot s)\,[1-(T\cdot s)^2]\le B(N\cdot s).
$$
If $1/B\ge D/10$, then $D\ge2A$ requires $N\cdot s\ge A/(5R)>.883$. Applying this at both opposite registered points implies
$$
 2N\cdot X\ge .883\,(|X-O|+|X+O|)\ge 1.766\,|X|.
$$
This contradicts the explicit upper value above. The obstruction holds without (3), without a specified polar cap and without symmetry of the free completion. It excludes the global bound (1) at a budget sufficient to prove the desired reach by that bound alone. The actual hard waist has its separate curvature and ordered-ball proofs. Local reciprocal-radius controls on the free part and direct full-surface rolling-ball tests remain applicable.
