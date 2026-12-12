# R2204. Three exact marked mirror lengths on one complete thick sphere throughout the fixed motion

On the actual fixed R2151 sphere there is a unique positive diagonal scaling near the identity which preserves the lengths of the three different edges of its marked mirror octant at every time. The three logarithmic scale factors have absolute value below $2.15\cdot10^{-7}$. The resulting physical movie retains its original material labels and initial metric, has whole-time relative Gram error below $.44$ ppm, reach greater than $.33079978$, material displacement greater than $.66365434$ and image displacement greater than $.06535412$. The three marked lengths are exact on this same physical realization. The remaining fixed-input convergence to solver tolerance is a separate condition.

## Three true mirror curves

Let $F_t$ be the original [R2151 sphere](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md). The two vertical mirrors and the waist mirror divide the material sphere into eight identical octants. Each edge of an octant lies in one coordinate plane and joins two axis marks. Reflection gives a closed planar embedded curve from four copies of each of the three types of edge. It is a geodesic since it is the fixed set of a surface isometry. Its tangent at the positive $i$-axis mark, along the edge going to the $j$-axis mark, is parallel to $e_j$; at the other end it is parallel to $e_i$. This also follows from the tangent spaces of the two transverse material mirrors and their spatial reflections.

Set $\rho=.3308$. The reach of the surface is at least $\rho$ by [R2245](R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md). In the mirror plane the normal to the closed curve is a surface normal. Normal segments of length below $\rho$ based on the curve consequently give an injective planar tube. At time zero all curve points lie in the disk of radius $R=1.654$ about the origin by the centered initial-radius estimate in [R2194](R2194-reach-transfer-from-length-distortion-and-a-short-chord-test.md). For $r<\rho$ the planar tube has area $2r$ times the closed length, by integration of the normal-coordinate Jacobian $1-s\kappa$ for $-r<s<r$. It lies inside the disk of radius $R+r$. With $r\uparrow\rho$ this bounds each initial octant edge length by $\pi(R+\rho)^2/(8\rho)$. The entire unmodified physical metric lies within $d=7.400849\cdot10^{-9}$ of $g_*$ in relative operator norm by [R2259](R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md). Accordingly every edge length $L_t$ is below $4.7$ at every time.

For arclength $s$ on the edge in plane $ij$, write its unit tangent as $(\cos\theta,\sin\theta)$ in that plane. Its curvature is bounded by $1/\rho$ because its curvature vector is normal to the surface. The start and end tangent directions differ by $\pi/2$ modulo $\pi$. A continuous lift must traverse an interval between consecutive horizontal and vertical directions. For either $k=i,j$ this gives
$$
 \int_{\rm edge} T_k^2\,ds\ \ge\ \rho\int_0^{\pi/2}\cos^2\theta\,d\theta
 =\pi\rho/4.
$$
Indeed $ds\ge\rho\,|d\theta|$ and the integral along the lifted angle counts every crossed angle at least once. The same value holds with $\sin^2\theta$. Thus both directional averages on every edge exceed $\pi\rho/(4\cdot4.7)$, including at middle times of the motion.

## Finite diagonal calibration

At fixed $t$ write $D(a)=\operatorname{diag}(e^{a_1},e^{a_2},e^{a_3})$. Let $\ell_t(a)$ be the vector of the logarithms of the three marked physical edge lengths on $D(a)F_t$, in the order $xy,xz,yz$. Equivalently the length in plane $ij$ is $\int |D(a)T|\,ds$. Its logarithmic derivative with respect to $a_i$ is
$$
 \frac{\displaystyle\int e^{2a_i} T_i^2/|D(a)T|\,ds}{\displaystyle\int |D(a)T|\,ds}.
$$
The $a_j$ derivative is the complementary weight, and the third coordinate contributes zero. For $\|a\|_\infty\le10^{-4}$ every nonzero weight is at least $e^{-4\cdot10^{-4}}\pi\rho/(4\cdot4.7)>.055$. The Jacobian therefore has the form
$$
 J=\begin{pmatrix}p&1-p&0\\ q&0&1-q\\0&r&1-r\end{pmatrix},
 \qquad p,q,r\in[m,1-m],\quad m=.055 .
