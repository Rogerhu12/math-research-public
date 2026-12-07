# A nonradial metric at the full positive exit and a registered developable annulus

Start with the [complete eccentric positive-exit disk](R940-a-sideways-stationary-polar-cap-meets-a-large-positive-exit-disk-without-the-short-changing-orbit-of-the-earlier-disk.md), with $C=.20,\ d=.17,\ P_b=2.05,\ p_b=P'_b$, rim curvature $K_b\in(.070699,.070706)$ and the actual nine-phase input extended continuously to $0\le\tau\le\pi/4$ by its prescribed formula. Write $T,E,N$ for the outward-meridian material unit vector, the increasing-angular unit vector and their cross product. Its physical outward normal is $-N$.

## One material metric, through a nonradial change of curvature

Let $\delta=5\,10^{-9}$, $v=\delta t$, $0\le t\le1$, and $h(u)=\cos u/2+\sin(2u)/3$. Define $H(t)=t^3(1-t)^3$ and use exactly the same metric $dv^2+P(v,u)^2du^2$ at every phase, with
$$
P=P_b+p_bv-K_bP_b\delta^2(t^2/2-t^3/6)+.012\delta^2H(t)h(u).
$$
This matches the incoming $P,P_v,P_{vv}$. At $t=1$ both $P$ and $p=P_v$ are constant in $u$ and $P_{vv}=0$. Inside the transition the metric depends on $u$. In fact $K=-P_{vv}/P$ and
$$
H''=6t(1-t)(1-5t+5t^2),\qquad
P K=K_bP_b(1-t)-.012H''h .
$$
Thus $0<K\le K_b$ for $t<1$, since $.012\cdot6\cdot(5/6)<K_bP_b$, and $P\ge P_b$. The subsequent flat collar has $P(v)=P(\delta)+p(v-\delta)$.

Put $m=II(T,E),\ k=II(E,E)$ and $n=(K+m^2)/k$. Their complete periodic equations are
$$
m_v=P^{-1}n_u-2(P_v/P)m,\qquad k_v=P^{-1}m_u+(P_v/P)(n-k).
$$
The initial values are $m_b=c\sin(2u+2\tau)$ and $k_b=Cw+(c/w)\cos(2u+2\tau)$, where $w=(1-dP_b^2)^{-1/2}$. The same coordinates are used at every time. In particular shifting the angular argument of the entire collar would change its metric.

Here are explicit periodic convergence estimates. In $\|f\|_\sigma=\sum_j|\hat f_j|e^{\sigma|j|}$ let $D_\sigma f=\sum_j|j\hat f_j|e^{\sigma|j|}$ and $W=(m-m_b,k-k_b)$ with the sum norm. The directed incoming bounds give $c<.649$, $Cw<.375$, $c/w<.347$, $Cw-c/w>.028022$ and $p_b<2.001194$. On $\sigma\le.004,\ \|W\|_\sigma\le .001$, the geometric series about the constant $Cw$ bounds $\|1/k_b\|_\sigma<40$ since $.028022-.347(e^{.008}-1)>.0252$. A second series yields $\|1/k\|_\sigma<42$. Directly $\|m\|_\sigma<.656$, $\|k\|_\sigma<.726$, $D_\sigma m_b<1.31$, $D_\sigma k_b<.701$, $\|1/P\|_\sigma<.489$, $\|P_v/P\|_\sigma<.979$. The same explicit formula for $P$ gives $\|K\|_\sigma<.103$, $D_\sigma K<.044$: use $\|h\|_\sigma<.841$, $D_\sigma h<1.18$ and the geometric series for $1/P$. Expanding $n_u=K_u/k+(2m/k)m_u-[(K+m^2)/k^2]k_u$ now gives, with room for both equations,
$$
\|W_v\|_\sigma\le600+600(D_\sigma W_1+D_\sigma W_2).
$$
For example $\|(K+m^2)/k^2\|_\sigma<942$, $\|2m/k\|_\sigma<56$, and the entire zeroth-order contribution after including the initial data derivatives is below $410$.

