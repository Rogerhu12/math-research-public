# R432. Oblique visibility and radius .1812 normal balls on the same exact polar disk

**Proved, intermediate.** One fixed sufficiently thin positive transition in R429 gives a single embedded $C^2$ disk, with the same rotational metric and exact quarter-turn family, whose complete-image Hausdorff displacement is $>.405$. Every ordered pair of points of this disk, including boundary points, satisfies
$$
 |Q-P|^2\ge .3624\,|\langle N(P),Q-P\rangle|.
 \tag{1}
$$
Thus both surface-normal open balls of radius $.1812$ at every point miss the entire disk. This improves the earlier $.16$ bound on the same construction. It does not assert the reach of a closed completion. A genuine open grip, an actual complementary cap with the complete matching data, and all point pairs involving that cap remain to be supplied.

## A sharper estimate at the regular pole

Use the exact R425 pole and the same R426 compact-radius certificate. No previously certified compact cell is recomputed. Set $p=f/r^2$, $H=h'/r$, $v=rf'/f-2$, $t=r^2$ and $\gamma=r\Gamma$. The proved tail bounds on $0<r\le .01$ are
$$
 p<.358,\quad H<3.82,\quad |v|<.01064,\quad |v_x|<.047,\quad
 0<\Gamma<29,\quad 1\le E<1.0047,\quad N_z>.998,\quad h''<4.10.
 \tag{2}
$$
Here $x=\log r$, and $E\ge1$ follows by integrating $E_x=2tE\Gamma>0$ from its limit $E(-\infty)=1$.

