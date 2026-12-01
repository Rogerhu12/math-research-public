# A whole-metric decrease after moving the three-coordinate waist and its material chart

The original R395 metric is prescribed on every material label. The circular-jet native complement `221df1fa71782a592bcbf515396bbebc73beb8f502bac02b467d4b604b99df91` and the actual material chart `30c4e1a54538057bc77cd0623360c052d37df0e40894151fb4fa2002c2c58e77` define the common starting position. The two actual additive Cartesian corrections have hashes `2f5019365443595fcc94b39d54247860528f9279568994a66b450bd720de6990` and `e296e81fe300396f76d26549b77dd9f70bf29fa3a6d76daafd8299c5d5de42f5`. The entire retained band is `9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e`. On the complete closed family the two corrections together give
\[
 \varepsilon_{\rm child}<0.090253969<0.09037589167<\varepsilon_{\rm common\ start}.
\]
The comparison uses the same original target and the same material map. The single intermediate Cartesian group has separate sampled observations.

## Whole certificate

Let \(q\) be the original unmarked meridian arclength, \(g(q)\) its squared parallel radius, \(S=\operatorname{diag}(1,g(q))\), and write the true material map as \((q+d,u+b)\). The unmarked target in the old chart is
\[
 T=d(q+d)^2+g(q+d)d(u+b)^2 .
\]
Here each squared differential denotes its symmetric tensor square. The actual field uses both Cartesian groups at \((q,u)\) before the inverse material map is applied. Its induced first form is \(I\). The closed equality at the retained cut and the original antipodal upper charts continue to hold because all new columns vanish there through order two.

The source encloses \(q,g,g_q,g_{qq}\) on all three complementary charts. It integrates the original Volterra equations using outward integer endpoints of denominator \(2^{112}\) and includes the exact original flat and inner-ring cases. Replace \(g(q+d)\) temporarily by \(g(q)+g_q(q)d\) to form \(T_b\). The omitted tensor is bounded in the \(S\) norm by \(\tfrac12\sup |g_{qq}|\,\sup|d|^2\sup\|d(u+b)\|^2_{S^{-1}}\). The bound applies even when the displaced label crosses a native chart seam. The first derivative of \(g\) agrees at the true arclength seam and the piecewise second derivatives are bounded.

For each sign \(s=\pm1\) and \(a=.0899\), evaluate
\[
 S^{-1/2}[s(I-T_b)-a(T_b-S)]S^{-1/2}.
\]
At a fixed meridian point each signed scalar Rayleigh evaluation is a trigonometric polynomial of degree at most 160. The radial graph reaches angular degree 80 in position. The chart terms have lower degree. On 3,072 angles the entire circle is bounded using the factor \([1-(160\pi/3072)^2/2]^{-1}\). At every node, the actual center matrix plus the enclosed radial derivative of that same matrix times the true arclength offset bounds the complete cell. The Taylor error is included with factor \(1+a\). Both signs satisfy the cutoff, so \( -aT\preceq I-T\preceq aT\). The fixed material marks and physical marks contribute independently. The chart comparison has minimum singular value above .6824503, and each mark's derivative is below .000115681 in its native plane. The additional bound is .000353968780287. The angular rotation and antipodal reflection cover every phase of both halves.

| Level | Radial intervals tested | Newly accepted | Still open | Largest newly accepted score |
|---|---:|---:|---:|---:|
| 0 | 176 | 116 | 60 | .089830841250 |
| 1 | 120 | 64 | 56 | .089832497974 |
| 2 | 112 | 112 | 0 | .089160281752 |

The final covered complementary length is exactly \(13273736040497248972947137341947904/2^{112}\). Each open interval was bisected, and its exact two child lengths were checked against the parent length. R443 covers the remaining band on the same finite field. The complete upper bound is 0.09025396878028692.

On the common start, take chart 5, the exact binary64 number \(t=.2187667887667888\), \(u=4513\cdot2\pi/16384\) and phase zero. At this point both Cartesian corrections are absent, and the material registration is still active. The source recomputed the genuine point on 16,384 reference panels per regime. The dyadic Rayleigh vector \((1,-.46484375)\) gives the directed lower bound 0.09037589167571611. Its displaced arclength lies above 1.86762 while its flat seam lies below 1.63083, so the marker terms vanish here.

The independent correlated initial diameter is at most 3.830617167198755. Both full physical tensors enter at every interpolation vertex. Their real first and second arclength derivatives enter the radial interpolation error. The retained opposite material chord gives \(\delta_{\rm mat}>.19300000000663\); this supplies more than five percent of this diameter. The existing end-chord and mark regularity tests apply to this field. Global identification of the marked image points uses embedding. The whole normal tube requires separate curvature and offset tests.

Reproduce with `scripts/3f95_short_waist_d2_marked_meridian_complete_gram.cjs` at `9c5864d2a967e3af579402c73a5d46eeda981117`, passing the native directory, retained band directory, chart JSON, both Cartesian JSON files, and a local summary path. The correlated size check is `3f95_short_waist_d2_marked_meridian_size_and_material.cjs` with the same input files, native SHA, and `--correlated`. Each entry point verifies the actual bytes and the coefficient ancestry. The enduring inputs in the public repository consist of the generators and these identities.
