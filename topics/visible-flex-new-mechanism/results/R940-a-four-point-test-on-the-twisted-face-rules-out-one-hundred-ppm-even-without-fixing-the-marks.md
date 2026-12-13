# A four-point test on the twisted face rules out one hundred ppm even without fixing the marks

**Proved.** Take the initial reference shell at $r=-.19$ of the [twisted box](R940-a-rounded-twisted-box-with-true-initial-diameter-and-two-sided-tube.md), and the untwisted shell at $r=0$. The second shell may use either the original dimensions or those of the [branch with two fixed integrals](R940-two-moving-sides-give-a-whole-twist-with-both-integrals-fixed.md). Replace each shell by **any** closed $C^2$ embedded surface of reach at least $.97$ within Hausdorff distance $.0002$ of it, allowing separate rigid placements. No identification of marks or coordinate charts with the reference shells is assumed.

The two replacements cannot be registered to one metric with relative error at most $.0001$ on both of them. The proof uses three radial distances and the three opposite distances on the first shell. The second shell is convex at reference level. The replacements can have saddle pieces of their own. The reach assumption follows already from the target reach ratio and the initial diameter lower bound in this setting.

There are two additional short paths for the particular twelve marks on the branch with two fixed integrals. They impede that registration even in the absence of the comparison argument. Thus a small modification such as replacing just an arbitrarily narrow axial strip while keeping the rest close in Hausdorff distance cannot suffice. A different intermediate shape can leave and return to the two reference endpoints, and no obstruction for such a general intermediate shape is asserted here.

## 1. The initial three radii

Use the top core face at depth $-b$, $b=1.01$, $a=2.22$, $H=2.54$. In the notation of the twisted box put $T=Q_{ry} e_x$, $L=Q_{ry} e_z$, $W=\sqrt{1+r^2x^2}$. The core face, outward normal and actual outer sheet are
$$
          P=xT-bL+y e_y,\qquad n=(L-rx e_y)/W,\qquad X=P+bn .
$$
This sheet is embedded over the rectangle $|x|\le a$, $|y|\le H$ by the normal representation of the box. Relative to the center $O=X(0,0)=0$, its squared position norm is
$$
             x^2+b^2(1-1/W)^2+(y-brx/W)^2 .
$$
On the boundary this is at least $2.22^2$. Indeed for $|y|=H$ use $x^2+(H-b|r x|)^2\ge H^2/(1+b^2r^2)$.

The face $P$ has metric entries $1,rb,1+r^2(x^2+b^2)$, and second form entries $0,r/W,br^2/W$ in the convention $n\cdot P_{ij}$. Hence the trace of its shape operator $S$ is $-br^2/W^3$ and its Gauss curvature is $-r^2/W^4$. The offset has
$$
           K_X=\frac{-r^2/W^4}{1+b^2r^2(W^{-3}-W^{-4})}<-.025 .
$$
For the inequality use $W^2\le1+.19^2(2.22)^2$, and bound the denominator by $1+b^2r^2$.

Geodesic polar coordinates from $O$ are valid through any radius less than $2.22$. All these rays stay in the open sheet by the boundary distance. The angular Jacobi factor $J$ starts with $J(0)=0,J'(0)=1$ and satisfies $J''=-K_X J$, so remains positive. A ray cannot first cross itself, nor can two rays from $O$ meet again. Indeed a first loop would bound a geodesic monogon, and for two simple rays the first encounter with the other arc gives a geodesic bigon. Tangencies are handled by uniqueness of geodesics, which for a repeated ray with the same direction gives a closed loop, and opposite-direction retracing would give a zero tangent at its midpoint. The loops lie in a simply connected rectangular chart. On their enclosed disks the integral of curvature plus the exterior angles must be $2\pi$ by Gauss–Bonnet. Negative curvature makes this impossible with at most two corners. The same identity follows here by integrating the connection form in a frame on the rectangle and counting a single turn of the positive boundary. Consequently the rays are minimizing in this range, since a shorter path would have a minimizing geodesic in the same chart. The entire intrinsic ball in this range is covered for the same reason.

Choose $A_1,A_2,A_3$ at common intrinsic radius $s=1.18$, with the initial directions successively $2\pi/3$ apart. Their pairwise intrinsic distances are strictly greater than $D=2.04675$. A path of length at most $D$ between two would stay at radius at most $s+D/2<2.22$ by using the nearer end. In polar coordinates the Jacobi equation gives
$$
                J(l)\ge\frac{\sinh(\gamma l)}{\gamma},
                             \qquad \gamma=\sqrt{.025},
$$
by integrating $J''-\gamma^2J\ge0$ with the positive kernel. Thus path length is bounded below by distance in the hyperbolic plane of curvature $-.025$. The two model endpoints have distance $d$ with
$$
                  \cosh(\gamma d)=1+\tfrac32\sinh^2(\gamma s).
$$
For example this follows in the unit hyperboloid model using $(\cosh(\gamma l),\sinh(\gamma l)\cos\theta,\sinh(\gamma l)\sin\theta)$, dividing lengths by $\gamma$. The Lorentz product gives the hyperbolic cosine of distance by sending one endpoint to the origin of polar coordinates. The last right side exceeds $1.05282368$ whereas $\cosh(\gamma D)<1.05282344$. These comparisons follow from the cosine hyperbolic series through degree ten and the remaining geometric majorant with ratio $.4^2/(11\cdot12)$, using $2\sinh^2 z=\cosh(2z)-1$.

## 2. The convex comparison at zero twist

