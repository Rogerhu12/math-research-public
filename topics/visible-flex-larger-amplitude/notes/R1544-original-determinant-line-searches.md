# The determinant on nine positive GQRZ speed lines

These are the second original numerical tests following [R1544](../results/R1544-whole-period-second-order-conditions-on-a-ruled-band-with-a-genuine-first-bend.md). They use the same stated twelvefold spherical indicatrix and the exact Fourier identity for the vertical period. This time the program roots the moment determinant itself along the positive speed line. Every original sector returned.

The [literal source](../scripts/20261210-gqrz-periodic/gqr_determinant.py) has 7311 bytes, Git b9054f95ff1093be88ce0480daef376beaadb8ff. It includes its complete geometry, Fourier differentiation, speed construction and matrix computation. Native run 48461970978 used Python 3.12, NumPy 2.2.6, SciPy 1.15.3, OPENBLAS_NUM_THREADS and OMP_NUM_THREADS both 4. TEST_MODE was first, second or third. GLOBAL_RETURN was the corresponding mode-return.json. The actual sparse pulls were 03:08:11Z, 03:08:12Z and 03:08:12Z at 3078fc2622a5b279cde1c653e9bc307121c6badd on 2026-12-10. All three governing README comparisons were empty.

On each line the offset and tangent come from the other linear period equation. The normalized line parameter covers $[-.975,.975]$ of the positivity half-chord at 81 cosine-spaced stations. Independent grids of 2048, 4096 and 8192 evaluated every bracket; candidate roots from the last grid were checked at 16384. Positive row and column scalings preserve determinant signs. At each numerical zero, the last right singular vector was unscaled before extracting $m$ and $\sigma$. The code also computes all quartic roots and the homogeneous-scaled residual at each stationary point. This is a floating-point diagnostic with finite bracketing.

| Modes | Job | Artifact | JSON bytes | SHA-256 |
|---|---|---|---:|---|
| 4–6 | 148864300311 | 16361499083 | 14498 | 0a456247c013ed01a80e941823cb18773d80a684415d0f8e5f9225072f5d2445 |
| 7–9 | 148864300808 | 16361437015 | 15941 | 7dce7ac35882e926e6492978f6e53c84db3d3dcb6ee86e554e03233167de174e |
| 10–12 | 148864300827 | 16361601835 | 11433 | 7b6ec16e4d84f06d3d61f26c9a00844db8fd4060629996eaba538790614de629 |

Each grid gave the same candidate counts $3,3,3,3,4,3,3,1,3$ for $n=4,\dots,12$, totaling 26. Eighteen returned negative $\sigma$. The remaining eight, indexed from zero within each mode, were $(4,1),(6,1),(7,1),(9,0),(9,1),(10,1),(12,0),(12,1)$.

For a genuine leaf band on the positive ruling side one needs $c>-\min_s\omega$. A profile with support there has $m>-\min_s\omega$. A band on the negative ruling side would instead need $m<-\max_s\omega$. On the eight positive-$\sigma$ candidates the numerical values of $m$ lay between those two thresholds. The smallest distances to the positive and negative feasible regions were $75.8132$ and $74.0914$. Across *all* 26 candidate quartics, the smallest tested stationary-point residual was $.1378090$ when normalized by the absolute-coefficient evaluation at that stationary point's modulus. An exact multiple root requires zero residual. The measured minima therefore supply no candidate for the two required repeated edges, even before the external closed surface and higher orders are considered.

These numbers describe the returned finite searches only. They neither certify every continuum determinant root nor exclude other true spherical inputs, overlapping supports or a different first field.
