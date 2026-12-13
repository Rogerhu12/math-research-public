# R3162. Whole-movie price below 25.81 ppb with fourteen accurate positions

**Proved for the fixed R2698 sphere.** Take the last R3082 motion, including R3153 at $3/4$ and the whole R3126 terminal arc with both corrected endpoints. The R3106 change of material labels below gives relative spectral error **below $25.81$ ppb throughout**. It needs no dilation. The motion is continuous into spatial $C^2$, has the very same images as the corresponding unscaled motion, reach $>.3307>.1D'_0$ everywhere and the R3082 displacement bounds. All fourteen prescribed positive maps and the R3153 and R3085 accurate neighborhoods are retained. The R3126 interval still costs below $.409$ ppb. Together with the first two levels of R3082, including R3153, this improves the last full-time drop to more than $6.02$ ppb. Convergence between the accurate times is open.

## Field and verification data

Take the stored W of R2698 and the accompanying Z from part zero of [run 49056658841](https://github.com/Rogerhu12/math-research-public/commit/9d487571c2c0816873b7d90d901677a27fa43bb3), artifact 16653851597, state SHA-256
`7dc6cca9838df0fa088d68c79e4ab5066132ce0afc0f8885c8565b25f2ec579b`.
Use Z times $10^{-9}$ in world units, the ordinary $(46,33,27)$ initial spline rules at grading $.76$, on both sides of every mirror. The two larger experimental spaces in that run failed in the normal equations and are not used.

[Run 49063726600 source](https://github.com/Rogerhu12/math-research-public/commit/ac6397b127d13f0899391b489492aadfc857daa3), parts 0–1. Report SHA-256

```
6f5307a5e5b238c40cb1e15fb539aebdffd40a27a509d5927728aaae592dbfaa
59f6bca7fda23c7858d049367ccb07ab08656a827134d34f281c5aeedaac1c8e
```

Use the nodal columns in all rows, including the 207 shoulder rows flagged by the preliminary extension. Put $U=dA_1=(X,Y)$, $H=d^2A_1$, $J=10^9 dZ$, $C=10^9(W+Z)$, $G=U^TU$, $D=\det G$, $n=(X\times Y)/\sqrt D$. Here W and Z in formulas are physical. Scale both differentials as in R2710 on the disk and the Hessian quadratically. With the retained dyadic arrays the matrix for the directional price of R3086 is
$$
 B=U^TJ+J^TU+2(C\cdot n)(n\cdot H).
$$
The test is relative to $G$. All reports use the R2710 radial partitions including the added field knots. Use the full reflected grids of $2N,4M$ points in radial cosine angle and longitude. Each row has $N\ge416,M\ge464$ and the maximum angular degree of any input component is 53. The extrema below are rounded out, before arithmetic allowances.

Chart | Cells | Least Gram eigenvalue above | $D$ above | $D$ below | Relative price below | $\lVert P_n C\rVert$ below | $10^9 K$ below
---|---:|---:|---:|---:|---:|---:|---:
Shoulder | 460 | .05299 | .04322 | .419 | 5.600 | 1.481 | 5.390
Disk | 326 | .732 | .688 | 8.895 | .382 | .274 | .131

**Arithmetic.** The verified coefficient masses in Frobenius norm are below $25,150,755000,47050$ for $U,H,J,C$. Include $10^{-8}$ in the last bound for first forming C by addition. The R2710 exports, trig tables and cosine abscissae cost below $2^{-52}$ relative for normal coefficient exports plus $2^{-130}$ absolute, and below $2^{-52}$ absolute for the tables and abscissae.
The power recursion and the two contractions of lengths 25 and 184 cost in total less than $5\cdot10^{-14}$ times the masses by the ordinary dot-product bound, including these input costs. In particular the errors in the four arrays are below
$$
 1.3\cdot10^{-12},\quad 8\cdot10^{-12},\quad
 4\cdot10^{-8},\quad 3\cdot10^{-9}.
$$
For the normal this gives $8\cdot10^{-12}$ by projection using the singular bound, including the cross product and normalization. In the numerator the errors are bounded by
$$
 2\left(755001\cdot1.3\cdot10^{-12}+25\cdot4\cdot10^{-8}
 +151\cdot3\cdot10^{-9}+47051\cdot8\cdot10^{-12}
 +2\cdot151\cdot47051\cdot8\cdot10^{-12}\right)+10^{-5}<.00026 .
$$
The last term covers the remaining three-term dot products and additions. $G$ costs less than $10^{-10}$. The triangular orthonormalization uses $e/E,(f-F e/E)/\sqrt D,(Eg-F(2f-F e/E))/D$ for upper triangle entries $e,f,g$ of $B$ and $E,F,G_{22}$ of the Gram. Here $E\ge.052$, $D>.043$, $\operatorname{tr}G<10$ at nodes. Even the displayed computed prices imply absolute entries of the evaluated numerator below 100 by reversing the triangular substitution (the rounded transformed entries are below 6 and the substitution has relative operand errors below $10^{-13}$ before cancellation). Its scalar arithmetic and the two-by-two eigenvalue formula cost less than $.001$ in price. Thus take **5.65 and .43** as upper bounds for the exact polynomial arrays at the nodes. Increase each of the last two columns by $.01$. Away from nodes the same array budgets cover return from binary arrays to true jets, including R2710 tails below $10^{-18}$ per mode. We reserve $.02$ in price for this return.

## Angular norming at any of the sampled radii

We use this elementary version of the strong Bernstein test. Suppose $|P|\le m A$, $0\le A\le b$ at the grid nodes. If the absolute norm extension factor for both degrees is $1+\theta$, apply it to $P/m\pm(A-b)$. At every point
$$
 |P|\le m(A+\theta b). \tag{3}
$$
The same holds with an auxiliary nonnegative polynomial multiplier on both $P,A$, using the increased degrees. This also works for each fixed vector in a matrix test.

On the shoulder fix a sampled radius. Choose the R2654 degree-16 matrix $V$ of the B initial metric at that radius, using any one of its finer cells there. We only need its existence and the proved bound $.04224$ for its whole-cell Gram defect. By R3058 the differential of W is below $1.01\cdot10^{-7}$ in initial units, so including the array allowance
$$
 .957 I<V^T G V<1.043 I.
$$
For any unit vector $v$ take
$$
 P=(\det V)^2 v^T V^T (D B) Vv,\qquad
 A=\det(V^T G V)\, v^T V^T G Vv .
$$
The factor $D$ clears both normal denominators. Thus the degrees are at most $6\cdot53+6\cdot16=414$, even after the extra matrix and determinant. The nodal relative bound includes all these directions, even though $V$ varies with angle. The ratio of the upper and lower bounds for $A$ is below $(1.043/.957)^3<1.30$. By (3), $\theta=\sec(414\pi/(4M))-1<.310$ costs a factor below **1.404**. Invertibility gives every original direction at every longitude. There is no need to continue this chosen matrix to any other radius.

## A localized radial multiplier

On each shoulder cell fix the longitude and use any one nonzero constant direction $v$ in original coordinates. Take $A=D v^T G v$, $P=v^T (D B)v$. In radial cosine angle $x$ these have degrees at most **144 and 125** respectively. In the second count $C,J$ have radial degree at most five, so at most five of the six factors require degree 24.

For circular distance $\delta$ to a target angle $x_*$,
$$
 A(x)/A(x_*)\le(1+.39\min(\delta,2)+10^{-5})^6. \tag{4}
$$
Indeed the R2710 table for the B initial surface on its 416 shoulder cells has four radial subdivisions throughout and radial reserve below $.001232$. Its formula gives
$$
 (1/2)^2\,2(3.02378)B_1^2/8<.001232,
 \qquad B_1<.081.
$$
The 460 cells subdivide those cells. The change of the original local radial coordinate is at most $\min(\delta,2)$, by the cosine Lipschitz bound. Divide by the R2710 stretch lower bound $.20995$ at the target. Return to the actual two initial maps and back to the retained jets using the same array and W estimates as above. This gives the indicated factor before exponentiation for each directional length. Two Gram eigenvalue factors in the determinant and one more squared length prove (4).

Multiply by
$$
 L(\delta)=\left(\frac{\sin(15\delta/2)}{15\sin(\delta/2)}\right)^4 ,
$$
a nonnegative polynomial of degree 28 with value one at zero. For $\delta\le2\pi/15$ its upper bound is $\exp(-224\delta^2/6)$, by integrating the power series of $1/y-\cot y$ or using the sine product with each squared argument scaled by $15^2$. Thus $LA/A(x_*)<1.04$ by maximizing $2.34\delta-224\delta^2/6+.00006$.
 For larger $\delta$ use $L\le(15\sin(\pi/15))^{-4}$ and (4).

To use degree 125 for both polynomials, truncate $A$ only, taking $|v|=1$. Its power coefficient mass is at most $100\cdot25^6$ by direct expansion. The cosine tail above 125 for a power through 144 has mass at most $2\exp(-126^2/288)$ by the binomial expansion and $\cosh t\le\exp(t^2/2)$. The resulting error is below $10^{-12}$. The target denominator exceeds $.228^6$ by R3074. In (3) add $10^{-12}$ to the truncated $A$ before localization, so the nodal inequality is preserved. The enlarged degree is now 153, with $\sec(153\pi/(2N))-1<.196$. Dividing at the target costs a factor below **1.206**, including the truncation. Thus the true shoulder price is below
$$
 5.65\cdot1.404\cdot1.206+.02<9.60 .
$$

## Disk and remaining inputs of the transport

On the disk use the reported constant diagonal basis change per cell, second column scaled by the square root of the first nodal ratio $G_{11}/G_{22}$. For $D G$ in this basis the ratio of largest to smallest nodal eigenvalues on each cell is below 3.34 by the reported column, including rounding (nodal minimum above $.394$). Use (3) directly in both variables with degrees $144,318$ and product factor
$$
 \sec(144\pi/(2N))\sec(318\pi/(4M))<1.362 .
$$
Extend each scalar denominator after subtracting the midpoint of the two spectral bounds. Its minimum stays above $1-.362(3.34-1)/2>.57$ times the nodal lower bound. This gives price below $.43(1+.362\cdot3.34/.57)+.02<1.4$.

For the R3106 projected field and skew tests, multiply each squared quantity by $D$ as there. The numerator degrees also fit $144,318$. Use the ordinary product factor 1.362 with the displayed nodal upper bounds on $D$, then divide by $.228^4$ on the shoulder and $.79^4$ on the disk by R3074 and the R2159, R2798 disk stretches with the radial scaling. Thus the tangential part of $C$ is below 30 and $10^9K<100$ including arithmetic and array return. The absolute masses for $C,J$ already imply the remaining hypotheses of the sharper R3106 test.

Use that construction with $l=-9.60,u=9.60$ and the actual transport fraction at each time, hence with dilation identically one. On the R3153 supports its pretransport bound is $16.201$ ppb and the fraction stays one throughout the accurate neighborhood. The same bound off the accurate arc holds on the original supports by R3082 and R3086. The total is below $16.204+9.60$ ppb. On the accurate arc and at every prescribed map the labels remain unchanged. At $.972$ the map agrees with the start of R3126 so the latter path needs no modification. Since the pretransport images are retained, use the unscaled tube and endpoint bounds of R3082 and R3153. This proves the assertions.
