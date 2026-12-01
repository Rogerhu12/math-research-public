# R457. A closed meridian refinement with a complete normal tube

The canonical D2 family on the original R395 metric has a strict whole-surface improvement at every-phase supremum. Write \(\epsilon(F)\) for the supremum of the largest absolute generalized eigenvalue of \(F_h^*I-g\) relative to \(g\), over the closed material torus and \(0\le h\le\pi/2\). The selected closed \(C^2\) family satisfies
\[
 \epsilon(F_{\rm ee6d})<0.09935974100939431
 <0.1001126292523047<\epsilon(F_{\rm 6de7}).
\]
All phases of this same family have reach at least \(0.3833\). Its initial diameter is less than \(3.831549119552255\), so its reach-to-diameter ratio exceeds \(0.10003786\). Its material displacement relative to the full Euclidean group, including reflections, exceeds \(0.05037127D\). Its two endpoint images are incongruent. The metric error in this result remains above the requested part-per-million scale.

## Position, phases and fixed material

| Component | SHA-256 |
|---|---|
| Retained R443 band, 216 original Hermite pieces | `9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e` |
| Canonical native closed complement | `d15d78277c3980e18f72d28f51fa2220bb3fe9c5b499d6b175a98678ba48dfc2` |
| Common material diffeomorphism | `f0006a78fe6ce19f148d7635abef44cff50697e294295ed7c1dffc86cd4279f1` |
| First Cartesian displacement, 1,026 controls | `6de70ee5f0ceebfa209c343b6b94de59555401157f38ad51261e62be81ac99a1` |
| Additional Cartesian displacement, 609 controls | `ee6ddef003cdfcc93b7c2321c8f6061ca1d8d9903a0fea25ec7ef77abb7b4c61` |

Both displacements are added to the native Cartesian position before the common material coordinate change. The second one has 24 meridian spans and spatial angular orders through 9. Three accepted steps on a \(37\times65\) grid and five on a \(51\times83\) grid produced its cumulative coefficients. Each displacement has vanishing two-jet at its clamped outer join. The native six charts supply the joint positions and two-jets, including the common equatorial coefficients checked against the last 2,952 bytes of the retained band at input. The mirrored charts and phase rotation give the whole moving image. The four stationary marks have their own value, gradient and Hessian bounds in their full support annulus for the entire phase interval.

The directed Gram proof covers 1,505 terminal meridian intervals on the complementary charts and the entire angular circle. It uses the two signed Rayleigh forms and their centered second and fourth angular differences, plus the stationary-mark and translated-target terms. The retained band has a separate upper bound below \(5.98751\,10^{-7}\). The direct predecessor lower comes from chart 5 at phase zero, radius 0.19715973003374582, angle \(11901(2\pi)/16384\) and Rayleigh vector \((1,0.5390625)\). Both fields use the same material diffeomorphism. The original whole-Gram receipt SHA-256 is `ef38128d7c28a680bda6e4d680925d563587ad2174abd6e92ee35bcb7ec967b0`. [Complete spectral derivation and replay](../notes/2026-12-01-3f95-ee6d-fixed-metric-complete-strict-decrease.md)

## Directed normal coordinates on the whole closed surface

Let \(A=69/80\), \(n\) be the outward unit normal, \(p\) a surface point and \(r=0.3833\). For the offset point \(p_s=p+sn\) use its azimuth and its meridian angle relative to the circle of radius \(A\) in \(z=0\). The certificate bounds the following quantities throughout every closed material cell.

1. The two matrices \(I/r+II\) and \(I/r-II\) are positive definite. Their directed Sylvester tests ensure regularity of both signed offsets for \(|s|\le r\).
2. The radial distance \(\rho_s=|(p_s)_{xy}|\) is positive. Outward transversality is \(C_s=n\cdot(p_s-Ae_\rho(p_s))>0\). For \(J=p_xn_y-p_yn_x\), \(dC_s/ds=1-AJ^2/\rho_s^3\). The evaluator uses the full interval or splits the positive offset interval into 32 pieces. These inequalities also exclude the generating circle, where \(C_s\) would vanish.
3. On the complement, the reference positive meridian ray is excluded by \(\max(|z|,A-\rho)>0\) at \(s=0\). The retained band has exactly one positively oriented equator covering each azimuth once. Thus the two-angle map at zero offset has degree one. Offset regularity and \(C_s>0\) give an oriented local diffeomorphism for every offset, and homotopy preserves degree one. Each compact offset is therefore a single graph over the angle torus. On a fixed angular ray its radial derivative with respect to \(s\) is \(1/(n\cdot e_{\rm ray})>0\). Different offsets are disjoint. This proves injectivity of the whole normal tube and the reach bound.

R443 uses the identical axis and retained band. Its directed bounds give \(C_0-.385>.03927827\), \(\rho-.385>.99745854\) and \(1-AJ^2/(\rho-.385)^3>.96506106\). In particular \(C_s>.04097827\) also on that band for \(|s|\le.3833\). Both pieces use the same Cartesian two-jet and normal on the common seam. All spatial directions and all phases enter the complement calculation through interval Fourier cells, the phase action and the stationary-mark bounds.

