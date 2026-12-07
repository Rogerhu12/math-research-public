# R1385. Two nested mirror circles cannot close the R1384 waist within the required thickness

**Status: proved.** This result concerns the original $.72/.75$ cutoff class of R1384.

Let a compact embedded $C^2$ surface in Euclidean three-space contain the exact R1384 hard belt. Suppose a plane contains its waist $\Gamma$ and a second disjoint embedded circle $\Sigma$, with the plane normal tangent to the surface along both circles. Suppose the two bounded planar Jordan disks are nested. Then the surface has $\operatorname{reach}<D/10$, where $D$ is its diameter. In particular this excludes the proposed reflected torus with two coplanar mirror seams when the half-turn about the plane origin preserves each seam and acts freely on it.

## Directed waist bounds

Use the full smooth monotone cutoff class in [R1384](R1384-a-sixth-power-waist-with-a-certified-material-gap-and-two-moving-sectors.md). Its strictly convex waist has opposite long tips at distance $2a$ and lies in the strip of half-width $b$ between its short supports. The directed checker gives
\[
a>1.151,\qquad b<.440,\qquad 5b<2a.
\]
For $0\le q\le\pi/2$, the turn $\phi$ of every allowed cutoff dominates the turn obtained by truncating $\cos^6q$ sharply at $.75$ and renormalizing. With $I(x)=\int_0^x\cos^6q\,dq$, this lower turn is
\[
\phi_*(q)=q/5+(2\pi/5)\,I(\min(q,.75))/I(.75).
\]
Sine increases and cosine decreases on this range. On 512 equal subintervals, the left sum for $\sin\phi_*$ bounds $a/r_0$ from below and the left sum for $\cos\phi_*$ bounds $b/r_0$ from above. The extended [integer checker](../computations/6b811939_six_power_waist.py), at scale $10^{20}$, returns respectively
\[
115106579752128916007,\qquad 43922193570538289366,
\]
using $.859<r_0<.8591$. All four previously published R1384 bounds are unchanged.

## The two possible nestings

Write $d=\operatorname{dist}(\Gamma,\Sigma)>0$. A minimizing planar chord is perpendicular to both curve tangents. The plane normal is also tangent to the surface, so this chord is normal to the full surface at both endpoints. The reach normal-chord inequality gives $\operatorname{reach}\le d/2$. Explicitly, every normal ball of radius $t<\operatorname{reach}$ is disjoint from the surface; comparing its center $p+t\nu(p)$ to another point $q$ gives $2t|(q-p)\cdot\nu(p)|\le|q-p|^2$, and then let $t$ increase to reach. Thus this bound does not assume the chord midpoint has no third nearby surface point. Required thickness would force
\[
d\ge D/5.
\]

If $\Gamma$ bounds the outer disk, each point of $\Sigma$ is within distance $b$ of $\Gamma$. Indeed, from that point take a perpendicular ray to the nearer edge of the enclosing width-$2b$ strip. The ray leaves the outer disk no later than that edge. Hence
\[
d\le b<2a/5\le D/5,
\]
a contradiction.

If $\Gamma$ bounds the inner disk, its entire open planar $d$-neighborhood lies in the outer Jordan disk: each radius-$d$ open ball centered on $\Gamma$ misses $\Sigma$ and has its center inside the outer disk. The outer disk, and therefore its boundary, has width at least $2a+2d$ in the long-tip direction. Consequently
\[
D\ge2a+2d\ge2a+2D/5,\qquad D\ge10a/3>3.836.
\]
The retained R1384 hard belt has a principal curvature of magnitude $3.60$. Its focal radius bounds reach by $1/3.60$, so required thickness would instead give $D\le10/3.60<2.778$. This is the second contradiction.

## Application and scope

For the half-turn application, each invariant closed Jordan disk has a fixed point by Brouwer's theorem. The origin is the only fixed point of this half-turn in the plane and cannot be on either boundary because the action there is free. Both disks therefore contain the origin in their interiors. Their disjoint boundaries make the disks nested, as required.

An additional restriction applies if both proposed mirror planes are *global reflection symmetries of the entire compact surface*, and the same ambient axial half-turn preserves each planar seam and acts freely there. An invariant seam plane is either perpendicular to the half-turn axis or contains that axis. In the latter case the restriction of the half-turn is reflection in the axis; an invariant connected circle missing the axis is impossible because it would be contained in one of two interchanged half-planes. Both mirror planes must therefore be perpendicular to the axis. If distinct, their reflections compose to a nonzero translation, which cannot preserve a compact nonempty surface. They must coincide, returning to the proved obstruction. The global reflection hypotheses in this paragraph are additional; the tangency assumptions alone do not imply them.

Ordinary polar caps remain permitted away from the waist. This theorem does not exclude other radial inputs, noncoplanar seams without the additional global symmetries, or other closed topologies. A wider cutoff changes the waist and is not included without new bounds.

