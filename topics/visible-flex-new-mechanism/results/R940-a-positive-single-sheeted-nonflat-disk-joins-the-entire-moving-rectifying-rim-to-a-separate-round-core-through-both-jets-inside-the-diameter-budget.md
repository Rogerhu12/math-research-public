# A regular nonflat disk on the whole moving rectifying boundary

The [positive cylindrical chart](R940-the-whole-moving-rectifying-annulus-is-a-positive-cylindrical-graph-and-a-full-round-hemisphere-with-total-curvature-two-pi-fits-its-diameter-and-both-ball-orders.md) gives physical longitude \(x\), bearing \(\beta=\operatorname{atan2}(y,z-h)\), and positive radial function \(U(x,\beta)\) on the incoming helix and its native sleeve. Use \(x_b(\beta)\) at its full material boundary \(s=.15\). The positive hemisphere has radius \(R=1.05\), axial center \(c_\lambda\) and \(h=-1.015\). Here \(c_\lambda\) is the continuous piecewise-linear interpolant of the five actual poses \(6.229241093225176,7.266949402943387,7.399217717576008,7.2614070059529965,7.4375177983751986\) at \(\lambda=1,.75,.5,.2,.02\), respectively.

For every phase there exists a full, explicitly specified embedded \(C^2\) material disk on the incoming rim. Its outer annulus occupies \(x_b(\beta)\le x\le c_\lambda\), and the intact positive hemisphere fills the inner disk. Its union with the old assembly has initial diameter at most \(9.90511\). This establishes regularity, both interface jets, embedding, and the diameter allowance on the entire new cap. The connecting annulus has a separate curvature and common-metric test. In particular the narrow cutoff below gives no tube bound on that annulus.

## Additional directed margins

Use the three old soft pieces in their existing orientation \(N=B\times T\), and write \(Y=y,Z=z-h\), \(U=(Y^2+Z^2)^{1/2}\), \(m=YN_y+ZN_z\), \(v=ZT_y-YT_z\). The source checks all six of
\[
 x_b-x_{\rm native,max}>0,\quad m-.02v>0,\quad64m-|N_x|U>0,\quad U>.5,\quad U<16,\quad c_\lambda-X_x>2 .
\]
The first comparison uses the upper enclosure \({\rm ax}+.03\sqrt{1-\lambda^2p_*^2}\) for all native disk \(x\) coordinates, subtracting the identical \({\rm ax}\) before interval evaluation. Thus the new annulus stays strictly to the positive \(x\) side of every native disk and the original receiver. It also lies beyond the old strip on every individual bearing. Inward, the physical graph has more than \(0.15\cdot0.02=.003\) of axial width and \(|U_x|=|N_x|U/m<64\). For the hard cylindrical sector the previous explicit frame gives the same margins: \(c_0=\sqrt{1-\lambda^2p_*^2}>.08\), \(Z\ge1.015,\ b'\!>.985,\ 0\le b\le1,\ q/\lambda<.17\), and \(x_b-{\rm ax}=c_0(.15-p_* f)\) with \(0\le f<.004\). Together with \(U/Z<\sqrt2\) these inequalities suffice for the claimed slope and inward-width bounds. The native source has axial maximum above \(1.15\) at every phase (the native positive \(x\) curve already exceeds \(1.50\)).

\[
\begin{array}{c|r|r|r|r}
\text{soft quarter piece}&\text{original time-split cells}&\text{new accepted leaves}&\text{unresolved}&\text{queued}\\\hline
\text{first straight}&188&205&0&0\\
\text{helical turn}&289&495&0&0\\
\text{last straight}&522&711&0&0
\end{array}
\]
The changed pose preserves the signed-ball separations of the old assembly and the hemisphere in both orders. At the initial phase its center is slightly closer to every old point than the previously certified center \(6.25\), since all old points are on its negative-\(x\) side. Thus the old combined initial bound \(9.9047031\) applies to those components.

## The connecting annulus

Write \(d=x-x_b(\beta),e=c_\lambda-x\), and let \(\eta=10^{-7}\). The radial baseline joining the outer curve to the equator is
\[
 V=U(x_b,\beta)+d\,\frac{R-U(x_b,\beta)}{c_\lambda-x_b}.
\]
Every such point is a convex combination of a true rim point and a true equatorial point at the same bearing. The incoming continuation on \(0\le d\le\eta\) is
\[
 S(d,\beta)=6U(x_b-d,\beta)-8U(x_b-2d,\beta)+3U(x_b-3d,\beta).
\]
All three arguments lie inside the paid incoming chart. In the coordinate \(d\), its signed coefficients sum to one and reproduce derivatives of orders one and two, since \(\sum a_j(-j)=\sum a_j j^2=1\). The equality holds with the mixed and angular derivatives as well. At the other end set \(H(e)=\sqrt{R^2-e^2}\), the exact continuation of the sphere across its equator.

Choose the \(C^2\) cutoff \(\chi(v)=1-10v^3+15v^4-6v^5\) on \([0,1]\), extended by zero at \(v\ge1\). Set the radius to \(V+\chi(d/\eta)(S-V)\) inside the incoming layer and \(V+\chi(e/\eta)(H-V)\) inside the equatorial layer. Elsewhere set it to \(V\). The two layers have disjoint support. The baseline has slope at most eight; the signed continuation differs from \(U(x_b,\beta)\) by at most \((6+16+9)64\eta\). Thus the new radius differs from its convex-combination baseline by at most \(1992\eta=.0001992\); the same bound covers the equatorial cutoff. In particular the entire radius stays positive. The chart is one-to-one, each neighboring piece agrees in both derivatives, and the complete disk is regular through the spherical pole. Compactness and the strict chart margins imply continuity of the image family in local \(C^2\) graph coordinates. If a single material collar is required across the moving interface, use the native \((s,\ell)\) collar and extend its orientation-preserving transition into the disk. This topological regularity supplies no bound comparing the resulting material metrics.

A convex hull has the same diameter as its source set. Every new point is within \(.0001992\) of that hull, so the enlarged initial diameter is at most \(9.9047031+.0003984<9.90511\). At the terminal phase the old included width gives unmarked displacement greater than \(.5730\), and the same four material marks still give \(2.982138>.3(9.90511)\). Other exposed boundaries of the original assembly and the rolling and material-metric constraints of the new annulus remain separate.

[Directed source](../scripts/r940_enclose_a_genuine_single_sheeted_nonflat_radial_join_from_the_complete_physical_rim_to_the_positive_hemisphere_in_the_initial_diameter_budget.py) blob `c96da318ab8d75efc6ad3cc92d06c6643f15f7a0`, config `3658737bbce360f894fffb26bdd2e392805434d4`, unique trigger `dbbf9ef3b847fdfd9c82cd0322aab20f0aef9559`. Run `47689310123`, job `146207895615`, wrapper time \(0.513478985\) seconds. Artifact `16003284508`, 47608 bytes, SHA-256 `a5b1e6f8c34e2831849d78b9560b5ff2db776d5c4b9fb8bcbcf3565275406238` contains the complete new partition.