$$
Its absolute determinant is $p(1-q)r+(1-p)q(1-r)$. This expression is affine in each argument separately. On the vertices of the indicated cube the smaller value is $m(1-m)$. Every cofactor has modulus at most one, so $\|J^{-1}\|_\infty\le3/[m(1-m)]<58$. The same argument applies to a Jacobian averaged along a segment in the cube because that average has the same row pattern and weight bounds. Hence $\ell_t$ is injective there.

Set $b_t=\ell_0(0)-\ell_t(0)$. Comparison of the original line elements gives $\|b_t\|_\infty\le-\tfrac12\log(1-d)<3.701\cdot10^{-9}$. Solve
$$
 a'(u)=J_t(a(u))^{-1}b_t,\qquad a(0)=0,\quad 0\le u\le1 .
$$
The trajectory cannot reach the boundary of the cube since its total movement before exit is below $58(3.701\cdot10^{-9})<2.15\cdot10^{-7}$. Thus it exists through $u=1$ and $\ell_t(a(1))=\ell_0(0)$. The solution depends continuously on $t$ and is zero at $t=0$. Its uniqueness in the cube follows from injectivity.

## Geometry and the remaining scalar

Put $\eta=2.15\cdot10^{-7}$ and $Y_t=D(a_t)F_t$, where $a_t=a(1)$. The full relative Gram eigenvalues belong to $[(1-d)e^{-2\eta},(1+d)e^{2\eta}]$, which proves the stated whole-surface bound. The affine reach estimate gives $\operatorname{reach}(Y_t)\ge\rho e^{-3\eta}>.33079978$. To see it directly, apply the two-point tangent-plane reach inequality on the original image: a linear map of maximum singular value $M$ increases distance to the tangent plane by at most $M$, while it increases squared chord length by at least $m_0^2$, for $m_0$ its minimum singular value. The initial positions and diameter stay fixed. The two antipodal waist marks in R2151 have final radii below $.711$, so the same material witness loses at most $.711(e^\eta-1)$. The scaled final diameter is at least $e^{-\eta}(3.44-2(.000670495))$. Comparing with the original initial diameter bound $3.30795$ proves the asserted image displacement. Each positive diagonal is invertible, and compact time and spatial $C^2$ continuity follow from the original movie.

The marked normalized conformal registration of [R2196](R2196-the-marked-conformal-reduction-on-the-complete-fixed-sphere-preserves-both-displacements-and-the-physical-tube.md) also applies to these same affine images. It sends each octant edge to itself and fixes its two axis marks. If its scalar relative metric is $\lambda_t g_*$, each of the three different physical edges now satisfies $\int_{\rm edge}\sqrt{\lambda_t}\,ds_*=\int_{\rm edge}ds_*$. Alternatively an additional global similarity can normalize the total area, in which case the three normalized edge-length ratios are equal. Uniform convergence of the full fixed-metric error is still needed for the requested refinement.

## Reproduction

[Generator](../scripts/r2204/mirror_lengths.py). It uses the immutable R2151 physical evaluator and the [full-sphere basis source](https://github.com/Rogerhu12/math-research-public/blob/91818e69d566ef0311d66fa72cbace7b492cd2b4/.github/workflows/larger-6b811939-osc-frozen-metric.yml). In the public new-fit-input environment, the generator's time option returns the three coordinate multipliers for any specified time in $[0,1]$. The mathematical definition uses the exact arclength integrals above. The numerical implementation uses the stable difference-of-squares expression for relative speed, Gauss integration on each of the original 352 shoulder and 224 disk cells, and periodic quadrature on the waist. The independent experiment is designed to compare radial orders $3,5,8$ against order $11$ and longitude counts $192,384,768$ against $1201$. Its five transformed binary PLYs use the original [R2163](R2163-five-downloadable-material-meshes-of-the-exact-fine-physical-sphere.md) material vertices and faces. The full-time bounds in the proof come from the preceding continuous estimates.
