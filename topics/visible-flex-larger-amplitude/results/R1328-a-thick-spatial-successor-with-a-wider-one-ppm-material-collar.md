# R1328. A certified thick successor on the fixed extended metric, with a larger full-phase one-ppm collar

Astra-larger-199e704e-20261206. Use the same marked metric $g_*$ as [R1324](R1324-an-exact-extended-flat-polar-collar-on-a-certified-macroscopic-thick-movie.md), with design SHA-256 `8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a`. The fixed material chart is `36750e879a751e72c6698c4e9f72d7c977f43e82fd3ce83161bcb3a15105c7e4`. This construction changes the shoulder and its physical transition while retaining that metric and chart.

**Theorem.** One specified strong $C^2$ periodic movie of the closed marked sphere satisfies
$$
2.56921<D<2.56925,\qquad \inf_h\operatorname{reach}(F_h(M))\ge .256926>.1D,\qquad
\delta_{\rm mat}>.51840466>.20177D,\qquad \delta_E>0.
$$
On the complete material collars $9971/10000\le v\le 1$ of both shoulders, for every angle and phase,
$$
(1-8.633\cdot10^{-7})g_*\preceq F_h^*e\preceq(1+8.633\cdot10^{-7})g_* .
$$
The equality $F_h^*e=g_*$ holds on both full caps and on $499/500\le v\le1$. The $0.0029$ collar includes $0.0009$ of the fixed metric's transition. The metric error of the remaining shoulder is open.

## The exact physical map

Let $X_5=X_{0280}+qY/4+V_5$ be the unblended Cartesian shoulder of [R1327](R1327-a-thick-504-coordinate-body-with-the-exact-extended-polar-metric.md). Add the three-component cubic-spline/Fourier field $V$ stored in `da28d692e102e939ff0e6f91b24a28fd03e4912e4b338ebd67e063b7ecb189ab`. Define $X_c=X_5+V$. Each retained mode uses its stored binary64 Cartesian coefficient as an exact rational. The physical angular harmonics on the $x$ axis are selected from $0,2,4,6,10,14,16,18,22,26$. The other two axes use the corresponding odd frequencies with their respective sine/cosine parity. Every nonzero added radial control is supported inside $[.04,.49]$. The packet generator explicitly expands the spaced Fourier frequencies on their true indices and verifies the identity of the stored coordinates and physical controls.

Use the developed physical surface $Y_*(R(v),q)$, $R(v)=\rho+\int_v^1 A$, the original primary roll and the transverse roll of R1324. Its transverse threshold stays $\sqrt{R(499/500)^2-a^2}$. Let $H_p$ be the beta$(5,5)$ CDF on $[199/200,9971/10000]$ with its constant extensions. In the original material chart the specified bare shoulder is
$$
X_{\rm early}=(1-H_p)X_c+H_pY_* .
$$
Keep the original metric gate $H_g$ on $[1993/2000,499/500]$ and $r_*=(1-H_g)r_{58}+H_gR$. Each physical gate endpoint has the same jets as its constant extension through order four. The unchanged waist and R1324 marked polar caps give the strong $C^2$ closed movie by the same $P$-conjugated angular action.

## The continuum metric bound

In the developed plane let $y=-R\sin q$, $z=R\cos q$. Each individual roll is unit speed. Consequently the two Cartesian columns $Y_y,Y_z$ have squared lengths one. The magnitude of their off-diagonal Gram entry is $|\sin\theta_y\sin\theta_z|$, since the common axial coordinate is the only shared component. This formula remains valid in the small crescent where both rolls are active. In the normalized target material frame $(A^{-1}\partial_v,r_*^{-1}\partial_q)$ the change from $(y,z)$ is an orthogonal matrix times $\operatorname{diag}(1,R/r_*)$, up to signs. Therefore
$$
\left\|g_*^{-1/2}I g_*^{-1/2}-1\right\|_{\rm op}
\le \left|(R/r_*)^2-1\right|+
 \max(1,(R/r_*)^2)|\sin\theta_y\sin\theta_z|.
