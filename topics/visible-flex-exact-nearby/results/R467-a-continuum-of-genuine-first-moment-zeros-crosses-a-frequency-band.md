# R467. A continuum of genuine first-moment zeros crosses a frequency band

Let $g_{t,s}$ be the regular shooting metric of the R422 two-pulse rectangle. Use the fixed negative donor $C_*$ and its complete mixed primitive $Q_*$ from R407, the same material angle, and the normalized $\pi$-periodic average. Set
$$
I=[15/32,1/2],\qquad
d_1(t,s)=\langle(C_{g_{t,s}}[Q_*]-C_*)\cos2\theta\rangle.
$$
On the entire frequency band the two sides have the strict signs
$$
d_1(t,-1)>0.00025102806572,\qquad
d_1(t,1)<-0.00000823902062214
\quad(t\in I).
$$
Consequently the genuine zero set contains a compact connected subset of $I\times(-1,1)$ meeting both end frequencies. Its frequency projection is all of $I$. More generally this conclusion holds for each separate level set $d_1=\xi$ with
$$-0.00000823902062214\le\xi\le0.00025102806572.$$
Every member of the continuum has the common R422 meridian-length bound $1.658139$ and global shape bound $7.27$.

## Both whole side comparisons

On each side the material location $s$ stays fixed and the trial is the physical-frequency quadratic through $15/32,31/64,1/2$. The two halves are checked on their closed intervals. The [whole-side shooting enclosure](../notes/2026-12-06-e68bc6c3-matching-high-strip/t-side-shooting.md) contains the actual regular-pole amplitude for every frequency on each side. At every fixed offset from the center of that tube the physical meridian tables and the fixed-physical-coordinate parameter remainder enclose the radial metric on the full half. The bounds are uniform in the offset. The actual shooting amplitude is selected on each individual metric.

Use the corrected R427 primitive $\widehat Q_{192}$ in the trace comparison. Each signed characteristic uses $P\pm(.000575-.00165y)$. The scalar root residual is integrated after subtracting a reference quadratic in frequency. The common-ring calculation integrates the difference of the radial means after subtraction and retains all angular differences between the root and annular trials. The [comparison construction](../notes/2026-12-06-e68bc6c3-matching-high-strip/side-wide-paid.md) gives the R405 root-to-annulus join for each sign when its scalar gain exceeds the two-circle cost and the additional physical annular area. The full annular check propagates a continuous added radial weight inward from zero on the outer ring. Every indicated radial leaf covers all material angles. The admissibility bound stays positive. The two full-angle sphere crossings connect these barriers to the genuine regular pole.

The root overlap uses the physical circle pairs $(.040016521949152915,.08037457396612459)$ on the early side and $(.04001652679794053,.08037701068548884)$ on the late side. Their outer sphere crossings use $(1.3131429711259528,1.4861580276630146)$ and $(1.311326015705265,1.4868751416959252)$, respectively. Across the four comparisons the positive polar gaps exceed $.592\,10^{-6}$ and the negative ones are below $-.55\,10^{-6}$; the root elliptic residual for either signed field exceeds $.0001504259$. The table uses outward bounds. Its last column is the smaller of the two signed surpluses after all charges.

| $s$ | $t$ | Annular leaves | Added physical area upper bound | Net root overlap lower bound |
|---:|---|---:|---:|---:|
| $-1$ | $[15/32,31/64]$ | 1016 | $1.094075\,10^{-5}$ | $6.27304\,10^{-6}$ |
| $-1$ | $[31/64,1/2]$ | 1016 | $1.096967\,10^{-5}$ | $5.99678\,10^{-6}$ |
| $1$ | $[15/32,31/64]$ | 1126 | $8.388279\,10^{-6}$ | $3.44794\,10^{-6}$ |
| $1$ | $[31/64,1/2]$ | 1126 | $8.397946\,10^{-6}$ | $3.16543\,10^{-6}$ |

At the common rim $|a_* C[\widehat Q_{192}]-P|\le.000575$. Thus the absolute cost for its first cosine is $2(.000575)/(\pi a_*)$. The normalized pressure moment itself is the selected first physical coefficient divided by $2a_*$. Its quadratic Bernstein controls cover each whole side. The true-input fee from R427 is at most $92(.000000090968+.00000001823609)=.00001004677628$, uniformly in all metrics here. For the positive lower bound subtract the frozen donor upper endpoint $-.04726533032148238$. For the negative upper bound subtract the frozen lower endpoint $-.04726647973123653$. The two signed lower margins before rounding are $251028065724873309584703407\,10^{-30}$ and $8239020622146004383133565\,10^{-30}$. The signed margins refer to the original fixed $Q_*$.

The exact shooting-table hashes, selected trial identities, polar gaps, root states and physical subtractions are in the [early receipt](../notes/2026-12-06-e68bc6c3-matching-full-sides/early-mid-15-receipt.json) and [late receipt](../notes/2026-12-06-e68bc6c3-matching-full-sides/late-mid-15-receipt.json). The source is pinned at commit 91f44492085ccdae7934d1c221e421e89e149aee in [the joint run](https://github.com/Rogerhu12/math-research-public/actions/runs/47596029270), jobs 145913118779 and 145913118714.

## Connected crossing on the true parameter rectangle

Fix an indicated $\xi$ and put $f=d_1-\xi$. The weak moment continuity used in R451 applies on this compact R422 rectangle with fixed input $Q_*$. Every point has the same continuous regular shooting branch and the common R422 bounds. In particular $f>0$ along $s=-1$ and $f<0$ along $s=1$, with strict margins also at the two endpoint choices of $\xi$.

Triangulate the rectangle by meshes with diameter tending to zero and with its boundary made of edges. On each mesh choose a scalar $\epsilon_h\to0$ different from every vertex value of $f$, with modulus less than half the minimum boundary margin on the two horizontal edges. Interpolate $f-\epsilon_h$ affinely on the triangles. These functions $f_h$ converge uniformly to $f$ by uniform continuity. No vertex is a zero. A triangle meeting their zero set contains a single interval joining the interiors of two distinct edges. The intervals pair across interior edges, so their union consists of polygonal cycles and arcs with boundary endpoints. No endpoint lies on the two horizontal sides. On the side $t=15/32$, the endpoint signs at $s=-1,1$ are opposite, hence the number of its zero crossings is odd. Arcs whose two ends lie on that side account for an even number. At least one arc $K_h$ joins the two distinct fixed-frequency sides.

The distance functions to the $K_h$ are uniformly bounded and $1$-Lipschitz. By a finite-net diagonal subsequence they converge uniformly. The zero set $K$ of their limit is nonempty by compactness. It is the Hausdorff limit of the selected arcs: uniform convergence approaches every point of $K$ by points of $K_h$, and a subsequence of points of $K_h$ a fixed distance from $K$ would have a limit where the distance function vanishes. Points on each fixed-frequency side have limiting points in $K$. If $K$ split into two disjoint nonempty compact sets, take disjoint neighborhoods of them separated by a positive distance. Every sufficiently late arc would both lie in their union and meet both, contrary to connectedness. Thus $K$ is connected. Uniform convergence of $f_h$ gives $f=0$ on $K$. Its continuous frequency projection contains both endpoints of $I$ and hence all of $I$. Strict signs on $s=\pm1$ place $K$ in $I\times(-1,1)$.

This supplies a true connected level set. To obtain a common first and fourth moment by this route one still needs both signs of $d_2$ on one such connected zero set, or a full two-row boundary degree on another rectangle. R457 and R458 supply opposite fourth-moment signs at two other fixed frequencies. The present band alone leaves simultaneous two-moment and full circular matching open.
