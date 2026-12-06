# Eight independently bent planar tongues at the eccentric aperture retain one exact metric and the entire lower normal tube

The stationary lower surface is the [certified thin eccentric lid](R940-a-complete-thin-eccentric-hard-window-widens-the-actual-core-with-all-finite-directed-bounds.md), with aperture \(a=1.04\), top footprint containing the centered disk of radius \(\ell=1.041\), rolling radius \(r_s=.5002\), and target \(r=.4997\). We join a new sheet to its *actual upper planar face*. The old inward quarter and the neck constructed from it do not belong to this input. Their place is the still-free annular bridge to the moving upper disk.

Use polar material coordinates \((r_m,u)\) on the added sheet. If \(d=u-j\pi/4\) is the signed angle from the nearest of eight axes, set
\[
 \rho(u)=1.020-.010B(d/.04),\qquad
 B(v)=\begin{cases}\exp[-v^2/(1-v^2)]&|v|<1,\\0&|v|\ge1.\end{cases}
\]
The sheet consists of \(\rho(u)\le r_m\le a\). Its inner hole has radius at least \(1.010>2r\). In a bay write \(x=r_m\cos d,\ y=r_m\sin d,\ L=1.015-x\). All points with \(L>0,\ |d|<.04\) form the flexible tongue. Its transverse boundaries are in the material hole: at \(|d|=.04\) one has \(x\ge1.020\cos(.04)>1.015\). Thus bending a tongue across its straight root imposes no jump across its sides. The open region near the original circular aperture remains planar and fixed.

Let \(S\) be the clamped quintic \(10t^3-15t^4+6t^5\). Choose eight independent continuous functions \(0\le \alpha_j(t)\le.002\) with \(\alpha_j(0)=0\), and set
\[
 \theta_j(L)=\alpha_j(t) S(L/.004)S((.020-L)/.010).
\]
For \(L>0\) the position in the local horizontal axes and vertical direction is
\[
 X_t(x,y)=\left(1.015-\int_0^L\cos\theta_j(s)\,ds,\ y,\ 
                       \int_0^L\sin\theta_j(s)\,ds\right).
\]
All other material points stay fixed. Since \(X_x=(\cos\theta,0,-\sin\theta)\) and \(X_y=(0,1,0)\), these are exact isometries of one Euclidean material metric. The jets match at the root to the order required for \(C^2\). The material outward normal is \((\sin\theta,0,\cos\theta)\). The one nonzero signed normal curvature, in the \(x\) direction with this normal, is \(\partial_L\theta\). An open portion of each tongue tip has \(.004<L<.010\) and is a rigid planar tab tilted by the prescribed \(\alpha_j(t)\). This freedom changes the physical positions, tangent planes and normals on the new edge. The finite displacement of the full assembly still comes from the pre-existing upper material witnesses and stationary lower labels.

## Complete two-sided normal balls

We certify the actual surface by filling its new nonconvex hole with an auxiliary planar graph. This fill is used only to prove the rolling inequalities; the moving bridge is free to occupy the hole. For one tongue the developed horizontal coordinate \(X\) is strictly increasing in \(x\). Write its vertical coordinate as \(G_0(X)\), extending the same formula to all \(L\) (the integral is constant when \(L\ge.020\)). Then
\[
 0\le G_0\le .00004,\quad |G_0'|\le .002/(1-.002^2/2),
 \quad |G_0''|\le [.002(15/8)/.004]/(1-.002^2/2)^3 .
\]
The rise and fall of the slope act on disjoint intervals. In the Eulerian plane multiply \(G_0\) by quintic cutoffs in \(X\) and \(y\). The first rises from 0 to 1 on \([.8,.95]\); the second is 1 on \(|y|\le.045\) and vanishes on \(|y|\ge.09\), with the transition width .045. The eight rotated support rectangles are disjoint. On every actual bent material point these multipliers are 1, since \(L>0,\ |d|<.04\) implies \(|y|<1.015\tan(.04)<.041\). Where \(L>0\) and a cutoff could modify the height of an unbent material point, its horizontal radius is below \(\sqrt{1.015^2+.09^2}<1.019<1.020\); any such point outside the angular bay is in the hole. This describes an actual graph completion agreeing with all prescribed material. Elsewhere the original filled convex lower body is unchanged.

