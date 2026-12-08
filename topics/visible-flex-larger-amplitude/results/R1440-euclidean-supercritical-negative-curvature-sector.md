# R1440 — An actual Euclidean negative-curvature sector supplying the supercritical chord charge

On a material sector with coordinates \(x,q\), fix \(\mu>0\). For \(-1<t<1\), \(0<x<1\), \(2x<1-t\), define
\[
 m=(1+t)/(1-t),\quad r=2x^{3/2},\quad z_t=(1-t-2x)^{3/2}/\sqrt{1-t},
 \quad F_t=\mu(\sqrt m\,r\cos(q/\sqrt m),\sqrt m\,r\sin(q/\sqrt m),z_t).
\]
The position is absolute in a fixed Euclidean frame and all squared radii below use the same origin. All patches specified below satisfy the strict inequalities on a common open neighborhood. Results R1421 and R1430 give two Euclidean disks; R1438 proves that an exact common squared-radius chord retaining those centered disks needs negative curvature where \(|du|^2>c\). This sector provides such Euclidean data for an entire time interval.

**Metric and radius.** The polar components of \(F_x/\mu\) are \((3\sqrt{mx},0,-3\sqrt{(1-t-2x)/(1-t)})\), and \(F_q/\mu=(0,r,0)\). Hence
\[
 g=\mu^2[9(1-x)dx^2+4x^3dq^2],\qquad K=-1/[12\mu^2x^2(1-x)^2].
\]
The latter either follows from \(K=-r_{ss}/r\) in proper meridian distance or directly by the second fundamental form. The cube in \(z_t^2\) gives
\[
 2w_t=|F_t|^2=\mu^2[(1-t)^2-6(1-t)x+12x^2-4x^3].
\]
Set \(t=t_m+d(\tau-1/2)\), \(0\le\tau\le1,\ d>0\). Denote the resulting endpoint scalars by \(w_0^*,w_1^*\), and write \(u=w_1^*-w_0^*\). Then
\[
 w_\tau^*=(1-\tau)w_0^*+\tau w_1^*-\tfrac12 c\tau(1-\tau),\quad
 c=\mu^2 d^2,\quad u=\mu^2d(3x-1+t_m),\quad |du|_g^2={c\over1-x}>c.
\]
Thus every point supplies strictly negative signed curvature mass in the supercritical range. The full Euclidean squared-radius Darboux equation holds for every time since \(w_\tau^*\) is the actual squared radius of \(F_\tau\). One can verify its quadratic coefficient directly from \(u_s=\mu d/\sqrt{1-x}\) and \(u_{ss}u_s r_s/r=K(c-u_s^2)\). The required linear coefficient and both endpoint equations are already imposed by these Cartesian embeddings.

**Normal and cost.** Take \(N=(F_x\times F_q)/|F_x\times F_q|\). Its meridian components are \((-z'_t,0,\sqrt m\,r')/[3\sqrt{1-x}]\). Direct differentiation gives
\[
 (F_t\cdot N)^2=\mu^2{(1+t)x(1-t-2x)\over 1-x},\quad F_t\cdot N>0,
\]
\[
 \kappa_q^2={1-t-2x\over 4\mu^2(1+t)x^3(1-x)},\qquad
 \kappa_x^2={1+t\over36\mu^2 x(1-x)^3(1-t-2x)}.
\]
The mixed second form is zero, and the two principal curvatures have opposite signs. In each stated sector, the range of \(q/\sqrt m\) has length less than \(2\pi\); the radius \(\sqrt m\,r\) is strictly increasing in \(x\). Thus all the displayed compact sectors are smooth embedded material patches. The time-dependent angular factor cannot give a single period making these charts immersed longitude circles for an open interval of \(t\).

Two explicit words have the same \(c=1/9\) as the centered disks in R1438.

