# A closed equatorial chain of counter-sliding helicoids with arbitrarily large active area fraction

**Proved.** The [sliding joints that pass through zero turn](R940-sliding-saddle-joints-pass-through-zero-turn-and-bend-a-thick-plate-by-more-than-thirty-two-percent.md) can close exactly in the longitudinal direction. Two facts are useful. The screw drift over a half-turn of the assembled chain is independent of the distribution of the individual signed turns. One fixed translation in each rigid connector cancels that drift. Also the small-scale second derivatives need not converge in the geometric filling argument.

For any prescribed $\eta>0$ there is a $C^2$ continuous motion of closed embedded spheres with
$$
               D_0<9.78,\qquad {\rm reach}\ge1,\qquad
               \delta_{\rm mat}>.302D_0,\qquad \delta_{\rm E}>0 .
$$
A complete equatorial annulus of period $23.8$ in the longitudinal parameter and width $.5$ has **one exact common metric**. More than $1-\eta$ of its area is in strictly negative-curvature pieces, each passing through a straight central meridian and changing the sign of meridian curvature. Its area can be made arbitrarily close to $11.9$. The complementary disks are geometric fillings and their metrics may vary. In particular these are not closed isometric spheres.

## 1. Cancelling the drift with one static choice

Use Section 3 of the linked strip with four consecutive arcs of length $l=5.95$ in place of the original bend and plates. Each arc consists of $N$ identical copies, with $\epsilon=N^{-12},\ d=1/N$ and scale $\sigma=l/(N(s_1+d))$. Keep width parameter $|y|\le .30$ after scaling. The unscaled transverse argument is $y/\sigma$. Use a fixed orientation of the angular parameter in all pieces.

Let $\widehat\Omega$ be the unit screw axis, $\omega$ the angular speed and $b_1$ the terminal value of $b$, as in the [single-joint formulas](R940-a-sliding-straight-line-drives-a-rigid-helicoid-from-a-fixed-flat-plate-through-an-exact-saddle-strip.md). For turn $\Delta$ the receiver pose $G_\alpha$ with $\alpha=-\Delta/\omega$ has exact axial translation
$$
             \gamma\Delta,\qquad
        \gamma=\frac{b_1/\omega-e_2\cdot\widehat\Omega}{\omega}
                                                       =O(\epsilon).
$$
Indeed the generator of the screw has axial speed $b_1/\omega$, the added pure translation is $\alpha e_2$ and $\widehat\Omega=e_2+O(\epsilon)$, $b_1/\omega=1+O(\epsilon^2)$.

Add to the initial rigid connector in the linked construction the vector
$$
             -(1-\zeta((s-s_1)/d))\,\frac{\pi\gamma}{2N}\widehat\Omega .
$$
Under $G_\alpha$ this vector is unchanged by rotation. It vanishes near the first seam and becomes constant near the second. Its unscaled $C^2$ norm is $O(\epsilon N)$, within the existing error bounds. This correction is the same for **every** pose. The longitudinal end vector of an unturned copy without drift, $(s_1+d)e_1$, is perpendicular to the axis. Thus the component of one placed, scaled end displacement along the axis is exactly
$$
                     \sigma\gamma(\Delta-\pi/(2N)).
$$

For $0\le v\le1$ set $b_*=-1/N+v(\pi+2/N)$ and use successive signed turns
$$
             \pi-b_*,\quad b_*,\quad \pi-b_*,\quad b_*
$$
on the four arcs, dividing each equally among its $N$ copies. The estimates for the strip hold unchanged with $|\Delta|\le(\pi+1/N)/N$. Every pair of successive arcs in this pattern has signed turn $\pi$ and zero axial drift. Thus the relative pose of the first half is a half turn with perpendicular translation. The second half repeats it, so the total pose is exactly the identity. The flat end jets give $C^2$ seam closure, including the last seam. The periodic material chart has one metric at all times by construction. Every copy changes signed turn through zero. The connector length fraction tends to zero as before, and the common metric tends uniformly in coefficients to the Euclidean product on the periodic chart, giving the claimed area fraction and area.

