# Signed normal centers, gradient extension and a second-moment condition for a closed tube

Let a bounded set of oriented surface data consist of points $p$ and unit normals $N_p$ in Euclidean three-space. Fix $R>0$, and write $C_\pm=\{p\pm RN_p\}$. In the closed-surface statements the positive sign denotes the exterior. Flipping every normal gives the same tests. All the tests below use the same physical time.

## What separation of opposite centers gives exactly

The following conditions are equivalent.

1. Every center in $C_+$ is at distance at least $2R$ from every center in $C_-$.
2. There is a globally $C^{1,1}$ function $F$ with $F(p)=0$, $\nabla F(p)=N_p$ and $\operatorname{Lip}(\nabla F)\le 1/R$.

Indeed the two Taylor bounds from given jets are
$$
 R/2-|x-(p+RN_p)|^2/(2R)\le F(x)\le -R/2+|x-(q-RN_q)|^2/(2R).
$$
Comparing at the midpoint of the displayed centers proves necessity. Conversely, define
$$
 l=\max\{-R/2,\ R/2-\mathrm{dist}(x,C_+)^2/(2R)\},\qquad
 u=\min\{R/2,\ -R/2+\mathrm{dist}(x,C_-)^2/(2R)\}.
$$
The two bounds overlap by center separation. The lower obstacle is $1/R$-semiconvex, the upper obstacle $1/R$-semiconcave. Put $F=\mathrm{conv}(u+|x|^2/(2R))-|x|^2/(2R)$, taking the greatest convex minorant. Convexity of $l+|x|^2/(2R)$ gives $l\le F\le u$. Translating every member of a nearly minimizing convex combination by the same $\pm h$ passes the semiconcavity constant $2/R$ of the function inside the convex envelope to the envelope. Thus $F$ has Hessian between $-I/R$ and $I/R$ in distributions, which gives the claimed sharp Lipschitz bound. The tangent quadratics at each $p$ prescribe the stated jet. At the centers, $F(p\pm RN_p)=\pm R/2$, with zero gradient there. Equality in the one-dimensional Lipschitz gradient bound between these end jets gives, for $|s|\le R$,
$$
 F(p+sN_p)=s-s|s|/(2R),\qquad \nabla F(p+sN_p)=(1-|s|/R)N_p .
$$
In particular any regular compact zero level of this extension with $m=\inf|\nabla F|>0$ has reach at least $mR$: Taylor's inequality bounds each ordered normal chord by $|p-q|^2/(2mR)$. The hypotheses on the complete zero level require separate verification. One can enforce $F=R/2$ far away by including all exterior centers outside a sufficiently large ball in $C_+$. Regularity of the resulting entire zero level, its material metric and its time registration are separate requirements.