On the untwisted shell take a point and three others at intrinsic distances at most $s_*<1.3$ from it. Two of the three have intrinsic distance at most $\sqrt3\,s_*$. To see this first use smooth convex approximations as in the [cap smoothing](R940-smooth-rotating-end-caps-with-connected-flat-entrances-and-full-reach.md). They are convex since the mollified defining function in the relevant neighborhood is the convolution of distance to the convex core minus $b$. The curvatures have absolute value at most $1/b+o(1)$. The approximations converge in $C^1$ charts and hence in their intrinsic distances under the nearby transverse graph identifications.

On the smooth approximations take three minimizing geodesics from the common point. Two of their starting directions have angle at most $2\pi/3$. A point at distance zero can be handled immediately. The geodesic exponential on a tangent disk of radius $1.4$ does not increase lengths. Indeed the angular Jacobi factor stays positive there by the curvature upper bound and comparison with $\sin(1.1l)/1.1$, and is at most $l$ by concavity. Applying this contraction to the straight segment between the two tangent vectors bounds the intrinsic distance by the Euclidean cosine formula, at most $\sqrt3$ times the maximum of the three radii. Pass to the limit to obtain the assertion.

## 3. Loss under Hausdorff perturbations

Put $\delta=.0002$, $a_*=1-\delta/.97$, $c_*=1-\delta/1.01$, and $\tau=.000201$. Nearest projection from a surface within distance $\delta$ onto a surface of reach $R>\delta$ multiplies curve lengths by at most $(1-\delta/R)^{-1}$. Indeed the two normal ball inequalities at projected points $p,p'$ give
$$
       (q-q')\cdot(p-p')\ \ge\ (1-\delta/R)|p-p'|^2
$$
for points $q,q'$ above them.

We will need a short return-path estimate. Project a point $p$ of either surface onto the other, obtaining $q$, and back to the first, obtaining $p'$. If the first has reach $R\ge .97$, then
$$
       \delta^2\ge |p-q|^2\ge(1-\delta/R)|p-p'|^2 .
$$
This follows by expanding at $p'$ and using the tangent ball inequality there. Project the chord from $p$ to $p'$ onto the first surface. Its points are at distance at most half the chord length from that surface, less than $\delta$. Therefore the intrinsic distance from $p$ to $p'$ is at most $\delta/a_*^{3/2}<\tau$. This sharper estimate avoids charging two full Hausdorff errors for a return.

Now project $O,A_i$ onto the first replacement, transport by any proposed registration to the second replacement, and project onto the convex reference shell. If the two replacements have relative metric error at most $e=.0001$ to a common metric, intrinsic distances between them in either order increase by at most
$$
                       q_*=\sqrt{(1+e)/(1-e)}.
$$
The three final radial distances are at most $s_*=q_*s/(a_*c_*)<1.3$. Each of the three opposite distances is at least
$$
                 a_*\left(c_*(D-2\tau)/q_*-2\tau\right).
$$
Indeed the opposite distances on the first replacement must be at least $c_*(D-2\tau)$ by projecting back to the initial sheet. After transport they are at least that divided by $q_*$. Projecting onto the convex reference and using the return estimate again gives the claim.

But
$$
          a_*\left(c_*(D-2\tau)/q_*-2\tau\right)>2.04491,
                     \qquad \sqrt3\,s_*<2.04486 ,
$$
by direct substitution and squaring. This contradicts Section 2 and proves the unmarked assertion.

## 4. Two paths using the twelve labels

For the [local marks](R940-twelve-local-rigid-disks-still-give-both-changes-on-the-equal-integral-twist.md) on the [equal-integral branch](R940-two-moving-sides-give-a-whole-twist-with-both-integrals-fixed.md) put $t_1=.2019$, $t_2=.4318$, $l_i=b/\sqrt{1+t_i^2}$. Use one fixed end and one fixed sign of the transverse coordinate. The initial chords from I to III and from II to III have respective lengths
$$
 \begin{split}
       &\sqrt{l_1^2+(t_1l_1-t_2l_2)^2+(1.10+l_2)^2}>2.26496,\\
       &1.10+2l_2>2.95449 .
 \end{split}
$$
At zero twist the [interval calculation](../scripts/r940_twisted_box_with_two_integrals.js) gives $.55753154<k<.55753175$. Starting at I, descend along the core depth distance $k$ while maintaining its normal direction on the cylindrical part of the rounding. Finish on the sphere of the lower corner by a great circle to III. That shorter arc stays in the corner normal cone since its endpoints do and its directions are positive linear combinations of them. From II to III take the circular rounding at the upper edge to the axial normal, go depth distance $k$ on the plane, and reverse the circular rounding at the lower edge. The two lengths are
$$
 \begin{split}
             &k+b\arccos(t_1t_2l_1l_2/b^2)<2.06472,\\
             &k+b(\pi-2\arctan t_2)<2.90716 .
 \end{split}
$$
The angle bounds can for example be checked by the alternating cosine series through degrees fourteen and sixteen at the proposed upper angles after subtracting $k$ and dividing by $b$. For the second use the angle cosine $(t_2^2-1)/(t_2^2+1)$. In both cases the path on the actual convex box is shorter than the initial chord by much more than the registration tolerance. These marked tests also persist under sufficiently small $C^1$ graph changes with the marks followed.

The two failures concern different data. Moving the intermediate labels alone can invalidate the last path comparisons, but leaves the preceding four-point obstruction intact. To continue a twisting construction with those initial positions one can instead seek an intermediate wall with distributed negative curvature and sufficient intrinsic transverse length, avoiding the prescribed convex intermediate geometry.