Project the complete right sides to modes $|j|\le M$. For $\sigma(v)=.004-600v$, the changing norm cancels the derivative term, giving $\|W\|_{\sigma(v)}\le600v\le3\,10^{-6}$. This strict continuation estimate holds for every $M\ge2$. On smaller positive strips all angular derivatives and first $v$ derivatives are uniformly bounded. Passing to a diagonal limit gives the periodic analytic-in-angle solution through the entire transition. Uniform Lipschitz dependence on the input phase on a smaller strip follows by applying the same loss-of-strip estimate to the difference equations: the variable-coefficient derivative bounds above also hold for differences, while multiplication by the already bounded first derivatives on the smaller strip is a bounded zeroth-order operator. The initial phase data are smooth and uniformly bounded. Equivalently local analytic Cauchy uniqueness on overlapping intervals identifies the compact Galerkin limits across phases. On the real circle,
$$
|m-m_b|,\ |k-k_b|\le 3\,10^{-6},\qquad
|m_u-m'_b|,\ |k_u-k'_b|<.00028 ,
$$
by $\sup_{j\ge0}j e^{-\sigma j}\le(e\sigma)^{-1}$. Hence $k>.02801$. For $0\le K\le K_b$ the matrix obtained by holding $m_b,k_b$ fixed is nonnegative and bounded above by the donor rim shape matrix. Changing $m,k$ by their displayed errors costs less than $.003$ in operator norm: the scalar Gauss quotient is controlled by $2(.65)/.02801$ and $(.071+.65^2)/.02801^2$. The true principal curvatures stay below $2.526<1/.375$.

Gauss and Codazzi give a flat Euclidean frame connection. Integration in $v$ with the actual periodic incoming frame gives the physical immersion, preserves its complete Euclidean period and depends continuously on phase. The position and both first and all three second derivatives match the donor at $v=0$, because the initial frame, $P,P_v,P_u$ and all three shape coefficients match. The outgoing form at $v=\delta$ has $n=m^2/k$.

## Exact common metric for the full material circumference at every subsequent radius

At the exit write $\gamma(u)=F(\delta,u)$, $\beta=m/k$ and $A=p(1+\beta^2)-\beta_u$. For the unperturbed rim, $k_b^2 A_b=p_b k_b^2+p_bm_b^2-m'_bk_b+m_bk'_b$. As a polynomial in $z=\cos(2u+2\tau)$ this is
$$
p_b(a+bz)^2+p_b c^2(1-z^2)-2c(az+b),\qquad
a=Cw,\quad b=c/w.
$$
Its quadratic coefficient is negative. At $z=1$ it is $k_{\max}(p_bk_{\max}-2c)>.09$; at $z=-1$ it is $k_{\min}(p_bk_{\min}+2c)>.036$. Here $k_{\max}>.719$, $k_{\min}>.028022$, $c>.646$, $c<.649$ and $p_b>2.00118$. Changing to the actual exit $p,m,k,m_u,k_u$ costs less than $.001$ in this polynomial, by the previous $C^1$ estimates and $|p-p_b|<10^{-8}$. Consequently $A>0$ on the full circle at every phase.

For any $l\ge0$ the exact space and material developments are
$$
X(u,l)=\gamma(u)+l(T-\beta E),\qquad
y(u,l)=(r_0+l)e_{pu}-l\beta e_{pu}^{\perp},\quad r_0=P(\delta)/p.
$$
In material space the polar angle is taken modulo $2\pi p$ on the flat cone. The oriented derivative columns in the real and developed orthonormal frames agree. In particular, the determinant is $P(\delta)+lA>0$ and $N$ is constant on each real ruling. For a given full new radial arclength $x\ge0$, solve
$$
(r_0+x)^2=(r_0+l)^2+l^2\beta^2 .
$$
The solution is unique and increases with $x$. At that radius the new material azimuth is $u-p^{-1}\arctan(l\beta/(r_0+l))$. It has strictly positive derivative by the determinant test and winds exactly once. Thus the real surface is a single-valued regular immersion on *every* annulus $0\le x\le L$ in the one, phase-independent cone metric. In the ruling's initial frame the nonzero eigenvalue is
$$
\frac{P(\delta)\,k(1+\beta^2)}{P(\delta)+lA}.
$$
It stays below the exit value $2.526$. The actual normal convention is again the negative of the stored frame normal. The ruling gives matching complete second derivatives at the zero-curvature join.

This gives a genuine nonradial change of common metric followed by an exact full-period developable continuation of arbitrary material width. Its unrestricted length is a statement about a regular immersion. Spatial self-intersections, interactions with the receiving component, diameter, and a terminal closure all depend on the width and still need their own checks. Independently of any terminal choice, the given nonsymmetric $h$ removes the two original material reflections from the metric of the positive transition. The term $\cos u$ forces a rotation stabilizer to be trivial and permits only the first-axis reflection, which $\sin 2u$ removes.