In finite data the optimal gradient constant is the maximum over distinct ordered points of $\sqrt{A^2+B^2}+|A|$, where $A=(N_p+N_q)\cdot(q-p)/|q-p|^2$ and $B=|N_p-N_q|/|q-p|$. This follows by expanding the squared distances of both center pairs. These data are a special case of the sharp Whitney $C^{1,1}$ extension formula. [Azagra, Le Gruyer and Mudarra](https://carlosmu.folk.ntnu.no/FormulaeForC11Extension.pdf)

## A stronger test for any closed realization

Choose any two probability measures supported on the supplied positive and negative centers. Let $m_\pm$ be their respective means, $V_\pm=\int|c-m_\pm|^2$ their centered second moments, and $b_\pm=\sqrt{(4R^2-V_\pm)_+}$. Every compact embedded closed boundary of reach at least $R$ realizing these oriented data satisfies
$$
                 b_++b_-\ \le\ 2R+|m_+-m_-|.                 \tag{1}
$$
Neither measure has to correspond to a physical surface point. For specified means in finite clouds, minimizing each variance is a linear program with an optimum on at most four centers in three dimensions.

To prove (1), suppose it fails, put $x=m_+$, and write $d=|m_+-m_-|$. Since both $b_\pm\le2R$, we have $b_\pm>d$. The squared distances of centers to $x$ average to $V_+$ and $V_-+d^2$, both strictly below $4R^2$. There is a center of either sign less than $2R$ from $x$. Signed distance takes the two values $+R,-R$ on these centers, so its value $s$ at $x$ belongs to $(-R,R)$. If $N$ is the normal at the unique nearest surface point, the actual center on the negative side is $x-(R+s)N$. Its distance from every positive center is at least $2R$. Squaring and averaging gives $R+s\ge b_+$. Likewise the actual positive center $x+(R-s)N$ is at distance at least $b_-$ from $m_-$; hence $R-s\ge b_--d$. Addition contradicts the assumed strict violation. Point masses recover the ordinary two-center test as a special case.

There are oriented surface data for which $1$ adds a genuine obstruction. Take two small flat disks through $\pm a e_x$, with corresponding normals $\pm e_y$, for $R<a<\sqrt2 R$. All opposite-sign center pairs have distance at least $2R$. Across the two disks this holds strictly after reducing their radii, and within each disk it holds by orthogonality. Both signs have a two-center distribution with equal weights, mean zero and variance $a^2+R^2<3R^2$. Inequality (1) fails, excluding a closed realization at radius $R$ even though the bounded gradient extension exists. This example uses two open patches.

## A sufficient covering test and an exact completion criterion for the geometry

Enlarge the two center sets while keeping all original centers and global opposite-center separation at least $2R$. Require $C_+$ to contain all points outside some ball. Suppose every point of space lies within $(1+\delta)R$ of one of the two closed center sets, with $0\le\delta<\sqrt2-1$. For the extension above define
$
 m_\delta=1+\delta-\sqrt{4\delta+2\delta^2}.
$
Its compact zero level is a $C^{1,1}$ embedded boundary through every given foot with its actual normal, and has reach at least $m_\delta R$.

Indeed at a zero $x$, choose the nearest center $c$ of either sign and put $d=|x-c|$ and $m=|\nabla F(x)|$. The obstacles give $d\ge R$. At $c$ the gradient vanishes, so $m\le d/R$. Integration along the line from $x$ to $c$ gives
$
 R/2\le\int_0^d\min\{m+t/R,(d-t)/R\}\,dt
       =d^2/(4R)+md/2-Rm^2/4 .
$
It follows that $m\ge d/R-\sqrt{2(d/R)^2-2}\ge m_\delta>0$. The ordered normal chord bound proved above now applies on the entire level. For a finite inner cloud and outer centers including the far field, the covering radius can be bounded by a spatial subdivision, since distance to a set is one-Lipschitz.

In particular, at $\delta=0$ the existence of such enlarged center sets is **equivalent** to a compact $C^{1,1}$ closed realization of the given oriented data with reach at least $R$, allowing several components. Necessity follows by taking the two true deep sets where signed distance is respectively at least $R$ or at most $-R$. Every point of signed distance strictly between the two thresholds has a foot and lies within $R$ of the nearer signed center along its normal. The deep sets satisfy opposite-center separation by the Lipschitz property of signed distance. For sufficiency the preceding construction yields $m_0=1$. If the center sets are connected, both sign domains are connected: every strictly negative point is at distance at most $R$ from the negative centers, and the line from that point to a nearest such center, except possibly its first point, stays in the same open negative ball. The corresponding argument applies to the positive side. Both sign domains connected imply one boundary component by separation. Conversely a connected compact embedded closed boundary gives connected deep sets by normal retraction of each side. Fixing the genus, realizing a common two-dimensional material metric through time, and proving spatial $C^2$ regularity remain additional steps.

The specified core has a stronger diameter obstruction from further inward centers and a focal test. [Zero-pitch centerline jets](R940-even-the-centerline-jets-of-the-screw-at-zero-pitch-force-too-large-an-initial-closed-diameter.md)

## The three-boundary physical movie

For a closed completion bounding a region $\Omega$, its initial diameter also satisfies
$$
 D_0\ge 2R+\mathrm{diam}\{p-RN_p:p\text{ is an initial retained foot}\}.
$$
Every interior closed radius-$R$ ball lies in $\overline\Omega$, whose diameter is attained on the boundary. The initial screw has two retained points with identical normal and chord $6.4$, so the full completed initial diameter is at least $6.4+2R$. The requirement $R\ge D_0/10$ already forces $D_0\ge8$ and $R\ge0.8$. This argument uses only the retained screw core.

For the connected screw and return surface there is also an obstruction from a single pair of opposite centers across the two pieces. At $R=.700$ the certified limiting center distance is in $[1.21026923932,1.21026923962]$. The limiting critical radius is below $.62642895775$, and sufficiently small positive-width realizations satisfy the strict bound $.627$. The latter bound conflicts even with $D_0\ge6.4$. It applies to every topology of a closed completion preserving these data. A redesigned return piece must be evaluated with its own orientation, all retained initial normals, new initial diameter, and the complete common metric. [Three-boundary movie](R940-one-connected-positive-width-surface-has-the-exact-common-metric-the-full-normal-ball-window-and-both-macroscopic-marked-motions.md) · [Two-foot interval certificate](R940-an-interior-and-an-exterior-rolling-ball-intersect-on-the-connected-screw-and-return-surface-before-any-filling.md)

## Four terminal feet exclude a closed completion of the redesigned screw

The redesigned meridian has a different radius, pitch, shear and initial shape. Its own positive inward orientation passes the initial center-diameter upper test at $R=.92$, with upper bound $7.271183<8R$. Both actual terminal marked witnesses exceed $3R$. The following two-time argument still excludes **every** compact embedded closed realization with reach at least one tenth of its initial diameter that preserves these two physical snapshots and their surface germs. It uses neither a proposed filling nor a rotationally symmetric completion. [Changed meridian and original input](R940-a-changed-screw-meridian-fits-its-initial-inward-rolling-balls-below-the-closed-diameter-budget.md)

Fix the rational test radius $R_*=22/25=.88$. At time zero choose the same material stations $(w,s)=(8\pi/3,-.09),(\pi/2,+.09)$. The two choices of common orientation give the following intervals for the distance $d(R_*)$ of their **interior** rolling centers:
$$
 [7.14796068364,7.14796068370],\qquad
 [7.58129347475,7.58129347482].
$$
Both lower ends exceed $8R_*=7.04$. If a purported completion has $R_0=D_0/10\le R_*$, these two interior balls force $10R_0\ge 2R_0+d(R_0)$, whereas $d(R_0)\ge d(R_*)-2(R_*-R_0)>8R_0$. Consequently any such completion must have $R_0>R_*$. The prescribed terminal surface must therefore admit the radius-$R_*$ centers required by a closed boundary.

At the terminal pitch $h=1.579$, form these two pairs of true centers, with weight $1/2$ on each member:
   
| Selected sign | First material station $(w,s)$ | Second material station $(w,s)$ |
|---|---|---|
| Positive | $(8\pi/3,+.09)$ | $(\pi/3,+.09)$ |
| Negative | $(8\pi/3,-.09)$ | $(\pi/4,+.09)$ |

Both signs use the same orientation $N=(X_s\times X_w)/|X_s\times X_w|$. This choice costs no generality because swapping both sets preserves (1). In the original polar frame, with $g=\sqrt{j^2-h^2}$, $r=g/\omega$, azimuth $\omega(s+L+U)$ and height $\zeta+h(s+L+U)$, the oriented normal is
$$
 N=(g\zeta' e_r+h r'e_\varphi-g r'e_z)/(j\sqrt K),\qquad
 r'=j j'/(\omega g).
$$
It follows directly from the two derivatives: the term from the derivative of $L+U$ is a multiple of $X_s$ and drops from their cross product. Here $K$ denotes the given squared meridional-speed coefficient of the source script.

Using 98,304 equal cells on a full $4\pi$ period, the calculation integrates the real branches of $\zeta'$ and $U'=-h\zeta'/j^2$ through the last retained station. It checks the signs at both ends of the original terminal maximizer bracket. For each equal-weight pair its variance is one quarter of the squared center distance. The resulting outward intervals give
$$
 b_+>1.34396186525,\qquad b_->.65144973152,\qquad
 |m_+-m_-|<.13146592337 .
$$
Thus the left side of (1) exceeds its right side by **more than $.10394567340$** at the required terminal radius. This excludes a completion for either orientation and every topology. The stations on the edge also apply to any surface attaching with continuous tangent plane there. By continuity the strict inequalities survive moving the selected stations slightly into the interior of the same strip. The proof does not require that an individual cross-sign pair fail.

The [interval calculation](../scripts/r940_compare_the_two_signed_center_variances_on_the_changed_screw_before_any_closure.js) uses the authenticated original geometry blob; run it from the checkout at **c44ba6659c6b9595550372e3faa6a94252c5a3cc**. Individual same-time marked motions and intrinsic isometry of the open screw retain their original statements.

## Both center families must admit one normal through a spatial probe

At a spatial probe $x$, retain any exterior centers with $u_i=c_i^+-x$, and any interior centers with $u_i=x-c_i^-$. Use at least one of each sign, and retain only those with $q_i=4R^2-|u_i|^2>0$. A closed realization forces $x$ into its true two-sided open tube. Its two actual centers on the normal through $x$ have the form $x-aN$ and $x+bN$ with $a+b=2R$, $a,b>0$, and the same unit $N$. Opposite-center separation gives, respectively,
$$
 a\ \text{or}\ b\ \ge H_i(u_i\cdot N),\qquad H_i(z)=\sqrt{z^2+q_i}-z .
$$
Thus the sum of the maxima of $H_i$ in the two sign groups, minimized over the closed unit ball of possible vectors, cannot exceed $2R$. The minimization is convex. For any probabilities $p_i$ summing to one **within each group**, and for any $v_i\in[0,2]$, this implies the elementary finite condition
$$
 \sum_i p_i\sqrt{q_i v_i(2-v_i)}
 -\left|\sum_i p_i v_i u_i\right| \ \le 2R ,
$$
with both sums extending over both sign groups. Indeed $H_i(z)\ge -v_i z+\sqrt{q_iv_i(2-v_i)}$ by Cauchy–Schwarz. The second sum pays the worst normal once across all feet. All coordinates of the probe and all weights may be chosen rationally after a strict numerical separation.

The [three-variable probe solver](../scripts/r940_price_one_common_normal_at_a_spatial_probe_of_two_signed_rolling_center_clouds.js) minimizes a smoothed version and returns the active groups and slopes. Rounded probabilities must be normalized separately on each side and the last displayed expression re-evaluated on the real enclosed physical centers before it certifies a violation. Both the second-moment test and this directional test are necessary for a closed completion. An independent global condition is that every prescribed exterior center must belong to the unbounded component of the complement of all prescribed interior open $2R$ balls: the full exterior deep region is connected by normal retraction and avoids all those balls.

## Five physical centers already exclude the earlier pitch 1.565

Keep the first changed meridian and the material origins used in the four-foot calculation. At the initial pitch the lower bounds for the two orientation choices at radius (0.88) are 7.14796068364 and 7.58129347475. A center difference changes at most twice the radius change. At radius (0.89) both distances therefore exceed (7.12=8(0.89)). The same Lipschitz comparison for smaller radii shows any qualifying initial closed diameter would have to exceed (8.90).

At pitch 1.565 set (R=0.89) and take the world probe (x=(0.43,2.20,1.04)). The five integer station IDs use three consecutive longitudinal feet per latitude and 192 equal latitude steps around the material period. Positive centers use IDs 47, 50 and 378 with weights 15, 361 and 624, and directional slope parameters 1148, 1208 and 917 thousandths. Negative centers use 44 and 390 with weights 741 and 259 and slopes 688 and 1594 thousandths. Each group has unit weight after division by 1000. Reversing all signs swaps the two roles and the unknown normal may be reversed.

The [directed physical calculation](../scripts/r940_enclose_five_true_rolling_centers_at_one_spatial_probe_before_the_screw_reaches_its_terminal_pitch.js) uses 393216 meridian cells. All five radicands (4R^2-|u_i|^2) are positive. In ascending station order their lower bounds exceed 0.39579, 1.43393, 1.26537, 2.27481 and 0.03358. The intercept exceeds 1.83396072841 and the norm of the summed linear part is below 0.00738019232. The certified excess above (2R) exceeds **0.04658053610**. These five earlier feet rule out a closed completion at the required reach in either global orientation, even if the movie stops at this pitch. A shorter interval ending before this witness needs its own test.
