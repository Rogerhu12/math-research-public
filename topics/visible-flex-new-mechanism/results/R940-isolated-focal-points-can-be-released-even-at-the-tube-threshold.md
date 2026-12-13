# Isolated focal points can be released even at the tube threshold

**Proved.** In the [fixed-middle infimum without the three mirrors](./R940-only-active-geometry-can-support-a-positive-floor-on-the-fixed-middle-sphere.md), consider a minimizing sequence with uniform strict margins for diameter and both displacement tests. The tube is allowed to be at the threshold $R=.298772$. Here is a sufficient condition for zero infimum. In particular the reach of the limiting shapes is now allowed to equal $R$.

Center the poses as in that problem and write $E$ for the whole error of the particular movie. For a pose $Y$ record the following two closed sets, taking closures over its compact range of data:
 
* $(x,w,z)$, with $x=Y(p)$, $v$ a unit material vector at $p$, $w=dY(v)/|dY(v)|$ and $z=|dY(v)|^2-1$.
* $(x,n,y,u,a)$, where $x,y$ are distinct points on the image, $n$ either unit normal at $x$, $u=(y-x)/|y-x|$ and
$$
                      a=2R|n\cdot(y-x)|/|y-x|^2 .
$$
Include the closure at coincident points. The entries $a$ are at most one by the normal ball criterion. For a smooth pose the diagonal entries arise from absolute normal curvatures times $R$ by Taylor expansion.

Take joint Hausdorff limits along arbitrary single poses on subsequences, also limiting $E$ to $e_*$. These pairs of records form a compact set by boundedness and diagonal extraction. Suppose, if $e_*>0$, that in **each** such limit

1. All entries $a=1$ have $x=y$ and their base sites form a finite set.
2. At each such site $x$, a real symmetric form $B_x$ on its tangent plane satisfies
$$
 B_x[w,w]<0\quad (z=e_*),\qquad
 B_x[w,w]>0\quad (z=-e_*).
$$

Then $e_*=0$. Condition 2 is automatic at a site carrying just one sign or neither. It is also automatic if the physical lines for the two signs there are orthogonal, in particular under $C^1$ convergence of parametrizations to immersions. Thus with $C^1$ compactness and strict observation margins, a positive floor requires a limiting pose record with a separated tight chord or infinitely many focal sites. The records include concentration of curvature invisible in the Hausdorff limit of the shapes. No convergence of curvature fields is assumed.

The tangent plane used here is unambiguous. A limit of the unmarked images has a $C^{1,1}$ structure of reach at least $R$ by the [signed-distance argument](./R940-only-the-unmarked-Hausdorff-limit-family-needs-a-uniform-tube-margin.md). Limits of normals are normals by the limiting ball inequalities, and all tested lines at the site are tangent. A limiting $u$ with $x=y$ is tangent by the ball inequalities as well.

## A continuous ambient correction before heating

Suppose $e_*>0$. We will choose bounded smooth spatial fields $V$ with uniform bounds on derivatives, allowed to depend continuously on pose along each movie. Write $S_V(w)=2w\cdot DV(x)w$. For a second-record entry use
$$
              T_V=-n\cdot DV(x)n+2u\cdot DV(x)u
$$
on the diagonal. For the change $P=\operatorname{id}+\sigma V$, $\sigma>0$, the transformed price at a chord has the formula, with $b=y-x$,
$$
 a'=\frac{2R|n\cdot b+n\cdot DP(x)^{-1}(\sigma V(y)-\sigma V(x)-\sigma DV(x)b)|}
               {|DP(x)^{-t}n|\ |P(y)-P(x)|^2}.
$$
In particular the denominator divided by $|b|^2$ is $1+\sigma T_V+O(\sigma|b|+\sigma^2)$ and the extra numerator after division by $|b|^2$ is bounded by $C\sigma$ times the maximum of $\|D^2V\|$ on the chord. For affine fields around a tight diagonal entry the first derivative of $a'$ is exactly $-T_V$. These estimates are independent of the material maps.

For one limiting pair of records, take small disjoint balls about the finitely many sites. At each site extend $B_x$ by a sufficiently large negative eigenvalue on the normal, setting mixed components to zero. Scale the tangential part first so that $2B_x[w,w]$ is at least $40$ on the lower tests there and at most $-40$ on the upper tests. Absent signs impose no constraints. Choose the negative normal entry so $T_V\ge40$ for every tangent $u$ when $DV=B_x$ extended in this way. Take
$$
                  V(y)=\chi(|y-x|) B_x(y-x)
