# R3100. A finite linear program for strict feasibility of the full R3092 test

**Proved.** For the original R2151 input fix any constant blend of R2308 up to $19/30$. Use the R3092 notation including $a=9.90\cdot10^{-12}$. There is a reduction to **one finite linear program on each closed time interval**, with no variables shared between intervals. Its size depends on the subdivisions. Success on a cover gives the full R3092 conclusion. Conversely, if at every time the static R3092 inequalities hold with some $a_t<a$, even with no common tangent dictionary or a priori gap, sufficiently fine covers with sufficiently large polynomial dictionaries have strictly feasible finite programs. No attainment of the input test is assumed here.

The variables for each material box are two scalar endpoints. Using a single height for each closed box would force equal values across all touching boxes under the chord test.

## Fixed chord prices for entire clock intervals

Put $R=.33066$, $e=5\cdot10^{-9}$. The reach bound follows from R2308's curvature and support tests. The absolute Gram bound follows for the whole blend from R2308's two input bounds and its variance estimate. For $x=X(p),x'=X(q)$ one has
$$
 |Y_t(p)-Y_t(q)|\ge
 2R\sin\left(\min\left\{\pi/2,\frac{\sqrt{1-e}\,|x-x'|}{2R}\right\}\right). \tag{1}
$$
Indeed, if the moving chord has length $r<2R$, project its segment onto the moving surface. The projection is continuous because each segment point is within $r/2$ of the surface. Every projected point remains within $r$ of the first endpoint by comparison with the second endpoint. The intrinsic distance from the first endpoint varies continuously along the projection. It cannot attain $\pi R$. A unit-speed minimizing geodesic of length $s\le\pi R$ has ambient curvature at most $1/R$, hence its squared chord is at least
$$
 \int_0^s\int_0^s\cos((v-u)/R)\,du\,dv=4R^2\sin^2(s/(2R)),
$$
by integrating the tangent dot products. Such minimizers exist by compactness and length minimization. In a local chart the Euler equation for the constant-speed energy gives the weak derivative of the momentum as a bounded function since the induced metric is $C^1$ and the velocity bounded. The velocity is then continuous, and the same equation gives a $C^2$ geodesic. Thus $s<\pi R$ for the original moving chord and $s\ge\sqrt{1-e}|x-x'|$, proving (1).

For boxes $P,Q$ in material space and a clock interval $I$, take any certified lower bound $r_{PQ}$ on the simultaneous moving distances. One may maximize the bound from (1) with the ordinary distance between bounding boxes for $Y(I,P)$ and $Y(I,Q)$. Use the latter too for convergence. Define $C_{PQ}=\min(2d,C(r_{PQ}))$ using R3088. For instance if the argument before truncation by $\pi/2$ in (1) reaches $\pi/2$, the pair is automatic since $C(2R)>2d$.

## Linear rows

Use a finite dictionary of tangent fields on $X$. One exhaustive choice projects the three Cartesian component monomials at $X$ onto its tangent plane. The unknown $V$ is their linear combination, constant in the clock variable on this test interval. For every box take
$$
 -d\le l_P\le u_P\le d,\qquad l_P-u_Q\le C_{PQ}
$$
for all ordered pairs including the diagonal. For $z=l_P,u_P$ require throughout $I\times P$ and in every $g$-unit direction
$$
 \left|\,|w|^2-1-2dX\xi\cdot dV\xi-2z\langle Sw,w\rangle\,\right|\le a,
 \qquad w=dY_t\xi. \tag{2}
$$
Enforce the two R3092 tangent bounds too. For a point in several boxes take any one of their intervals. Its entire interval satisfies (2), so the largest permitted interval there contains it. The full two-point test follows. R3092 selects the time-continuous physical labels and images.

For explicit finite rows, use a regular chart with oriented coordinate derivatives $Y_1,Y_2$ and write $Y=N/D$ with positive common polynomial time denominator on the interval, splitting at the native joins and all 393 knots. This is available by clearing R2151's time weights and including R2300's polynomial body. Put
$$
 T=(N_1\times N_2)\cdot N_{\xi\xi}/\sqrt{\det g},\qquad
 r=|Y_1\times Y_2|/\sqrt{\det g}.
$$
Here the second derivative uses the coordinate components of $\xi$ held fixed. Its tangential connection correction disappears from the triple product. In (2) the normal curvature term is $T/(rD^3)$. Use both endpoints $b_0$ of a fixed interval enclosing $1/r$ on $I\times P$. For each sign take the Bernstein coefficients in physical time of
$$
 aD^3\ \pm\left(D|dN\xi|^2-D^3(1+2dX\xi\cdot dV\xi)-2z b_0 T\right). \tag{3}
$$
Require all of them nonnegative. The resulting inequality holds for the actual $1/r$ by affinity, even though it varies with time. A quick option is to replace $b_0$ by one and decrease $a$ in (3) by $10^{-15}$ since $|r-1|\le e$ and $2d(1+e)e/R<10^{-15}$. For arbitrary small margins use converging enclosures of $1/r$.

Enclose each coefficient of each affine row separately over the material box and a closed angle cell of the $g$-unit circle in a continuous orthonormal frame. For an unknown $v$ write $v=v^+-v^-$ with nonnegative parts. Use the lower coefficient endpoint on $v^+$ and minus the upper endpoint on $v^-$. The tangent bounds become analogous rows by testing $V$ and $dV\xi$ against all unit ambient vectors in angular cells. No angular sampling assumption is involved. On disk cells at the pole use regular Cartesian jets. Equivalently use the limiting regular polar coframe on closed angular sectors and keep its frame angle in the box. Direct enclosures of (2) over time as well as space give a second implementation requiring no polynomial clearing.

## Why the finite reduction loses no strict solutions

At a fixed clock take a feasible static $V$ at $a_t<a$. The permitted intervals for (2) at $a_t$ satisfy every pair inequality by R3092. Multiply $V$ and the two endpoints of every interval by a common factor slightly below one. This makes the norm and height bounds strict and preserves the pair inequalities by nonnegativity of $C$. The directional change can be made uniformly small using $L,d,R,e$. Expand the intervals at both ends by a fixed sufficiently small positive amount. There is still strict directional and height slack, and now uniform strict pair slack. Approximate $V$ in $C^1$ by a projected polynomial, preserving these margins. For this density assertion extend the original field by nearest-point projection on a smaller initial tube and multiply by a $C^1$ cutoff supported inside that tube. On a containing cube Bernstein approximation converges in $C^1$ because the derivative sums use first difference quotients which converge uniformly to sampled derivatives by uniform continuity. Tangential projection on $X$ is $C^1$ and preserves the limit.

Choose a representative in each box and take the expanded interval at that representative. Uniform continuity of the coefficient functions, of $C$ and of the moving positions preserves all strict rows on sufficiently small material boxes and a time neighbourhood of the chosen clock. No continuity of the chosen endpoints in the material variable is needed. The Bernstein coefficients of a fixed polynomial restricted to shrinking intervals converge uniformly to the value at a representative point, by expansion in powers of the rescaled variable. Thus (3) and the split-variable interval rows also retain strict slack as the enclosures shrink. Finitely many such time neighbourhoods cover the motion. Take a common dictionary containing the finitely many polynomials and subdivide finely enough that each time interval lies in one of those neighbourhoods. The split variables for unused columns may be zero. This proves the stated finite reduction.
