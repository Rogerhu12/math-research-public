# A single analytic middle bounds every contact path by four arcs

**Proved.** In the [asymmetric analytic seed class](./R940-one-large-motion-input-rules-out-all-cycles-of-equal-angular-contact-arcs.md), a residual choice of the single physical middle perturbation has the following property. In **every** $C^{1,1}$ exact isometric embedding of the fixed metric $g$, for every radius $0<r\le R=.2987721$ within its reach with no antipodal contacts, every nonempty component of the genuine contact graph is a finite path with at most **four arcs**. Outside a countable set of radii depending only on $g$, the bound is **three arcs**. We retain all strict tests on the input and the uniform oscillator exclusion. The radii can vary, the metric does not.

In particular there are no one- or two-sided infinite paths. The exceptional set for the three-arc statement does not affect the four-arc statement. By the [expansion theorem](./R940-an-actual-tube-increase-with-exact-lengths-on-any-finite-list-of-genuine-contact-arcs.md), for any $1\le p<\infty$ and $\varepsilon>0$ there is a smooth compactly supported ambient field $V$ satisfying simultaneously
$$
 \begin{gathered}
 L(V)>1/r\quad\text{on all focal and actual tight records},\qquad
 E(V)=\operatorname{sym}D_{\rm tan}V>0\quad\text{everywhere},\\
 \|V\|_{L^p}+\|E(V)\|_{L^p}+\|V_{\rm tan}\|_\infty<\varepsilon .
 \end{gathered}
$$
This gives an actual strict expanding step increasing the reach bound to $r+h$ for every sufficiently small $h>0$. The step can depend on the pose and $\varepsilon$. The [corresponding strictly shortening result](./R940-a-pointwise-nonstretching-tube-release-at-arbitrarily-small-integrated-price.md) also holds. These do not assert that approximate poses have the same contact graph or that the integrated prices vanish on a whole interval of larger radii.

## Two scalar rows at every junction

Take the open coefficient ball of the analytic seed construction, with analytic middle immersion $H$, metric $g=H^*e$, $(r^2|K|)<1$ for the entire range, and the second form of $H$ nowhere zero as a matrix. It suffices to shrink the coefficient ball as in the cited result. The material curvature and all derivatives below are computed in $g$ in the original units.

Consider $j$ consecutive **distinct** shared endpoints in a directed chain, $j=3$ or $4$. The incoming unit tangent $T$ and outgoing unit tangent $U$ of the chain have a signed turn $\alpha$ of absolute value less than $\pi/2$. At every junction the [angle theorem](./R940-at-a-junction-of-opposite-contact-arcs-the-angle-and-the-whole-quadratic-tangent-are-forced.md) and [gradient theorem](./R940-an-opposite-arc-junction-reflects-the-directed-geodesic-across-the-curvature-gradient.md) require
$$
                 \tan^2(\alpha/2)=-r^2K,\qquad dK(L)=0,\qquad
               n=\frac{T+U}{|T+U|},\quad L=J n ,
$$
where $J$ rotates by a right angle in the oriented material plane. The directions $n,L$ agree up to signs with the two junction axes. Give each endpoint a letter $+$, $-$ or $0$ according to the sign of the turn. On a nonzero letter work on the open set $K<0$. Put $z=-r^2K$ and set $\alpha=\pm 2\arctan\sqrt z$ according to the letter. The two selected rows are
$$
 \begin{aligned}
         &dK(L),\\
         &r^4\big(4z K_{nn}+(1+4z+7z^2)K_{LL}\big)
                  +\frac{5z-1}{1+z} r^6\big(dK(n)\big)^2-4z^2(1+z)^2 .
 \end{aligned}                                                               \tag{1}
$$
The second vanishes by [the fourth-order junction condition](./R940-an-intrinsic-fourth-order-junction-condition-on-a-C11-isometric-image.md). For a zero letter **set the turn identically to zero** and use the two rows
$$
                              K,\qquad dK(L).                                  \tag{2}
$$
No fourth-order assertion at $K=0$ is needed. The definition with the turn set to zero is smooth in a full parameter neighborhood, and the zero of its first row enforces the required curvature.

For a given word, start with the first site and incoming unit tangent, specified via the unit bundle of a fixed smooth metric and normalized in $g$. The remaining variables are $r$ and the $j-1$ geodesic lengths between consecutive sites. The state dimension is therefore $j+3$. At each site determine $U$ by the indicated turn and propagate by the geodesic flow to the next. This is valid for genuine contacts by the short-arc and geodesic properties. We thus have $2j$ smooth scalar rows on an open set with distinct sites. We can extend the domain slightly at the top radius where necessary. We impose no extra condition on the portions before the first or after the last junction.

