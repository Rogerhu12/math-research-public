# R3083. Tube of the fourth physical update on the left B interval

**Proved.** Use the left arc of R2959 with the following replacement. In place of the three-round improved controls, read the fourth update using [the input reader for run 49036927316](https://github.com/Rogerhu12/math-research-public/commit/00514cf1d07e03968784f20b309a632200936152) and artifact 16642274738, state SHA-256
`4620e158cb2ee7cdc9ce545529ce61954a254515be7ef8710bf4298e5d40c280`.
Explicitly, to each of the seven original interior controls $C_j$ add
$$
 (10^{-9})_{64}\sum_{i=1}^7 T_{ji} Z_i,
$$
using the last of the five stored states for $Z$ and the stored binary64 scalar. The endpoints, the secant in displacements and the B initial surface stay fixed. The corrected arc has reach above $.3307$ throughout, both for the octic background and for the true R2151 background.

**Position and support.** Use [run 49051275934](https://github.com/Rogerhu12/math-research-public/actions/runs/49051275934) and its [source](https://github.com/Rogerhu12/math-research-public/commit/e95ddbd3f261fc8cc259ac6bcf3cff025c092913). Parts 0 and 2 cover even and odd radial cells on the shoulder, 1 and 3 those on the disk. Apply R2987 to the total interior field, combining the signed cosine coefficients in time on each local radial polynomial before taking absolute sums. At the polar origin use the exact vanishing of the angular nonconstant zeroth jet and all first jets except frequency one. Elsewhere on the disk use the lower radial endpoint in the denominator. The position, radial and regular angular bounds in millionths are
$$
 (9.535,40.40,283.84),\qquad (.375,1.842,.502).
$$
They fit R2742 with the R2835 background change. Hence the R2694 embedding and focal reduction apply.

**Full curvature.** For each of 1234 shoulder and 812 disk cells form both first columns and all three regular second columns of the complete position by the R2987 method. Use $k=3.02378$. In each coordinate let $(f,d,e)$ and $(h,b,c)$ be the absolute coefficient bounds on the tangent and Hessian arrays and their first and second derivatives in that coordinate. The mixed Hessian counts twice in the squared norm. Deduct from the least nodal singular value $10^{-7}$ and the sum of $d$ times half the corresponding mesh size to obtain $s$. Differentiating the unit normal as in R2987 bounds the pure second derivatives of either signed matrix $kg\pm \mathrm{II}$ by
$$
 2k(fe+d^2)+c+2db/s+(e/s+3d^2/s^2)h.
$$
For each coordinate charge this times the squared mesh width divided by eight. Multiply the sum of these charges by $1.000001$ and include the R2987 $6\cdot10^{-6}$ reserve for arithmetic and spectral tails. There are zero open cells. The lower bounds on $s$ and on the remaining margin are $(.21304,6.46\cdot10^{-5})$ and $(.81765,.37695)$ in chart order. R2987's change of less than $5\cdot10^{-9}$ for restoration of the exact background still applies, as the checked tangent and Hessian bounds are again $40,300$.

This arc can replace the left interval in R3046 with its true background. The joins on both sides are identical to the old ones, so embedding, spatial $C^2$ continuity, full-time tube, diameter and both displacement conclusions persist. Transferring the R2959 interior metric bound would require a separate verification on the new coefficients.

Report SHA-256 in part order

```
9a20dd3973cbb85306542ed316270d486b2782c248fded82a983afc0d44a51ff
5fb16ea235f1ef31f9b50a828d0497378193465dde840177334295fb9466c00b
a17b6ed4202acf84e834ab6d5722d68fad77a5040b21a6ed8fa3074f85920768
565e0dd90311ef3bf02b156470b9dcc46cd4325d03bf5d2cc7669a0aca4f28f1
```
