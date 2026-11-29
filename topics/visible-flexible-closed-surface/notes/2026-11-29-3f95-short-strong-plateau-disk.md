# Strong three-sector flexible disk with exact optimal uniform reach

Use the true three-sector disk map and the slab-width witnesses of `2026-11-29-3f95-short-exact-developable-disk.md`, with \(R=1.04\), \(b=.523\) and a new turning profile. Put \(d=.245,\ \epsilon=.012,\ a=1.48,\ K=a/(d-\epsilon)\). Define
\[
 P(t)=\tfrac52t^4-3t^5+t^6,\qquad
 \alpha(q)=\begin{cases}
 0&q\le0,\\
 K\epsilon P(q/\epsilon)&0\le q\le\epsilon,\\
 K(q-\epsilon/2)&\epsilon\le q\le d-\epsilon,\\
 a-K\epsilon P((d-q)/\epsilon)&d-\epsilon\le q\le d,\\
 a&q\ge d .
 \end{cases}
\]
For phase \(s\) set \(\theta_s=-s\alpha\). The polynomial \(P'=10t^3-15t^4+6t^5\) joins the constant-speed and zero-speed pieces with two continuous derivatives, so the position is \(C^4\) in material coordinates, continuously in phase. The horizontal differential is bounded below by \(\cos a>0\), and isometry to the same flat disk is exact. The largest principal curvature on the whole disk and all phases is exactly \(K=1480/233\). The held central disk has diameter \(1.046\). The terminal tip sag \(h\) satisfies \(.41977845<h<.42027640\), and \(b+r_*/2>h\). With \(D=2.08\), the same slab-width argument gives \(\delta_{\rm hold}/D>.20181656\) and \(\delta_{\rm E}/D>.10090828\).

The optimal uniform reach over all phases equals
\[
 \rho=1/K=233/1480>.15743243,\qquad \rho/D>.07568866 .
\]
To see the lower bound, use the first note's normal-cone comparison for straight material geodesics. Same-sector pairs and those involving the central flat region satisfy \(L\le |\Delta X|/\cos(a/2)\). Thus every same-sector chord shorter than \(2\rho\) has \(L<\pi/K\).

For two distinct sectors the first note gives the depth separation
\[
 |\Delta X|\ge L_*(q_i)+L_*(q_j),\quad
 L_*(q)=\tfrac12\left[\sqrt3\,(b+C_1(q))-\sqrt{R^2-(b+q)^2}\right].
\]
The horizontal loss \(A(q)=q-C_1(q)\) and \(L_*(q)\) both increase. By triangle inequality in the horizontal plane, the length \(L\) of the material segment satisfies \(L\le |\Delta X|+A(q_i)+A(q_j)\) at every phase. This avoids using the large tilt of a single deep sector as a slope bound for the full segment. Distinct-sector depth pairs with \(L_*(q_i)+L_*(q_j)\le2\rho\) have \(A(q_i)+A(q_j)<.168270\). Therefore \(L<.483135<\pi/K=.49458857\ldots\) on every short chord. Normal-cone comparison includes the outer boundary and gives reach at least \(\rho\). At phase one choose the central material line of one sector and any subarc with depth strictly between \(\epsilon\) and \(d-\epsilon\). It is a genuine planar circular arc of radius \(\rho\). Its center is \(O=P+\rho N\) for every point on that arc with the corresponding unit principal normal \(N\). The global normal-ball inequality just proved gives \(|O-Q|^2-\rho^2=|Q-P|^2-2\rho N\cdot(Q-P)\ge0\) for every point \(Q\) of the entire disk. Thus all points on the subarc are simultaneous closest points of \(O\), at exactly \(\rho\), proving the matching upper bound.

The directed enclosures use 1034 adjacent depth intervals of width \(1/2000\), including all endpoints and every profile break. Monotonicity of \(\alpha\) directly encloses \(\sin\alpha,\cos\alpha\) and their integrals. In a depth-cell pair use the lower endpoints for the separation inequality and upper endpoints for both horizontal losses. Once a pair of left endpoints is excluded, all pairs with a larger second index remain excluded, so a single monotone scan covers the whole depth square. Run `python scripts/3f95_short_plateau_disk_bounds.py`. The absolute reach exceeds the existing closed-mother target \(.115\), so this complete disk can supply a low-curvature noncircular port for a physical connector. Its genuine junction with a closed shell still requires a separate metric and mixed-chord proof.

