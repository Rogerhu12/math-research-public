# A complete bent Euclidean receiving disk for the eccentric positive outlet

Keep the whole $C=.20,d=.17,P=2.05$ disk from [the positive-outlet certificate](R940-a-sideways-stationary-polar-cap-meets-a-large-positive-exit-disk-without-the-short-changing-orbit-of-the-earlier-disk.md). Its outward normal is $-N$, its radius budget is $r=.375$, and its eight marked points have displacement at least $1.261322811$ modulo all rigid motions at $\tau=\pi/4$.

The new receiving material domain is the Euclidean disk $x^2+y^2\le .24^2$. Its actual immersion is
$$
G(x,y)=c+(x,Y(y),Z(y)),\quad c=(0,1.8,-.2),\quad
(Y',Z')=(\cos\psi,\sin\psi),\quad \psi(0)=Y(0)=Z(0)=0 .
$$
Write $S(t)=3t^2-2t^3$ on $[0,1]$, with its constant extensions, and prescribe $\psi'=-2S((|y|-.12)/.05)$. The graph has its true outward normal $(0,-\sin\psi,\cos\psi)$. It contains the original stationary flat central disk and bends on both sides beyond $|y|=.12$.

Apply the same material shift and world rotation as for the donor:
$$
G_\tau(x,y)=c+R_z(-\tau)\,[G(R_\mathrm{plane}(\tau)(x,y))-c].
$$
Here $R_\mathrm{plane}$ is a rotation in the two material coordinates before applying $G$. Both material directions have unit length and are orthogonal, so the induced metric is Euclidean at every time. The entire image rotates around the same eccentric vertical axis as the donor. Points in $x^2+y^2\le .12^2$ are individually stationary. The other material points follow their specified motion, and the new rim is generally nonplanar.

The ordinary and opposite balls of the receiving component follow directly by extending its graph beyond the material disk. Extend the curvature smoothly to zero outside $|y|\le .32$ while retaining $|\psi'|\le2$ and $|\psi|<.5$ everywhere (continue the plateau to $.25$ and use the reversed $S$ on $[.25,.32]$). The horizontal coordinate of the curve shifted by signed distance $t$ has derivative $(1-t\psi')\cos\psi>0$ for $|t|\le r$, and is proper. At fixed horizontal coordinate its height increases in $t$ at rate $1/\cos\psi>0$. Every point at distance below $r$ from the complete graph has a nearest foot, hence lies on one of these nested offsets. This gives unique projection. Both opposite open radius-$r$ balls centered on the $+r$ and $-r$ parallels lie in different components of the complete graph's complement. The conclusions persist for the retained physical subset for the stated smooth oriented normal balls. As a set, the trimmed disk also has reach at least $r$: between two material points the straight segment maps to a unit-speed curve of curvature at most two. The material diameter is $.48<\pi r$. Schur and the chord–distortion characterization give the assertion including the edge.

The saved directed donor world enclosures were used without reintegration. For each receiving cross price the new proof covered all $y$ by 96 intervals and all allowed $x$ by its enclosing exact interval. The midpoint values of $Y,Z$ use 25-millionth steps with the integral enclosed between the endpoint cosine and sine values. The signed centers move along $y$ at speed at most $1+2r$. Integer world coordinates enclose the midpoint and a complete $y$-interval. Each of the resulting distances was minimized in $x$ analytically. The two initial tangent support prices take the maximum over four signs only after bounding every sign on the full local cell. The one-axis rotation carries these complete spatial inequalities to every phase.

| Certified quantity | Bound |
|---|---|
| Full hard inward-ball hull diameter | $\le3.676183$ |
| Full true donor-to-receiver bare distance | $\ge1.129061$ |
| Smallest of the six cross normal-ball margins | $\ge.030232$ |
| Two-end tangent support minus $4r$ | $\ge.047315$ |
| Actual maximum material Gram error on nine complete receiving fields | $6.67\,10^{-16}$ |

At each rim use polar material coordinates $\rho,u$, with $s$ increasing toward the center so $\rho_s=-1$. The saved six derivatives are in the order $X,X_s,X_u,X_{ss},X_{su},X_{uu}$. Their cross-product orientation is opposite the physical outward direction, exactly as on the companion donor. The stored positions and normals have already undergone the appropriate world rotation; the initial and later material labels agree. The full fields have shape $9\times65\times512\times6\times3$. The remaining unknown is the complete adjoining annulus with one fixed material metric and the full normal radius.

[Receiving graph and continuous certificate](../scripts/r940_certify_a_wider_exactly_flat_bent_disk_against_the_entire_eccentric_positive_donor.py) · [frozen parameters](../computations/r940-complete-bent-euclidean-side-receiver-20261207.json). Run **47752017576**, jobs **146406802769**, **146406802943**.
