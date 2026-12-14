# An exact two-chord test on mirror curves at one fixed induced metric

**Proved.** Take a continuous family in $C^2$ of embeddings of one fixed surface inducing one and the same metric, with reach at least $R>0$. Suppose a fixed material reflection is realized throughout by a plane reflection and let $s$ be common arclength on a regular mirror arc. Choose its direction and a continuous orientation of its image plane. Write $k_t(s)$ for signed planar curvature in these conventions and $K(s)$ for intrinsic Gaussian curvature. One reference embedding at time $t_*$ supplies $k_*$ and $K$.

Consider any three ordered labels on the arc cutting out two successive intervals $I_1,I_2$ of lengths $0<h_i\le\pi R$. Write their successive directed chords as complex numbers $p_t,q_t$ in oriented orthonormal coordinates in the image plane. We will enclose their turn $\arg(q_t/p_t)$ using just the reference and $R$. The test accounts for the common endpoint of the two chords and can use intervals of unequal lengths.

## Signed curvature bounds

At a mirror point the tangent along the arc and the transverse tangent are principal directions, by reflection symmetry. The normal belongs to the mirror plane and the arc is a geodesic. Thus $K$ is the product of the signed tangential and transverse principal curvatures, with the same normal convention. This intrinsic product is available even when the same metric is only $C^1$ in coordinates. Indeed smooth local approximations of each embedding converging in $C^2$ give $C^1$ convergence of the first forms and uniform convergence of the curvature products. In the intrinsic curvature formula, the connection coefficients converge uniformly, their derivatives in distributions, and the factors of the metric multiplying the derivatives converge in $C^1$. Thus the common intrinsic curvature density in distributions recovers the continuous product.

The empty-ball inequalities of the reach bound imply both absolute curvatures are at most $1/R$. At each fixed $s$ with $K(s)\ne0$ the sign of $k_t(s)$ cannot change with time. Therefore
$$
 \begin{array}{c|cc}
       & l(s)& u(s)\\\hline
  K\ne0,\ k_*>0 & R|K| & 1/R\\
  K\ne0,\ k_*<0 & -1/R & -R|K|\\
  K=0           & -1/R & 1/R
 \end{array}
 \qquad l\le k_t\le u .                                                   \tag{1}
$$
The last row matters on zero sets of positive measure. An isolated zero contributes nothing to an integral. If additional signed information is known, the bounds there can be narrowed.

## Monotonicity up to a half-circle

For any measurable $w$ with $|w|\le1/R$, define
$$
 A_w(s)=\int_{s_0}^s w(v)\,dv,\qquad
 P_w=\int_{I_1}e^{i A_w(s)}\,ds,\quad
 Q_w=\int_{I_2}e^{i A_w(s)}\,ds,
 \qquad T(w)=\arg Q_w-\arg P_w ,
$$
where $s_0$ is the common label. Use the argument lifts from $w=0$ by radial interpolation. On an interval $I$ of length $h\le\pi R$ the chord $Z=\int_I e^{iA_w(s)}\,ds$ satisfies, in local arclength $0\le s\le h$,
$$
 \Re\big(e^{iA_w(s)}\overline Z\big)
       \ \ge\ \int_0^h \cos((s-y)/R)\,dy
       =R\left(\sin(s/R)+\sin((h-s)/R)\right).
$$
Indeed the absolute angle difference is at most $|s-y|/R\le\pi$. The lower bound is positive in the interior. Integrating gives $|Z|\ge 2R\sin(h/(2R))$. The direction at the shared endpoint is $1$, so the lifts belong to $[-\pi/2,\pi/2]$.

If $w_1\le w_2$, interpolate them linearly. The derivative of $\arg Z$ is the integral of the angle derivative against $\Re(e^{iA_w(s)}\overline Z)/|Z|^2$. On the right interval the angle derivative is nonnegative and on the left it is nonpositive. Thus $T$ is increasing. In particular the possible turn is in the closed circular image of
$$
                         [T(l),T(u)].                                   \tag{2}
$$
Both endpoints are attained by the model curves under just the measurable planar curvature bounds, without imposing any condition on the rest of the surface. For the surface this is a necessary test.

## Displacement from an observed triple

Suppose the three labels are compared in the same oriented plane with three specified positions of successive nonzero chords $p,q$. An arbitrary common translation and rotation may be used before the comparison. Let $a$ bound the three Euclidean position errors, and set
$$
 r_-=\frac{2R\sin(h_2/(2R))}{h_1},\qquad
 r_+=\frac{h_2}{2R\sin(h_1/(2R))}.
