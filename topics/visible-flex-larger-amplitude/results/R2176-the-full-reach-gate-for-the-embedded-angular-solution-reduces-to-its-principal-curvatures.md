# R2176. The full reach gate for the embedded angular solution reduces to its principal curvatures

**Proved.** Fix $r=.330795>.1D_0$ on the actual R2151 initial sphere. At each time the R2164 embedded angular normalization has reach at least $r$ if and only if its maximum absolute principal curvature is at most $1/r$. Under this curvature hypothesis the weighted support surplus at every point exceeds $.0905$, for every offset radius through $r$. More generally the same equivalence holds with support surplus above $.031$ for any embedded two-field surface of R2168 with $\|u+s\|_\infty\le4\,10^{-5}$. The quantities $u,s$ are the free and balancing weighted-flow heights before angular reparametrization. No spatial derivative of the meridian or angular reparametrization enters the test.

Write $F$ for the physical fine sphere at the same time. R2151 encloses the weighted position of its R2118 reference below $1.987276$, and its pointwise distance to that reference below $.000670495$. Thus $\|WF\|_\infty<1.989$. R2245 gives $\operatorname{reach}(F)\ge R=.3308$, and the R2151 normal-cone transfer gives
$$
 n_F\cdot WF-R\,n_F\cdot Wn_F>.11476 .
$$
Use the physical image before the final arc-length diffeomorphism. Each point there has the form $\exp(hW)A_t F(p)$, where $A_t$ is the horizontal polar alignment, $h=s$ for R2164, and $h=u+s$ for R2168 after its meridian reassignment. All initial points remain the R2151 material points. With $b=(1-.38\,10^{-6})^{-1/2}-1<1.901\,10^{-7}$, one has $|(A_t-I)F|\le b|WF|$ since the third diagonal entry of $A_t$ equals one. Commutation with $W$ and integration of the flow derivative give the image distance bound
$$
 d\ \le\ 1.989\,[b+e^{\|h\|_\infty}(1+b)\|h\|_\infty].
$$
Hence $d<.0000067$ for the exact R2164 normalization ($|s|<.000003168$), and $d<.0000801$ in the stated two-field family. [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) · [R2245](R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md) · [R2164](R2164-embedded-angular-isometry-on-the-entire-physical-sphere-by-a-weighted-flow.md)

Assume $k=\max_i|\kappa_i|\le1/r$ for the physical image $S$. Let $\sigma$ be the signed distance to $F$. On the $d$-tube $\|D^2\sigma\|\le1/(R-d)$. Along any unit-speed physical geodesic of $S$ we have $|\sigma|\le d$ and $|(\sigma\circ\gamma)''|\le L=k+1/(R-d)<6.05$. All such geodesics extend in both directions. The centered first difference with step $\sqrt{2d/L}$ gives $|\nabla_S\sigma|\le\sqrt{2Ld}$. Consequently at the nearest old point $Q$ the oriented new normal differs from $n_F(Q)$ by at most
$$
 v=\sqrt{2-2\sqrt{1-2Ld}} .
$$
The case $d=0$ follows directly. For the two distance bounds above, $v<.0091$ and $v<.0312$, respectively. The nearest-point normal consistently orients $S$. For every $0\le\rho\le r<R$,
$$
 n_S\cdot WS-\rho\,n_S\cdot Wn_S
 >.11476-d-(1.989+2\rho)v .
$$
This proves the claimed strict surpluses. For every $\rho<r$, $k\rho<1$ and the weighted support proves that the offsets through $\rho$ are disjoint embedded graphs over the same flow orbits, by R2034. Thus the reach is at least every $\rho<r$, hence at least $r$. Conversely the usual focal bound of an embedded $C^2$ surface gives $|\kappa_i|\le1/r$ whenever its reach is at least $r$. This equivalence leaves an actual physical curvature calculation and both remaining Gram conditions. [R2034](R2034-a-convex-full-jet-test-for-the-moving-normal-tube.md) · [Two independent fields](R2168-two-scalar-fields-parametrize-nearby-embedded-movies-with-the-prescribed-angular-gram-entry.md)
