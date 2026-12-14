# Ordered pairs of overlapping mirror chords

**Proved.** The signed curvature bounds of the [fixed-metric mirror test](./R940-an-exact-two-chord-test-on-mirror-curves-at-one-fixed-induced-metric.md) control turns between two intervals with their left and right endpoints in the same order. The intervals may overlap or have a gap. The following version requires that each interval have length at most $\pi R/2$. It also gives a search over all such pairs in a finite table without listing the pairs.

For use on a mirror, let $s$ be common arclength, $R$ a reach lower bound and $k$ the signed plane curvature of the mirror in a continuous family of exact embeddings with the same material and spatial reflection. Orient the mirror plane consistently. An anchored embedding has signed curvature $k_*$ along this mirror and intrinsic curvature $K$. As in the linked proof, the arc tangent is principal, both principal curvatures are bounded in absolute value by $1/R$, and their product is fixed. Thus $\ell\le k\le u$, with
$$
 \ell=\begin{cases} R|K| & K\ne0,\ k_*>0,\\ -1/R &\text{otherwise},\end{cases}
 \qquad
 u=\begin{cases}-R|K| & K\ne0,\ k_*<0,\\ 1/R &\text{otherwise}.\end{cases}
$$
The order argument below works for arbitrary measurable bounds $-1/R\le\ell\le u\le1/R$. It is independent of how the bounds were obtained.

## Order for arbitrary overlapping windows

For a curvature profile $w$ in this range take $\theta(s)=\theta_0+\int_{s_0}^s w$. Write
$$
 Z_w(a,b)=\int_a^b \exp(i\theta(v))\,dv,\qquad
 \phi_w(a,b)=\arg Z_w(a,b).
$$
Use the real argument close to $\theta(a)$, continuously in the endpoints and the profile. On $I=[a,b]$ of length $0<h\le\pi R/2$ the angle range is at most $\pi/2$, so this argument is well defined. For windows $I=[a,b]$, $J=[c,d]$ of these lengths write $I\le J$ if $a\le c$ and $b\le d$. Then
$$
 \phi_\ell(J)-\phi_\ell(I)
 \ \le\ \phi_k(J)-\phi_k(I)
 \ \le\ \phi_u(J)-\phi_u(I).                                    \tag{1}
$$
Equality in either bound is achieved for the corresponding extremal curvature as a plane curve, ignoring other geometric constraints.

To prove (1), first note that
$$
 |\theta(x)-\phi_w(I)|\le h/(2R)\quad (x\in I).                   \tag{2}
$$
Set $A=h/(2R)$ and $D=|x-v|/R$. On $[-D,D]$ the maximum of $\sin(y-A)$ is $\sin(D-A)$. The right endpoint gives the larger endpoint value since $\cos A\ge0$, and the interval has no internal maximum of the sine. Thus
$$
 \Im(e^{-i(\theta(x)+A)}Z_w(I))
 \le\int_a^b\sin(|x-v|/R-A)\,dv
 =2R\left[\cos A-\cos((x-a)/R-A)\right]\le0.
$$
Apply the reflected statement to get (2).

The derivative of $\phi_w(I)$ with respect to a curvature change at $s$, up to a term independent of the window, is
$$
 W_I(s)=
 \begin{cases}
 1&s\le a,\\
 \Re\left(Z_w(s,b)/Z_w(a,b)\right)&a<s<b,\\
 0&s\ge b .
 \end{cases}
$$
Indeed take the base point $s_0$ before all windows and differentiate under the integral, then interchange the two integrations. At fixed $a<s<b$ the two endpoint derivatives of $W_I(s)$ are
$$
 \Re\,\frac{e^{i\theta(a)}Z_w(s,b)}{Z_w(a,b)^2},\qquad
 \Re\,\frac{e^{i\theta(b)}Z_w(a,s)}{Z_w(a,b)^2}.
$$
Both are nonnegative. After dividing out the phase of the denominator, each real integrand contains a cosine with argument of absolute value at most $h/R\le\pi/2$ by (2). The kernel is continuous through $s=a,b$. Interpolate both endpoints linearly from $I$ to $J$. The length stays within the same allowed range and $W_I(s)\le W_J(s)$ follows. Along the linear interpolation of curvature from $\ell$ to $k$ the derivative of the difference of the two chord arguments is therefore nonnegative. Repeating from $k$ to $u$ proves (1).

