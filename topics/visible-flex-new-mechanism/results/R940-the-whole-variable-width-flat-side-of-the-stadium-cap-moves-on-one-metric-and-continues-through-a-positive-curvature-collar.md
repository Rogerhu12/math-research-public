# A nonplanar material geodesic carries the complete flat side of the stadium cap

The fixed initial object is the closed stadium sphere of [the negative belt and high convex cap](R940-a-complete-periodic-belt-of-constant-negative-curvature-carries-a-large-marked-and-unmarked-motion-between-two-opposed-stadium-axes.md). Write $s$ for arclength on its original planar waist. This construction moves the entire original material face between $y=1.10$ and the first edge of the convex rounding on one exact metric. Its lower edge can shorten the chord between two specified opposite material points by more than 5.8. Its normal offsets and the prescribed negative belt have a common radius $.94$ on these pieces throughout the entire movie. The two intervening returns and the rest of the upper and lower caps require further work. [Why the free edge must become nonplanar](R940-the-circular-material-seam-of-the-complete-convex-stadium-cap-must-become-a-nonplanar-space-curve.md)

## The two material edges and their common metric

Let $0\le\tau\le.95$ and $ds=\rho_\tau(\theta)d\theta$, with the original $\rho=1+22[(1-\tau)\cos^{64}\theta+\tau\sin^{64}\theta]$. The period $P$ is independent of time. Define $H=(\cos\theta,0,\sin\theta)$, $E=H_\theta$, $J_y=e_y$, $a=.002\tau/.95$, $\psi=a\sin2\theta$, $h=1.10-.15\tau$ and
$$
T=\cos\psi H+\sin\psi J_y,\quad M=-\sin\psi H+\cos\psi J_y,\quad
w=(\cos^2\psi+\psi_\theta^2)^{1/2}.
$$
Take $\gamma_\theta=\rho T$ based at the original waist point $\Gamma_\tau(0)+h e_y$. Antipodal symmetry closes the two horizontal coordinates. Reflection of $\theta$ closes the vertical coordinate. The tangent equals $T$, the inward principal normal is $N=(\cos\psi E+\psi_\theta M)/w$, the other unit tangent is $B=(\cos\psi M-\psi_\theta E)/w$, and $k=w/\rho$. In particular $B=e_y$ initially. Use
$$
q={\cos\psi\,\psi_{\theta\theta}+\sin\psi\cos^2\psi+
2\sin\psi\,\psi_\theta^2\over w^3}.
$$
Direct differentiation gives $T_s=kN$, $B_s=-qkN$. The four parameter angles $0,\pi/2,\pi,3\pi/2$ form two perpendicular diameters in horizontal projection. The endpoints on each diameter have equal heights, and the two heights differ by the strictly positive integral $\int_0^{\pi/2}\rho\sin(a\sin2\theta)d\theta$ for each $\tau>0$. Thus the actual material geodesic leaves every plane.

For the original core foot $\xi=\Gamma_0-.996 n_0$, where $n_0=-E$ points outward, the entire face has material coordinates
$$
0\le v\le W(s)=\sqrt{3.61^2(1-10^{-5})-\xi_x(s)^2}-1.10.
$$
Solve $s=l+vq(l)$ and put $Y=\gamma(l)+v(B+qT)(l)$. All right-hand frame fields in the next display are evaluated at $l$. With $J=1+vq_s$ the two tangent vectors and three second derivatives are
$$
Y_s=T,\quad Y_v=B,\qquad
(Y_{ss},Y_{sv},Y_{vv})=(1,-q,q^2)kN/J.
$$
Consequently the entire face carries $ds^2+dv^2$ exactly, and its second edge uses the original fixed $W(s)$. Both edge positions, first derivatives and second derivatives are supplied in the artifact. At $\tau=0$ this is precisely the initial vertical face.

## All offsets of the two faces

Take $n=-N$ and $r=.94$. The script uses rational bounds on $|\psi|,|\psi_\theta|,|\psi_{\theta\theta}|,|\psi_{\theta\theta\theta}|$, respectively $.002,.004,.008,.016$, with $\cos\psi\ge1-\psi^2/2$. They give $|q|<.0101$, $|q_s|<.0201$, $k<1.000009$, $|(B+qT)_y|>.99995$ with positive sign, $|n_y|<.00401$ and $|B-e_y|<.00602$. They include the variation of $\rho$ in $q_s=q_\theta/\rho$. The primitive deviates from the planar stadium translated by $h e_y$ by at most $.002P/2$, using closure in either direction.

