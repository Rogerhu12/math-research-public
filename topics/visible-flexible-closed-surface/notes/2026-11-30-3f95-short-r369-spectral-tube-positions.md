# Spectral-tube projection on the actual R369 torus

The actual complete R369 annulus uses metric `a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275`, frozen reference `ea9ab70077db87f0fec4ad2b83ca194adde3abf8fd40f7ef3a0f34f7ca86c1bd`, and the 96-span starting position `8ec5e27e9e40e5d7459933f91324b238561410b75c52821f774e4183f71d8a76`, with coefficients `e1df6cff8acf9a581b14a879cac77349737686dca80017e92a283ef3e1d8c57b`. On 2026-11-30 all four identities were reproduced in the local executor from the original 5db6 R358 donor, binary 359d491c M12 prefix, and historical 66b397 and 41ece2 sources. A transient disk-full interruption occurred after the ninth genuine 96-span update. Resumption used its verified physical coefficient array and its already recorded damping and step factor. The final 96-span position, coefficients, frozen metric/reference, and original 4,735,642-byte interval packet `b9841f9550467665df4d3f0a946d84224707c78818acdb0281ac601147633498` matched R369 byte for byte.

For each material point put $C=(X_s/\sqrt{E_0},X_u/\sqrt{G_0})$. For tolerance $0<\epsilon<1$, projection onto the admissible frame set in Frobenius norm clips the two singular values of $C$ to $[\sqrt{1-\epsilon},\sqrt{1+\epsilon}]$. To verify the minimization, use a singular value decomposition of $C$ and the singular-value trace inequality for its inner product with the candidate frame. At prescribed candidate singular values, aligned singular vectors maximize the inner product. The remaining two scalar least-squares problems give the stated clips. The implementation obtains the same spectral function from the two-by-two $C^TC$ and preserves each interior frame exactly. Across 396 independent random full-rank frames, the largest discrepancy from NumPy SVD was $2.53\,10^{-13}$. Each global integration projects onto derivatives of one clamped 175-by-278 position tensor. The positive latitude weights preserve angular diagonalization. The horizontal radial systems use frequencies $3j+1$ and $3j-1$ and the vertical systems use $3j$. All directions have zero physical two-jets at both cuffs.

For the same 8ec5 true parent, 96 alternating and 96 relaxed reflected iterations toward completely orthonormal tangent frames gave no qualifying nonzero direction. Using four successively tighter admissible tubes on the $352\times128$ training grid gave a best peak of $0.0010208345559198295$ for alternating and $0.000950425239382502$ for reflected integration, starting from $0.001059072851578749$. The reflected direction at iteration 43 and factor 1 met all seven independent physical comparisons. Its independently reconstructed first derivatives disagreed with the spectral tangent evaluator by at most $4.22\,10^{-19}$, and the full centered Gram derivative discrepancy was $1.19\,10^{-15}$.

| Material grid | Parent peak | Selected peak |
|---|---:|---:|
| Parent training | .00106536006052 | .00096781700657 |
| Child training | .00104373645397 | .00100045652535 |
| Original common | .00103803755937 | .00099394012638 |
| Independent full circle | .00107494179359 | .00100327202725 |
| Dense matched circles | .00104827960148 | .00094434114147 |
| Offset dense inlet | .00106158390503 | .00098235274969 |
| Staggered circumference | .00107640171139 | .00096967245591 |

The selected physical position is `6d013ac68c81596d0bc584f0fb73f2f5f4ac44771fcab659f7a9bc66f8af539f`, with additive tensor `828f0ec17f727372ddc3b7454f3c7b8e36c840c59aba887966aaa742471972d5`. All seven sampled geometry predicates passed, with observed curvature at most $8.312732$ and transverse support at least $0.14896652$. The complete numerical selection receipt is `277122fcc7f7c29dad1635e3fe8af87b402d5a9839901fc011c9396bf4d26c72`.

The actual new position uses the same nonaxisymmetric cuff and original receiver, adds the selected clamped tensor to the 96-span parent, and keeps every term of the frozen reference. To assess its entire bridge, the exact-dyadic position coefficients of both splines were extracted in rational Bernstein form on the union of the original 96- and 176-span knot sequences. Each of the resulting 256 positive-width subspans carries six controls per signed angular mode through mode 92. The resulting directed packet is `a919d32966bfb6c8435ba099ae33f6b172ea46038a0e36c929ebe23a191b94e7`. At the time of the numerical selection, the child's own full geometry and relative Gram covers were still running.

The numerical producer is `scripts/3f95_short_toroidal_spectral_tube_integration.py` at `4d85eec2ce99bfd8dacfe3c58901f015894c8072`. It takes the same manifest, original prefix, original 48-metric work, and actual 96-span work as `3f95_short_toroidal_frame_integration_probe.py`, with `--iterations 96`. The full interval packet producer is `scripts/3f95_short_toroidal_frame_proof_packet.py` at `1e7a16949a8b8c157ed38e1f87575b7a1255f6c9`.

## Three further physical updates on the same target

The continuation in `scripts/3f95_short_toroidal_spectral_tube_continue.py` at `1bae8cccd891a7373c56c6f461354d16bf8f34f9` started from the saved tensor of the first field above. It used 352 physical radial midpoints, 173 material angles and 128 iterations for each projection method. After two accepted updates the third iteration failed the simultaneous seven-grid test. At the last position the inlet grid attained its largest error at $(t,u)=(0.0055785124,0.85131768)$, while several other grids attained theirs near $t=0.046$, $u=\pi/3$.

| Physical position archive | Update chosen | Maximum on the seven grids |
|---|---|---:|
| `0680d0e09a0a808f81c71012fff282bdc422e9f2ad0483c06a61465ad6d651ce` | Reflected, unit scale | 0.000939562577892 |
| `2399178b3a13d6270b2b1c647cee631d1a04fd1b75c7f779de474db357d2d96d` | Alternating, scale 0.125 | 0.000939498612985 |
| `0801143980d938a711862dcb4fcc692ca8fcb5148dff8b17c01877c6a3cffaf0` | Joint signed stretch gradients, unit scale | 0.000910774872853 |

The last update used `scripts/3f95_short_toroidal_price_tube.py` at `58ccb43cb32d45c8829b31ecc3547a7e723c518c`. For each of seven actual grids, the solver selected signed Rayleigh directions at both the starting position and the current proposal, then computed their physical position derivatives in the full 175 by 278 coefficient space. A positive banded Sobolev metric couples the rows. All seven complete grid maxima were re-evaluated after each numerical proposal. Six internal proposals decreased the largest of the seven ratios. The saved unit update with coefficient SHA-256 `7501b2a845dc00222756059b921d0f545bb5229124cfb0f45fe7707369458bd8` separately passed the seven original nonlinear observers at the final rounded accumulated tensor. The largest observed curvature was 8.312749358, transverse support exceeded 0.14896652 and all sampled geometry gates passed. The resulting observation receipt has SHA-256 `0e2b2cd82026cd93e55cbf198a677bdd3938053deb14a81ec7c6b2fda696a616`. These three further positions have sampled error and geometry bounds.