Write $c=\cos2\theta$, $s=\sin2\theta$. In the orthonormal material radial and angular frame the normal matrix is
$$
 \mathrm{II}=\frac1{N_z}\left\{
 \begin{pmatrix}(h''-\gamma h')/E&0\\0&H/E\end{pmatrix}
 +2p\begin{pmatrix}c&-s\\-s&-c\end{pmatrix}
 +\mathcal R\right\}.
 \tag{3}
$$
Direct differentiation of $f=pr^2$ gives the three error entries:
$$
 \begin{split}
 \mathcal R_{11}
 &=\frac pE[3v+v^2+v_x-t\Gamma(2+v)-2(E-1)]c,\\
 \mathcal R_{22}
 &=\frac pE[v-2(E-1)]c,\\
 \mathcal R_{12}
 &=-2p[(1+v)/\sqrt E-1]s .
 \end{split}
 \tag{4}
$$
Using (2), with every decimal enlarged outward,
$$
 \begin{split}
 |\mathcal R_{11}|
 &<.358(.03192+.0001132096+.047+.005830856+.0094)<.03375,\\
 |\mathcal R_{22}|&<.358(.01064+.0094)<.007175,\\
 |\mathcal R_{12}|&<.716(.01064+.0047/2)<.009301.
 \end{split}
$$
The last estimate uses $0\le1-E^{-1/2}\le(E-1)/2$. The symmetric row-sum estimate yields $\|\mathcal R\|<.043051$. The middle matrix in (3) has norm exactly $2p<.716$. The first diagonal matrix has largest eigenvalue at most $4.10$, since $\gamma h'>0$.

The normal matrix is positive definite: R425 gives $K>0$ and the upward angular curvature is positive, including its limiting value at the pole. Consequently its absolute largest principal curvature is its largest eigenvalue, and
$$
 \frac{k_*}{N_z}
 <\frac{4.10+.716+.043051}{.998^2}<4.88
 \qquad(0\le r\le .01).
 \tag{5}
$$
This is the improvement over the absolute row-sum estimate used in R425. It uses the full trace-free harmonic matrix instead of bounding its entries separately.

On $.01\le r\le .80$, R426 already proves $k_*/N_z<5.516$ using simultaneous integer enclosures for numerator and denominator. Therefore this same bound holds on the whole R425 disk. For the R429 modification, keep the original part only through $r_0=.60$. In the vanishing-width limit the transition matrix has the same angular and mixed entries and its radial entry lies between the positive-semidefinite flat value and the original positive-definite value. Hence its largest eigenvalue is bounded by that of the original rim. The strict $5.516$ bound persists for sufficiently small positive transition width. R429 proves $k_*/N_z<4.537$ on the limiting flat collar, and this too persists below $5.516$ for such a fixed width. Thus on the entire actual R429 disk,
$$
 k_*/N_z<5.516<1/.1812,
 \qquad 5.516\cdot .1812=.9994992<1.
 \tag{6}
$$
The disk is a graph over a convex projected domain. The complete vertical-section and tangent-circle argument of [R426](R426-two-sided-normal-balls-on-the-entire-exact-polar-disk.md) now applies with $b=.1812$ and proves (1) for every ordered pair. This argument includes the pole and boundary by continuity. In any eventual completion with $D\le6.04$, these already controlled disk-to-disk pairs pay $.03D$; no such assertion is made for new point pairs.

## Complete-image oblique support

The [oblique-support certificate](../notes/2026-12-06-e68bc6c3-amplitude-oblique-support.md) uses the same initial period root, the same $r_0=.60$ cut and the same flat extension to $r_1=.83$. Its integer supplement checks $K>.00306268$ on $.45\le r\le.60$; R425 supplies positivity inward. Thus the original retained disk has positive-definite upward second form. The R429 transition and flat collar have positive-semidefinite second form. The whole actual graph is therefore a convex height function $z$ on its convex projected domain.

For $\lambda>0$, reflection symmetry and convexity give $z(x,0)\le z(x,y)$. Hence the maximum of $x-\lambda z$ occurs on the $x$ axis, and the corresponding statement holds on the $y$ axis. The positive-axis height slopes are nondecreasing. If $\lambda<\cot\alpha_x$, where $\alpha_x$ is the larger terminal meridian inclination, then both linear functions increase strictly along their positive axes and their maxima occur at the terminal symmetry points.

Denote the horizontal supports there by $H_x,H_y$ and their heights by $z_x,z_y$. In the zero-width limit the straight generators give
$$
 z_x-z_y=2f+2(r_1-r_0)f',
$$
with $f,f'$ taken at the original cut. The difference between the two complete-disk support values in the unit directions $(e_y-\lambda e_z)/\sqrt{1+\lambda^2}$ and $(e_x-\lambda e_z)/\sqrt{1+\lambda^2}$ is
$$
 \Delta_\lambda=
 \frac{H_y-H_x+\lambda(z_x-z_y)}{\sqrt{1+\lambda^2}}.
 \tag{7}
$$
These two support values are exchanged by a quarter turn. The exact integer enclosures, with $\lambda=.4$, give
$$
 \cot\alpha_x>.44298581,\qquad z_x-z_y>.30225811,
$$
$$
 H_y-H_x+.4(z_x-z_y)>.43641052,\qquad
 \Delta_{.4}>.40519699.
 \tag{8}
$$
The positive inclination margin and all strict bounds persist for a fixed sufficiently small positive transition width. Choose that width to satisfy both (6) and $\Delta_{.4}>.405$; these are finitely many open conditions on the same continuation. A difference of support functions in a unit direction is bounded above by the Hausdorff distance of compact sets. This proves the stated complete-image displacement of the actual disk.

## The remaining cap budget

The same inequalities allow a useful, explicitly conditional completion budget. Suppose an added cap is in the same spatial placement, the completed unmarked family rotates by the same phase, and its diameter is $D\le4.7$. If its $x-.4z$ support exceeds the disk support by at most $.183$, the completed $y-.4z$ support is at least its original disk value. The unnormalized support difference is therefore still greater than
$$
 .43641052-.183>.235\sqrt{1.16}.
$$
This survives a sufficiently small actual transition. The complete closed image would then retain displacement $>.05D$. This is a sufficient support condition on an actual cap, not a construction of one. It also explains why a cap can extend horizontally farther when it is placed higher.

The independent cut $r_0=.36$, $\lambda=.6$ has the certified limiting bounds $\Delta_{.6}>.35655045$ and additional $x-.6z$ support allowance $>.14175096$ at $D=4.7$. It is an alternative continuation, not a second piece that has been glued to the $.60$ disk.

## Sources and reproduction

The sharpened polar estimate (2)–(6) is analytic and uses exactly the previously proved R425 tail and R426 compact boxes. Their integer source blobs are recorded in those results; no new array or repeat execution is needed. The oblique source is [the small integer supplement](../notes/2026-12-06-e68bc6c3-amplitude-oblique-support.mjs), committed as 8d58db4a9aa35dedddd62a65b85f69eea591c8a8; it imports the R424 exact kernel and uses the same exact period bracket. Its successful outward computation and all parameters are recorded in the accompanying note, committed as 8f1808dd1016918d95486a257e6ca0eaaebef7b7. Execute that source with Node from the topic's notes directory. Large reproducible arrays are not stored.

