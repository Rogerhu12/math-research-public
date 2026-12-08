# Matching complete polar graphs before projecting the weak equation

At the R596 Cauchy-matched meridian use the compact R594 cutoff, original parameter columns and the two R592 optical labels. Launch the trial from the south with its **complete** physical polar conormal and the test from the north with its **complete adjoint** polar conormal. Extend their arriving heights by the respective whole opposite Dirichlet solutions. On the high subspace below the physical weak pairing of these fields, in the R518 double-halfweighted normalization, is invertible with inverse norm **less than 2.138781**. Its finite angular complement contains at most **47,763 nonnegative magnitudes**, including the constant and all 34,816 below the first cutoff. The index count alone does not solve the finite Schur system or the added phase and metric rows. R606 applies at this field; R608 applies at R607.

For a smooth finite incoming trace, the trial solves the negative-band Jacobi equation and both positive Dirichlet problems. Its conormal is continuous at the launching turn. Green's identity on the three pieces therefore reduces its global material weak pairing to the arriving flux jump evaluated against the northern test height. The northern test satisfies the adjoint graph there. This is exactly the Wronskian of the two negative-band waves. It counts the two polar boundary operators in full; imposing a truncated conormal at either launching end would give a different pairing. Use the maximal diagonal graph domain and the angular trace norm of R594.

Write \(D_j=\max(1,|j|)\), \(P\) for the exterior angular mask and \(M=M_0+\Delta M\) for the full two-component connection. The incoming canonical columns are \((I,I+E_S)D^{1/2}P\) and \((I,I+E_N^*)D^{1/2}P\), with the signs of the R518 Wronskian. There is no \(P\) between \(I+E\) and the physical wave. The comparison-polar line has length \(\sqrt2\); the two matching normalizations and row multiplier have product \(1/\sqrt3\). Thus each linear cap term involving \(\Delta M\) has coefficient at most \(\sqrt{2/3}<.817\). The free single-cap terms still have the R594 coefficients 1.155 and .578 on the exceptional square, since \(M_0\) is diagonal in angular frequency. For the double-cap term use 3 for the free coefficient and 1 for the wave coefficient, increasing the respective actual bounds. The factor 1.007 on each same-cut or two-cut R593 cap price is the compact-cutoff correction, including the true endpoint graph and northern adjoint. The [two-way frequency-gap bound](2026-12-08-e68bc6c3-R596-optical-cap-frequency-gap.md) with weights \(1+|j|\) majorizes the same bound with \(D\).

### Reference inputs through the constant mode

Set \(q=\mu^2+5/36,\ \mu=|j\alpha|,\ \omega=3/|\alpha|,\ a=1/6,\ b=5/6\). At the midpoint use the two rows \(E,E_X/\sqrt q\), with \(E=(f_a,r_*f_b)/\sqrt{(2/3)\omega r_*}\) as in the [complete reference basis](2026-12-07-e68bc6c3-R515-complete-optical-cosecant-reference.md). For \(j=0,1,2,3\) their squared Frobenius norm times \(D_j\) is less than 4.300985, 1.339303, 1.480876 and 1.512651. Use both exact midpoint gamma formulas and upper-bound each trigonometric factor by one. The checker evaluates each gamma at \(x+10\) by Stirling with first omitted correction bounded between \(-1/(360(x+10)^3)\) and zero after the \(1/(12(x+10))\) term, then uses the exact ten recurrences. In particular it uses the actual zero-frequency reference solutions. For \(\mu\ge2\) both midpoint terms of each column have the common coefficient used for the R515 Sonin bound, so the squared Frobenius norm times \(D_j\) is at most \(B(\mu)/3\). Define \(C(k)=2.1,1.8,.9\) for \(k<4,\ 4\le k<1024,\ k\ge1024\), respectively.