## Independent variations in the actual middle

At every zero the rows have full rank in the embedding parameter. Here are the details as transport depends on the unknown metric. On each negative-curvature site use scalar bumps of homogeneous degrees three and four, multiplied by the constant spatial normal of $H$ there. Cut off at small radius $\delta$ with a rescaled smooth bump equal to one near the site. The degree-three jet changes the first row of (1) by an arbitrarily prescribed amount, leaving lower jets fixed. The degree-four jet changes only the second row there among the two, with nonzero principal symbol proportional to
$$
       r^4\,\big(\operatorname{cof} II_H[\xi,\xi]\big)
          \left(4z\,\xi(n)^2+(1+4z+7z^2)\,\xi(L)^2\right) .                     \tag{3}
$$
Here the cofactor is taken in a $g$-orthonormal frame. The symbol follows by twice differentiating $K=\det II_H/\det g$ and varying its highest immersion derivatives. Lower-order terms including connection changes do not affect that symbol. The cofactor is nonzero and the second polynomial is positive away from zero. The degree-three symbol for the first row is the cofactor polynomial times $\xi(L)$ up to normalization. Hence these two direct variations have rank two. The direct angle change is zero since neither bump changes $K$ itself. On a zero letter use degrees two and three for (2), with cofactor and cofactor times $\xi(L)$ as symbols. Its turn rule stays fixed even when $K$ changes.

The first metric variation of these bumps tends to zero in $C^1$ as $\delta\to0$. For the worst degree two, the first derivative of the scalar bump is $O(\delta)$ and the tangential projection of its constant vector is $O(\delta)$, so differentiating their product costs at most $O(\delta)$. Linearized transport on each of the finitely many geodesic intervals thus changes by $o(1)$ at fixed initial data. All sites are distinct and the bump supports disjoint. The resulting position and direction changes at subsequent sites are $o(1)$ by induction, using the original smooth functions at the visited sites and the absence of a direct turn change. The same is true of the corresponding extra contributions to the rows. Therefore the whole derivative approaches a block diagonal matrix with invertible blocks. First take small fixed supports, then approximate those finitely many variations in $C^4$ by vector polynomials. Rank persists and these polynomials belong to the given analytic coefficient space. This proves the submersion assertion.

## Eliminate the long words

For $j=4$ there are eight rows against seven state variables. Apply the [meager projection argument](./R940-one-large-motion-input-rules-out-all-cycles-of-equal-angular-contact-arcs.md) splitting off the eight independent polynomial directions. The implicit function theorem writes the eight parameter coordinates at a zero as a smooth function of the complementary parameter and the seven state variables. Locally bound the state in a compact coordinate box. The projection is relatively closed over the complementary neighborhood and has empty interior since each fixed complementary slice has eight-dimensional null image. Countably many smaller charts suffice by separability. Thus generically there is no such word, including all choices of zero letters.

For $j=3$ there are six rows and six state variables. Split off the same number of independent parameter directions. In the local graph parametrization, discard only the images of state points at which the derivative to these six parameters has rank below six. This is again a meager projection. In fact the critical set on a compact state box is closed, and for each fixed complementary parameter the image is null. For the latter assertion cover the box by cubes of side $s$. On each cube meeting the critical set the linear approximation at one critical point has image in a disk of dimension at most five and radius $O(s)$, with uniform remainder $O(s^2)$. Its thickening has six-dimensional volume $O(s^7)$ and there are $O(s^{-6})$ cubes. This proves the null assertion. As before one may restrict to smaller closed complementary neighborhoods within the implicit function domain. Outside the discarded parameter set all solutions for the fixed parameter are isolated by the inverse function theorem. They form a countable set by second countability. Their radii form the claimed countable exceptional set. Intersect the finitely many word conclusions.

Finally the graph has degree at most two and opposite signs at a shared vertex by the [arc geometry](./R940-an-exact-price-on-genuine-contact-arcs-at-positive-radius.md). A cycle would have even length. Two edges cannot have both endpoints in common since the two opposite centers determine the site as their midpoint. Every longer cycle would visit four consecutive distinct junctions. A path of at least five edges does so as well. Thus the bounds follow. In the expansion argument a nonzero pressure driven by a positive semidefinite singular stress would have to extend at both ends of each pressured arc by the strictly positive Dirichlet endpoint derivatives. The path bound forbids this. This is precisely the alternative left open in the cited expansion theorem.