$$
in that ball, zero off the balls. The smooth cutoff is one on a smaller concentric ball, between zero and one and vanishes before the outer boundary. Its radial derivative satisfies $|r\chi'(r)|\le\epsilon$ for any prescribed small positive $\epsilon$, by a cutoff on a long logarithmic interval. Choose the outer radius first sufficiently small that all upper tests in it have $2B_x[w,w]\le-30$, by compactness (or there are none). Then take $\epsilon$ so small that **all** upper tests have $S_V\le .01$ including transitions. No constraint is needed on lower tests in a transition. On a neighborhood of every tight second-record entry $V$ is affine, $T_V>30$, and on the lower tests there $S_V>30$.

Here and below neighborhoods of chords can be chosen with their entire straight segments in the affine balls. These conclusions with slightly weakened constants persist for nearby records, replacing the extremal tests by $z\ge E-\eta$ or $z\le-E+\eta$ and the tight chords by $a\ge1-\eta$, for some $\eta>0$. For the lower assertion include **all** lower tests whose sites are within $\eta$ of either end of such a chord. Indeed a failure as the record distance and $\eta$ tend to zero would give a failure in the limiting records. Use a finite subcover of the limit records, reducing $\eta$ uniformly, so all sufficiently late movies are covered. Include also a zero-field choice near the exact middle, where both the tests and the near-tight chords are absent by the fixed strict middle bounds. Its record neighborhood may use a smaller $\eta$.

The record of a smooth movie varies continuously, by Taylor expansion at the diagonal. Choose a continuous partition of unity in time on the first half, using just the zero choice at the middle. Convex combinations of the finite fields preserve the assertions at each current record. In particular on each near-tight chord the field is affine along and near the chord with $T_V>20$, because this is true for every field of positive weight. For all sufficiently small $\sigma$ this gives
$$
 \begin{array}{ll}
      a'\le 1-10\sigma & (a\ge 1-\eta),\\
      a'\le 1-\eta/2 & (a<1-\eta),\\
      S_V\le .05 & (z\ge E-\eta),\\
      S_V\ge20 & (z\le-E+\eta\text{ within }\eta\text{ of a near-tight endpoint}).
 \end{array}                                                         \tag{1}
$$
We keep the affine changes at these low-error poses, tapering only the heat step and final contraction as in the uniform decrease proof. This distinction preserves the tube even on low-error parts of the path.

## Localizing the expansion

Here are details to ensure the order of the small constants causes no loss in (1). Use the expansion of the [uniform decrease theorem](./R940-only-active-geometry-can-support-a-positive-floor-on-the-fixed-middle-sphere.md) only off the protected points described below. In selecting its Hessian allowances use an initial reach of $R/(1-\eta/2)$ and a final bound $R/(1-\eta/4)$, decreasing $\eta$ to be less than $.1$. This use of an improved initial bound is **only for individual chords in the second row of (1)**. The ambient change estimate there is chordwise, obtained by Taylor expansion between endpoints. Use the actual bound $R$, or $R/2$ while making estimates, for all graph constants. Take $C_0\ge1$ sufficiently large that after the ambient correction the squared speeds everywhere are at least $1-E-C_0\sigma$. Choose $0<\beta<1/(C_0+10)$ first. Use the finite-color construction with
$$
        c=m s_0^2/5,\qquad \sigma=\beta c h^2
$$
in the notation of its ordering of constants. Require upper losses and negative lower budgets to sum separately to less than $\beta m s_0^2/20$ in units of $h^2$. This is possible since $s_0/D$ there is independent of the terminal loss tolerances. Fix those tolerances, then $D$ and then the heat coefficient, all before $h$. Thus the switches on full covered lower tests increase squared speeds by at least $3ch^2$ relatively and on upper tests by at most $.5\sigma$. On any omitted lower test the total decrease from switches is at most $.5\sigma$ relatively. This also holds if any subset of the switches is omitted, provided full coverage is used for the first conclusion.

Apply (1), then the [material heat step](./R940-a-uniform-short-time-material-heat-flow-for-all-the-nearly-isometric-thick-spheres.md) with time $\gamma h^2$ small enough to cost at most $.05\sigma$ in the squared speeds. Use the original pose error for the taper as in uniform decrease. The upper error before expansion is at most $E+.12\sigma$, the lower error at most $E+C\sigma$ for a fixed $C$. Consequently the test threshold $E-h$ and the two-line compactness proof there apply without change (the limiting bounds are the same).

We need a local lower estimate. In the old spatial $\eta$-neighborhood of any endpoint $x$ with $a\ge1-\eta$, the corrected squared speeds are at least $1-E+18\sigma$ for small $h$ by (1), using the fixed gap on the other directions. After heating, on the old spatial $\eta/3$-neighborhood the bound is at least $1-E+15\sigma$. To verify this, about any material point of that smaller region take a fixed small material ball mapped into the larger region by the uniform original speed bound. Use a smooth material bump equal to one at its center supported there, with uniform first and second derivative bounds. The initial lower bound is at least
$$
        1-E-C_0\sigma+(17+C_0)\sigma\,\mathrm{bump}
