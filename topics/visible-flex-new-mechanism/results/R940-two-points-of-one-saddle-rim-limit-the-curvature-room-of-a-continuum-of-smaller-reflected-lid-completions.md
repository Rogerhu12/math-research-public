# Two ordinary points of a smaller saddle rim limit the curvature room of a reflected thin lid

Keep the actual Enneper scale \(C=1\). Let \(4/5\le q\le21/25\), \(w=\min(R,r_s)\in[.43,.47]\), \(R<1/2\), and \(0\le\tau\le.004\). Here \(R\) is the parallel-body and edge-fan radius, \(r_s\) is the circular plateau radius of the lower roll, and \(\tau\) bounds its endpoint speed deficit. Retain the true lower quarter, the joining disk, the upper negative \(R\)-ball centers of the disk, and a floor at least as high as the actual reflected quarter. The aperture, disk height and directional stationary eccentricity may all vary. Assume the stationary footprint contains the aperture disk and the reflected neck disk is inside the horizontal projection of the upper core. These are the components of the successful [original complete geometry](R940-the-complete-raised-parallel-sphere-and-its-smooth-time-family-have-a-uniform-two-sided-tube-and-strict-marked-and-unmarked-motion.md).

Every such initial body has \(D>9.6124w\). With the four-label sufficient size budget \(D\le20q^2/3\) it has the stronger
\[
 D>9.8w+.002 .
\]
The actual open fan contains a principal curvature of absolute value \(1/R\), and the actual circular part of the lower roll contains \(1/r_s\). Thus these retained pieces alone allow less than two percent curvature room relative to \(10/D\) when using the four-label budget. This leaves room to test an actual one-percent input. It is a constraint on this disk/neck/floor design. A surface with a different route between its two hard pieces may have different bounds.

## A real supporting direction eliminates the cap height

Write \(x=q-q^3/3\), \(A=q+q^3/3\), \(h=2Rq/(1+q^2)\). At a rim bearing \(v=\cos 2u\) the true negative \(R\)-ball center has horizontal radius and height
\[
 \rho(v)=\sqrt{(h+xv)^2+A^2(1-v^2)},\qquad
 Z(v)=H+q^2v-R(1-q^2)/(1+q^2).
\]
Take \(v=-4/5\) and \(v=1\) on this same rim. At the first point \(\rho\ge3A/5\), and the second center is exactly \(9q^2/5\) higher and has horizontal radius \(x+h\). The neck radius \(p_0=a-g-R\) satisfies \(0\le p_0\le x-h\) by the \(v=-1\) boundary point, with \(r_s\le g\le r_s+\tau\). Here \(x-h>0\) in the stated ranges. Hence \(\alpha=a-r_s-R\) obeys \(0\le\alpha\le x-h+\tau\).

The reflected floor at a true radius \(\rho\in[p_0,a]\) is \(2g-d(\gamma)+R\cos\gamma\), with \(a-\rho=w_{\rm roll}(\gamma)+R\sin\gamma\). The physical roll satisfies
\[
 w_{\rm roll}(\gamma)\ge r_s\sin\gamma,\qquad g-d(\gamma)\ge r_s\cos\gamma
\]
by integrating \(0\le d\gamma/dl\le1/r_s\) along the two ends of the quarter. Consequently the floor is at least
\[
 r_s+\sqrt{(R+r_s)^2-(a-\rho)_+^2}.
\]
For \(\rho\ge a\) this continues as the same lower bound on the flat floor. The chosen low point has \(\rho>p_0\) from the bounds below. Its center lies above that floor.

In the vertical plane of the high center, use the unit supporting direction with horizontal and vertical components \(3/5,4/5\). Opposite it, the true lower roll contributes at least the support of a radius-\(r_s\) ball centered at horizontal coordinate \(-a\) and height \(-r_s\). In detail take the outward lower quarter direction with \(\sin\gamma=3/5,\cos\gamma=4/5\). The stationary planar support in that direction is at least \(a\); the two quarter inequalities add \(r_s\sin\gamma\) horizontally and at least \(r_s+r_s\cos\gamma\) downwards. Any extra vertical cylinder only increases this bound. On the upper side the full radius-\(R\) ball about the high center belongs to the parallel body. Directional width therefore bounds \(D\) below.

Set \(T=\alpha/w\). The elementary estimates are
\[
 \frac{x}{w}>\frac43,\quad \frac{h}{w}>.97,\quad
 \frac{q^2}{w}>1.36,\quad \frac{\rho}{w}>1.23,\quad
 0\le T<.54 .
\]
For the last bound use \((x(.84)+.004)/.43-2(.8)/(1+.8^2)<.54\). In particular \(\rho>p_0\). The function \(L\mapsto\sqrt{L^2-(L-d)_+^2}\) increases in \(L,d\) for the positive \(d\) used here, so we may lower \(R+r_s\) to \(2w\) without losing the diameter lower bound. The resulting expression is
\[
 D/w>
 2+\tfrac35(2+T+4/3+.97)+
 \tfrac45\left(2+\tfrac95\,1.36+\sqrt{4-(.77+T)^2}\right).
\]
It is concave on \([0,.54]\). At the two endpoints the square roots exceed \(1.84\) and \(1.51\) respectively. The two strict lower bounds are \(9.6124\) and \(9.6724\).

## Simultaneous curvature and marked budgets

To retain their actual \(q,w\) dependence use \(d=3A/5\), \(b=x-w\,2q/(1+q^2)+.004\). The feasible interval for \(\alpha\) is contained in \([0,b]\). In the directional lower bound use \(2w\) for \(R+r_s\), \(w\,2q/(1+q^2)\) for \(h\), and \(w\) for \(r_s\). The square-root term becomes \(\sqrt{4w^2-(2w+\alpha-d)_+^2}\), a concave function of \(\alpha\) wherever used. On each parameter rectangle the program verifies the radicand is strictly positive even at the larger endpoint. It is enough to test \(\alpha=0,b\) against \(\min(9.8w,20q^2/3)+.002\). Each test only squares two nonnegative rational expressions.

The [integer/rational certificate](../scripts/r940_certify_the_two_point_size_obstruction_for_a_continuum_of_smaller_saddle_disks_and_reflected_thin_lids.py) passed all 3,200 endpoint inequalities on 1,600 rectangles covering the whole two-dimensional parameter range. The least strict squared margin was \(209614073020577881591/178273950625000000000000>0\), at address \((30,39,0)\). Thus \(D>\min(9.8w,20q^2/3)+.002\). Assuming \(D\le20q^2/3\) forces the smaller expression in that minimum to be \(9.8w\), proving the claim. A different marked witness could replace the four-label sufficient budget; the first height-independent bound still applies to this geometry.

GitHub Actions run **47642614405**, job **146060184389**, completed with zero unresolved inequalities. The exact partition certificate is artifact **15984901568**, 64787 bytes, SHA-256 `90c308673a393cc2f0dfa91a7e9b66c85d7146b3f4ce6cea6ab5ef66bdb95bc0`. [Parameter file](../computations/r940-smaller-hard-rims-reflected-floor-curvature-room-20261206.json)
