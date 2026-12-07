# A complete rolling sphere carries moving isometric patches of opposite curvature

One closed family carries an entire positively curved material disk and a rectangle of negative curvature. Its $C^{1,1}$ surfaces have reach at least $.445$, initial diameter at most $4.430$, terminal diameter $4.610$, and an eight-point displacement above $1.6235$ after optimization over all rigid motions, including reflections. Relative smoothings keep both prescribed patches with their true second derivatives, all-state reach above $.444$, and initial diameter below $4.431$. The two given patches have fixed metrics throughout. At the origin $O=-.70e_z$, their support-weighted Herglotz integrals have opposite signs, with the positive saddle contribution exceeding the magnitude of the negative disk contribution. Two vector moments and the global common metric remain to be supplied by a different complementary deformation. The final section records a detected short path and a separate obstruction to exact isometry of this literal family.

## Two fixed material domains and their actual positions

Use the [analytic positive disk](R940-two-crossed-explicit-positive-curvature-disks-share-one-fixed-metric-and-exceed-the-full-eight-mark-threshold.md) with $H=1/16$, $|\xi|\le 27/500$, and $\lambda=(1-t)/6+8t$. Its outward normal is $N_p$. Write $R=.445$, $A_p=X_p-RN_p$. For the lower patch put $S=.92$, $e=.06$, $\mu=.1+9.9t$, $h=1.8+t$, $p=e\sin 2x$, $q=-e\sin 2y$, $A=\sqrt{1-\mu^2p^2}$, $B=\sqrt{1-q^2/\mu^2}$ and $d=\sqrt{1-p^2q^2}$. Let $I_k(u)=\int_0^u\sqrt{1-k^2\sin^2(2v)}\,dv$. Before applying the rotation $R_z(\pi t)$ to both position and normal, the lower surface is
$$
X=S\left(I_{\mu e}(x), I_{e/\mu}(y),
\tfrac e2[\mu(1-\cos 2x)-(1-\cos 2y)/\mu]\right)-he_z,\qquad
N=(\mu pB,Aq/\mu,-AB)/d .
$$
Its metric is $S^2(dx^2+2pq\,dx\,dy+dy^2)$ for all $t$. The retained rectangle $|x|\le .72, |y|\le .75$ lies strictly inside $(-\pi/4,\pi/4)^2$ and has $K<0$ throughout. The construction also uses the complete graph with $x,y\in\mathbb R$.

The full graph has a bilateral tube of radius
$$
r_s=\frac{S(1-e^2)\sqrt{1-e^4}}{20e}>.7639017,\qquad |N_h|\le e\sqrt{100.01}<.600031 .
$$
Indeed its second fundamental form is diagonal in $(x,y)$, with diagonal entries of absolute value bounded by $2Se\max(\mu,\mu^{-1})/d$. Here $|\cos(2x)|/A\le1$ and $|\cos(2y)|/B\le1$. Comparison with the least eigenvalue $S^2(1-e^2)$ gives the stated curvature bound. Every parallel at distance less than $r_s$ still has downward normal with nonzero vertical component. Its horizontal projection is a proper local diffeomorphism onto the whole plane, hence a global graph. The graphs are strictly ordered because a normal variation has nonzero vertical speed at fixed horizontal foot. This is the complete-graph argument of the [translation saddle](R940-a-whole-exact-translation-saddle-can-supply-the-opposite-sign-in-the-closed-common-metric-herglotz-identity.md) applied at the new amplitude and scale.

## A single core with a global exterior rolling bound

Set $c=(0,0,-.51-.39t)$ and $b=1.77+.09t$. Let $K^+$ be the ball $\overline B(c,b)$ intersected with all the half-spaces $N_p\cdot(w-A_p)\le0$ of the upper disk. Let $E$ be the epigraph of the complete lower inner parallel $X-RN$. Define
$$ K=K^+\cap E,\qquad \Sigma=\partial(K+\overline B_R). $$

All the following inequalities hold on the full indicated domains. The 125-bit Arb covers used 15,979 boxes for the upper patch, 115 for the retained lower rectangle, 2,429 for the full lower graph within the ball and 497 for the terminal equatorial pair. Counts include the parent boxes. There were no unresolved boxes.