## Price in measured positions

Place a measured plane curve and the candidate in the same oriented plane by any orientation-preserving rigid motion. Write $p,q$ for the measured chords on $I,J$ with lengths $P,Q>0$. Let $d\in[0,\pi]$ be the circular distance from $\arg(q/p)$ to the interval in (1) modulo $2\pi$. Write $m=\min(P,Q)$, $M=\max(P,Q)$. The maximum distance of corresponding endpoints is at least
$$
 D(P,Q,d)=
 \begin{cases}
 \dfrac{PQ\sin d}{2\sqrt{P^2+Q^2+2PQ\cos d}}&
 d<\pi/2+\arcsin(m/M),\\[6pt]
 m/2& d\ge\pi/2+\arcsin(m/M).
 \end{cases}                                                      \tag{3}
$$
Indeed at distance $\delta<m/2$ the two arguments can change by at most $\arcsin(2\delta/P)$ and $\arcsin(2\delta/Q)$. The sum increases continuously to $\pi/2+\arcsin(m/M)$. Solving for the distance when the sum equals $d$ gives (3) by the sine addition formula. It applies even at a shared endpoint. The linked three-point test can be sharper there. For a comparison allowing orientation reversal, test both orientations and use the smaller required distance.

## Search in a finite table

Index windows by integer starts $i$ on a common arclength grid with prescribed positive integer widths $w_1<\dots<w_m$. Take consistent argument lifts of the measured chords. Test the two arrays
$$
      f_I=\phi_{\rm meas}(I)-\phi_\ell(I),\qquad
      g_I=\phi_u(I)-\phi_{\rm meas}(I).
$$
The corresponding arrays for an admissible curve must be increasing in the endpoint order. For a trial displacement $\delta$ and windows of length in space exceeding $2\delta$, allow each measured angle a slack $r_I=\arcsin(2\delta/|p_I|)$. For either array $z$, a search for an inversion exceeding the two slacks reduces to
$$
  M_{i,k}=\max\{z_{i,k}-r_{i,k},
     M_{i-1,k}, M_{i,k-1}, M_{i+w_k-w_{k+1},k+1}\}.
$$
Ignore nonexistent terms and, for omitted windows, omit only their own contribution. Indeed every predecessor of equal width and strictly smaller start is covered by the second term, every predecessor of smaller width by the third, and every longer predecessor ends no later than $i+w_k$, hence belongs to the last predecessor set. Each predecessor in the recursion is itself ordered below $(i,k)$. Increasing $i$ first and then $k$ within each row evaluates one pass in linear time in the number of table entries. If $M_{i,k}>z_{i,k}+r_{i,k}$, recover the predecessor attaining the maximum. When the lift of a measured argument need not agree across windows, this is only a way to propose pairs. **Use the circular distance in (3) separately for each recovered pair.** That final check requires no prior agreement of lifts.

For the [quartic motion and realized comparison](./R940-one-real-comparison-surface-and-a-certified-bridge-at-the-middle-of-the-quartic-motion.md) this is a way to choose which positions on each mirror to reconsider during fixed-metric refinement. The curvature bounds require the signed hypothesis above. A finite spectral discrepancy alone does not supply that hypothesis, and the chord test does not certify or exclude a one-ppm approximation.
## Three mirrors in the eleven-region motion

Use the [physically realized comparison](./R940-one-real-comparison-surface-and-a-certified-bridge-at-the-middle-of-the-quartic-motion.md) as the prescribed pose and the original eleven changes in the quartic motion as guides. The tube radius in this search is $R=0.29866$. For each of the three plane curves compute the signed curvature in the increasing material coordinate and the Gaussian curvature from the two position jets. Accumulate the comparison lengths by trapezoidal integration. Build the two bounding plane curves by the same quadrature for turn and then for the unit tangent. Evaluate positions and the lifted angle guides by cubic splines on a common equally spaced comparison arclength grid. Search 42 geometrically spaced window lengths from .008 to .46, rounded to whole station differences. For a candidate pair returned by the ordered search, recompute the circular distance of its turn to the allowed arc, and use the two distinct chord lengths to infer the displacement diagnostic above.

