# R2471. Gauss-compatible cubic position jets enlarge the measured high-accuracy contact radius

For a nonflat patch of the R2151 sphere at a fixed material label, let $P,P^0$ denote the current and original positions in smooth material coordinates. Replace the tangent rows $P_a$ by the positive polar correction $T_a$ with $T_a\cdot T_b=g^0_{ab}$. This determines the linear correction of the actual position. Let $n$ be the corrected normal and $B_{ab}=n\cdot P_{ab}$. The tangent part of the desired second derivative is prescribed by
$$
 T_c\cdot Q_{ab}=P_c^0\cdot P^0_{ab}.
$$
This makes all first derivatives of the Gram exact. A free symmetric normal component controls the remaining compatibility for the second derivatives.

**Construction.** Whiten $B$ and $B^0$ by the Cholesky factor of $g^0$, writing the results as $b,b_0$. Put $m=\|b\|_F^2,\ D=\det b,\ \Delta=\det b_0-D$. Where the denominator is positive take
$$
 b_* = b+\frac{2\Delta}{m+\sqrt{m^2+4D\Delta}}\operatorname{cof} b .
$$
The determinant identity for $2\times2$ matrices gives $\det b_*=\det b_0$. Use the unwhitened $b_*$ for $n\cdot Q_{ab}$. The ideal third derivatives $Q_{abc}$ now solve the nine equations $\partial_{cd}(Q_a\cdot Q_b)=\partial_{cd}g^0_{ab}$. Their unknowns are eight tangential components $U_{a+c+d,b}=T_b\cdot(Q_{acd}-P_{acd})$ for binary coordinate indices. Each left side contains $U_{a+c+d,b}+U_{b+c+d,a}$. This constant $9\times8$ matrix has full column rank. Its single compatibility is obtained by contracting $\partial_{11}g_{22}+\partial_{22}g_{11}-2\partial_{12}g_{12}$. After the connection components agree, Gauss reduces it to equality of the two normal determinants. Set the third normal corrections to zero. The linear, quadratic and cubic Cartesian position polynomial with these derivative increments has Gram error of order $O(|u|^3)$ within a smooth native cell. Multiply by a smooth-in-material $C^2$ cutoff with unit core, and reflect the disjoint patch orbits. This produces a single position on the sphere. At initial time all corrections are zero.

**Actual readback.** Compare a linear patch, a quadratic patch matching the connection and retaining normal curvature, and the Gauss-compatible cubic. The reported rows use a .030 core in the initial tangent-plane norm and a .0525 outer cutoff. The tested inner radii use Euclidean distance on the current original surface. The early shoulder center is $(1.3541385696887518,.5131268000863328)$. The disk center uses $r/R=.8019022051627388,\ q=.8063421144213802$.

| Center and clock | Physical radius | Linear peak | Quadratic peak | Cubic peak |
|---|---:|---:|---:|---:|
| Shoulder, .015225383132953851 | .001 | .0297484 | .0027988 | .0000467 |
| Same | .002 | .0600487 | .0111998 | .0003150 |
| Same | .004 | .1271627 | .0476927 | .0020030 |
| Same | .008 | .3135929 | .2301679 | .0126881 |
| Disk, same early clock | .008 | .1164428 | .0121226 | .0047583 |
| Disk, .4453125 | .004 | .1630506 | .0118554 | .0076660 |
| Disk, 1 | .004 | .0643787 | .0251180 | .0050652 |

All entries are ppb rounded upwards from the measured values. At the early shoulder the required change of the whitened second form is $2.597\,10^{-6}$ or less. Including its taper raises the cubic peak to 11.17276 ppb. Cubic does not uniformly outperform quadratic: at the shoulder, $t=.2730435313490123$, radius .004, they cost .01452217 and .00640546 respectively. The 8 jobs cover both tracks in four time slabs. Each readout evaluated 19,881 shifted material points. The third jets used fourth-order centered stencils on the actual second jets, repeated at half step. Across all cases the maximum coefficient change of the two stencils was below $5.29\,10^{-11}$, and the nine-equation compatibility residual was below $5.34\,10^{-15}$. These are floating checks on these finite physical patches. The intrinsic positive-radius continuous certificate is a separate calculation.

[Immutable program and dataset recovery](https://github.com/Rogerhu12/math-research-public/blob/b04f26396719e35d6372aa299d72192b27a323ff/.github/workflows/larger-6b811939-cubic-physical-metric-jet-after-the-gauss-compatibility-condition.yml) · [Eight successful public jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48942070469). SHA-256 of each generated `cubic-i.json` follows.

0. `f08820505ad150b017a2f476707e086bbc95d915417f8d23694bffc75b5bf041`
1. `ca45213da35591f87e9db2c9965fdd4a0e5fc42b103121fe7a26bcec1ad782de`
2. `bf5ac7ca22335060427d6507a6964e75ddf36685cc3992cc117ad0d16fa78266`
3. `ffd200ebfbe7fbb036b4419fc7d824aaf629d927183844f8cf8456c742200e13`
4. `e817ea686f0fa2a5dd9b3edc1f9fac62a597f6640b16e54396dace0f3b6ccfbf`
5. `c7a18bc6ddcbc563f28bda7b249f7b1e3b27b7683c0db4484ddfa9b215276438`
6. `84cfd0ab4e9e0f3afd072b12b359d9e46b0fb3bb8971cb48346774358a9571dc`
7. `d595ffd04a0b19f061567d0a44eb6c2535702643c95368fb79afd2cc3a329b01`