[Full real-frame and phase source](../scripts/r940_transport_a_nonradial_shared_positive_to_flat_transition_and_its_registered_long_ruled_annulus_at_the_new_side_disk.py) · [fixed input and two larger numerical widths](../computations/r940-new-positive-nonradial-and-ruled-20261207.json).

## Actual wider transitions

Run **47753676127** developed the whole rim at nine material phases for each fixed transition width. With $\delta=.012$ the independent 128/256-azimuth, 64/128-step transition six-jet discrepancy was at most $2.04\,10^{-7}$. For $\delta=.025$ it was at most $3.49\,10^{-8}$. The largest angular position compatibility error was $2.81\,10^{-12}$. The two outgoing minimum values of $A$ over the real nodes were $.20461983$ and $.20670283$. Both positive transition fields had peak absolute principal curvature $2.52294593$. Their ruled continuations at material radial stations through $.75$ had peak absolute principal curvatures below $1.653748$ and $1.559068$, respectively. The initial spline interpolation in the explicit cone registration introduced up to $1.49\,10^{-6}$ in the *unnormalized* Gram entries and a two-mesh six-jet difference up to $1.74\,10^{-4}$. Geometry estimates using that interpolation carry this finite accuracy. The small width treated analytically above also has a saved real field. At $\delta=5\,10^{-9}$ the prescribed azimuthal variation in $P$ is below double precision; the exact formula for $P$ specifies it.

| Transition width | Complete nine-phase artifact | Bytes | SHA-256 |
|---|---:|---:|---|
| $.012$ | 16031730393 | 6370476 | 88b2b4fdda6bf86e65388f5544afe4ce39807f79b04d80e6a882f38c652cb56b |
| $5\\,10^{-9}$ | 16031502184 | 4766029 | c7688117573d9c17d4910392d5395dea7278e922f34dd4dee084007311a56f31 |
| $.025$ | 16030993767 | 6485327 | 33083a8fea467c8033b02b2d5b59f47e50bb32499e7f6ca56a5aba169be21b25 |

## A complete embedded physical shoulder and strict unmarked motion

Retain the analytically certified $\delta=5\,10^{-9}$ transition and a further complete cone arclength $W=.00050$. Use $R=.375$ for the old hard pieces, $r_1=.370$ for this larger object, and $B=2.526$. Radially retreat any new material point to the original cut, leaving old points fixed. The actual path length is at most $w=.000501$. Hence both its position and its unit normal change by at most $w$ and $Bw$, respectively. This assertion is uniform in phase.

The enlarged donor is embedded and has ordinary reach at least $r_1$. Indeed if two positions are within $2r_1$, the old projected pair has chord below $.741002<2R$. Its intrinsic distance is at most $2R\arcsin(.741002/(2R))$ by the certified reach. Reattaching both radial legs gives a material path shorter than $1.07<\pi r_1$. A shortest path between the two material points is a true geodesic, since the new rim has strict inward geodesic curvature $p/(P(\delta)+pW)$. Schur first excludes coincidence of distinct material points, then yields the short-chord inequality at $r_1$ for every point pair. The reach characterization applies also at the boundary.

For the stronger opposite-center separation write $d_0$ for the chord between the retreated original feet. The squared old opposite-center distance at $t\le r_1$, minus $4t^2$, is at least $(1-t/R)d_0^2$, by expanding the squared inequalities in both orders at $R$. If $d_0\ge .54$ the excess of the center distance above $2t$ is at least
$$
\sqrt{4r_1^2+(1-r_1/R)(.54)^2}-2r_1>.0026 .
$$
The two centers move by at most $2(1+r_1B)w<.00194$ in total. For $d_0<.54$ the new intrinsic distance is at most $2w+2R\arcsin(.54/(2R))<.607$, so $BL<\pi/2$ for a shortest path of length $L$. [The first-contact normal sign proof](R940-a-sideways-stationary-polar-cap-meets-a-large-positive-exit-disk-without-the-short-changing-orbit-of-the-earlier-disk.md) covers every case with at least one interior foot. More directly, if the first foot is interior then the center displacement equals either sign of $2tN_a$. Its component along the initial geodesic unit tangent is zero, giving $D\cdot T=tN_b\cdot T$. The left side is at least $\sin(BL)/B$ and the right side is at most $t\sin(BL)$ since the angle from $N_a$ to $N_b$ is at most $BL<\pi/2$ and $T\perp N_a$. This handles both signs directly for $t<1/B$.

