# R2710. Signed polar curvature and the actual tube of the fixed B initial sphere

**The actual B initial sphere has the required tube.** The two absolute principal curvatures on the whole fixed B initial surface of R2530 are strictly below $3.0238$. This includes both ends of the shoulder, the disk seam and the pole. Combining this with R2694 gives
$$
 \operatorname{reach}(X_0)\ge\min\{.3308,1/3.0238\}>.1D_0.
$$
This result checks the initial member of each of the proposed B motions. The proof uses no smallness hypothesis on the residual of the positive-time solve. To extend it through time one still needs control of the actual moving curvatures.

**Keeping the signed disk cancellation.** At each point write $U$ for the two Cartesian tangent columns and $H$ for the three flat Hessian entries in the same frame. For the disk use the polar orthonormal frame of the flat material disk. The test is positivity of both forms
$$
 3.02378\,U^TU\ \pm\ n\cdot H,\qquad n=\frac{U_1\times U_2}{|U_1\times U_2|}.
$$
Multiplying $U$ by any positive scalar and $H$ by its square gives the same test. For a mode $f(r)$ of order $m$ on a disk cell centered at $c>0$, use the scalar $r/c$. If $s=1$ for a sine mode and $-1$ for a cosine mode, the five radial coefficient functions are now
$$
 rf'/c,\quad sm f/c,\quad r^2 f''/c^2,\quad sm(rf'-f)/c^2,\quad (rf'-m^2 f)/c^2 .
$$
The angular factors for the second and fourth switch parity. At the first cell take scalar one and perform the divisions by $r,r^2$ in the power basis using the exact pole equations. For example the last coefficient for term $r^l$ of the position has multiplier $l-m^2$ and loses two powers. This combines the signed terms *before* bounding them, including the potentially expensive angular Hessian of R2610. On the shoulder use ordinary chart derivatives. The connection terms introduced by these choices are tangent and disappear against $n$.

Use exactly the R2594 chart expansion with only the initial data. Include every knot of the three B initial fields and R2151. On positive disk cells bisect uniformly until the subcell width is at most one eighth of its left radius. Write $z$ for the local power variable, ranging from $-1$ to $1$ or from 0 to 1 at the pole. Compute the signed coefficients with 640-bit balls through the local powers of the spectral terms. Retain powers 0 through 24 with the per-component per-mode absolute tail checked below $10^{-18}$ for each derivative. The following bounds use the truncated array with coefficients exported to binary64.

**Remainder for the curvature itself.** For either variable $z,q$ obtain $B_j,C_j$, $j=0,1,2$, by summing absolute coefficients separately in each component after multiplying by the descending power factorial or by $m^j$, respectively. Take the Frobenius aggregation of tangent components for $B_j$ and of the Hessian components counting the mixed entry twice for $C_j$. At the test nodes find the smallest tangent singular value. Subtract $10^{-7}$ and then half a mesh width times $B_1$ for each variable. The result $b$ is a valid global lower bound on the cell for the truncated jets, by taking a nearest node. In particular each successful test requires $b>.1$.

For the actual normal of this polynomial tangent array, differentiation of $U^T n=0$ and $|n|^2=1$ gives
$$
 |n'|\le B_1/b,\qquad
 |n''|\le B_2/b+3(B_1/b)^2 .
$$
Indeed the second tangent projection costs at most $(B_2+2B_1|n'|)/b$ and the normal projection costs $|n'|^2$. Thus either curvature form has second derivative norm bounded by
$$
 J=2(3.02378)(B_0 B_2+B_1^2)+C_2+
 2 B_1 C_1/b+(B_2/b+3B_1^2/b^2)C_0 .
$$
Apply ordinary linear interpolation first in one variable, then the other. For each fixed unit projection the two contributions add because both interpolation weights are positive. Subtract $\sum \Delta^2 J/8$ times $1.000001$ and another $2\cdot10^{-6}$ from the smaller nodal eigenvalue. Start at four radial subdivisions and 128 per quadrant, doubling the more expensive direction until this is positive. The tests are invariant under reflection across the material mirrors.

**Arithmetic reserves.** Each exported coefficient has verified error $2^{-52}|x|+2^{-130}$. Each trigonometric table entry has absolute error below $2^{-52}$ by direct ball comparison. The code enlarges positive coefficient sums by a relative $10^{-10}$ and an absolute $10^{-10}$, covering roundoff in fewer than 5,000 terms per component, multipliers at most $183^2$ and the final Euclidean aggregation. The checks give $B_0<25,C_0<150$ before the node test. The powers use exact dyadic nodes. Applying $3l\,2^{-53}$ absolute-product factors at lengths 25 and 184 and allowing the table errors, the Frobenius tangent and Hessian errors are below $3\cdot10^{-12}$ and $2\cdot10^{-11}$ respectively. In particular the direct singular value test from the Gram, whose computed trace is below 50 and smaller eigenvalue above .03, costs less than $10^{-7}$ in singular value. For the normal, the cross product has norm above .01, and changes by less than $5\cdot10^{-11}$ from the tangent error including short arithmetic. A sharper denominator follows from the same Gram test, above .029. Normalization thus costs less than $4\cdot10^{-9}$ in the unit vector. Its product with the Hessian costs less than $6\cdot10^{-7}$. The remaining dot products and two-by-two eigenvalue formula cost less than $10^{-8}$ including the change in the Gram. For extension back to the true field, the sum over at most 184 mode tails and the coefficient exports is below $10^{-12}$ in each array norm. The same normal perturbation estimate now uses the whole-cell singular bound $.1$. All these errors fit the subtracted $2\cdot10^{-6}$. The small relative multiplier on the interpolation reserve covers the evaluation of its positive terms and the rounding in the strictly positive lower singular bound.

**Outcome.** On the 416 shoulder cells and 295 disk cells the final remaining margins exceed $3.2\cdot10^{-6}$ and $.00604$ respectively, after all deductions.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/3649719f4c36803f1ef34fab110687f62166576b/.github/workflows/larger-6b811939-true-curvature-on-the-entire-sphere-from-signed-regular-material-jets.yml) · [Public run 48968642815](https://github.com/Rogerhu12/math-research-public/actions/runs/48968642815), parts 0 and 1. The rows contain part, time, side, cell and open counts, minima and maxima of the columns, unresolved sample, and SHA-256 of the full coupled-report.json. Column order is original interval, subindex, endpoints, subdivision counts, $b$, sampled smaller eigenvalue, radial and angular reserves, remaining margin and witness coordinates.

```
0 0.0 0 416 0 [0.0, 0.0, 0.0, 0.003818461814002536, 4.0, 128.0, 0.20995580135625833, 0.0014945020726742086, 1.6790231448473085e-07, 0.0004924364195423473, 3.2121027500611623e-06, -1.0, 0.1718058482431918] [415.0, 0.0, 3.196181538185998, 3.2, 4.0, 1024.0, 0.4157904934801694, 0.33543981807269896, 0.001231519772367149, 0.07343365532599988, 0.28707537939249705, 1.0, 1.5707963267948966] [] 6fe94f09eb105b1fe4410fd8f78e3ab9e9baa3e6073d243a897156273ee5fcd3
1 0.0 1 295 0 [0.0, 0.0, 0.0, 0.002220317471505547, 4.0, 128.0, 0.8145673084822109, 0.09770422335992412, 4.752879474940621e-07, 0.0016948564365299407, 0.006046541619466774, -1.0, 0.0] [263.0, 15.0, 1.1817346083386138, 1.1839549258101194, 8.0, 512.0, 1.0012281283383708, 2.2314551293517852, 0.06651487317536141, 0.35007754367311683, 2.2296549404838943, 1.0, 1.5707963267948966] [] 5b35d2fff629ffb2df51dcd37259bed70eb7412840837a5f541ab2db4491a4c6
```
