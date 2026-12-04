# The selected complete reference from 474404 requires a different area budget

**已证明（指定有限参考输入，精确有理证书）。** 本结论排除一个当前参考度量与一组尺寸／厚度预算的组合，不是本题的完成对象，也不是所有参考度量的不可能性结论。会话 Astra-new-mechanism-4fe8b2c7-20261202，2026-12-04。

## 1. Precise statement

Let $g_*$ be the complete rotational reference retained in run 47440422676, defined by the final member identified below. Its two polar disks have Euclidean radius $a$, the exact binary parameter represented by 1.003 in the retained configuration; on the annulus
$$
 g_*=\lambda(q)^2\,dq^2+p(q)^2(du+\alpha(q)dq)^2,\qquad
 \lambda=6e^{v_\lambda},\quad p=p_0e^{v_p}.
$$
The three functions $v_\lambda,v_p,\alpha$ are the registered degree-five B-splines with the frozen finite coefficients. The positive base $p_0$ is the registered degree-seven Hermite interpolation on $[0,w,s_0,1/2]$, reflected across $1/2$; its data are given by the retained configuration. Its exact Hermite interpretation and the finite Bernstein realization produced by the pinned implementation are both enclosed in the certificate.

The complete reference has
$$
 A(g_*)>37\pi. \tag{1}
$$
Consequently, if an embedded $C^2$ sphere has initial diameter $D\le471/100$, reach at least $D/10$, and induced metric $I$ satisfying
$$
 (1-\varepsilon)g_*\preceq I\preceq(1+\varepsilon)g_*,\qquad 0\le\varepsilon<1,
$$
then necessarily
$$
 \varepsilon>\frac{1337671}{9250000}>.1446. \tag{2}
$$
In particular this combination cannot reach the required $10^{-6}$ metric error.

Equivalently, any such $10^{-6}$ realization of this same complete $g_*$, with reach at least one tenth of its own initial diameter, must have
$$
 D>509/100=5.09. \tag{3}
$$
Neither statement excludes a changed $g$, a larger object meeting the actual amplitude requirement, or a different construction. In particular the running spatial continuation allows the selected $g$ to change.

## 2. Existing geometric inequality and its application

The [already registered whole-sphere tube/area inequality](R938-a-terminal-diameter-forced-by-the-whole-area-and-the-two-ordered-normal-balls.md) gives
$$
 2rA(I)+\frac{8\pi}{3}r^3\le\frac{\pi}{6}(D+2r)^3.
$$
Set $r\uparrow D/10$. This yields $A(I)\le(107\pi/75)D^2$. The relative spectral bound gives $A(I)\ge(1-\varepsilon)A(g_*)$ by taking the square root of the product of the two relative eigenvalues. Thus (1) implies
$$
 (1-\varepsilon)\,37 < (107/75)(471/100)^2.
$$
Exact rational rearrangement is (2). At $\varepsilon=10^{-6}$, the same inequality and
$$
 (75/107)(1-10^{-6})\,37>(509/100)^2
$$
give (3). This application introduces no new general tube theorem.

## 3. Exact proof of the reference area lower bound

The connection $\alpha$ cancels from the determinant, and the two complete flat disks are included:
$$
 \frac{A(g_*)}{\pi}
 =2a^2+12\int_0^1p_0(q)e^{v_\lambda(q)+v_p(q)}\,dq. \tag{4}
$$

All stored spline coefficients and knot values are converted to their exact binary rationals. On each common interval of the degree-five logarithmic spline and degree-seven radial profile, the script computes the logarithmic polynomial's exact Bernstein coefficients. Specifically it evaluates the frozen spline at six rational nodes by the exact de Boor recurrence, then applies the inverse of the degree-five Bernstein evaluation matrix. Six distinct nodes determine the degree-five polynomial, so this is an identity, not a sampled bound.

Each such common interval is divided into eight parts. Exact de Casteljau subdivision supplies lower bounds $L_j$ for $v_\lambda+v_p$ and $P_j>0$ for $p_0$ on the entire part. For $p_0$, the lower bound is the minimum over the exact Hermite and the actually generated finite Bernstein profiles. The former is computed from rational endpoint derivatives. This avoids silently treating a floating interpolation evaluation as a directed interval bound.

For every real $x$,
$$
 e^x\ge \max\left(0,\sum_{k=0}^7\frac{x^k}{k!}\right).
$$
Taylor's remainder has the form $e^\xi x^8/8!$ and is nonnegative; clipping a negative lower polynomial at zero remains valid. Hence on the $j$th part,
$$
 p_0(q)e^{v_\lambda(q)+v_p(q)}
 \ge P_j\max\left(0,\sum_{k=0}^7\frac{L_j^k}{k!}\right).
$$
Multiplication by the rational interval length and summation in (4) uses only rational arithmetic. There are 248 parts. The resulting exact rational lower bound is strictly greater than 37. Its displayed decimal is 37.78412228720969; the decimal is informational and is not used in the comparison. The certificate stores every interval, every lower coefficient bound, the polynomial lower estimate, all rational contributions and the final exact rational sum. The script asserts (1), the current budget exclusion, and (3) by integer comparisons.

