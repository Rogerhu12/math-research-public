# An actual fillet contact and the full spherical arc force the maximal saddle body below the required exterior reach

The initial maximal visible core $\Omega$ has two simultaneously active exterior ball centers at a free point. The actual boundary of $K=\Omega+\overline B_{.49}$ has reach strictly less than $.470$. Its diameter is exactly $4.82$, so this initial body fails the required $.482$ tube. The moving hard ribbon, the two interior separators and their previously established intrinsic distance bounds retain their separate conclusions. The closed body constructed by a further morphological closing has a different boundary.

## A point with two genuine material contacts

Use $R=.49$, $B=2R=.98$ and the fixed receiving edge at azimuth $\phi=\phi_0-.003$. Let $A$ be its inward center, $e_\rho$ the horizontal radial direction, $e_\phi$ the increasing azimuth direction and $e_z$ the upward direction. Write
$$
n(\theta)=\sin\theta\,e_\rho-\cos\theta\,e_z,\qquad
h=-.62,\quad k=B-\sqrt{B^2-h^2},\qquad
p(\theta)=A+h e_\phi+k n(\theta).
$$
For $1.08\le\theta\le1.09$ the points $p(\theta)$ stay strictly inside the diameter lens $\overline B(M,1.920)$. The true center $b_1=A+B n(\theta)$ lies on the circular rounding and satisfies $|p-b_1|=B$. Indeed $h^2+k^2=2Bk$. For another meridian angle $\alpha$ the squared endpoint distance is
$$
|p-A-Bn(\alpha)|^2=B^2+2Bk\,[1-\cos(\alpha-\theta)] .
$$
Over the entire real meridian the segment-foot test $(A+B n(\alpha)-p)\cdot(p-O)>.09802$ places the minimum distance to $[O,p]$ at $p$. At every fixed meridian angle the distance from any point of $[O,p]$ to the rounding center increases with azimuth through the physical strip. This follows from the strictly negative dot products of both $p-C$ and $O-C$ with every increasing azimuth direction in that interval. Here $C$ is the stationary sphere center. Thus the whole rounding satisfies the visibility inequalities, with $b_1$ active. A separate integer comparison against all 20,117 wide-strip, 16 narrow-strip, 16 plane and four first-sphere source boxes excludes every other piece except the spherical arc.

Let $m(\theta)$ be the minimum distance from $[O,p(\theta)]$ to the compact set of all exterior centers on the actual positive-width spherical arc. This minimum is continuous. At $1.08$ a directed cover of the whole arc gives $m(1.08)>B+.00002864$. At $1.09$ the actual centerline point with longitudinal material coordinate $.129$ has endpoint distance below $.979075$. Therefore $m(\theta_*)=B$ somewhere strictly between these values. All possible minimizing arc centers $b_2$ at this crossing have positive $(b_2-p)\cdot(p-O)$ and hence touch at the endpoint. The interval computation uses the physical transverse width of the entire arc. In particular the centerline supplies only the strict upper sign at the right endpoint. The full curve on both sides enters the left sign and the enclosure of all possible minimizers.

At $p=p(\theta_*)$ every true constraint of $\Omega$ holds. The two equal-radius open balls $B(b_i,B)$ contain no point of $\Omega$. Both contain $p$ on their boundary.

## The obstruction occurs on the actual outer parallel surface

Set $n_i=(b_i-p)/B$, $c=|.69 n_1+.31 n_2|$ and $v=(.69n_1+.31n_2)/c$. For every $z\in\Omega$ the two disjoint open balls give
$$
2B n_i\cdot(z-p)\le |z-p|^2,\qquad
2Bc v\cdot(z-p)\le |z-p|^2.
$$
The directed lower bound $Bc>.8045378$ implies that $p$ is the unique nearest point of $\Omega$ to $p+t v$ for $0<t<Bc$. Consequently $x=p+.49v$ is a true exterior boundary point of $K$, with exterior proximal unit normal $v$. This proves that the point used in the obstruction survives the first offset.

The original inward hard center $A$ belongs to $\Omega$. Take $L=.960$. Throughout the possible locus of the second contact the strict comparison is
$$
2L v\cdot(A-p)-|A-p|^2>.00101856.
$$
Thus $d_\Omega(p+Lv)<L$ and $d_K(p+Lv)<L-R=.470$. If $\partial K$ had reach at least $.470$, its exterior proximal normal at $x$ would extend at unit speed with distance equal to its parameter up to $.470$, including the endpoint by continuity. This contradicts the strict inequality. The argument uses an actual core point and a normal to the outer parallel surface, so a failure of a sufficient normal-cone direction test plays no role in the conclusion.

The 160-bit Arb source and the exact integer checks are in blob `4772761d9a54b0902ddbf9161d523badfb98ae4d`. The left sign required 165 interval leaves. The coupled test used 595 strictly separated angular boxes and 335 allowances for possible true contacts. The stored certificate has artifact ID 16118513252, 727 bytes, SHA-256 `2494816dcac66c5dee4e7073232d9d86f864876b87e47e58bff20b99b5531641`. [Native run 47952578500](https://github.com/Rogerhu12/math-research-public/actions/runs/47952578500) · [Exact initial diameter](R940-the-two-directed-safe-centers-realize-the-full-4point82-diameter-of-the-maximal-saddle-body.md) · [The separate double-offset body](R940-double-offsets-preserve-the-complete-saddle-hard-patches-and-give-an-explicit-positive-reach-through-the-whole-motion.md)
