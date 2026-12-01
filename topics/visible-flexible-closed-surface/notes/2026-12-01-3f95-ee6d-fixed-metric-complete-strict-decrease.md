# Closed meridian refinement on the original R395 metric

The material chart is fixed throughout this comparison. The second position field satisfies a strict whole-surface estimate for every phase, including the four stationary marks,
\[
 \epsilon(\mathrm{ee6d})<0.099359741010<0.1001126292523047<\epsilon(\mathrm{6de7}).
\]
Both positions use the retained R443 equatorial band and the same undeformed metric from R395. The earlier construction of the common material chart and the first physical field is in [the meridian position note](2026-12-01-3f95-canonical-closed-waist-meridian-positions.md).

| Input | SHA-256 |
|---|---|
| Retained 216-piece equatorial band | `9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e` |
| Native six-chart field | `d15d78277c3980e18f72d28f51fa2220bb3fe9c5b499d6b175a98678ba48dfc2` |
| Material controls | `f0006a78fe6ce19f148d7635abef44cff50697e294295ed7c1dffc86cd4279f1` |
| First 1,026 physical controls | `6de70ee5f0ceebfa209c343b6b94de59555401157f38ad51261e62be81ac99a1` |
| Additional 609 physical controls | `ee6ddef003cdfcc93b7c2321c8f6061ca1d8d9903a0fea25ec7ef77abb7b4c61` |

The second increment spans 24 radial intervals and angular orders through 9. Three accepted steps on the 37 by 65 grid and five on the 51 by 83 grid determine its cumulative coefficients. Two independent staggered grids of sizes 98 by 154 and 127 by 191 gave respective generalized Gram peaks 0.09712203054 and 0.09725543299. The second physical field comprises the native field plus both increments, each summed exactly once before the common material change.

## Whole signed spectral estimate

At fixed meridional radius, let \(A(u)\) denote either signed comparison matrix in the meridional reference frame, after separating the Taylor remainder of the translated target. Its angular degree is at most 160. The source treats the closed radial range by its midpoint and an interval enclosure of the radial derivative. The R395 reference metric is angularly constant in this frame. The stationary marks and target Taylor remainder are subsequently included. Write \(p(u)=z^T A(u)z\) for an arbitrary fixed unit vector \(z\), and \(h=2\pi/1024\).

Four-node cubic interpolation on a central mesh cell differs from the linear chord by at most one eighth of the largest absolute second difference. Its fourth-derivative remainder is at most \((9/384)h^4\|p^{(4)}\|_\infty\). To evaluate this last norm without paying for unrelated large low harmonics, take the centered fourth difference at each node. The identity
\[
 h^{-4}\Delta_h^4 p(u)=\mathbb E\,p^{(4)}(u+S)
\]
uses the sum \(S\) of four independent uniforms on \([-h/2,h/2]\). Because \(\mathbb ES=0\) and \(\mathbb ES^2=h^2/3\), the difference from \(p^{(4)}(u)\) is at most \(h^2\|p^{(6)}\|_\infty/6\). Write \(d=160\). Bernstein's inequality bounds the sixth derivative by \(d^2\|p^{(4)}\|_\infty\). An extremum of the fourth derivative is within \(h/2\) of a grid node, where its magnitude is at least \((1-d^2h^2/8)\|p^{(4)}\|_\infty\). Applying the two estimates successively gives
\[
 h^4\|p^{(4)}\|_\infty\le
 \frac{\max_i\|\Delta_h^4 A(u_i)\|_{\rm op}}
 {1-d^2h^2/8-d^2h^2/6}.
\]
Here the directed implementation also uses an independent multiplicative bound. The smoothed polynomial \(b=h^{-4}\Delta_h^4 p\) has degree at most \(d\). At a true extremum of \(p^{(4)}\) its absolute value is at least \((1-d^2h^2/6)\|p^{(4)}\|_\infty\). Nearest-node norming applied to **the smoothed polynomial** \(b\) bounds its node supremum below by \((1-d^2h^2/8)\|b\|_\infty\). This proves the product of those two factors in the code. All factors are positive at the chosen degree and mesh. At reflected nodes the off-diagonal matrix entry changes sign before second or fourth differences are formed. The identical fixed-radius argument applies to every radius enclosed by a closed cell and to both signs.

| Level | Tested meridional intervals | Paid at this level | Outstanding after testing |
|---:|---:|---:|---:|
| 0 | 176 | 64 | 112 |
| 1 | 224 | 50 | 174 |
| 2 | 348 | 53 | 295 |
| 3 | 590 | 289 | 301 |
| 4 | 602 | 446 | 156 |
| 5 | 312 | 21 | 291 |
| 6 | 582 | 582 | 0 |

Each previously outstanding interval contributes both closed children. The 1,505 paid leaves have total width \(13273736040497248972947137341947904/2^{112}\) in the three original complement charts. Reflection and phase rotation cover the opposite charts and all phase values. The retained band contributes at most \(5.98751\times10^{-7}\). The complement satisfies the bare 0.099 gate and the global stationary mark allowance is at most 0.00035974100939429. The direct-parent lower bound uses chart 5, phase zero, the binary64 radius 0.19715973003374582, source angle \(11901(2\pi)/16384\), and signed Rayleigh vector \((1,0.5390625)\). Its material arclength lies in [1.841615332024241, 1.8416165890312233], beyond the flat seam.

From the restored native fields and selected coefficients, run

```sh
node scripts/3f95_short_waist_d2_canonical_meridian_gram.cjs INPUT .099 1024 2048 12 complete.json
```

The optional last argument can resume the original six paid levels from the input- and source-bound SHA-256 `31bf520b38bf6c3527281f2064dff0595806897aadba4335c7182bd62f3ff718`. Starting at level zero with the improved fourth-difference bound can pay leaves earlier. The input reader checks the exact coefficient bytes and the retained cut against the native seam.

The second field has independent directed diameter upper bound 3.8315491195522546 and material displacement lower bound 0.1930000000066398. The two identified marker chords differ by more than 0.12853600864826775, with transverse component of absolute value greater than 0.0873796035860414. Its separate full normal-tube calculation is in progress.