* Each upper $A_p$ lies strictly in the ball, with $b^2-|A_p-c|^2>1/20$ and $N_p\cdot(A_p-c)>1/50$. Its ordinate exceeds $z_*=-h+Se\mu+R$ by more than $1/5$. The whole lower inner graph has ordinate at most $z_*<c_z$.
* Put $\beta=z_*-c_z$. An upper plane stays strictly away from the entire part of the ball below $z_*$. The certified slack is
  $$N_p\cdot(A_p-c)-|N_{p,h}|\sqrt{b^2-\beta^2}-N_{p,z}\beta>1/25,\qquad N_{p,z}>0.$$
  The cap support proof at $.484$ in the [complete positive disk](R940-an-explicit-moving-positive-curvature-disk-and-flat-anchor-close-to-a-whole-thick-sphere-with-a-large-five-mark-displacement.md) implies that each upper $A_p$ satisfies every other upper half-space at $R=.445$. Thus the upper patch survives in full. The strict local curvature gap and strict support between distinct normals also allow a sufficiently small enlargement of the analytic disk for the relative smoothing at its outer rim.
* Every retained lower $A=X-RN$ satisfies $b^2-|A-c|^2>1/12$. On the complete lower graph inside the ball, $(A-c)\cdot N>1/10$. To cover it, $|x|,|y|\le3$ suffices since $S(.8)3-R e\sqrt{100.01}>1.86$. Reflection in each coordinate reduces the directed check to one quadrant.

At a pure upper intersection every supporting normal of the convex constraints supports $K$. The full lower inner graph has at every point $P=X-RN$ an external ball of radius $R+r_s$ with center $X+r_sN$. To see this globally, every $Q\in E$ has its $R$-ball on the inner side of the original complete graph, disjoint from the latter's external $r_s$-ball. The strict upper-plane separation leaves only sphere and lower-graph normals at a mixed lower edge. There $N_B=(P-c)/b$ has nonpositive vertical component, so
$$N\cdot N_B\ge-e\sqrt{100.01}>-(R+r_s)/b.$$
Each outer unit normal is $n=\alpha N+\gamma N_B$ with $\alpha,\gamma\ge0$. This follows from transversality of the two one-sided inequalities, including the coincident-normal case. For $Q\in K$, the exterior lower ball and the containing sphere give
$$
2n\cdot(Q-P)\le\left(\frac{\alpha}{R+r_s}-\frac{\gamma}{b}\right)|Q-P|^2
\le\frac{|Q-P|^2}{R+r_s}.
$$
For the last step use $\alpha-(R+r_s)\gamma/b\le \alpha+\gamma(N\cdot N_B)=n\cdot N\le1$. This global normal inequality yields unique exterior projection onto $K$ for distance less than $R+r_s$. The boundary of its $R$-offset consequently has reach at least $\min(R,r_s)=R$.

The center $c$ lies in the interior of the core. At every boundary stratum all outer normals have strictly positive support relative to $c$, by the directed bounds and the spherical normal's support $b$. Every ray from $c$ crosses the boundary once and the parallel boundary is itself a radial sphere, since its support increases by $R$. In particular this is one embedded closed sphere at every time. It contains the two actual hard patches with their stated outward normals.

The raw sets depend continuously in Hausdorff distance on $t$ by the strict interior and radial transversality. Their common reach bound gives continuously varying normals. The [relative signed-distance smoothing](R940-a-complete-positive-reach-initial-skin-can-be-smoothed-relatively-to-its-actual-hard-open-patches-with-arbitrarily-small-geometric-loss.md) can be carried out with a single sufficiently small regularization over the compact time interval: the regularized defining functions converge in $C^1$ uniformly, their global second-derivative bounds control reach, and all cutoffs stay inside true smooth patch collars. The smoothed zero surfaces admit continuous $C^2$ parameterizations. To fix the given material coordinates, extend the two material parameterizations of disjoint disks to the moving sphere by isotopy extension in disk collars. This operation specifies the material correspondence but does not solve the metric on its complement.