$$
Then
$$
           a\ \ge\
 \min_{\substack{r_-\le r\le r_+\\T(l)\le\tau\le T(u)}}
 \frac{|q-r e^{i\tau}p|}{1+r+|1+r e^{i\tau}|}.                        \tag{3}
$$
Indeed the new ratio of chord lengths is in this range and the new second chord equals $r e^{i\tau}$ times the new first chord. Write the three errors as $d_1,d_2,d_3$. The change in the numerator's complex residual is $d_3-(1+r e^{i\tau})d_2+r e^{i\tau}d_1$. Its modulus is bounded by $a$ times the denominator. In fact the independent three error disks map onto the complete disk of that radius. Consequently the right side is the exact minimum displacement for the relaxed complex ratio constraint when it is below $\min(|p|,|q|)/2$. In this case the chords cannot collapse.

A simpler bound uses the circular distance $d\in[0,\pi]$ of the observed turn to (2),
$$
                       a\ge \tfrac12\min(|p|,|q|)\sin(d/2).
$$
Indeed at smaller displacements each chord direction changes by at most the arcsine of twice the displacement divided by its length. In an unoriented comparison both choices of the observed plane orientation must be included.

For two equal short lengths $h$ an alternative estimate needs only two antiderivatives of the curvature bounds. For any angle on such an interval with derivative bounded by $1/R$, write $\bar A$ for its mean. Then
$$
   |\arg Z-\bar A|\le
      \arctan\!\left(\frac{(h/R)^3}{144(1-(h/R)^2/24)}\right)
$$
with consistent argument lifts. The angle variance is at most $h^2/(12R^2)$ by integrating the squared pair differences and $|A-\bar A|\le h/(2R)$ by averaging absolute pair differences. After rotation by $-\bar A$, the real part of $Z/h$ is at least $1-h^2/(24R^2)$, and the imaginary part in absolute value at most $(h/R)^3/144$ by subtracting the mean-zero linear term from the sine. The difference of the two means equals
$$
                 \frac1h\int_{s_0-h}^{s_0+h}
                           (h-|s-s_0|)\, w(s)\,ds .
$$
Thus one may enlarge the resulting mean-turn interval by twice this arctangent before using the displacement test.

The signs in (1) exploit a continuous path of exact isometries through the specified reference. A finite uniform error on the first forms alone does not give (1) with the reference curvature. The argument does not assume or establish convergence in $C^2$ from a reach bound and spectral convergence alone.

## Persistence on a positive patch under uniform metric refinement

**Proved.** Let the reference on a closed material sphere be a $C^2$ embedding, of class $C^{2,1}$ near the mirror segment in question, inducing $H$. Consider a sequence of families of embeddings with reach at least $R$, continuous in position in time, with
$$
  (1-\epsilon_j)H\le G_{j,t}\le (1+\epsilon_j)H,\qquad \epsilon_j\longrightarrow0
$$
uniformly. Use the same material and plane reflections throughout. Take a closed subarc $J$ in an open positive-curvature patch of the reference. Suppose some time in each family recovers the reference on this mirror in the uniform limit, with the indicated plane orientation. In fact it suffices that a fixed ordered triple strictly inside $J$ has the reference sign of turn at that time, with total reference length less than $\pi R$.

At any sequence of times, pass to a uniformly convergent subsequence of the positions after translation. In the limit the mirror is parametrized by reference arclength, with $|k|\le1/R$ a.e. On $J$ its signed curvature has strictly the reference sign a.e. Thus (2) and its displacement consequences persist for subsequential limits with the relaxed bounds $[-1/R,1/R]$ everywhere, strengthened on $J$ by this sign. Several disjoint such arcs may be used. There is no uniform assumption on derivatives in time or on continuity of second derivatives in space.

Here are details at low regularity. Denote the distance of $H$ by $d$. Existence of a position limit $Y$ follows from the upper Lipschitz estimate. The short-chord estimate for reach gives, for small $d(x,y)$,
$$
  2R\sin\!\left(\frac{d(x,y)}{2R}\right)\le |Y(x)-Y(y)|\le d(x,y).
$$
Indeed apply the estimate to the actual chord and intrinsic distance first, then let the spectral errors go to zero. Locally $Y$ is $C^{1,1}$ in the original labels. To see this, take coordinate points $x-h,x+h$ and their intrinsic midpoint $m$ along a minimizing geodesic of $H$. Its length $L$ is $O(|h|)$, and $|m-x|=O(|h|^2)$ by the bounded Christoffel symbols in a smaller chart. The Euclidean parallelogram identity gives
$$
 \left|Y(m)-\tfrac12(Y(x-h)+Y(x+h))\right|^2
 \le L^2/4-R^2\sin^2(L/(2R))=O(|h|^4).
