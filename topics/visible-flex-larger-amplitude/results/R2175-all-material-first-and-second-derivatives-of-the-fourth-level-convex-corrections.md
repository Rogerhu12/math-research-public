# R2175. All material first and second derivatives of the fourth-level convex corrections

**Computer-assisted proof.** For every physical time, on the entire material sphere, the three actual displacement fields $V_1,V_2,V_3$ used in [R2167](R2167-continuous-selection-restores-the-fourth-fixed-metric-refinement-on-a-separate-grid.md) satisfy
$$
 \max_j\|D V_j\|_{\rm op}<4\cdot10^{-5},\qquad \max_j |V_j|<.00032 .
$$
The same estimates hold for any convex choice among these three fields and zero with weights depending on time. If the weights vary continuously, the resulting movie on the locked fine initial sphere consists of $C^2$ embeddings and is continuous in the spatial $C^2$ norm. It has $D'_0<3.30795,\ \delta_{\rm mat}>.6633345>.2D'_0,\ \delta_{\rm E}>.0650345$. Up to .3308 its reach is determined solely by its actual largest absolute principal curvature. These conclusions apply to both continuous films constructed in R2167.

The table gives upper bounds for the largest absolute Cartesian component of each second derivative. On the disk these are the components of the Hessian in the regular flat polar frame, including the pole limits. On the shoulder use the original material derivatives in $x,q$.

| R2146 candidate | Chart | $rr$ | $rq$ | $qq$ |
|---|---|---:|---:|---:|
| Step 1 | Shoulder | .00004286 | .00009795 | .00077056 |
| Step 2 | Shoulder | .00004659 | .00010701 | .00084078 |
| Step 4 | Shoulder | .00005111 | .00010364 | .00081348 |
| Step 1 | Disk | .00053957 | .00004439 | .00001472 |
| Step 2 | Disk | .00060587 | .00004210 | .00001747 |
| Step 4 | Disk | .00152462 | .00005377 | .00002163 |

## Certified positions and signed material boxes

Read the unique raw fourth-level basis archive of R2167 and its three archived node arrays and coefficient matrices from R2146. The scope here is the actual three correction fields, before time selection. The shoulder degree is 74, longitude order 71, disk count 40, and time degree of the cleared numerator at most 128. For each shoulder basis column solve its six endpoint conditions using Arb at 320 bits, subtract the corresponding quintic in the first six Chebyshev coefficients, then multiply the corrected basis by the stored dyadics. This order implements the exact representative before conversion. Each resulting coefficient is checked for binary64 error below $2^{-52}|c|+2^{-142}$.

For the actual 129 rounded time nodes compute prefix and suffix products of their linear factors. Normalize the cleared denominator at time zero. On 841 cosine-angle samples all denominator deviations are below $10^{-8}$ and the sum of absolute normalized numerator weights is below eight. The one-dimensional norming factor $\sec(128\pi/(2\cdot840))<1.1$ therefore gives a continuous denominator error below $1.1\cdot10^{-8}$; the sum-of-moduli extension follows by considering each fixed choice of signs. The cleared time words are the polynomials sampled in the calculation.

Use [R2237](R2237-the-full-second-derivative-difference-on-the-fixed-fine-sphere.md)'s regular Jacobi first and second derivative formulas, evaluated at the new degrees. All angular and radial tables are checked in Arb. On the full cosine-angle grids take 840 time, 900 radial and 426 quarter-longitude intervals. For the interpolant of each Cartesian jet the maximum possible trigonometric degrees in these variables are 128, 149 on the disk or 74 on the shoulder, and 71. With $S=\prod_i\sec(n_i h_i/2)$ and $d_i$ the largest grid second difference along axis $i$, its tensor multilinear interpolation error is bounded by the sum of
$$
 \frac{S(d_i+4.1e+10^{-14}(1+\max|p|))}
 {8(1-S n_i^2h_i^2/12)}.