$$
for a uniform $C_0$. Subtract $C_1 t$ in heat time. At a first lower contact one must account for the gradient of this barrier in the simple and repeated singular-value calculations. We give this detail next.

Use the **logarithm** of the smaller singular value $\mu$, and a smooth scalar lower barrier $l$. At contact $\nabla\mu=\mu\nabla l$ when simple. In the frame of (4) of the heat proof, relabel the first speed as the tested smaller speed $r$ and the other as $s>r$. Put $d=u^1_{11}$, $f=u^1_{12}$, $p=u^1_{22}$, $q=u^2_{11}$, $b=u^2_{12}$, $k=u^2_{22}$. Directly tracing the eigenvalue second derivative and the coefficient derivative gives, up to a uniformly bounded curvature term,
$$
 (\partial_t-a\Delta)r =
 a\left\{ \frac{r(f^2+q^2+p^2+b^2)+2s(fq+pb)}{s^2-r^2}
                 -\frac{2(d+b)(d+p)}{r+s}\right\}.
$$
Here the coefficient derivative is along direction one, hence no $k$ term. The $p,b$ part after subtracting the $bp$ term equals $r(p+b)^2/(s^2-r^2)$. The $f,q$ part is bounded below by $-f^2/r$ by completing the square. The remaining mixed term $-2d(p+b)/(r+s)$ is absorbed by the positive square at a cost bounded by $C d^2$, uniformly up to coalescence. Thus the result is bounded below by $-C(1+|\nabla l|^2)$, also after passing to $\log r$. At a repeated speed the derivative of the full Gram tensor equals the derivative of the scalar barrier $e^{2l}$ times the identity, by testing all directions. The Christoffel formula gives $|\nabla dU|\le C|\nabla l|$. The fixed-unit-direction computation of the heat proof then has the same lower bound. Take $l$ to be half the logarithm of the displayed squared barrier minus $C_1t$ in logarithmic units. Its spatial derivatives through order two are $O(\sigma)$ uniformly. The maximum principle with $C_1$ fixed large (starting infinitesimally below) proves the claimed local estimate by reducing $\gamma$ if necessary before choosing $h$. All constants for these estimates are uniform over the movies.

Now in the expansion grid of the uniform proof omit the assignments near the set of near-tight endpoints. More precisely at each reference time omit centers within $\eta/6$ of an endpoint with $a\ge1-\eta$. Every retained center stays away from **all** endpoints with $a\ge1-\eta$ by at least $\eta/8$ on a time neighborhood, by compactness of the chord records and closedness of this threshold. For omitted centers, lower speeds after heat in their spatial $10h$-balls have the strict estimate above at the reference time, since the total position change up to that step is $O(h)$. On a time neighborhood they have at least $1-E+14\sigma$ by continuity (use slightly larger balls at the reference time). Intersect these neighborhoods with the ones in the expansion proof, and use its finite time stars and switches. Every lower test failing this strict estimate thus still receives a full core. A lower test with that strict estimate can tolerate the negative budget even with no full core. The upper estimate applies on all tests. During the switches the endpoints with $a\ge1-\eta$ and their normals are untouched, since heating only relabels and the supports miss a fixed neighborhood. All other chords retain the specified improved bound by the Hessian allowances. In particular the graph estimates used along the way are valid inductively.

Finally contract by the tapered factor $1-\sigma$ of the uniform proof. All tested poses have full taper. Chords in the first row of (1) retain strict room since their prices increase at most by $1/(1-\sigma)$. All other chords have the fixed room just obtained. The upper tested speeds gain at least $.7\sigma$ in squared-error units after including (1), expansion and contraction. Lower tests outside the strict local estimate start the switch step at squared speeds at least $1-E-(C_0+.1)\sigma$. They gain at least $3ch^2$ relatively before the contraction, hence exceed $1-E+\sigma$ at the end for all small $h$. Lower tests with the strict local estimate can afford both the negative budget and the contraction. Untested signs have room $h$ against changes $O(h^2)$. All changes of positions tend to zero uniformly, so the stated strict diameter and displacement margins persist.

Restore centering, reverse-time exchange and finite polynomial approximation at the exact middle as in the uniform proof. There is a strict reach margin after the contraction and room to keep an error decrease of at least $.4\sigma$. The choice of a single sufficiently small $h>0$ works on the tail, contradicting positive infimum. This proves the claim.

In particular this argument has not inferred a strict tube from the absence of a separated chord. It uses the signed length tests and the isolation hypothesis to open the focal constraint before using any oscillatory change. The hypotheses on the limiting records and observations for the actual infimum remain open.