## Diameter, marked displacement and two bending integrals

Containment in $\overline B(c,b+R)$ gives $D_0\le4.430$. For $.98\le t\le1$ each of $c\pm b e_y$ satisfies every upper plane with slack above $1/4$ and lies above $z_*$. The two opposite radial offsets give $D_t=2(b+R)$, in particular $D_1=4.610$. The unmarked Hausdorff separation after arbitrary rigid motion is therefore at least $(D_1-D_0)/2\ge.09$ at the endpoint. This also persists, with a strict margin, for a terminal open interval and under small relative smoothing.

Take the two antipodal pairs on the upper coordinate axes and the two antipodal corner pairs of the lower rectangle. The weights of the four pairs are $1/8,1/8,3/8,3/8$. Reflection and endpoint half-turn symmetry make the centered cross-covariance diagonal. The weighted Procrustes error over all $O(3)$ is the square root of the two centered second moments minus twice the sum of the three absolute diagonal covariances. Interval integration of the elliptic profiles gives $[1.624\mathbin\pm .000481]$. This lower bounds the material supremum for the full sphere.

Write $D=\det(S_0-S_1)$ on each truly fixed metric patch, $h_i=(X_i+.70 e_z)\cdot N_i$. The directed rows give enclosed integrals in order $\int D$, $\int(h_0+h_1)D$, $\int N_{0,z}D$, $\int N_{1,z}D$:
 
| Component | Unweighted | Support-weighted | Initial normal | Final normal |
| --- | ---: | ---: | ---: | ---: |
| Positive disk | $-1.8\pm.0598$ | $-3\pm.204$ | $-1.7\pm.0548$ | $-1.6\pm.0310$ |
| Negative rectangle | $1.6\pm.0344$ | $5\pm.340$ | $-1.5\pm.0281$ | $-1.5\pm.0269$ |

The other normal components integrate to zero by paired symmetries. For the positive disk the integrand follows from the explicit shape matrices in the preceding disk paper. For the saddle set $v_\mu=\mu B/A$. Its unweighted density is
$$
(2e)^2\cos(2x)\cos(2y)
\frac{v_{10}/v_{.1}+v_{.1}/v_{10}-2}{(1-p^2q^2)^{3/2}}\,dx\,dy .
$$
The signed weighted remainder needed on the complement is negative; its two vertical normal moments must both be positive. These are three different constraints on any exact common-metric continuation. A zeroth-order near-isometry does not transfer an exact curvature identity.

## Remaining metric defect and reproducibility

The core side contains spherical open patches of radius $b(t)+R$. The actual spherical patches near the terminal equator vary in radius on any short terminal time interval. If the whole raw images with these patches fixed were continuously parametrized by a common exact metric, an interior material point would remain in this open spherical region for nearby times and have changing Gaussian curvature. Also, on the complete numerical initial sphere, upper rim index 51 and lower perimeter index 12 have a mesh path of length about $2.936997$, while their terminal true chord is about $3.637345$. The mesh includes its endpoint attachments. This is a numerical fixed-initial-metric warning; the mesh chords are not a certified intrinsic path on the continuous smooth surface. Any next full metric candidate must change the geometry or material motion responsible for these defects.

The [single source](../scripts/r940_intersect_a_supported_positive_disk_and_an_entire_negative_translation_graph_with_a_ball_and_roll_the_whole_sphere.py) is commit 84f19d7d752441639a0ab68537ae4c3352a65939, blob 93a7fc1aa05c4f58f30d01d183ab6d07aadba32c. Configuration d7550904adbe3bff035ab8049ff11a13a2133948 triggered native run 47864626653 once. Its nine jobs all succeeded. Initial, midpoint and terminal whole-sphere artifacts are 16080130936, 16080022325 and 16078938764 respectively. Each has 10,226 points and 20,448 oriented faces together with separate true material coordinates/normals on each analytic patch. The radial full-sphere gauge is a geometry diagnostic and carries a different material convention from the named hard disks. The integral artifact is 16080670973, SHA256 c67d2fbf4dfb3db63a7d07545cbf9a59506737cc5c65169fb61d5796038e2152.
