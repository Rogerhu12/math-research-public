# A strict complete-field descent on the R395 metric

The complete R421 rolled seed has relative Gram error greater than $.03672529$ at one exact material point. Its two-band Cartesian child has relative Gram error less than $.014996966$ on the entire closed surface and every phase. Both bounds use the same prescribed R395 tensor, including the four stationary planar metric germs.

| Object | Archive SHA-256 | Coefficient-array SHA-256 |
|---|---|---|
| R421 shoulder and complete parent | `8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42` | `d7f8f6d358a54cf8d96333915cd946fc44c32c972976179ee3c8b3719c159fd3` |
| 64-span, two-band child | `362426ffb723cfa8f65db18897cacc24e3bd86c8c1cbb81e69840980f58ec392` | `62deb2256445ec3e63295c2f81e90c928b09f4f8e47bab6a0867a1a663af6432` |

The child adds two clamped Cartesian tensor-product splines on the complete inner and outer bands joined to the rolled shoulder. The spatial coefficients are evaluated in the co-rotating frame at material azimuth $u-h$, and the result is rotated by $R_h$. The upper and lower sides each use their own arclength stations on the respective band. The complete curved shoulder $1.02\le r\le1.068$ retains its original position and all derivatives. The remaining material width in the three native meridian charts is exactly $13/5$. Reflection and the two evaluated sides cover the closed six-chart domain.

Write the unchanged meridian derivatives in the cylindrical frame as $V_0=(r_v,0,z_v)$ and $U_0=(0,r,0)$. First sum all physical changes into $V=V_0+p$ and $U=U_0+q$. This includes the 13b angular harmonics and changed cap, the Cartesian Hermite extension from the rolled shoulder, and the two new whole-band derivatives. For the angle-independent part of the exact target write $e=|V_0|^2+e_1$ and $g=r^2+g_1$, where $e_1=\epsilon^2(10B_v^2+C_v^2)/2$ and $g_1=\epsilon^2(64B^2+9C^2)/2$ use the original shooting root. The residual matrix entries are
$$
2V_0\cdot p+|p|^2-e_1,\qquad
V_0\cdot q+U_0\cdot p+p\cdot q,\qquad
2U_0\cdot q+|q|^2-g_1.
$$
The computation cancels the common meridian terms before enclosure. Where the original stationary vertical bump $f$ is present on a flat piece, each side of the comparison contains the same positive tensor $df\otimes df$. The cross terms between $df$ and the true vertical tangents are retained. Normalizing the remaining difference by $\operatorname{diag}(e,g)$ is sufficient, since adding $df\otimes df$ enlarges the reference as a quadratic form. The two signed eigenvalues of the normalized residual are both covered. On the unchanged rolled shoulder the independent all-angle, all-radius bound for the same 108-mode object is $1.9153295661\,10^{-8}$.

At the parent point on the upper outer wall with $v=2/11$ and $u-h=5\pi/3$, the spherical parameter is exactly $5\pi/3$ by symmetry of the arclength integrand. The signed radial Rayleigh quotient is enclosed in $[-.040088909,-.03672529094]$. This uses the original actual shooting-root interval, all 108 complex Fourier coefficients, and the analytic shoulder frame. The parent point and two-band upper bound establish strict descent without comparing two upper bounds.

| Level | Radial intervals | Angular cells per row | Unresolved rows |
|---:|---:|---:|---:|
|0|690|384|179|
|1|358|768|177|
|2|354|1536|256|
|3|512|3072|11|
|4|22|6144|0|

The accepted upper is $.014996965081914327$, attained as an enclosure in level 3. Each unresolved interval was divided at its exact midpoint. Both physical bands use a 65,536-cell directed integration of the original arclength. The highest point found on an independent nine-phase six-chart sample was $.005178129556074886$. The continuous certificate reports its own enclosure above. The fixed-metric correction remains far from the required $10^{-6}$.

Run the witness once, then generate the five-level child receipt chain. The two NPZs are the regenerated physical coefficients identified above.

```sh
S=topics/visible-flexible-closed-surface/scripts
F=/tmp/rolled-fields/rolled-m108.npz
X=/tmp/rolled-peak64.npz
OPENBLAS_NUM_THREADS=1 python "$S/3f95_strong_waist_rolled_metric_rows.py" "$F" --angles 3072 --witness
OPENBLAS_NUM_THREADS=1 python "$S/3f95_strong_waist_rolled_child_gram.py" "$F" "$X" --threshold .015 --out /tmp/child62-gram0.json
for level in 1 2 3 4; do
  OPENBLAS_NUM_THREADS=1 python "$S/3f95_strong_waist_rolled_child_gram.py" "$F" "$X" --threshold .015 --angles "$((384 << level))" --previous "/tmp/child62-gram$((level-1)).json" --out "/tmp/child62-gram${level}.json"
done
```