| mirror coordinates | guide clock at fine maximum found | coarse estimate | fine estimate |
|:---|---:|---:|---:|
| $x,y$ | 0 | .0007897021 | .0007822394 |
| $x,z$ | 35 | .0000432015 | .0000432019 |
| $y,z$ | 29 | .0003658501 | .0003631121 |

The coarse pass uses angular and radial parameters 3840 and 96, 2048 comparison arclength steps and all 72 integer clocks. The fine pass doubles each spatial parameter and checks the 285 quarter clocks. At the fine waist pair the four station indices are $0,94,102,477$. The estimated guide turn .3022492 exceeds the estimated upper turn .2465431. These are floating point searches for candidate feet. In particular the change in the estimated meridian length from 2.286268 to 2.286490 precludes using the last displayed digits as an integration error bound. This gives no certified cost for any nonzero allowed strain.

[Search source](../scripts/r940_the_order_of_overlapping_mirror_windows_on_the_quartic_motion_and_its_induced_comparison.py) at 62a64e2cbe13bd5a8d9cc5e4c9f4ce79f912984c, run 49389392438, job 152009133049, native archive 16807379371, windows.json SHA-256 d77964bb529049567b8ab743d7c4079001b6a133ca6f71e25923fa050a3e1d74.
## Certified horizontal loss from the axis of the realized middle

**Proved by interval computation.** Take the [specific realized comparison](./R940-one-real-comparison-surface-and-a-certified-bridge-at-the-middle-of-the-quartic-motion.md) $H=Y^*I$ and let $X$ be the initial position of the eleven-region guide before the proposed updates. In the original material coordinates take two waist labels
$$
          p=(v=0,\phi=0),\qquad q=(v=0,\phi=33\pi/480).
$$
For any spatially $C^2$ isometric motion at this $H$, continuous in spatial $C^2$, visiting $Y$, preserving the material and world coordinate reflections, with reach $\ge .298645$, **every** one of its positions $F$ satisfies
$$
         F_x(p)-F_x(q)<.060415708,\qquad
         \max_{a=p,q}|F(a)-X(a)|>.0049517324.                 \tag{7}
$$
Positions are compared with these fixed world axes and labels. If $F_x(p)=X_x(p)$, the second label alone costs more than $.0099034648$. The same strict displacement threshold holds for all sufficiently advanced members of any sequence with uniform relative spectral error tending to zero, the same reach and mirrors, and a clock recovering $Y$ uniformly in each family in the limit. The times of recovery and the times compared may depend on the member. The first coordinate-axis labels are assumed on the same oriented rays as for $Y$ throughout. This last convention also follows by continuity for exact coordinate-reflection-equivariant embeddings through $Y$.

This excludes the corresponding small-displacement refinements even with arbitrary new derivatives and time partitions. The comparison, the anchor and the mirror constraints matter. There is no numerical cutoff here for a single nonzero tolerated error. In particular (7) alone does not rule out an isolated one-ppm interpolation, an unanchored input, or the replacement by [flat open strips](./R940-a-flat-open-grid-on-one-thick-macro-motion-with-all-six-axis-feet-preserved.md).

### Scalar calculation

Write $s$ for $H$-arclength on the quarter waist starting at $p$. In the oriented plane $(x,y)$ the initial unit tangent at $p$ is $e_y$ by the two crossing mirrors. The tangent for increasing arclength is $(-\sin\alpha,\cos\alpha)$ with $\alpha(0)=0$. The signed curvature is $k=\alpha'$ and $|k|\le1/R$. On a closed interval of strict positive Gaussian curvature where $Y$ has negative signed waist curvature, the trial has $k\le 0$. For an exact family this follows from the principal directions at a reflection and continuity in time. For sequences use [persistence on positive patches](./R940-an-exact-two-chord-test-on-mirror-curves-at-one-fixed-induced-metric.md#persistence-on-a-positive-patch-under-uniform-metric-refinement). The reference is piecewise smooth $C^{2,1}$ here. The finite collection of retained intervals is in open positive patches. The limiting curve has the reference arclength, is $C^{1,1}$ and satisfies the same upper rate bound a.e. Its initial tangent follows from the mirrors, regularity and the positive side. To see the latter, the image of an interior label cannot meet its reflected twin. For distinct fixed labels their limiting chord cannot vanish by the lower intrinsic distance bound and the short-chord inequality for reach. In each family the interior side is therefore the anchored one.