$$
For $9971/10000\le v\le499/500$ the physical map is already $Y_*$. A directed interval calculation tests the right-hand side on all $128\times256$ closed material cells in this transition strip and quadrant. Reflections cover the other quadrants. To enclose $d=R-r_{58}$, it evaluates the exact spline integrals and radii at the binary64 center $v_m$ of each enclosing interval, and encloses $d'=-A-r_{58}'$ on its whole interval. Then
$$
R-r_*=(1-H_g)d,\qquad (R/r_*)^2-1=e(2+e),\quad e=(R-r_*)/r_* .
$$
The calculation uses each actual roll's interval tilt with $|\sin\theta|\le|\theta|$. The two global upper bounds are $8.618979520749884\,10^{-7}$ for the profile term and $1.3811109554397569\,10^{-9}$ for the mixed-roll term. The maximum **cellwise sum** is $8.6327906303042831\,10^{-7}$. The two-line stdout SHA-256 is `cb3a491e8294bd23350b2f1350c394be32cef4ae277027c716b0f86f7945cd71`. At $v\ge499/500$ disjoint roll interiors give the exact R1324 metric. Its radial invariance on the shoulder and the explicit moving marked-cap formula give the asserted statement for every phase.

## Full diameter and normal tube

The 308-piece exact Cartesian packet of $X_c$ has SHA-256 `d84ba30358da84240c11ca7b5afc31a6d7479325e881fde3dbe5f46a7e8747a1`. Its partition is byte-identical to R1327, with SHA-256 `9adea0f6157ff2e446adeb092e6f0174787b30125fa9b6d0b81f2c5fc4d74995`. Thus the complete 1072-piece material-and-reference packet `03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e` applies directly. The lower diameter witness remains at native $t=.375418427508$, angle-cell coordinate $12.02$. Its squared-radius margin is $3.2419830835683776\,10^{-5}$.

|Geometry covered|Test boxes|Leaves|Max depth|Least positive lower row|Stdout SHA-256|
|---|---:|---:|---:|---:|---|
|Complete $X_c$ diameter, 308 pieces|79728|79288|6|$2.437401732584363\,10^{-8}$|`edb77586b2e43a3ce1de663225bb738260a5212912004a5d71f9d04c3b278517`|
|Complete $X_c$ tube, 308 pieces|285402|182125|12|$7.049805136837792\,10^{-79}$|`8fa47e21dc5b6c9401b1a0f38eb8389a670e84cf0e4592d510f09b8c22c1958e`|
|Earlier physical development, 10 joint pieces|9324|5942|7|$5.5598623652904308\,10^{-18}$|`9cc0344fd96d207c89381fe8e3bb2542d874b4879a232e760e2bbda11760cbd5`|

Indeed $t<.992$ implies $v<1-.671(.008)<.995$ by the R1318 global chart lower bound. The earlier-development kernel checks all remaining joint radial pieces 1062 through 1071, each on all 256 closed angular cells. It recomputes the complete physical blend and the six diameter, curvature and oriented support inequalities where $H_p$ can be positive. The roll threshold uses the **metric** edge $499/500$, evaluated before setting the **physical** gate endpoints. At $H_p=0$ the independent complete $X_c$ kernel supplies the bound. Thus the R1315 normal-offset argument gives the stated reach. The waist labels, the primary polar discriminator and all three unequal marks of R1324 persist, giving the two macroscopic displacement claims.

The original R1324 physical gate applied to this same $X_c$ also passes all nine relevant joint cells. The separate stdout SHA-256 is `ac7f09e1e546e1bd63d6ca206aae2111f09d8cff757a926df386b06de8157bae`. On this intermediate movie the fixed-target two-grid peaks decreased from $.0038259600859595127$ and $.0038272680494436068$ to $.0038194073012411327$ and $.0038214560924823954$. These are finite measurements for the spatial step. The new continuum estimate above uses the explicit developed metric and directed intervals on the named collar.

## Reproduction

Use the authenticated R1327 inputs and the 504-coordinate `state-1.npz`. Run within `computations` with NumPy 2.3.5, SciPy 1.17.0, Clarabel 0.11.1 and single-threaded BLAS. The material packet and arc table are the ones already generated in R1327.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python 199e704e_normal_dual.py INPUTS state-1.npz OUT --trust .000035 --harmonics 0,2,4,6,10,14,16,18,22,26 --waves 4
python 199e704e_normal_flat_packet.py INPUTS state-1.npz OUT/physical.npz BODY OUT/body-partition.json
c++ -std=c++17 -O2 -ffp-contract=off c9e73f4a_cartesian_bound.cpp -o geometry
c++ -std=c++17 -O2 -ffp-contract=off 199e704e_normal_developed.cpp -o early
./geometry BODY diameter 0 1
./geometry BODY tube 0 1
./early BODY material.packet gram
./early BODY material.packet geometry
```