## Literal verification

Root ran the complete extended Python source with exit 0 and reproduced all six numerical bounds above. The extended source has 4096 bytes, Git blob `c87ad47a2d4ada0e4996af00195bd15d049610d9`, SHA-256 `f6f9e65af85642459bef93047c8e5e71b0b05d8f5db7d75c71eaace79d0bd60d`. The earlier four-bound source remains at Git blob `62a6a59610567b385135eea093104692e16d050b` and in its recorded public run. This new execution is a source-level extension, not a claim that the old public job ran the new lines.

## Public return of the extended kernel

Public run 47793639228/job 146541836000 completed successfully on 2026-12-07 at 09:48 UTC. Its actual pull/read commit was ac36f34cf833485df1c4134093e16ffb0487ec38, with all three README differences empty. Root read the full returned job log: Python 3.14.4 reproduced all six exact scaled integers, and Node 22.23.5 independently reproduced the original 1024-cell bounds. Artifact 16046534478 contains eight files, 1,638 ZIP bytes; the uploader reports SHA-256 219778a38951e1dbe55a7c82d5c15f62e7d23e1c0cafa37779dd4aa6e7cae879. This receipt is based on actual returned stdout and artifact metadata, without a separate local ZIP download claim.

## Stronger obstruction when the waist center is exterior

A second mirror seam is unnecessary under a precise alternative hypothesis. Let a connected closed embedded $C^2$ surface $S$ contain the same original R1384 hard belt. Let the waist plane be $\Pi$, its strictly convex Jordan disk be $\Omega$, and its centered long tips be $(\pm a,0,0)$. Assume that the center $0$ belongs to the unbounded component of $\mathbb R^3\setminus S$. Then $S$ cannot have reach at least $D/10$.

Here is the full argument. Put $\tau=\operatorname{reach}(S)$ and suppose $\tau\ge D/10$. For any $y\in(S\cap\Pi)\setminus\Gamma$, choose a point $p\in\Gamma$ nearest to $y$ within the plane. The chord $y-p$ is perpendicular to the planar tangent of $\Gamma$. The hard belt's other tangent at $p$ is perpendicular to $\Pi$, so $y-p$ is normal to the full surface there. The normal-ball inequality already proved above gives
\[
 |y-p|\ge2\tau.
\]
Every point of $\Omega$ is within distance $b$ of $\Gamma$: intersect the line through it perpendicular to the width-$2b$ strip's supports with the convex disk; the nearer endpoint has distance at most $b$. Since $D\ge2a$ and the directed bound is $b<2a/5$, we have
\[
 b<2a/5\le D/5\le2\tau.
\]
Consequently $S$ has no point in the open planar disk $\Omega$. That disk is connected and contains the center, so it lies entirely in the unbounded complement of $S$.

The Jordan separation theorem gives one bounded inside region for the connected closed embedded surface. At each long tip, the long-axis direction is normal to $S$, since its tangent plane is spanned by the waist tangent and the perpendicular axial direction. Thus a long-axis ray crosses $S$ transversely at that tip. Immediately before the crossing it lies in $\Omega$, hence outside the bounded region; immediately after, it lies inside. Compactness forces that ray to meet $S$ again before it eventually reaches the unbounded exterior. Write such subsequent points as $y_+=(a+d_+,0,0)$ and $y_-=(-a-d_-,0,0)$, with $d_\pm>0$.

The chords from each tip to its subsequent point are normal at the tip. They need not be normal at the other endpoint, and no assertion about nearest points to their midpoints is used. The same normal-ball inequality gives $d_\pm\ge2\tau$. It follows that
\[
 D\ge |y_+-y_-|=2a+d_++d_-\ge2a+4\tau
 \ge2a+\frac{2D}{5},
 \qquad D\ge\frac{10a}{3}>3.836.
\]
The retained hard belt has actual principal curvature magnitude $3.60$, so $\tau\le1/3.60$. Required thickness also gives $D\le10/3.60<2.778$, a contradiction. This proves the claim without assuming any second seam, any nesting of additional circles or any global mirror plane.

In particular, suppose the material surface carries a free half-turn $P$ and an embedding $X$ obeys
\[
 X(Pp)=\mathcal R_\pi X(p),
\]
where $\mathcal R_\pi$ is the ambient half-turn about the perpendicular axis through the waist center. The image cannot meet that axis: otherwise $\mathcal R_\pi X(p)=X(p)$ and injectivity would imply $Pp=p$, contradicting freeness. The whole axis is connected, disjoint from the compact image and extends to infinity, so the waist center is exterior. The obstruction therefore applies to every such equivariant closed receiver containing this original hard belt, including free-circle-action torus proposals with that ambient half-turn. It does not apply to a polar closure with material fixed points on the axis, to an equivariance-free topology, or automatically to the different wider waist. All numerical constants used here were already supplied by the full directed kernel above.