The terminal refinement bounds the curvature in an additional material basis. With a dyadic literal \(n_0\), the identity \(n\cdot n_0-1=(|n_0|^2-1-|n-n_0|^2)/2\) keeps the normal and its derivative data correlated. The evaluator subtracts literal tangent combinations from each acceleration, then extracts the constant component in the \(n_0\) direction. The two resulting Sylvester tests use a fixed, interval-verified invertible basis on each cell. A positive certificate from either basis proves the same inequality. The sparse angular evaluator computes only the requested dyadic centers, including the certified sine and cosine width over their entire cell. Reference metric intervals are evaluated over the intersection with each actual Volterra panel. A comparison on 105 true residual cells verified all 3,780 six-jet interval endpoints against uncached evaluation of the same formula, bit for bit.

| Full-circle angular count | Tested radial rows | Cells paid | Cells unpaid |
|---:|---:|---:|---:|
| 128 | 176 | 3,196 | 8,068 |
| 256 | 254 | 9,554 | 22,718 |
| 512 | 482 | 61,189 | 29,683 |
| 1,024 | 504 | 79,841 | 38,891 |
| 2,048 | 460 | 114,538 | 41,026 |
| 4,096 | 322 | 96,731 | 67,373 |
| 8,192 | 390 | 178,036 | 91,456 |
| 16,384 | 480 | 86,838 | 278,986 |
| 16,384 | 416 | 169,097 | 109,889 |
| 32,768 | 478 | 208,050 | 231,506 |
| 65,536 | 652 | 673,871 | 252,153 |
| 131,072 | 668 | 1,008,612 | **0** |

The second 16,384 pass refines the arclength enclosure on the outstanding cells of the first pass. Other transitions bisect each outstanding radial interval and split every one of its outstanding angular cells in two. The terminal integer mass is exactly
\[
 \frac{869907565150027708691063592841897836544}{65536\,2^{112}}
 =\frac{13273736040497248972947137341947904}{2^{112}} .
\]
The smallest reported lower margins for curvature, offset transversality, radial distance and reference-ray exclusion were respectively \(1.2476803864\,10^{-9}\), \(3.6405133018\,10^{-6}\), \(0.04343768367\), and \(0.41026102773\). The verifier checks paid and unpaid masses at every checkpoint. The previous partial receipt SHA-256 is `848c5a9b71d63118964a5d774f4eb8b196a8e9f690bda226699a116e4647756f`. The complete receipt is `d49069b804f27ea95d45877a31c489991c1fa2b3a8acafcb04f1af1f8ad57254`. To replay the terminal portion, run

```sh
node scripts/3f95_short_waist_d2_sparse_ee6d_tube.cjs INPUT PRIOR_32768.json FINAL.json 17 4
```

## Material, endpoint images and the three meshes

The full initial diameter and both endpoint chords were enclosed on this actual position. Intervals quoted verbatim from a receipt denote their binary64 endpoints in shortest round-trip notation. The two lengths of the same marked material diameter lie in \([2.7696231028888567,2.7696231028889167]\) and \([3.1556231029021964,3.1556231029022586]\). Any alignment in \(O(3)\) preserves the initial chord. Its change gives a displacement of at least \(0.1930000000066398\) at one endpoint. For distinctness of the endpoint images, the four isolated regularity exponents distinguish their centers geometrically. The minimum vertical transversality test exceeds \(0.08737960358\), and the chord between centers 2 and 3 changes by more than \(0.12853600864826\). Embeddedness proved above makes these image marks unambiguous. The size and mark receipt is `edb56fa59e4fad793cb2ded7e71471a567ae0887bb74029e7f631792a5d07961`.

The three actual ASCII meshes each have 6,120 vertices, 18,360 edges and 12,240 triangles. Their decimal coordinates were converted to exact integers. Each had two oppositely oriented incident faces per edge, Euler characteristic zero, positive facet transversality and exactly one positive regular-ray hit. The oriented graph test certifies embedding. The meshes were delivered separately.

| Phase | Bytes | Signed volume | STL SHA-256 |
|---|---:|---:|---|
| \(0\) | 3,736,627 | 15.7174459454 | `adbb73f4fe37e111d1a56650312cc068a5df8fded6412509502ca92ed9914b7e` |
| \(\pi/4\) | 3,732,379 | 15.7174429452 | `ecb1da36f77fc8214987315e9ee432a9dbd0036ad6ed9201d16a482d408d4ccb` |
| \(\pi/2\) | 3,742,187 | 15.7174945579 | `b94cb65225d0fa1da351f234afb1808116a62ff3d3e8bc1273729e1a17f03c8b` |

The three-frame verifier receipt SHA-256 is `9a766779ae19f01e7467cf6d77e9f714b3f81904884b3b41bf35e6f34ebd7927`. [Exact mesh writer and verifier entry](../scripts/3f95_short_waist_d2_canonical_meridian_meshes.py)
