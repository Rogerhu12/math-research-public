# The signed compact angular source for the original two material waves

For the same corrected low response in the six-step two-wave estimate, the unheld material \(H^1\) norm is less than \(2.521410\,10^{-10}\). Including the original held pulse gives \(2.575546\,10^{-10}\). The first two complete scalar observations are less than \(4.148066\,10^{-17}\) and \(3.999612\,10^{-17}\). The input is the original pure-scalar-driven bordered problem, with the same two physical parameter columns, both gauges and the phase calibration. The claim concerns this source throughout its original allowed control set. A uniform inverse on a nonlinear ball requires further estimates.

## The signed fields

For the original nodal and five internal columns of waves 1 and 3, use the physical cosine norm \(m_0=1,\ m_{j>0}=1/2\), with angular frequencies \(3j\), \(0\leq j\leq354\). In each material cell of width \(h\), write \(s=2(\tau-L)/h-1\). The two end values contribute \((x_L+x_R)P_0/2+(x_R-x_L)P_1/2\). Internal column \(b_k,\ k=2,\ldots,6\), contributes \(b_k(P_k-P_{k-2})/(2k-1)\), with radial derivative \(2b_kP_{k-1}/h\). These formulas use the literal original nodal polynomials, including every one of their five internal coordinates.

Combine the two polynomials with signed coefficients \(u\) before pricing each of their radial-derivative, angular-derivative and value norms. In Legendre coefficients the mass is \(h m_j/(2k+1)\). Full-precision squared Gram centers are retained as diagnostics. The eight certified local norms include separate pre-cancellation floating-point allowances. They add \(2\,10^{-12}\sqrt h\) times the sum of the two absolute input scales with coefficients \(|u_i|\); the scales use the angular \(\ell^2(m_j)\) norms of the sums of the seven absolute material coefficients, multiplied by \(2/h,3j,1\) for the respective slots. Each norm is enlarged by \(1.000004\) and \(10^{-85}\). The implementation checks at least 63 significand fraction bits on extended-precision operations. This preserves the original signed fields throughout all 4,119 material cells.

## Compact projected coefficient

On the original twenty cells numbered 3141 through 3160, the scalar product with the angular derivative of the retained test only samples the \(P_6\) time projection. For the same frozen angular coefficient \(A_b=a_0+2\sum_{l\ge1}a_l\cos(3l\theta)\), its multiplier on the mass-normalized positive sine modes is \(a_{|j-k|}-a_{j+k}\). The angular derivative of the physical mean is zero. The arrays contain every coefficient of the center and retain the original uniform error on the whole angular multiplier.

On every one of the 943 original subintervals integrate the product of its fitted pulse derivative, the material Legendre test and the signed Legendre coefficients of the two waves. The time degree is at most 15 for the cubic pulse fit. The original 12-point rule is exact at this degree. For the resulting signed moments \(\ell_{kj}\), the projected norm is \((\sum_{kj}(2k+1)|\ell_{kj}|^2/h)^{1/2}\). The multiplier-radius error acts on the full true signed angular-derivative norm. The fitted pulse error adds \(2\,10^{-6}\|A_b\|_{\rm Wiener}\|\partial_\theta q_u\|\). The native arithmetic allowance adds \(5\,10^{-7}\|A_b\|_{\rm Wiener}\) times the two absolute pre-cancellation angular scales including \(\sqrt h\). These payments use the original complete coefficient-radius field, including its angular tail. The original pulse derivative has modulus at most one by its disjoint monotone ramps. The conversion is applied only after verifying the material coordinates \(|L|\le7,\ h\ge0.0004\). The 354-term binary64 row multiplication has absolute componentwise error bounded by the \(\gamma_{354}\) product with \(\gamma_{354}<4.0\,10^{-14}\); the original 943 panels partition the cells, hence their measure is counted once. The test/dual scaling involves \(\sum_{k=0}^6(2k+1)=49\). These allowances are applied before choosing any small signed value.

