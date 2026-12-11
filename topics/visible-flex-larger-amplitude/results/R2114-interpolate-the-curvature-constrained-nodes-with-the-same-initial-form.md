# R2114. Interpolate the curvature-constrained states through all nineteen original sections

**Numerical evidence.** Correct the **positions** from [R2094](R2094-gaussian-curvature-in-the-shared-initial-form-solve.md) using the complete vanishing kernel of [R2106](R2106-the-complete-prescribed-node-kernel-on-four-physical-films.md). The reference in the loss and both validation passes is the initial induced metric of that input. Keep all nineteen old material maps, including their spatial jets, at the cosine times of degree 18. Use the original degree-ten denominator. The two corrections of the first input are independent.

| Section | R2094 input, updates | $D,M,K$ | Training radii and angles | $k$ | Free times used | $\eta$ ppm |
|---|---|---|---|---|---|---|
| 0 | 2,93 | 26,25,14 | 58,42,43 | 7 | 48 | .5 |
| 1 | 2,93 | 26,25,14 | 58,42,43 | 10 | 54 | .22 |
| 2 | 1,129 | 23,21,12 | 53,37,38 | 8 | 50 | 1.25 |

Run 48820310717 at fbd79858cafe8fe1ef3b43e49dd9897690240eaf with [the expansion](../scripts/r2114/source.py), R2106 dependencies and three BLAS threads. All budgets finished. Scaled checks at step $10^{-10}$ are below $5.76\cdot10^{-8}$. Reinterpolating at degree $N=18+k$ changes the positions' control vectors at the prescribed times by at most $1.39\cdot10^{-16}$ in max norm. Validate on 181 shoulder and 94 disk radii, 420 angles, $32N+1$ cosine times and $8N+1$ uniform times.

At section 0 the cosine-grid operator maximum occurs on the shoulder at time .974918, radius coordinate 1.51626, angle 4.98167. Relative component peaks are at most .80203, .51465 and .77180 ppm. The weighted support minimum exceeds .1320. At times one half and one the first two sections give the same operator errors to the displayed precision, .69935 and .76795 ppm. Consequently further time interpolation with those sections frozen cannot establish convergence to zero. The smaller degree leaves more room for an independent continuous enclosure and is the input selected for that test. Its finite piecewise spatial representation will have its own exactly specified initial form.

| Section | Operator ppm, cosine grid | Operator ppm, uniform grid | Initial diameter | First and last half-chord | Largest curvature |
|---|---|---|---|---|---|
| 0 | 0.80218 | 0.80218 | 3.3051540 | 1.37513239, 0.71013241 | 3.011438 |
| 1 | 0.78789 | 0.78719 | 3.3051540 | 1.37513239, 0.71013241 | 3.011438 |
| 2 | 3.48733 | 3.48402 | 3.3054622 | 1.37513238, 0.71013242 | 3.004948 |

Uncommitted output archives in table order. Each line gives the Actions artifact, accepted updates and ZIP SHA256.

- 16542516638  12  01ca850c9becbb2404e0fb1a60b9b78c6aab1ad6863d1c5bc3e9271225ea57cd
- 16542517480  14  6bcf99a76c83f7846680bcc3a15df0562304ac1b2895b68989aeec91c06d63bd
- 16542417238  10  6dfad165470d44e65ef71502b461887a517f5717241340d66c3fb388a70bc75b