For each fixed height in the common slab swept by these faces and their signed offsets, extend the ruling coordinate $v$ to the unique value at this height, for all $l$ and $|d|\le r$. The explicit bound in the source is $|v|<2.62$ on this extension. In the oriented $(T,B)$ frame the determinant of the two derivatives of $Y+dn$, using $(l,v)$, is
$$
1+v q_s+d k(1+q^2)>.007.
$$
The horizontal outer normal is proportional to $-\cos\psi E+\psi_\theta\sin\psi H$. Its argument has positive derivative bounded below by $1-|\psi_{\theta\theta}|\tan|\psi|-\psi_\theta^2\sec^2\psi$, and turns once. Thus every horizontal slice of each signed layer is a regular closed planar curve with strictly increasing normal angle and degree one. These curves are strictly convex. At fixed height and normal angle their support has derivative $1/|n_h|$ with respect to $d$, since the changes within the surface are normal-orthogonal. The signed layers are disjoint. The coordinate $d$ has unit gradient. Extend it by the constant values $\pm r$ on the two complementary components in this slab. It is 1-Lipschitz there by local Lipschitz continuity and integration along straight segments. This proves the point-to-signed-center and opposite-center rolling inequalities on the whole face. It applies identically after horizontal reflection to the lower face.

For comparison with the prescribed belt, the planar cylinder over $\Gamma_\tau$ has interior rolling radius 1 because its planar curvature radius is at least 1. Subtracting the unit disk from its support gives a planar convex core. Relative to the cylinder points at the same frozen $s$ and model height $h+v$, the new side position error is at most
$$
.002P/2+W_{\max}(|B-e_y|_{\infty}+|q|_{\infty}.002)+(W_{\max}|q|_{\infty})^2/2.
$$
The last term pays for the original unit-speed planar Taylor remainder from $l$ to $s$. Its normal error is at most $|\psi_\theta|/\min\cos\psi+(|\psi_\theta|/\min\cos\psi)^2/2+W_{\max}|q|_{\infty}$. The old hard belt's position and normal errors from the same cylinder are at most $.001674$ and $.0164$ for $|v|\le.30$. The separation in baseline height between the upper side and the belt is at least $.9575-.30$. Thus baseline distances are at least $\sqrt{r^2+.6575^2}$ for the ordinary ordered balls and $\sqrt{4r^2+.6575^2}$ for the opposite centers. Subtract the stated endpoint and signed-normal errors. The latter center distances still exceed $2r+.025$ throughout. Between reflected sides the baseline height difference is at least $1.915$. The source verifies all inequalities with rational arithmetic. Signed statements here concern the growing patches with their chosen orientations. They do not give the missing closed surface.

## Exact continuation on the actual rounding

Use the original smooth maximum of the two homogeneous quadratic defining functions $f_A,f_B$. In its rounding let $t=1-\zeta$, $\zeta=(f_A-f_B)/\epsilon$, $\epsilon=10^{-5}$, and let $A$ be the polynomial used for the rounded absolute value divided by $\epsilon$. The original cap core at fixed $s$ is
$$
 f_A=(2-\epsilon A(\zeta)+\epsilon\zeta)/2,\quad
 f_B=(2-\epsilon A(\zeta)-\epsilon\zeta)/2,\quad
 C_h=\sqrt{f_A}\xi_h,\quad C_y=\sqrt{3.61^2 f_B-f_A\xi_x^2}.
$$
Offset the core in its true unit normal by $.996$. On the rounding side every formula is real analytic up to and past $t=0$ using the polynomial branch. At $\zeta=1$, $A=1,A'=1,A''=0$. Hence the original surface has $F_t=\alpha e_y$ on the seam where $\alpha=3.61^2\epsilon/[2(W+1.10)]>0$. The old metric is analytic and positive there. Its Gauss curvature vanishes at the seam and is positive immediately inside. On the open rounded sector the positive combination of the two convex Hessians has no common null line (their generator axes are $e_y,e_z$), and taking the outer parallel preserves positivity.