If both true feet are on the new boundary, the path never moves inward by more than $.607/2$ in the radial coordinate. Since $P\ge2.05$ outside the original disk and $P_s<3$ inside, $P>1.139$ along it. Its least angular separation is below $.607/1.139$, hence the corresponding boundary arc has length $\ell<1.10$. At the flat entrance $|\beta|<4.7$: the exact unperturbed maximum is $c/\sqrt{a^2-b^2}$ and the proven $3\,10^{-6}$ perturbations of $m,k$ cost less than $.001$. The angle $\xi=-\arctan(l\beta/(r_0+l))$ of the material radial frame against the ruling's original frame has magnitude below $.00231$. The normal speed along the true boundary is bounded by
$$
\sqrt{m_{\rm edge}^2+k_{\rm edge}^2}\le
 |\cos\xi-\beta\sin\xi|\,\sqrt{m^2+k^2}<.801.
$$
Here $\sqrt{m^2+k^2}<.79001$ follows from the old directed rim bound and the entrance errors. Similarly $|k_{\rm edge}|<.722(1+4.7\cdot.00231)^2<.739$, while $p/(P(\delta)+pW)<.977$. The boundary's space curvature is below $1.24$. The squared chord ratio has lower bound $[\sin(.62\ell)/(.62\ell)]^2>(r_1\cdot.801)^2+2r_1\cdot.801$. Integrating the boundary tangent against the two endpoint normals therefore proves the opposite-center condition in this last case. The strict diagonal margin follows from $Br_1<1$ exactly as for the old disk.

The [complete bent receiving cap](R940-a-complete-bent-Euclidean-receiving-disk-retains-both-normal-balls-and-the-diameter-margin-at-the-eccentric-positive-outlet.md) had six old cross clearances at least $.030232$. At fixed feet the smaller tangent balls nest in the original balls. Each new center moves by at most $(1+r_1B)w<.00097$, preserving strictly positive clearance. The initial inward-ball hull of the larger object has diameter at most $3.676183+2(.00097)<3.67813<10r_1$. These statements describe two components with complete boundaries.

The enlarged upper disk now has trivial intrinsic isometry group. Its only negative-curvature region is the central open disk bounded by the original sign-changing circle. In that region the intrinsic distance to its boundary is the remaining polar arclength and has its unique maximum at the pole. An intrinsic isometry must therefore fix the pole. It sends the complete material radial geodesics, uniquely determined by their initial vectors, according to $(s,u)\mapsto(s,\pm u+\alpha)$. The explicit interior factor $h$ admits only the identity in this group. An ambient congruence between initial and final upper-disk images would thus match every material point, contrary to the eight-point estimate. Compactness gives a strictly positive congruence-quotient Hausdorff separation. Adding the much smaller disjoint receiving disk cannot interchange the two connected components. There is also a conclusion for *any* compact exact common-metric completion. The surrounding complete positive ring isolates the central negative component, which has some intrinsic area $a>0$. An intrinsic isometry can send it to only finitely many components: distinct components of that area are disjoint and the closed surface has finite total area. Two isometries with the same target component agree on the complete original hard disk, since their quotient stabilizes the central component and the radial and angular argument just given applies. Thus only finitely many restrictions to the donor occur; this does not require a global regularity claim for an isometry fixing an open patch. An ambient congruence of a phase image to the initial closed image induces one of those material restrictions. The same restriction cannot serve two different phases in $[0,\pi/4]$: their tensors at the material pole have unequal eigenvalues $C\pm2$ and their eigenlines rotate by the phase difference. An orthogonal spatial motion can change the normal sign only jointly, and the nonzero trace $2C$ excludes a sign change between these two pole tensors. Thus at most finitely many phases have globally congruent images, regardless of the topology or extra negative-curvature components of the new bridge. Whenever the strict eight-mark bound exceeds $.3D_0$, an interval adjacent to the terminal phase satisfies that bound and contains a phase of strictly positive unmarked separation. The remaining missing object is the complete connecting annulus with the same metric and global tube.