$$
This is Taylor's centered-difference estimate and the trigonometric Bernstein inequality as in R2237. Odd and even reflections furnish the correct endpoint samples. Here $e=5\cdot10^{-12}(1+B)(m+10^{-15})+2\cdot10^{-13}$, where $B$ is the largest radial table magnitude for that derivative and $m$ is the largest row sum of absolute physical radial coefficients over the time nodes. The signed contractions use one checked time row of length 129, at most 75 radial terms per mode and at most 72 angular terms. A time table conversion costs at most $10^{-14}(1+|w|)$ per entry, with a true row sum below ten. These allowances include the measured nodal sum, the scalar table conversions and binary64 dot-product error. Add $3\cdot10^{-8}S(\max|p|+e)$ for removing the normalized time denominator and the final outward reserves in the code. There is no leftover seam amendment.

The six downloadable arrays use the same axes as R2237: lower/upper endpoint, twelve time intervals, native shoulder or disk interval, twelve angular sectors, five derivative rows, and three Cartesian coordinates. They include the selected neighboring sample indices at each material and time boundary. Each element bounds the corresponding actual signed jet throughout that entire cell. Thus the signed hull of zero and the three candidate endpoints may be used directly on the original space–time cells. Subsequent normal-curvature enclosures can retain the finer local intervals instead of substituting the chartwide table above.

## Global geometry of the selected film

On the shoulder the two rows have individual Cartesian components below $4.2\cdot10^{-6}$ and $2.1\cdot10^{-5}$. On the disk the corresponding component bounds are $4.2\cdot10^{-6}$ and $1.1\cdot10^{-6}$. The resulting Frobenius bounds imply the displayed $4\cdot10^{-5}$ bound on the operator norm. Convex time weights add no spatial derivative terms. At the waist $V(q+\pi)=-V(q)$, since its vertical coordinate vanishes and its horizontal coordinates use only odd harmonics. Integrating its longitude derivative along a half circle gives $|V(q)|\le(\pi/2)\sup|V_q|$ there. On each half-sphere continue along the meridian of the same longitude, of native parameter length at most $X+R$, with $X<4,\ R<2$. The position bound follows since $X+R+\pi/2<8$.

The initial correction vanishes, so both quotient displacement bounds of R2151 lose at most .00032 and the initial diameter is unchanged. Apply [R2159](R2159-chartwise-coercivity-and-an-embedding-budget-for-refinements-of-the-fixed-fine-sphere.md) to obtain immersion, embedding, and the focal-radius test for the whole fourth-level family. The table bounds derivatives of a displacement, not the principal curvatures of its sum with the reference film. [R2245](R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md) gives the reference film's own complete tube.

## Reproduction

[Public run 48880293674](https://github.com/Rogerhu12/math-research-public/actions/runs/48880293674) · [pinned workflow with all derivative formulas](https://github.com/Rogerhu12/math-research-public/blob/c3dc18d2b46e1adb463b90cc393e62f88e387499/.github/workflows/larger-6b811939-enclose-fourth-corrections-for-the-full-normal-tube.yml)

| Section | Saved step | Chart | Artifact ID | SHA-256 of the NPZ inside |
|---:|---:|---|---:|---|
| 0 | 1 | Shoulder | 16571807263 | `2a2c96be4c47de50cbc7dd1717fdc10b3bf351230db40fc58cf01fccd6ff440b` |
| 1 | 1 | Disk | 16570448853 | `80e2c9aedf965b644b4b4439c536e556a500293b6d831f5e68d6ed3edf644806` |
| 2 | 2 | Shoulder | 16570209341 | `1ef2f6109cc89503af6d7f6f8fdc8efabfc6301b953ced6d3b050842fcd8e5c3` |
| 3 | 2 | Disk | 16572181989 | `464a7c50c0057f4c810cda8b4660ab66cdaec19ab97669b8be90dc30bb2b0f88` |
| 4 | 4 | Shoulder | 16572431245 | `ae59204be24f477be1088dd07d0f2b9eb2b18a598ef8897b24c4414e4b7ebe32` |
| 5 | 4 | Disk | 16572471754 | `d34430a5731e765483000629e23cbb1b9bb02abc875a6b5b2de493e04250e8d8` |