For the full graph perturbation \(G\) let \(g_0=.00004,\ d_1=.002/(1-.002^2/2)\), \(k_1=[.002(15/8)/.004]/(1-.002^2/2)^3\), \(c_x=(15/8)/.15,\ c_y=(15/8)/.045\). Direct differentiation gives
\[
 |\nabla G|\le d_1+g_0(c_x+c_y)<.0043,\qquad
 \|D^2G\|\le k_1+2d_1(c_x+c_y)+g_0(6/.15^2+6/.045^2+2c_xc_y)<1.4<1/r.
\]
Consequently every ordered graph–graph pair obeys the two normal-ball inequalities by Taylor's formula along the horizontal segment. Every moved point \(p\) projects inside radius 1.019. Let \(N\) be its upward unit normal, \(d_0=\ell-1.019-r\sup|\nabla G|>.019\), and \(\eta=g_0+r\sup|\nabla G|^2/2\). The following comparisons are strict rational inequalities:
\[
 d_0^2>2r_s\eta+\eta^2,\qquad d_0^2>r^2\sup|\nabla G|^2,\qquad
 (\ell-1.019)^2>2rg_0.
\]

For the exterior \(r\)-ball at \(p+rN\), every point at horizontal distance at least \(d_0\) from its centre has height at least \(rN_z-r+d_0^2/(2r)>0\), whereas the old lower body has height at most zero. At distance below \(d_0\) the horizontal point is inside the radius-\(\ell\) top disk; the other lower boundary there has height at most \(-2r_s\). For the interior \(r\)-ball, \(c=p-rN\) has vertical coordinate \(-r_s+d_z\), where \(0\le d_z\le r_s-r+\eta\). At horizontal distance \(d\ge d_0\) from \(c\), displace \(c_h\) by \(d_0\) toward the tested point. This remains inside the \(\ell\)-disk, hence the old filled body contains the whole radius-\(r_s\) ball centred at this new horizontal point and height \(-r_s\). The squared distance from that centre of any tested point of the new interior ball is at most \((r+d_z)^2-d_0^2<r_s^2\). At \(d<d_0\) the non-top boundary again lies below \(-2r_s\), while the new ball has bottom at least \(-2r\).

In the reverse orders, old interior balls lie at or below \(z=0\) and the new graph has \(G\ge0\). Let \(b\) be an old non-top boundary point with outward normal \(n\) and exterior centre \(b+rn\). For \(p_0=(p_h,0)\), the old convex support inequality gives \((p_0-b)\cdot n\le0\). Since \(b_z\le0\),
\[
 |p-b-rn|^2-r^2\ge |p_0-b|^2-2rG(p_h)>0 .
\]
Indeed for \(|b_h|\ge\ell\) the horizontal distance is at least \(\ell-1.019\), and at smaller radius a non-top point is at or below \(-2r_s\). All old–old ordered balls were already certified. This closed filled graph is embedded: moved points stay over the interior of the original top face and all other pieces are unchanged. These inequalities give reach at least \(r\) for the complete filled lower body. Removing the auxiliary cap gives both ordered balls and an injective ordinary normal strip of the stated radius on the actual new lower material.

## Preserved budgets and actual data

At time zero the entire added material lies in the planar top face of the original filled convex lower body. Its required inward balls lie inside that same convex body. The convex hull of the original retained lower shell contains the filled lower body because it contains its whole circular opening and convex top. The previously certified initial hard diameter therefore carries over. The old marked labels keep their positions. For a new point compare to the old rim point at the same original bearing: positions differ by at most \(.030+.00004\) and normals by at most .002. The original six hard cross-piece inequalities lose at most \(.030+.00004+r(.002)=.0310394\). The broad corrected upper family thus retains all six with margin greater than .00905 at every phase. The certified hard initial diameter remains below 4.99291043 and the marked lower bound remains above 1.49910153351. [Upper and lower transfer at the actual shifted height](R940-the-certified-thin-eccentric-lid-preserves-the-four-C2-saddle-disks-and-the-new-fixed-metric-goursat-disk-at-the-actual-shifted-height.md)