$$
The same order holds with $x$ in place of $m$. Mollifying the second difference bound gives locally bounded Hessians and hence $C^{1,1}$. The chord estimate now implies $dY^TdY=H$. The unit-speed mirror is geodesic in $H$. On any sufficiently short subinterval of length $b$ its chord has length at least $2R\sin(b/(2R))$. At a differentiability point of its Lipschitz unit tangent $V$ the squared chord length is $b^2-|V'|^2 b^4/12+o(b^4)$, by integrating $1-\frac12|V(s)-V(t)|^2$ twice. This proves the curvature bound on the mirror itself.

The product of the principal curvatures of $Y$ equals the continuous reference $K$ a.e. Use smooth approximations converging locally in $C^1$ and $W^{2,p}$ for all finite $p$. The connection coefficients converge in $L^p$ and their derivatives in distributions. In the Gauss equation any derivative multiplied by a metric coefficient can be integrated by parts once, since the metric coefficients converge in $W^{1,p}$. All quadratic terms converge in $L^1$. This proves equality of the curvature densities. On a smaller tangent graph of $Y$ with height $f$ the identity gives
$$
 \det D^2 f=K(1+|\nabla f|^2)^2\ge c>0
$$
a.e. The graph change of coordinates is locally bi-Lipschitz. The gradient of $f$ has bounded dilatation because $D^2f$ is bounded. By [Lewicka, Mahadevan and Pakzad, Corollary 6.6, p. 55](https://www.numdam.org/item/AIHPC_2017__34_1_45_0.pdf#page=11), $f$ is locally convex or locally concave, with a single sign on a smaller disk. The Hessian with that sign is bounded below by a positive multiple of the identity a.e. by the determinant estimate. Subtracting a small positive quadratic and mollifying gives the corresponding strong convexity inequality on every line in the disk. In particular it holds on the mirror line in the tangent plane, since the two reflection eigenspaces there are one-dimensional. The mirror curve therefore has one strict curvature sign a.e. in that neighborhood. Overlaps propagate the sign along $J$. This argument avoids inferring a bound along a specified line from an a.e. two-dimensional curvature identity alone.

For the fixed test triple in $J$, the signed determinant of its chords in a limit cannot vanish. Integrate the sine of the tangent angle difference over the two successive intervals. It has one strict sign by the preceding result and the length restriction. If at a sequence of times the limiting sign were opposite to the reference one, continuity of the determinant in each family would supply intermediate times with zero determinant. Extracting a subsequence at those times contradicts the same argument. This proves the assertion, including the case where only the sign at the anchoring time was given.

## A positive meridian arc of the physical comparison at clock 71

**Proved by interval evaluation.** Fix $R=.298645$. Consider either of the following two comparisons, separately.

* Use the [forty-interval Cartesian motion](../scripts/r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds.py) at clocks $30,35,71$ with its stated accumulated changes.
* Use that same input followed by the [three levels of physical corrections](../notes/R940-a-fourth-physical-pose-as-the-frozen-comparison-and-successive-independent-position-fields.md) at clocks $30,35$ and just the first at clock $71$.

Use the induced metric of the indicated $71$ as fixed metric, the mirror $x=0$ in the same oriented coordinates $(y,z)$, and the segment on its positive $y$ side. A path through the indicated $71$ with exact first form and reach at least $R$ must differ from the specified observations by the following amounts. The same lower bounds hold for the liminf of the displacements under uniform refinement in the preceding section, including anchoring by the sign on the short arc. Only a regular reference patch near this segment is needed for the local comparisons. The statement for an induced metric presupposes regularity. It gives no separate global tube assertion for the corrected positions.

Take the three fixed material labels
$$
                  v=.01712,\quad .07326,\quad .10979 .
$$
At a pose compared with $30$, the maximum displacement of these three labels is **greater than $.000292$**. At a pose compared with $35$ it is **greater than $.000278$**. One may use any orientation-preserving planar alignment. The bounds concern approaches with the specified fixed metric, mirror and anchoring sign. They do not rule out a finite one-ppm fit or a different metric.

### Evaluation and comparison

[Program](https://github.com/Rogerhu12/math-research-public/blob/6602b25a9c17876970620b4dcd4d784c582eb783/topics/visible-flex-new-mechanism/scripts/r940_the_short_positive_turn_on_one_mirror_with_three_physical_labels.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/6602b25a9c17876970620b4dcd4d784c582eb783/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 6602b25a9c17876970620b4dcd4d784c582eb783, [run 49385677252, job 151995952874](https://github.com/Rogerhu12/math-research-public/actions/runs/49385677252/job/151995952874). The output mirror-triples.json has SHA-256 8fb88ceaf277d5b189f1088e78bda2aaa7afa46b0472699e2548a2f9f42b510d. Archive 16805038825 has SHA-256 02f449092d06009154364d2dbe046814a49435c982ae5b18a2c3289ff26706a8.

The workflow fixes the input scripts, parameters and parent archives. In the second comparison use the three stored arrays of retained.npz from run 49376701952 with SHA-256 4eab65b6a04e6480dba0492c0d99ab4f77ec4dd591123932fa8247f6e1e82468. For a precise real interpretation, take the array entries and the three amplitude vectors from initialize as exact binary64 values. The amplitude SHA-256 values for little-endian doubles, in order of use, are

* c07ff2b4cdf125c6677c4d8e178c66ee32183f916fb3993d2bd24ca57b029186
* 79973ff0451352dc4736c8750e90abfef09c852aae3446a9c44e79bd7df31789
* c2475ee86c35602fdc69fbbefee99c47a99dca77aae821170d8b17029f1d03dc.

The radial spline coordinate uses exact decimal constants $.58,.42,.012$ as in the linked definition, and the diagonal coefficient unit is exactly $10^{-7}$. At the last angular endpoint of panel $239$ use the existing polynomial enclosures of positions and angular second derivatives. Take radial derivatives directly from the radial quintics. The even mirrored angular cubic with end coefficient $a$ and neighboring coefficient $b$ has endpoint value $(2a+b)/3$ and angular second derivative $2(b-a)(2n_\phi/\pi)^2$ before multiplication by its amplitude. The reference additionally identifies the two horizontal coordinates under angular reversal. In each correction, multiply the incoming jets by the diagonal factors and add the spline jets at the original labels. Only the $y,z$ components enter here.

Write $a,l,p,r,b$ for the five successive labels
$$
             .01712,\quad .07223,\quad .07326,\quad .07415,\quad .10979 .
$$
Intersect each of the four intervals with each original radial span, divide every nonempty piece of length $h$ into the number of equal cells used by run (at least eight, approximately $140000h$), and use closed balls for the full cells. A cell meeting a transformed spline knot uses a hull over both polynomial pieces. These evaluations use Arb with at least 150 bits. For both comparisons the reference speed exceeds $.1$ and the successive lengths are enclosed by
$$
 .10487\pm .00000530,\qquad
 .002302\pm .000000311,\qquad
 .0020050\pm .0000000728,\qquad
 .10519\pm .00000830 .
$$
On $J=[l,r]$, writing $X$ for the reference in $(y,z)$, the enclosures give
$$
 \frac{\det(X_v,X_{vv})}{|X_v|^3}>.00346,\qquad
                       \det(X_v,X_{\phi\phi})>.56507 .
$$
The meridian and transverse directions are principal by reflection. The two determinants test the two second derivatives against the same planar normal. Hence $K>0$ throughout this closed arc and, by continuity, a neighborhood of it.

Use $k\ge0$ on $J$ and $k\ge-1/R$ outside it. Write $h_0,h_1,h_2,h_3$ for the four lengths. For the two observed successive chords from $a,p,b$, the lower model in (2) gives
$$
 T(l_{\rm model})=-F(h_0,h_1)-F(h_3,h_2),\qquad
 F(h,d)=\arctan\frac{2R\sin^2(h/(2R))}{d+2R\sin(h/(2R))\cos(h/(2R))}.
$$
Indeed each chord integrates one straight piece adjoining a radius-$R$ circular piece. The interval evaluation using the unrounded lengths gives $T(l_{\rm model})>-.3446714$. The upper model is constant $1/R$, giving turn less than $.36$. The observed chord products have positive real part. For both sets of positions their turns and lengths obey

| Clock | Observed turn less than | Both chord lengths greater than |
|---|---:|---:|
| 30 | $-.3556302677$ | $.1066084$ |
| 35 | $-.3551037559$ | $.1066090$ |

There is no angular wrap. The simpler displacement bound after (3) gives the assertions. For example, at $30$ use $\sin x\ge x-x^3/6$ at $x=(.3556302677-.3446714)/2$. The same calculation with $.3551037559$ works at $35$. The directly printed prices in the run use a coarser display of the final balls. The bounds here use the separately enclosed turn and chord lengths.
