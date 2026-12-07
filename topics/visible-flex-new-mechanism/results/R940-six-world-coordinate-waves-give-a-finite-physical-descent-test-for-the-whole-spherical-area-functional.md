# Six ambient world waves give a finite test for decreasing the whole registered area defect

Use the [complete spherical area-variance functional](R940-one-normalized-hard-boundary-tangent-gives-a-common-free-spherical-patch-for-the-full-time-area-variance.md), its harmonic pressure $\Phi_t$, and the same geometric admissibility assumptions. At positive defect some point of the common free image and some phase have strictly negative pressure: otherwise all pressures are nonnegative there, and their zero pointwise time mean and real analyticity imply zero defect. Select a small world bump $f$ supported on the corresponding free surface patch and a smooth time cutoff such that $\int\Phi_t(U_t)|f|^2dA_tdt<0$. Embeddedness lets the world support intersect the surface only in that patch. Compact-time localization keeps all constrained phases outside it unchanged whenever the negative pressure occurs in an open interior time interval.

Let $X$ denote the world position, $h=dX\cdot dX$, and $A$ a smooth ambient field on the support. The six real displacements are restrictions of literal ambient functions:
$$
 V_{j,1}=n^{-1} f A\cos(nX_j),\qquad
 V_{j,2}=n^{-1} f A\sin(nX_j),\qquad j=1,2,3 .
$$
Differentiating sine and cosine in pairs and summing the three physical coordinates gives the pointwise tensor identity
$$
 \sum_{j,b}dV_{j,b}\cdot dV_{j,b}
 = |A|^2 f^2h + (3/n^2)d(fA)\cdot d(fA).
$$
There is no oscillatory limit, and the coordinates need not be conformal. For a compact embedded surface of reach at least $r$, its signed distance in the half-radius tube has Lipschitz gradient bounded by $2/r$. Mollify there at spatial scale $1/n$ and set $A=\nabla(d*\eta_{1/n})$ on the support. Extend smoothly just outside the support, multiplying by a cutoff equal to one there. For $1/n<r/4$ this gives $|A-N|\le C/(nr)$, $|DA|\le C/r$, $|D^2A|\le C n/r$. The signs of the field may be chosen continuously by orientation. A smooth-time approximation is possible on a compact time patch with fixed strict margin. Since $dX\cdot N=0$, each first metric change $\gamma_i=2\,{\rm sym}(dX\cdot dV_i)$ has $\|\gamma_i\|_{h,\infty}\le C/n$. The second coefficient $k_i=dV_i\cdot dV_i$ is uniformly bounded. This construction applies when $X$ is merely spatially $C^2$, because the displacements are restrictions of smooth ambient functions.

For each sign the new material metric is exactly $h\pm\epsilon\gamma_i+\epsilon^2 k_i$. The Beltrami estimate in the whole-sphere note bounds the local metric Hessian of $J$ for bounded variations separated from the two anchor neighborhoods. Take the symmetric difference about $h+\epsilon^2k_i$ and the first variation at $h$. Uniformly at the chosen physical shape, as long as the tested metrics stay in that neighborhood,
$$
 \sum_i \big[J(X+\epsilon V_i)+J(X-\epsilon V_i)-2J(X)\big]
 =2\epsilon^2 \int\Phi_t(U_t)|A|^2 f^2\,dA_tdt
      +O(\epsilon^2 n^{-2}+\epsilon^4).
$$
Indeed $DJ[h][b h]=\int\Phi_t(U_t)b\,dA_tdt$ because $dA$ changes by $b\,dA$ and the uniformizing map stays fixed. The contribution of $3n^{-2}d(fA)\cdot d(fA)$ is $O(n^{-2})$; the sum of the six metric-Hessian errors is also $O(n^{-2})$. First choose a finite $n$ large enough, then a nonzero sufficiently small $\epsilon$. At least one of the twelve actual physical trials strictly decreases $J$. Neither evaluation of a shape adjoint nor identification of its negative eigendirection is needed. The same identity tests any two-dimensional reduced objective whose conformal trace potential has the stated sign and whose differentiability bounds hold.