For two angular ranges beginning at magnitudes \(a,b\) use
\[
 V(a,b)=2C(a)C(b)\{3200+1.5 R(a,b)\}.
\]
The factor 3200 majorizes the first midpoint insertion \(1.21582^2(2107)\). The retained-edge checker defines \(R\) as the full ordered midpoint bound times \((2/3)1.000003\), so \(1.5R\) suffices in midpoint coordinates. The extra factor 2 also covers a reference orientation change of norm at most \(\sqrt3\). The retained-edge estimate uses the full retarded Green between its two outside insertions; at a zero cutoff its leakage majorants default to the unrestricted mass. On ranges with one lower endpoint \(a\ge2^{20}\) and the other upper endpoint \(b'\le a/8\) use instead \(10^{-10}\). Indeed the [complete two-ended contour](2026-12-08-e68bc6c3-R596-opposite-cap-wave-coupling.md) gives an exponent \(123-.0014683 a+.004085 b'\) with the explicit cubic prefactors and geometric sums. At \(a=2^{20}\) the log bound is already below \(-780\), and the upper envelope at \(b'=a/8\) decreases thereafter. The free transfer is zero on these disjoint ranges.

### Both cap errors with unrestricted internal frequencies

For each exterior threshold \(J_i\) partition the **entire** intermediate circle into shells \(B=[k,k')\) of absolute magnitudes, including zero. If \(J_i<131072\) the breakpoints are \(0,1,8,32,128,512,1024,2048,4096,8192,12288,14336,15360,15872,16128,16256,16384\). Otherwise use \(0,J_i/2\). On each finite shell price \(e_{iB}^S,e_{iB}^N\) separately by the true cap frequency gap from \(J_i\) to \(k'-1\). On the last infinite shell use the certified whole cap sum at \(k\) for either end. Both bounds are for the twice-weighted cap, and remain valid under arbitrary additional projections at its outer end. Write \(d_B=\max(1,k)\).

For row \(i\), column \(j\), the two linear products cost
\[
 .817\sum_B [V(i,B)e^S_{jB}/d_B+V(B,j)e^N_{iB}/d_B] .
\]
Here the exterior ranges are the full tails beginning at the indicated thresholds. If a shell straddles the remote cutoff \(J_i/8\) for an exterior \(J_i\ge2^{20}\), split it there, keeping the same cap bound on both pieces and charging the new denominator on the upper piece. For the free and perturbed double products together pay
\[
 \sum_{B,C}e^N_{iB}e^S_{jC}
 \left(\frac{3\,1_{B\cap C\ne\varnothing}}{\max(d_B,d_C)}
       +\frac{V(B,C)}{d_Bd_C}\right).
\]
These are the actual products with one free inverse weight for each wave insertion. For the free term the middle Fourier multiplier commutes with the two shell projections and their intersection starts at \(\max(k_B,k_C)\). In particular the estimate includes two complementary conormals that return through a constant intermediate wave.

Use these costs **in place of** the cap product sums in the [R594 comparison](../results/R594-the-infinite-matching-compression-at-the-forty-seven-mode-rotation-root.md). Its free single-cap estimate, two-ended repeated wave, signed first insertion, fractional column sum, separation of the exceptional Fourier head, and exact quadratic-irrational sieve are otherwise the same. The ordinary groups have the following successive thresholds for \(d(j)\); the last ordinary group continues to infinity and the complementary exceptional frequencies are admitted from \(2^{42}\).

| Lower cuts in one ordinary group | Corresponding thresholds |
|---|---|
| 34816, 35840, 36864, 38912, 40960, 45056, 65536 | 8000, 4600, 2600, 1700, 1200, 1000, 1079 |
| 131072, 262144, 524288 | 777, 777, 777 |
| \(2^{20},2^{21}\) | 1552, 800 |
| \(2^{23},2^{26},2^{29}\) | 88, 60, 60 |

The directed ordinary pivots exceed .18762620, .52216880, .64469574 and .70067990. The eventual exceptional square before coupling costs below .013808063 in addition to its signed first remainder. The full exceptional margin exceeds .48202643. The weighted reconstruction gives the stated inverse bound. The exact finite sieve adds 12,947 magnitudes to the initial 34,816. [Directed computation](2026-12-08-e68bc6c3-R596-physical-two-cap-high.mjs)
