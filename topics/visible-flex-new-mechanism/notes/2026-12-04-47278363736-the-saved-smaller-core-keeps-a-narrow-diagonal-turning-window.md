# The saved smaller core retains a narrow window under four new diagonal turning tests

Run [47278363736](https://github.com/Rogerhu12/math-research-public/actions/runs/47278363736), job 144857568790, made the first nonzero Clairaut tests of the saved profile-1 whole seed from run 47272088537. Its metric has $a=23/50,b=77/100,c=3/40$; the whole exact noncircular core has $H=1.14,h=0.95$ and zero principal-axis angle and yaw. This is the incoming metric of the subsequent all-angle shape calculation, before its new outer-clock changes.

The computation read the original 512 shoulder positions and derivatives from the already saved small donor archive, and the previously measured best spatial seed from the old summary. It performed no new pose search, shoulder development, axis fit, Cartesian fit or Fourier transform. The whole-data source and actual pose are the same as [the six-step smaller-core continuation](2026-12-04-47275456356-the-full-angular-small-core-position-is-thicker-but-its-common-metric-is-still-far-off.md).

For an inward-moving polar geodesic with Clairaut constant $c_0$, the original angle shift and path length are
$$
\Delta u=\int_{\sqrt c}^{1}\frac{c_0q(r^2)}{r^2\sqrt{1-c_0^2q(r^2)^2/r^2}}\,dr,\qquad
l=\int_{\sqrt c}^{1}\frac{dr}{q(r^2)\sqrt{1-c_0^2q(r^2)^2/r^2}}.
$$
The two endpoint tangents have coefficients $\sqrt{1-c_0^2/p_i^2}$ and $c_0/p_i$ in the actual inward-meridian and positive-angle orthonormal frames. The right analytic core is evaluated at the original label plus the prescribed shift. The endpoint support calculation applies the [two-turning-loss inequality](../results/R938-the-two-hard-spindle-rims-exceed-the-turning-budget-of-two-registered-diagonal-geodesics.md), with seven successive support-gradient updates after the chord direction.

| Offset in units $2\pi/512$ | Clairaut constant | Path length | Largest tested excess, $B=1/0.242$ | Largest tested excess, $B=5/H$ |
| ---: | ---: | ---: | ---: | ---: |
| 24 | 0.160955608372 | 0.983967843419 | -0.0231494674 | -0.0242017040 |
| -48 | -0.298842024750 | 1.052444568365 | -0.0122410879 | -0.0132673650 |
| 80 | 0.429596340525 | 1.197500416243 | -0.0000512747054 | -0.00126642426 |
| -112 | -0.503239801426 | 1.382351713961 | -0.00302069977 | -0.00495776275 |

Two separate Gauss orders, 128 and 256, gave the listed values consistently at the shown digits. The $+80$ design-budget witness lies at original label 3, while its $5/H$ witness lies at label 260. The former is very close to zero. None of these tested supports excludes the incoming metric. This is a finite floating-point diagnostic: it is neither a directed certificate that all directions pass nor a construction of an isometric annulus.

At offsets $+160$ and $-160$, the tested non-turning radial branch did not attain the requested angular displacement before the finite cutoff $|c_0|=0.99999\min p$. Its largest sampled angle was approximately 1.78, below the required 1.9635. These observations leave turning geodesics unresolved and do not exclude the metric. In particular these two rows are not successful endpoint tests.

The original shoulder-frame orthogonalization corrections were below $7.3\,10^{-11}$ in the meridian tangent and $4.1\,10^{-10}$ in the angular tangent. The analytic core corrections were below $7\,10^{-16}$. A rigorous conclusion on the prescribed smooth shoulder would still require the actual interval and hard-data transfer. Changing the outer target clock also changes these geodesics. The original narrow window is not inherited by the later four-coefficient target.

The main trigger was 94501259a684b4e8dbd208178b838b1aa427414d, source blob 30548ff2130bb15f37d185d3e2a63b1845dafeed, config blob ae8ceb870eb79e2b89e905ba2bbcbcbbd51e4ddd and workflow blob b1b9e3a831ea25648b50ef41a0387cdd339a2912. Configuration SHA-256 is f58cef41e9735f2f3c3e906b2c8e98cab0751e05f2425fc4b50f3692f6970e97. Artifact 15814451500 contains 12,411 bytes with ZIP SHA-256 0797cd1bdd4a3652777479986bd00baa019ff15f02daafa05163466d31a6da50. Its 66,534-byte summary has SHA-256 d704cc9a499d2a5b1fad16453421a4f6379eeb0c152432446d9cdcbef3925218. Internal science took 125,823,100 ns and was included in the external 529,482,915 ns.