In the true four-slot and weak Gauss comparisons the eligible angular flux price is the minimum of the old complete cost and
\[
 m_e\|\partial_\tau q_u\|_e+(g_{{\rm reg},e}+g_{{\rm bank},e})\|\partial_\theta q_u\|_e+
 1.715475\,10^{-7}\|\Pi_{6,e}(d_1'' A_b\partial_\theta q_u)\|_e .
\]
Here \(g_{\rm reg}\) retains the denominator and Jacobian differences, the drift, the regular curvature and the single reference \(F_b\) fee. The four-slot coefficient and the ordinary/mixed \(K\) reference alternative each retain their original sign convention and outer fees. In particular both true polar terms, the continuous radial complement, the physical parameters and the calibrated pulse keep their original treatment. All original eight directions and five Bernstein sources enter the same correlated half-spaces. The sixth feasible set covers the full allowed interval. Source center roundoff is covered by the forty original rational comparisons, since these centers and their five half-widths are independent of the response energy in this readout.

## Complete observed prices

All 48 wave and step comparisons selected the weak Gauss potential. Here are directed upper bounds for the eight complete observations \(r[q_u]-\Delta(q_u,\Pi_6 z_h)\) on the last evaluation. Its input was \(2.52222668999999992\,10^{-10}\).

| \(u\) | Complete bound | Selected mixing numerator over 32 | Largest body cell |
|---|---:|---:|---:|
| \((1,0)\) | \(4.148066\,10^{-17}\) | 17 | 3149 |
| \((0,1)\) | \(3.999612\,10^{-17}\) | 18 | 3148 |
| \((1,1)\) | \(5.816179\,10^{-17}\) | 18 | 3148 |
| \((1,-1)\) | \(6.470985\,10^{-17}\) | 17 | 3149 |
| \((2,1)\) | \(9.300859\,10^{-17}\) | 17 | 3148 |
| \((2,-1)\) | \(1.011662\,10^{-16}\) | 17 | 3149 |
| \((1,2)\) | \(9.093828\,10^{-17}\) | 18 | 3148 |
| \((1,-2)\) | \(9.933584\,10^{-17}\) | 17 | 3149 |

Each step evaluates all sixteen vertices of each of the six original feasible sets with exact rational arithmetic. Add \(1.870001\,10^{-14}\) to the largest of the six whole bounds to recover the complete unheld response, take the smaller of this bound and the certified input, then round upwards for use in the next step. The held field adds \(0.0036(1.503783\,10^{-9})\) once. Starting with \(3.134679\,10^{-10}\), the six outward upper bounds in units of \(10^{-10}\) were

| Step | Unheld | Held |
|---:|---:|---:|
| 1 | 2.680426 | 2.734562 |
| 2 | 2.566246 | 2.620382 |
| 3 | 2.534337 | 2.588473 |
| 4 | 2.524988 | 2.579124 |
| 5 | 2.522227 | 2.576363 |
| 6 | 2.521410 | 2.575546 |

A second exact-fraction read of the published history checked all 36 vertex-group counts, the six maxima, each upward input transition, the held addition and both final strict inequalities.

## Original inputs and execution

The immutable event is a29ed6a1ab20712fcbe00ade26e1035bc3e72c1a. Run 48503271000, job 149002653668, succeeded on its first attempt. Its actual pull was 2026-12-10 08:18:03.786243232 UTC at b6dff2db9faf78749cf72e2473066b3443358b53. The repository and topic README blobs were b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. The pinned reader, patch and workflow preserve the old evaluator in Git and apply the change to its temporary working copy only. The nodal grid and trace, all eight contiguous interior blocks and the compact profile have individually checked digests listed in the signed observation JSON. The outer restored data ZIP and the two original energy-weight archives are checked before use.

Artifact 16382680221 has 1,082,668 bytes and SHA-256 4632a0e8868d0dd366336bce43b21f72e62922bce70efa0dee617b2062d9f376. Its five members were independently read back.

| Member | Bytes | SHA-256 |
|---|---:|---|
| paired-wave-material-observations.npz | 1070431 | ac6685ca6729e4f903a3b60de868dd1452ed09814567aabd2ccd1ebd3b564803 |
| paired-wave-material-observations.json | 7281 | 8a407fcf5e849ec0ee62a601c358f2d2f712b21f96f5147f02c2bd434ab3c1db |
| full-price-history.json | 18414 | 9db315bff02943b7b59d35a9e6021a63af9d77d0f4520ab9335bd002e0d2cf59 |
| final-source.json | 21108 | e7f3e7e2ddc917aed5eebb13c7d00631764243d2a1f0f9e9f3dc55a24df27b97 |
| prices.joint.1.rules.jsonl | 248 | 91e971655b384cb3e838da375f14164ed007f6fed53a2f1aca5ffaccd5009386 |
