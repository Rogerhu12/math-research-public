# A whole late interval and five synchronized meshes for the sixteen cubic time spans

**Proved.** For the [whole 764 ppm sphere motion](./R940-one-thick-closed-sphere-motion-on-sixteen-cubic-time-intervals-at-764-ppm.md) put $\lambda=18(1-t)$. At **every** $0<\lambda\le .012316$ one has both $\delta_{\rm mat}>.3D_0$ and $\delta_{\rm E}>0$. In particular

| $\lambda$ | lower bound on $\delta_{\rm mat}$ | lower bound on $\delta_{\rm E}$ | lower bound on $\delta_{\rm E}/D_0$ |
|--:|--:|--:|--:|
| .012316 | .89592123092 | .0001555037 | .0000520705 |
| .011084 | .89600247094 | .0001399438 | .0000468603 |

At $t=1/2$ the unmarked lower bound alone is $.04477312$, hence the relative one is $.0149923$. The reference, times and positions are all unchanged. The current accuracy and refinement gaps remain.

## Exact marked comparison and true volumes

Use [the volume and synchronized mesh generator](https://github.com/Rogerhu12/math-research-public/blob/07ff91aa4bb03e92fb73e279c06c69745612ccad/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/07ff91aa4bb03e92fb73e279c06c69745612ccad/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48969668014, archive 16616275716 SHA-256 4defe15b6ff4b25076967daca435a75b1e315b72a9e1af3e296cff4fb1cecd84. Inputs are the same two packed correction levels, parent pivot and eight pairs of cubic bridge fields as in the linked proof. For the first gap denote the physical positions by $Y(\lambda)$ with $Y(0)=X$, $Y(1)=X_2$. By the quarter exchange the late position at $1-\lambda/18$ has this volume and the positive horizontal intercept arising from the original second axis. The same opposite material pair argument bounds the marked displacement below by $x_0-Q(\lambda)$, with $x_0$ the initial first intercept and $Q$ the second intercept of $Y$. Direct evaluation of the endpoint and bridge fields gives
$$
 \begin{aligned}
 x_0&=1.3351725802536787544,\\
 Q(\lambda)&=.4384396348469940086+.0658690528476518051\lambda\\
 &\quad+.0031239434923326966\lambda^2-.0014047708608577246\lambda^3 .
 \end{aligned}
$$
The four coefficients and $x_0$ are given to within $10^{-19}$. The polynomial is increasing on the indicated interval. Evaluation gives the two bounds in the table, both greater than $.8959212\ge .3D_0$.

Compute $V(\lambda)=\frac13\int Y\cdot(Y_\phi\times Y_v)$ over the oriented surface. With orientation taken from the upper first quadrant, the other pieces contribute equal amounts. The three factors have degree at most three, so this is a polynomial of degree at most nine. Evaluate at the ten exact rational parameters $i/9$ and invert the monomial evaluation matrix in Arb. In each integral the 240 angular panels per quadrant and the 48 common radial spans are used, with angular Taylor degree 17 and the whole-panel last coefficient as in the enclosure of the path. Use the [radial Bernstein average and angular integral](./R940-a-specified-common-witness-time-and-three-material-meshes-on-the-linked-disk-path.md#material-conventions-and-rigorous-integrals) separately for each cell. The last Taylor coefficient can depend on the sampled angle, so interval coefficients on the two angular halves are allowed independent values even for odd powers. The area upper estimate uses Cauchy–Schwarz on each cell, bounding the integral of the product of the two first-derivative lengths. These are all smooth-surface calculations independent of any triangle sums.

For $V(\lambda)=\sum c_j\lambda^j$ one gets $c_1>.29649397$ and
$$
       c_1-\sum_{j=2}^9 |c_j|(.012316)^{j-1}>.29623943.
$$
In particular the full indicated punctured interval has strictly greater volume than the starting surface. The initial area is below $23.490189$. The initial volume is $7.8236885165166978640$ to within $10^{-19}$ and the positive gains at the two listed parameters and at the middle exceed $.00365471520,.0032888479157,1.20977985969$, respectively. Apply the [outer normal tube and Gauss–Bonnet bound](./R940-the-full-cubic-volume-and-three-synchronized-meshes-for-the-118-interval-motion.md#from-the-full-shapes-to-both-displacements) with $R=.298648$. If $h<R$ is the Hausdorff distance after any rigid alignment, the excess volume is at most
$$
                23.490189 h(1+h/R)+4\pi h^3/3.
$$
Using $\pi<3.1416$ and $D_0<2.986404$ gives all the stated lower bounds, including after taking the infimum. This uses the initial exterior tube, which is why only the initial area bound enters.

## Five mesh files

The generator outputs five binary little-endian PLYs of **4,464,229 bytes each**. They share 89,282 material vertices and 178,560 triangles, with 320 longitudes and 140 latitude spans on each half. The order is south pole, rings in increasing material latitude and then north pole, preserving the original labels when using the quarter exchange. The program checks both orientations of every edge, Euler characteristic, nondegenerate faces and positive oriented polyhedral volume. The following are the output SHA-256 values.

| file | $t$ | SHA-256 |
|---|---:|---|
| first.ply | $0$ | 85c18a124169e57f32fe03aa97cebaa471821cd9bcbf2c6162889aaeb7c01840 |
| one-quarter-gap.ply | $1/72$ | f2a753f3d0497e6159f71cab3795cc0ab991fc3a7248ab007afc7c64637b172e |
| middle.ply | $1/2$ | e93c42d73a1c84578c0a1c112dbf5fd22446720460d00cf07c216893aac9e807 |
| witness.ply | $1-.011084/18$ | 63836e2e5d653cea8eb328d9c8f418c4b68b6508917b48100474e1b83f2df119 |
| last.ply | $1$ | 1fe7d32313fc088c458d8c29b58a31435b38591b74e305e42b5b4840056941a2 |