The earlier 120.0450028558304 area value was ordinary quadrature and remains labelled numerical in its [unique diagnostic note](../notes/2026-12-04-47446296712-the-selected-complete-reference-exceeds-the-area-budget-and-the-old-spatial-coefficient-limit-is-active.md). No reliance on agreement of two floating quadratures is needed for (1)–(3).

## 4. Actual continuation required

The same diagnostic found that the last retained spatial coefficient was 0.499989049790816 against a .5 bound, while its sampled physical area was about 73.876 and its selected reference area about 120.045. These numerical quantities explain why both the accumulated spatial parametrization and the reference need attention. They do not replace the exact area argument above.

The subsequent 47444833502 already incorporates accepted real spatial layers into the base world and starts a fresh spatial layer, preserves every accepted material map, imposes actual physical step limits, and allows the reference to change. Its result must be read on its own complete world. Subsequent metric selection must include the whole-area requirement and the actual physical area; one must not freeze this excluded $g_*$ while claiming to pursue $D\le4.71$ and reach $\ge.1D$. Reducing an area residual alone does not prove isometry, reach, embeddedness, all-time control or refinement convergence.

## 5. Reproduction and exact inputs

Official run [47448026858](https://github.com/Rogerhu12/math-research-public/actions/runs/47448026858), job145442353813, attempt1, trigger 2620cd9ccf2712003fc8b50eae1c77795717a738; conclusion success.

- Script scripts/r938_certify_the_selected_complete_reference_area_by_rational_bernstein_and_taylor_bounds.py, main92dcf86b, blob f520ef1858533eebef8ba02e776ff45a33d09718, SHA-256 8a20e7c64520c71a6d5c8f618b7327852cb4aeb73ab7f1030d35c0fab92fb3db.
- Configuration computations/rational-area-bound-for-the-selected-complete-reference-20261204.json, blob6cc33a257c5077ec7cc43f6ee8f2f7b91a4aa51f, SHA-256 d03577eb09414cb8ff84f1d902305cbbe3f546cfef1f0745799ca36305ec2d92.
- Workflow .github/workflows/visible-r938-complete-reference-rational-area-20261204.yml, dcc75c2f/64039256. Python3.12.14, NumPy2.3.5, SciPy1.16.3, pinned dependency blob checks and compile checks.
- Retained reference member composed-final-complete-definition.npz, 1004054 bytes, SHA-256 27ac6913c389de2079c398b93580899fe6635f809b0adbda8e996e227068cf48; source artifact15897082793, archive SHA-256 25104d73afc38cf8b020bf419fc87e936e3be3fd6592238cd9b8ca9a65dd640c. Its generation chain is in the [474404 official note](../notes/2026-12-04-47440422676-composing-the-good-material-chart-preserves-the-reference-and-lowers-the-complete-world-error.md).
- This certificate artifact 15901138085, 473949 bytes, archive SHA-256 669fece25d057d768ef5523197d765868cecc5ac3bf455676858bec7dacb53a0.
- rational-area-certificate.json: 1118344 bytes, SHA-256 ea805c4d4eaf4a4decde564231337d3be580f42487492b52ce44cbe877d80a49; exact input member exact-reference-area-inputs.npz: 6612 bytes, SHA-256 434bd6ccf7d433c716fcf71bebbe68205f6b943e794ea7738a521b7ad8c65947.
- summary.json: 1232 bytes, SHA-256 9120e6129a446ec342663cc9303cc0d9228b65d335adfdc51c037cb1a1f46312.
- Science 298445387 ns; outer including imports 811539703 ns. These times are nested. Old world solves and old reference fits repeated: zero.

| Pinned dependency | git blob | SHA-256 |
|---|---|---|
| scripts/r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks.py | fa4248da32322000385f180ac2f771de5f4a1fb9 | 5054a8e478cb43e0495d568bfef91f952538f02fe54acc1580e7ff3be398f3a8 |
| scripts/r938_exact_two_jet_material_charts_on_star_shaped_skew_polar_parallel_bodies.py | 602a0501216cab89f5ab13e2756c2123276515cf | 48eace35b02b2b7578a3190eecda3dfd6b2d86bc346b40bc38268d0a15035c4b |
| scripts/r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric.py | 179b37bf67fc85a17ca71e93ff2bf11f321292ed | 68842d85034c3d7cb7832f4ac173032b5900df762247847065040aad00cda5b6 |
| scripts/r938_use_two_forward_material_labels_and_their_exact_inverse_two_jets_on_a_complete_world.py | 104cea101eebf004e69ed2201d1feb0b25cd8e3f | 23b1cba2dcc62f7d51549ac2b4b29a7b545fba47686bab0d782359bc5cf4057e |

The reproducible rational certificate and small numeric input member are Actions artifacts only; no generated arrays or certificate parts are put into git or Releases.
