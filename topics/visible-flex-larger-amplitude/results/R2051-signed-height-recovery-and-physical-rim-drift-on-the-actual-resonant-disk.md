# Signed height recovery and physical rim drift on the actual higher-order polar disk

**Numerical result.** On the fixed initial metric of [R2082](R2082-four-successive-orders-at-one-initial-metric-and-fixed-marked-coordinates.md), both finite signed-curvature height solves returned entire closed Cartesian motions. The dense sampled peak spectral errors are 783.62 ppm with fixed height at the disk perimeter and 257690.85 ppm with variable height there. The [incoming whole-motion projection](R2043-a-simultaneous-position-projection-on-the-whole-resonant-sphere-and-a-uniform-curl-estimate.md) had 27.4383 ppm on its own independent 69-time grid. The new results identify a substantial loss in developing horizontal position and then joining the prescribed shoulder. The target metric, input waist marks and original time interval stayed fixed.

## Curvature and the equation

Use the regular polar frame $(\partial_r,r^{-1}\partial_q)$ and denote the metric entries by $E,F,G$ and their determinant by $D$. The sign measurements of [R2047](R2047-gaussian-curvature-of-the-actual-initial-disk-on-the-higher-order-resonant-sphere.md) are resolved into radial and angular nodes. The $27\times74$ grid has 224 negative values among 1998 nodes. Its sampled curvature ranges from $-.03548265$ to $2.499201$. The $40\times110$ grid has 516 negative values among 4400 nodes, ranging from $-.03528298$ to $2.491557$. The most negative finer node is at $(r/R,q)=(.741538,3.712791)$. On that grid the first and last radial rows having any negative sample are at $.365924$ and $.806277$. Several rings contain both signs. These are direct floating-point evaluations of the initial position two-jet. Interval sign certification is open.

For trial height $z$, write $(a,b,c)$ for the three entries of its intrinsic Hessian in the regular polar frame and $h=1-|dz|_{g_0}^2$. Use the signed residual
$$
 \frac{ac-b^2-K D h}{\sqrt{(KD)^2+(.10D)^2}}.
$$
It remains defined for $D>0$ at every point where $K=0$. The graph condition is $h>0$. The trial Hessian may be indefinite. The fixed-perimeter solve uses regular polar Jacobi modes up to $(j,m)=(8,14)$ with zero boundary correction. The second solve uses $(13,20)$ and adds the ten smooth height fields $(r/R)^m\cos(mq)$, $m=2,4,\ldots,20$. Start with the supplied height and use the preceding knot's correction as the next initial correction. Each update tests up to eight step sizes, uses the exact first variation of the displayed residual and a column-scaled regularized least-squares system. The cap is a graph throughout each reported readback.

## Returning a position to the original material shoulder

On each prescribed material circle develop the horizontal angle derivative from the geodesic curvature in $g_0$, the tangent and conormal height slopes, and the covariant second derivative of height along the tangent. The even vertical-mirror convention gives the horizontal tangent angle $\pi/2$ at $q=0$. Select turning number one by keeping the linear angular term $q$, and integrate the remaining zero-mean Fourier modes. Multiply the resulting horizontal unit vector by the horizontal speed from $g_0$ and the height. Periodically integrate and center the resulting horizontal position. Record both the uncorrected turning discrepancy and the mean velocity. Append the fitted height as the third coordinate. A periodic curve on each circle still has to match the radial metric and the adjacent shoulder.

The mask is one on $.105\le r/R\le .86$ and zero for $r/R\le .035$ and at $r/R=1$. At each transition use the quintic smoothstep with zero first and second derivatives at its ends. Add the masked change from the original disk after subtracting its initial development discrepancy, which passed the $10^{-7}$ initial position guard. This preserves the complete original two-jet at both ends. Use the same true shoulder and reflected southern surface. The degree-three natural time spline interpolates all fitted control rows. Every readback differentiates the resulting Cartesian position, including the mask. The independent radial derivative uses a five-point stencil and the angular derivative uses the periodic FFT. The pole neighborhood itself retains the original position.

| Boundary choice | Time knots | Readback radii disk/shoulder, angles | Readback times | Peak whole sphere, ppm | Peak interior disk, ppm | Peak shoulder, ppm |
|---|---:|---|---:|---:|---:|---:|
| Fixed | 9 | 42/62, 120 | 17 | 674.889 | 619.571 | 10.672 |
| Fixed | 9 | 67/96, 184 | 25 | 783.617 | 631.613 | 22.717 |
| Variable | 17 | 42/62, 120 | 33 | 258541.316 | 656.849 | 25.869 |
| Variable | 17 | 67/96, 184 | 49 | 257690.854 | 653.809 | 24.337 |

Here interior means $.11<r/R<.85$. On the denser grids the starting cap peaks were 14.278 and 14.873 ppm on the corresponding time sets. The fixed-boundary reconstruction's whole peak occurs at $t=1/8$. The variable-boundary peak occurs at $t=13/48$. Both are on the measured ring $r/R=.939652$ within the outer connection. The largest unblended perimeter position changes are $.00007398$ and $.04987495$, while the largest uncorrected horizontal velocity periods are below $3.2\cdot10^{-15}$. A nearly zero positional period on every ring therefore coexists with a large radial strain. The free-boundary dense check has maximum absolute principal curvature 3.96353 and minimum upward disk normal component $.27455$. No new all-time reach bound follows from these samples.

The original nine-knot case produced eight stationary positive-time returns. The seventeen-knot case produced twelve update-limit and four stationary positive-time returns. All intermediate independent evaluations ran to completion. The measurements concern these two finite height spaces, their chosen graph development and their explicit joining function.

## Reproduction

Run 48816981185 restores the incoming R2043 fine physical state, the R2047 parent producer and all fixed source coefficients. The 4121-byte additional producer `signed_disk.py` has SHA-256 `92330d3f2f1c9197a9f8dd12c9cab24bc0447b79556b9337f207f579446f9bee`. Extract the `SIGNED_SOURCE` here-document in the [tracked workflow](https://github.com/Rogerhu12/math-research-public/blob/ecf711297f607910a10f3e150ae0b156a728c3fa/.github/workflows/larger-6b811939-signed-darboux-on-the-woven-whole-sphere.yml). It uses both saved input state and literal sources checked by SHA-256.

| Level | Job | Archive | Bytes | ZIP SHA-256 |
|---|---:|---:|---:|---|
| 0 | 150095192053 | 16538498049 | 16359 | `42a9213bc715f33b9aacc713dfdab285350a121415ce6934ba0aee5d372e0e4d` |
| 1 | 150095192431 | 16538919434 | 41615 | `4c5d11f4796daaec4755a702b3bb0d8ef00d9da656d7e48474fe46c7e27aea55` |

| Level | State bytes and SHA-256 | Report bytes and SHA-256 |
|---|---|---|
| 0 | 4761, `8c5684c8cdb177e3727a3c1e5b6135fe735a7f45a9d2d24f72e864381bc6a8e1` | 43482, `57f89a73ccb5ba215bd457877358b8902ac86dadd7d5d515f1a0f79d021c3d71` |
| 1 | 19889, `ca8d3f2900e38cb0aa26338002e153eca220a97da7b31980c27c0cc1528d9c73` | 91006, `746a9de3103ce7c18439efe809c0d56638bfccb36a33d4daeb228715a2ff2bb9` |
