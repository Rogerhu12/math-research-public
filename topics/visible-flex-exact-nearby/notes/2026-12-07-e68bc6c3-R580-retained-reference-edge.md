# One retained reference edge and the full interior Green operator at R580

Use the [actual wave and polar normalization](../results/R584-an-effective-mixed-frequency-inverse-at-the-twenty-five-mode-rotation-root.md) of the P24 meridian. Let \(V_t=B_t^*M_tB_t\), \(S_0=\mathcal J\lambda^{-1}\) as in the [complete Sonin factorization](../results/R564-all-repeated-wave-interactions-between-the-two-actual-turning-circles.md), and let \(X=1.21582^2(1918)\). Write \(Y_S=1.21582(1599),Y_N=1.21582(4636)\), \(Y=Y_S+Y_N\) and \(I=Y_S^2/2+.329Y_SY_N+.052Y_N^2\). All integrals are ordered in true material time. The same outer projections apply in either order.

| Lower angular magnitude on both ends | Full R518 interaction of orders two and above |
|---:|---:|
| 16384 | 3067.933 |
| 18432 | 1757.373 |
| 24576 | 641.658 |
| 32768 | 292.441 |
| 49152 | 118.908 |
| 65536 | 69.111 |
| 131072 | 23.050 |
| 262144 | 9.256 |
| 524288 | 4.123 |

**The two-component reference edge.** On the [interpolated contour](2026-12-07-e68bc6c3-R580-reflected-feet.md) set \(\rho=.00362,\ C_x=1.705\,10^{11}, C_e=8.522\,10^{18}\). The two foot ordinates have sum twice the optical space ordinate. On the exterior they have minimum ratio .636 and maximum ratio 1.364; in the two end layers these bounds are .94 and 1.06. Thus for an incident magnitude at least \(a\) the integrated price of \(P_{<K} V_t P_a\), where \(P_a=P_{|j|\ge a}\), is at most
\[
 E(a,K)=\min\{X,\ 32[C_x e^{-\rho(.636a-1.364K)}+C_e e^{-\rho(.94a-1.06K)}]\}.
\]
Use this formula only when both exponent differences are positive. The original one-sided estimate already sums signs and inputs and bounds the contour norm of the weighted material multiplier. Inserting the second normalized reference row costs at most 8.70 before summing components. The low-output geometric sum with growth ratio 1.364 or 1.06 is bounded by the previous prefactor with ratio one after its cutoff exponential has been extracted. The factor 32 covers the second row and its two components. Since \(z<1\), the earlier \(dt/\sqrt z\) bound covers this unweighted edge. The zero mode uses the same normalized midpoint reference. These estimates are made separately on each material slice before integration.

Take any increasing list of positive integers \(K_i\). Write \(r_0=1,\ r_i=1/(3K_i)\). The exact \(|S_0|\) is bounded on individual angular orders by
\[
 r_j{\bf1}+\sum_{i\le j}(r_{i-1}-r_i)P_{<K_i}.
\]
The skew unitary and the residual diagonal contraction have norm at most one. With \(e_j=\sum_{i\le j}(r_{i-1}-r_i)E(a,K_i)\), this gives integrated outer-edge norm \(h_j=r_jX+e_j\), including every mode below the first threshold. On the two-insertion term the part \(r_j\) has the ordered triangle of the identical unweighted majorant \(\|V_t\|\). Its cost is at most \(r_j X^2/2+Xe_j\).

**Tail with one unrestricted end.** Let \(b\) be the cutoff at the opposite exterior end. For increasing graph cutoffs \(k_i=\lfloor.636b\rfloor-m_i>0\), let \(e_i\) be the [one-sided graph leakage](2026-12-07-e68bc6c3-R580-reflected-feet.md), namely the smaller of \(Y\) and \(C_x e^{-\rho m_i}+C_e e^{-\rho(m_i+.304b)}\). Let \(g(k)\) be the strong/weak graph estimate of the [two-material-primitives proof](2026-12-07-e68bc6c3-R580-two-material-primitives.md), with the earlier projected estimate also available. Define
\[
 L_i=\min\{130 Y e_i,\ \min_{p<i}(L_p+g(k_p)Ye_i)\},\qquad
 Z(b)=\min_i\{L_i+g(k_i)I\}.
\]
The first choice for \(L_i\) uses the unrestricted physical Green operator on all low outputs. The other choices keep the shell \(k_p\le |j|<k_i\). Its incident cost is bounded by \(e_i\), while the Green price there is \(g(k_p)\), with the two physical \(z^{-1/2}\) factors included by the integrated sources. On the complementary high projection, retain both true ordered same-side time triangles and the mixed-side factor .329. This gives \(g(k_i)I\). There is no restriction on the source graph at the other end of this Green pairing, or on intermediate frequencies. All bounds hold on every tail interval following an arbitrary first material time by restricting the same nonnegative majorants.

**Every higher order.** In the ordered series remove its first free edge \(S_0 V_t P_a\). The remaining terms of order at least two in the interval after \(t\) equal the exact two outside insertions with the full retarded kernel between them, as in the original resolvent identity. Their exterior two-component Sonin input is now arbitrary; only the opposite end carries the cutoff \(b\). The preceding \(Z(b)\) therefore gives a uniform bound on the remaining operator, independently of \(t\). Integration of the removed edge gives \(h_j Z(b)\). Reverse source and test using the reversed ordered identity for the other orientation. In the R518 norm both estimates have the factor \((2/3)1.000003\). Take the smaller admissible value across the edge cutoffs, the two orientations and the older estimates. This argument needs no convergent expansion in the unweighted mass \(X\) since it leaves the remainder in its exact retarded form. The [Q160 checker](2026-12-07-e68bc6c3-R580-six-matching-bands.mjs) accepts <code>--free-edge</code>. The new bounds concern propagation on the actual P24 field; the finite Schur problem still includes its two polar graphs and both directional couplings.