## 2. A geometric reference over the whole time interval

Use the planar chain of length $4l$ in the $(e_1,e_3)$ plane with arclength $u$ and tangent initially $e_1$, the frame turning about $e_2$. Its four turns are as in Section 1 but with $b_0=\pi v$ in place of $b_*$. The curvature is constant on each arc, so it lies in $[0,\pi/l]$. This closed convex curve is centrally symmetric, with two axes through pairs of opposite arc midpoints. Denote it by $\Gamma_v$. We may center it by translation. Its maximum planar diameter is bounded by
$$
                2l/\pi+2l-\pi(l/\pi)=l(1+2/\pi)<9.738 .                   \tag{2}
$$
Indeed its perimeter is $4l$ and it is the sum of a centrally symmetric convex set and the disk of radius $l/\pi$. The diameter of the former is at most half its perimeter. This follows also by the support integral of Section 1 of the [four-bend geometric closure](R940-four-full-width-saddle-bends-close-the-equator-of-a-thick-moving-sphere-with-an-exact-annular-metric.md). At time zero the bound is attained by the stadium.

Use a smooth nonnegative even periodic mollifier of width tending to zero to smooth the piecewise constant curvature in $u$. Integrate the resulting unit tangent starting with the same initial direction. The half-period turn remains $\pi$ and the arcs still give a centrally symmetric convex closed curve $\Gamma_{v,N}$ of the same perimeter with the same curvature bound. Its position, tangent and unit outward normal converge uniformly over $u,v$ to those of the unsmoothed curve. For instance the curvature errors have uniformly vanishing $L^1$ norm as there are only four jumps. For each fixed $N$ the smoothed curve depends smoothly on time. Use the product of this curve with the interval $|y|\le .30$ in direction $e_2$.

The true equatorial chain converges in $C^1$ uniformly in time to the product of $\Gamma_v$ with this interval, allowing the matching translations of the references. This follows as in Section 4 of the linked sliding-joint strip. The angular vectors differ initially by $O(\epsilon)$, the total turns agree up to $O(1/N)$ on every initial part, and (4) of that strip gives first derivative errors $O(1/N)$ within each copy. Also
$$
             \sup_{|z|=1}|D^2 F[z,z]|
                    \le 1.59\,\pi/l+o(1)<.85                              \tag{3}
$$
on this part for sufficiently large $N$, since the largest turn per copy is $(\pi+1/N)/N$ and the connector costs $o(1)$ after scaling. Here $F$ denotes the assembled equatorial map.

Keep that map unchanged through $|y|\le .25$. On $.25<|y|<.28$ take a fixed smooth convex interpolation using a cutoff in $y$ between this map and the smoothed product, reaching the exact smoothed product before $.28$. The first derivative convergence persists. The second derivative bound (3), allowing $o(1)$, persists as well. In fact the terms differentiating the cutoff tend uniformly to zero by $C^1$ closeness and the other terms are convex combinations, with the smoothed product bounded by $\pi/l$.

Close the exact smoothed product at $|y|=.30$ by the same quarter-turn profile and planar end disks as in Section 4 of the four-bend geometric closure. To specify the construction, the tangent angle $\varphi$ of the turn, measured from vertical, has derivative ramping linearly up from zero to $1/1.04$ over $.005$ of meridian length, then constant, then ramping down to zero over the final $.005$ of total length $1.04\pi/2+.005$. Inward distance and extra height have derivatives $\sin\varphi,\cos\varphi$. Both final values belong to $[1.04,1.045]$. Use the inward planar parallels at these distances, then the final planar disk, and reflect at height zero. The reference product with its two disks has normal layers through radius $1.03$, since the available planar core radius $l/\pi$ exceeds $1.045$. The proof in the linked section applies directly. The same planar collar flow gives continuous $C^2$ material charts for the two disks, using the exact angular labels through the joints. Only the central strip through $|y|=.25$ is assigned the common metric.