Geometry can be checked directly in these world coordinates. For a global ambient displacement $\Psi=I+\epsilon V$, let $\ell=|\epsilon|\|DV\|_\infty<1$ and $k=|\epsilon|\|D^2V\|_\infty$. The chord remainder and the tangent-line image satisfy
$$
 {\rm dist}(\Psi(y)-\Psi(x),D\Psi(x)T_xM)
 \le (1+\ell){\rm dist}(y-x,T_xM)+(k/2)|y-x|^2 .
$$
Also $|\Psi(y)-\Psi(x)|\ge(1-\ell)|y-x|$. Federer's two-point criterion therefore gives
$$
 {\rm reach}(\Psi M)\ge(1-\ell)^2\big[(1+\ell)/r+k\big]^{-1}.
$$
This accounts for all distant as well as nearby pairs. Here $\ell=O(|\epsilon|)$, $k=O(n|\epsilon|)$ with constants depending on the support cutoff and fixed radius. Strict slack permits an actual nonzero step. Separate diameter and motion requirements are preserved by a sufficiently small displacement when strict, or exactly by a time or space support disjoint from their required data. At a constraint with no slack, the two signs cannot automatically be taken. Finite implementations may use a fixed world normal on a small patch and price the twelve actual moves; in that case the extra $O(1/n)$ control of $\gamma_i$ must be measured or replaced by a varying normal approximation. A bound along an entire decreasing sequence still needs uniform free geometry and pressure control, or another compactness and attainment argument.

## The hard labels in the tangent-normalized gauge

In the gauge $U_t(p)=0$, $U_t(p_1)=\infty$, $dU_t(p)T=1$, an exact zero-defect registration $\varphi_t=U_t^{-1}U_0$ fixes $p$ and sends the nonzero hard tangent $T$ to itself. The metrics agree at the boundary point, and the differential is oriented, so it fixes the whole tangent plane. Every short strictly inward geodesic from $p$ is the same for the two prescribed hard metrics and has the same initial data after $\varphi_t$. The registration is consequently the identity on an open interior sector and then on the full connected hard region by continuation of isometries. This argument uses a regular hard boundary with genuine matching traces. It also works for a flat hard strip; its local isometry group need not be discrete. For a different normalization without a fixed hard tangent, the separate two-invariant identity criterion remains useful.

## A linear whole-sphere solver when one hard patch has flat coordinates

Suppose an interior hard point $p_1$ has a known conformal material coordinate $z$ centered there (the present waist has an exactly flat coordinate). Put $S=\chi(z)/z$ with a radial smooth cutoff equal to one near $p_1$. On the punctured sphere take the ordinary pointwise Laplacian $f=-\Delta_h S$, extended by zero near $p_1$; its integral is zero because the inner boundary flux of $1/z$ averages to zero. Solve the two real scalar equations $\Delta_h C=f$ on the whole closed sphere, modulo constants. The sum $U=S+C$ is harmonic away from $p_1$ and its singular part is $1/z$. In conformal coordinates $\bar\partial U$ is an antiholomorphic differential. It extends across $p_1$, where the regular part is harmonic. A sphere has no nonzero such global differential. Thus $U$ is meromorphic, with one simple pole, and is a degree-one conformal diffeomorphism. The final affine normalization $U\mapsto (U-U(p))/(dU(p)T)$ enforces both hard registration conditions.

For a flat source circle and $z=\rho e^{i\theta}$ the ordinary non-distributional Laplacian used in the right-hand side is $\Delta S=(\chi''-\chi'/\rho)e^{-i\theta}/\rho$. One whole stiffness matrix handles both components. No boundary trace along the annular cuts and no precomputed target spherical coordinates enter the continuum calculation. On a triangulated surface all chart orientations, area quadrature, gauge jets and finite wave trials require separate verification.