Use an upper turn model starting at zero with rate zero on the retained intervals and $1/R$ everywhere else. Up to arclength $\pi R/2$ both true and upper turns lie in $[-\pi/2,\pi/2]$. Thus the horizontal drop, the integral of $\sin\alpha$, is bounded above by that of the model. An interval of length $l$ starting at model angle $a$ costs $l\sin a$ in the first case, and $R(\cos a-\cos(a+l/R))$ in the second. Increasing any interval length increases or preserves the total bound, provided the enlarged total length is below $\pi R/2$. This proves the same upper bound with each length replaced by its own outward upper endpoint. For a limiting family use compactness along any sequence of alleged exceptions and the strict numerical margins below.

### Reproduction and exact intervals

[Source](../scripts/r940_signed_curvature_at_the_axis_of_the_actual_symmetric_comparison_surface.py) at 20ea1fd605f376ab76d6acac1be21801a5e99565, [run 49390792744](https://github.com/Rogerhu12/math-research-public/actions/runs/49390792744), job 152014117629. Native archive 16809671882 SHA-256 885a38f1e49b5f6e0ec90d0c190980a1d7b7f8eceba99e48ac91b1f40449c182. Use the same original motion digest and stored target digest as in the realized comparison calculation. No compact correction in any of the eleven footprints reaches the waist cell. At angle cell $j$ read the first position of link 0 for the guide and the last of link 70 plus the stored comparison correction for $Y$. Write $B_{i,m}(x)$ for the six radial Bernstein coefficients of coordinate $i$ of the latter in the unscaled reader, with physical multiplier $c$. The local angular parameter is $x\in[-1,1]$, $\phi=(2j+1+x)\pi/960$.

In these reader units set
$$
 U=(B_{1,0}',B_{2,0}'),\quad V_i=B_{i,2}-2 B_{i,1}+B_{i,0}
 \quad(i=1,2),\quad Z=B_{3,1}-B_{3,0}.
$$
Let $M=|U|^2$, $P=\det(U,U')$, $Q=\det(U,V)$. At the waist the transverse derivative in local radial fraction is $5Z e_z$, and the second derivative projected to the waist plane is $20V$. Therefore
$$
       ds=c\sqrt M\,dx,\qquad
       k_Y=\frac{P}{c M^{3/2}},\qquad
       K_H=\frac{4PQ}{5 M^2 Z^2 c^2}.
$$
Use 32 equal closed subintervals of each angular cell. The speed, $P$ and $K_H$ use whole-interval enclosures, with the differentiated angular Taylor bounds from the position reader. The proof uses only the branch marked positive, retaining an interval for zero rate only if $P<0$ and $K_H>0$ hold strictly throughout. A whole-interval speed bound times length suffices. No cancellation of angular Taylor remainders under integration is used.

For cells $0,\ldots,32$ the total upper length is below $.210990179$ and the retained total length is in $.019986\pm.000000302$. At $R=.298645$ the computed model upper estimate is below $.060415707528$, while the original drop exceeds $.070319172352$. This gives (7) with room to spare. The model for $R=.29866$ gives a displacement threshold $.0049531477$ at the same labels. Even at $R=.29$ there is a threshold $.0041390365$, using the end of cell 31 instead. The sign test on all nonzero-curvature intervals, valid for exact families, did not improve these numbers at the selected labels.

The reported full-quarter diagnostic is separate. For exact anchored motions each point with $K_H\ne0$ preserves the signed curvature sign and satisfies $|k|\ge R|K_H|$. Thus lower and upper integrated rates can be propagated forward from $\alpha(0)=0$ and backward from $\alpha(L)=\pi/2$. The latter endpoint follows from the turning of a simple plane curve and the two mirrors. At a subinterval start intersect the two angle bounds and enlarge over that subinterval by including zero and both extremal increments. For the upper bound on $F_x(p)-F_y(v=0,\phi=\pi/2)$ integrate the supremum of $\sqrt2\sin(\alpha-\pi/4)$ using these angle intervals. The computed upper estimate $1.061746$ at $R=.298645$ is too large to exclude the desired axial difference without a proximity assumption.