## 3. Uniform geometry and the initial diameter

We give details because $C^1$ closeness alone would not transfer a radius bound. The reference spheres have the chord inequality
$$
            2 |N(P)\cdot (Q-P)|\le |Q-P|^2/1.03                            \tag{4}
$$
at all points by their normal layers. Each new sphere is obtained by changing only $|y|<.28$ of the central product. Points and unit normals under this correspondence differ by uniformly vanishing amounts. The modified product itself is embedded for large $N$ by the $C^1$ convergence to the embedded limiting products and compactness in time, including a uniform local lower chord bound from (3). The rest is part of the embedded reference sphere. The modified points cannot touch the end fillings because their absolute heights are at most $.28+o(1)$ while the fillings start at $.30$. This proves embedding.

If there were a failure of reach one along a sequence of $N$ tending to infinity, take two distinct nearest points to a center of distance below one. Chords of length bounded below are impossible by comparison to (4) since the nearest-point relation would give the left side at least the squared chord norm. Thus along a subsequence the chord lengths tend to zero. At least one point belongs to the changed region by (4), so both must belong to the central product chart for large $N$. Their parameter separation tends to zero modulo the period by compactness and injectivity of each limiting product. The ratio of chord length to parameter separation tends to one by (3) and the first derivative convergence to unit orthogonal columns. Taylor's formula on the short parameter segment gives
$$
             \limsup \frac{2 |N(P)\cdot(Q-P)|}{|Q-P|^2}
                         \le 1.59\,\pi/l<1 ,
$$
again impossible. This gives the reach bound over the whole motion.

The reference layer at depth $1.03$ lies inside the planar parallel at depth $1.03$ horizontally and between heights $\pm(.30+1.045-1.03)$. Accordingly (2) and the same inner layer diameter estimate as in the four-bend closure give
$$
           D_{\rm ref}\le
              \sqrt{(9.738-2.06)^2+.63^2}+2.06 <9.765 .
$$
The actual diameter is below $9.78$ for large $N$ by uniform position closeness.

## 4. Marked and unmarked motion on the same closed spheres

Use the two opposite material midpoints of the first and third arcs at $y=0$. Compare time zero with $v=1-.01/\pi$, strictly before the last station. At zero the limiting half chord is $l/2+l/\pi$. At the comparison time the limiting half chord is
$$
        \frac{l}{\pi-.01}\sin((\pi-.01)/2)
                    +\frac{l}{.01}(1-\cos(.01/2))<1.908 .
$$
This is the integral along the two half arcs from a short-axis midpoint to a long-axis midpoint, projected onto the short axis. The inequality follows also by bounding the sine by one and $1-\cos(.005)$ by $.005^2/2$. The change is greater than $2.960$, whereas $.302\cdot9.78<2.954$. Since a rigid comparison leaves the first chord length fixed, the uniform convergence of the two marked positions proves the marked assertion.

For the unmarked comparison the two limiting surfaces are obtained by using $\Gamma_v$ directly in the product and the same parallel construction. The smoothed surfaces converge to these compact sets in Hausdorff distance, since the planar normals converge uniformly and the flat disks are the convex hulls of their boundary curves. This remains true after the central interpolation. The limiting sets at the two chosen times cannot be congruent. At zero the stadium supplies open planar portions in two distinct vertical planes in addition to the two horizontal end disks. At the comparison time all four planar profile arcs have strictly positive curvature. The product then contains no open planar portion, and the quarter turns have positive meridian curvature in their interiors. Thus only the two end planes contain open surface portions. The finitely many seams cannot supply an open portion. This distinction is invariant under arbitrary Euclidean congruence.

Two noncongruent compact sets have strictly positive minimum Hausdorff distance under Euclidean motions by compactness of the orthogonal group and boundedness of relevant translations. The limiting positive distance persists for large $N$. Hence a single finite choice of the whole chain gives both changes, the reach bound and the claimed area fraction. Obtaining the same common metric on the two complementary disks remains a separate problem.