Give the new edge its actual closed position, tangents $Y_s+W'Y_v$ and $\alpha Y_v$, and its actual inward second form on these vectors. The first tangential coefficient is
$$
 b_{ss}=k(1-qW')^2/J>0.
$$
Indeed $|\xi_x|\le4.407-.996$ and $|\xi'_x|\le1$ give $|W'|<3.1$. The data are periodic analytic in $s$ and analytic in the phase. Use Gaussian elimination in the Gauss equation to set $b_{tt}=(K\det g+b_{st}^2)/b_{ss}$. The two Codazzi equations solve for $\partial_t b_{ss},\partial_t b_{st}$ in terms of the two unknowns and their $s$ derivatives with real analytic coefficients. The Cauchy–Kowalevski theorem with parameters applies. By uniqueness on overlaps and compactness of the material circle and time interval there is a single positive collar width valid for all of them. Integrate the position and the two tangent vectors and unit normal in $t$ by the Gauss–Weingarten system from their actual periodic boundary data. Its compatibility equations are precisely Gauss–Codazzi. They propagate the tangential equations, including the position derivative along $s$. In particular the developed collar closes around the whole circle. At $t=0$, the flat-side data satisfy the same Gauss equation and recover $b_{tt}$ exactly. Using the same material chart jets across the seam therefore gives a $C^2$ join. At phase zero uniqueness recovers the original rounding.

This proves existence on a positive-width subset of the actual two-dimensional positive-curvature rounding. A numerical lower bound on that width, extension to the entire rounding, and filling the roof are open. The exact width assertion uses analytic continuation on this specified polynomial branch. It does not assume analytic regularity for other possible solutions of the original problem.

## The real run and the residual cap budget

Run 47688251753, job 146204623420, restored the original belt without solving it again. It saved five $33\times1024$ complete side charts, both real edge jets and six hard cross tests. Initial and terminal opposite $x$ chords were 8.813741279 and 2.983761670. The terminal four-point height difference was .00333333235, maximum sampled absolute curvature 1.01736449 and smallest sampled opposite-center surplus .10920198. The largest three-entry Gram discrepancy over the five charts was $6.67\times10^{-16}$. The matched material chord from the end of the hard belt to the start of the side was no longer than its initial chord on every sampled pair. This check does not construct a return. [Pinned source](https://github.com/Rogerhu12/math-research-public/blob/1500e9aad2c9688dd9ccf511f3ce6ff80bad605c/topics/visible-flex-new-mechanism/scripts/r940_bend_the_entire_flat_side_of_the_stadium_cap_along_a_nonplanar_material_geodesic_on_the_same_metric.py) · [Artifact 16002814286, 21,248,338 bytes, SHA-256 59c9fe84d590574aa0196e3b3cefb28a41fc5af0ddb95b01053d3e7a4a0244f9](https://github.com/Rogerhu12/math-research-public/actions/runs/47688251753/artifacts/16002814286)

In the fixed orthonormal material frame $(\partial_s,\partial_v)$ the determinant of the difference of the two shape operators is $-k_0 k q^2/J$. Since $\psi_{\theta\theta}=-4\psi$ and $|\sin\psi\cos\psi-\psi|\le2|\psi|^3/3$, in this estimate $|q|<.006001$. Also $k_0\le1,k/J<1.054$, $P<20.016$, $W<2.51$. The stadium is inside the rectangle with semiaxes given by the convex combination of $(4.407,1.339)$ and its transpose, so its planar norm is less than 4.61. The position and normal margins above give $|Y_0\cdot n_0+Y_\tau\cdot n_\tau|<9.28$. The absolute Herglotz integral furnished by this particular complete moving side is therefore less than .0178. In conjunction with the independent late-phase negative-belt estimate from run 47688358420, job 146204962195, the remainder of each cap must contribute less than $-.08909$ on $.90\le\tau\le.95$. The whole return or positive cap must still supply that curvature change.

## The true roof shortcut excludes this side at the larger phases

The moving side above is locally compatible with the positive rounding. It cannot cap the original reference after $\tau=.19$. Use the two fixed material labels $s=0,P/2$ on its **upper** edge $v=W$. For the initial shape these weak-axis labels lie in $x=0$ where the signed core coordinates on the two rounds are $z=\pm(b-R)\sqrt{f_A}$ and $y=B\sqrt{f_B}$, with $b=1+22/65$, $R=.996$, $B=3.61$. On each round $f_A$ decreases from 1 to $1-\epsilon$, $f_B$ increases from $1-\epsilon$ to 1. The core arc has length at most $(B+b-R)(1-\sqrt{1-\epsilon})<.000021$. Its convex plane normal turns exactly $\pi/2$ between its two ends. Thus its true parallel arc has length at most $R\pi/2+.000021$. The connecting upper roof has the straight $z$ generator of length $2(b-R)\sqrt{1-\epsilon}$. Taken together these three original curves give an intrinsic distance upper bound below **3.8141**. Even modifying the middle roof while retaining both original rounds and their edge positions cannot increase the last contribution beyond $.703$ on a complete surface of reach at least $.9212$, by the short-chord bound for the same physical roof-edge points.

In the particular moving side $q(0)=q(\pi)=0$. Their two upper-edge labels keep the same angular foot through the entire variable width. Their separation in $z$ is at least $2[(1-\tau)b+\tau A]\cos a$, where $A=1+22\prod_{k=3,5,\ldots,65}(k-1)/k>4.4068$. The $B_z$ components add a further nonnegative term to this separation. For $\tau\ge.19$ this already exceeds 3.8141. The marked metric mismatch necessary for these two endpoints is also far larger than one part per million. The previously reported five-phase check compared chords between the hard belt and the **lower** edge of the free side; that different comparison remains valid.

## A minimum amount of transverse bending is necessary without prescribing the receiver

Keep the original complete metric and the terminal true negative belt, now allowing the entire free cap to move in three dimensions and the receiver to change arbitrarily. Its necessary curvature radius is at least $r=.9212$ because the initial sphere contains its two opposite points on the $y$ axis at $\pm(B+R)$. Compare the material paths $s=0,P/2$ from the hard waist-side limit at $v=.30$ through the return and straight across the original flat side. In the original metric these curves are geodesics by material reflection in $x=0$. Consequently in any exact isometric completion their acceleration in physical arclength is the normal curvature. The initial material length of either return is at most $L=.80025$. Indeed $Y_v=e_y+h'(V-e_y)$, $|Y_v|^2=1+h'(h'-1)|V-e_y|^2$, $|h'|\le1$ and $|V-e_y|\le.42(.0372)$ by the original hard-belt meridional curvature estimate. At the prescribed terminal hard belt, the incoming unit tangent has angle less than $\alpha=.0113$ to $e_y$ by the same estimate on $[0,.30]$.

For either path let $e$ denote the horizontal direction toward its opposite hard point, along $\pm z$. If $T=\alpha+L/r<.88001$, the inward $e$ displacement of the return is at most $r(\cos\alpha-\cos T)<.3343$. Its outgoing tangent has $e$ component at most $\sin T$. On the flat side write $k_i(v)=|\mathrm{II}(\partial_v,\partial_v)|$ on this material geodesic; its length is $W<2.51$. Integrating the unit tangent's angle bound and using concavity of sine up to its maximum gives the additional inward displacement bound
$$
W\sin T+\cos T\int_0^W(W-v)k_i(v)\,dv .
$$
The formula is still an upper bound when the evolving angle reaches $\pi/2$, because the endpoint tangent line to sine at $T$ dominates the function capped there. The two hard points have terminal $z$-separation at least $2(.05b+.95A)-2(.001674)>8.5035$, whereas the two upper-edge material labels are at most 3.8141 apart. On at least one weak material line it follows that
$$
\int_0^W(W-v)k_i(v)\,dv>.118,\qquad \sup_v k_i(v)>.0374.
$$
In particular no completion can keep both of these spatial material lines straight. If the side has the above rectifying coordinates, the rank-one shape operator gives $k_i\le q^2/[r(1+q^2)]$. Some point on one of these two lines needs $|q|>.188$. These last statements concern exact $g$. They do not use a connection estimate based only on finite $C^0$ metric error.


A further two-mirror obstruction using the entire family of upper-edge shortcuts is recorded separately.