* \(\mu=1,\ d=1/3,\ t_m=0,\ .10\le x\le.18,\ |q|\le.3\). Here \(1-t-2x>0.47\). The same formulas allow the alternative lower-curvature subdomain \(1/3\le x\le3/8,\ |q|\le.3\) under this same parameter law.
* \(\mu=3,\ d=1/9,\ t_m=-.23,\ .32\le x\le.345,\ |q|\le.15\). These are exact decimal fractions. From \(-.286<t<-.174\), \(1-t-2x>.484,\ 1-t-2x<.646,\ .655\le1-x\le.68\) the formulas give \(F_t\cdot N>1.20,\ |\kappa_i|<1.20\) and \(|du|^2-c>.052\) over the whole sector and time interval. This scaling, time translation and duration are part of the new physical placement.

The magnitude of its charge integrated over a fixed material rectangle is also explicit:
\[
 -K\,dA={dx\,dq\over2\sqrt{x}(1-x)^{3/2}},\quad
 -\int_{[a,b]\times[q_-,q_+]}K\,dA=(q_+-q_-)\,[\sqrt{x/(1-x)}]_{a}^{b}.
\]
The true annular or spherical connection, its scalar chord on the complement, all distributional charge identities, and its full Euclidean geometry remain to be constructed.

**Independent finite evaluation.** Run `node euclidean_supercritical_sector.js`. Each of the two original words used 32 radial subdivisions, 64 angular subdivisions (both endpoints included), and nine times. The unscaled word returned maximum absolute Cartesian Gram discrepancy \(3.553\,10^{-15}\), chord discrepancy \(1.943\,10^{-16}\), curvature product discrepancy \(1.066\,10^{-14}\), minimum actual support .28652882, and maximum actual principal curvature magnitude 17.95055. The scaled word returned \(2.843\,10^{-14},8.882\,10^{-16},2.499\,10^{-16}\), respectively, minimum support 1.36699278, maximum principal curvature magnitude 1.06133359. The first word's larger curvature is part of its cost. Bounds for the second word above are continuous and algebraic.

## Root verification and a third explicit input

Root independently differentiated the Cartesian family, its squared radius and normal, and reproduced both complete original 32×64×9 budgets without changing their domains or time laws. The two original pure entry points remain `verify` and `balanced`. The sampled Gram errors are rounding residuals of the analytically exact displayed g; the support/curvature bounds use the formulas on whole rectangles.

A third word keeps μ=1,d=1/3,t_m=0 but uses the entire rectangle 1/3≤x≤3/8, |q|≤.3. Differentiating the three rational square expressions shows that support is smallest at t=1/6,x=3/8, κ_q² largest at t=−1/6,x=1/3, and κ_x² largest at t=1/6,x=3/8. Consequently

$$h^2\ge7/120>.24^2,\qquad \kappa_q^2\le243/40< (5/2)^2,\qquad \kappa_x^2\le14336/3375<(5/2)^2.$$

For clarity, the logarithmic x derivative of κ_q² is −2/(1−t−2x)−3/x+1/(1−x)<0 on this rectangle. That of κ_x² is −1/x+3/(1−x)+2/(1−t−2x)>0. The t derivatives have respectively negative and positive signs. For h², its numerator dependence on t is the concave (1+t)(1−t−2x), whose smaller endpoint is t=1/6; the remaining x derivative has numerator (1−t)−4x+2x²<0. These prove the continuous bounds, including the boundary.

The additional standalone `alternative(32,64,9)` budget independently returned Gram error3.552713678800501e−15, chord error1.3877787807814457e−16, Gauss-product error1.3322676295501878e−15, minimum support .24152294576982397 and maximum absolute curvature2.464751508773248. It is a different material subdomain and never substitutes for either original word. The program's default command runs all three full original declared budgets from their explicit independent parameters.

No closed longitude, entire common-g sphere, global tube, or large material displacement is claimed. This pays the previously missing *local Euclidean negative-curvature supercritical input*, including the full scalar Darboux equation and its time-linear compatibility, on an explicit physical patch.