The new material rim uses \(\sigma=r_m-\rho(u)=0\), with \(+\sigma\) directed toward the retained lower lid. Its six functions are \(X,X_\sigma,X_u,X_{\sigma\sigma},X_{\sigma u},X_{uu}\). The source evaluates all three coordinates, normals and derivatives for arbitrary material and time values. Only the two one-dimensional position integrals use quadrature. The proof takes the integrals as the exact definition. The nine exported frames use \(\alpha_j(t)=.002\sin(\pi(j+1)t/16)\), \(j=0,\ldots,7\); other admissible time functions give the same metric and bounds. A central connector to the upper side, its full initial diameter, its true whole-surface tube and a common whole-surface metric still have to be constructed. [Physical field and rational bounds](../scripts/r940_move_eight_independent_rectangular_bends_at_a_nonconvex_inner_edge_of_the_actual_thin_planar_lid.py) · [Frozen input](../computations/r940-eight-moving-tabs-at-the-actual-thin-eccentric-flat-mouth-20261206.json)

## Nine physical frames and both senses of bending

The explicit lower input ran once as **47632983673**, job **146029559671**. Nine times with 2,176 material angles and eight radial stations gave 156,672 true physical reads. At the terminal time the strongest tongue reached normal curvature .9375000000000001 and height .0000059999968658. Those finite values accompany the exact all-time Gram identity and global bounds above. The remaining hard upper/lower cross margin is at least \(113299/12500000=.00906392\). The horizontal reserve \(d_0\) used in the rolling proof exceeds .0199.

The artifact **15980965545**, 8,266,640 bytes, SHA-256 `4314a17f476d1f2af31c42ad3b5a8b665c0a36b51b0230c1e38691deb694b23b`, contains every exported world jet and normal. Input commit `93bec8fe3a8e7efe4db5d86b2ebaae433152b31f`; source blob `8b82319e5df17d2dc0722d720d5c9d3672ad6370`. Endpoint file `eight-actual-lower-tongues-08.npz` has SHA-256 `d7586bd6271de54a0c70d2025d54187c70f5403718e8b6e1f582c8f763b022d4`. The callable formula also provides the whole continuous ring at unsampled times.

The actual lower meridian geometry permits each tab to bend in either direction, \(|\alpha_j(t)|\le.002\). Here are the changes required when a graph height can be negative. For the exterior ball of a graph point, replace its large-horizontal-distance height estimate by \(-g_0-r(1-N_z)+d_0^2/(2r)>0\). An interior centre has \(d_z=c_z+r_s\ge r_s-r-g_0>0\); its ball bottom remains above \(-2r-g_0>-2r_s\). The unchanged proof using displaced old radius-\(r_s\) interior centres applies. For the old exterior centre \(b+rn\) and either sign of the new height use
\[
 |p-b-rn|^2-r^2\ge(\ell-1.019)^2+b_z^2-2g_0(|b_z|+r)>0
\]
on the nonflat exterior meridians. A bottom planar point is separated vertically. Finally all old nonplanar interior centres have height at most \(-r\) and horizontal radius at least \(\ell\). For the latter fact the old true rolling meridian contributes the nonnegative outward offset \(w-r\sin\gamma\ge(r_s-r)\sin\gamma\) to its planar support point, whose support is at least \(\ell\). Reflection to the lower meridian does not change the horizontal direction. The straight side has the same property. Thus \(|p-(b-rn)|^2-r^2\ge(\ell-1.019)^2-2rg_0>0\); bottom planar centres are at or below \(-2r_s+r\). The bounds on the absolute height, slope, initial body and six cross orders are unchanged. This proves simultaneous signed control of all eight true rigid tip planes; the archived path is the particular nonnegative choice displayed above.
