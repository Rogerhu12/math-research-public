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
