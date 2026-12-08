# A complete first-jet cubic remainder for the known physical path

Use the same original scalar/log-metric path and interval as the [all-angle quadratic calculation](2026-12-08-e68bc6c3-R607-signed-first-jet-quadratic.md). For every actual parameter value in the closed binary64 interval plus/minus 1.715474e-7, write
\[
v_s=v+s h,\qquad w_s=w e^{s\gamma},\qquad 0\le s\le1.
\]
The [new consumer](r508_physical_material_integral/r607_full_first_jet_cubic.py) bounds the complete third-order remainder of the three weak densities \(P,A,V\) on **every** original radial cell. It consumes the existing quintic input bundle. It neither repeats the old quadratic moments nor limits its domain to the old determinant selection. The old selected-cell cubic number is not used.

## Whole-path denominators and jets

At a fixed time and angle let \(H,H_t,H_a,H_{ta},H_{aa},G,G_t\) be upper bounds on the corresponding absolute direction jets. On the real angle grid the exact interval restriction of the three quadratic Bernstein controls is followed by componentwise maxima, so all parameter values are included. In the complex strip use the already proved degree-46 enlargement by 27 and the same radial metric bounds. The full Taylor model radii enter the pointwise bounds before this operation.

Set \(i=w^{-2}\), \(R=2v\), \(S=R-ia^2\), \(W=S-ip^2\), \(p=v_t,a=v_\theta\). With \(E=(1-2G)^{-1}\), one has \(e^{2G}\le E\) and \(e^{2G}-1\le2GE\). The complete changes are bounded by
\[
 \Delta_R=2H,\quad
 \Delta_S=2H+i\{2GE\,a^2+E(2|a|H_a+H_a^2)\},
\]
\[
 \Delta_W=\Delta_S+i\{2GE\,p^2+E(2|p|H_t+H_t^2)\}.
\]
For each inverse bound \(I_D\) use \(I_D/(1-I_D\Delta_D)\). The computation rejects a relative change reaching .01, and rejects \(2G\ge.0001\). The original half-plane bounds on \(R,S,W\) and this small change preserve all branches. Bounds for \(\sqrt W\) and its inverse are respectively multiplied by \(1+I_W\Delta_W\) and \(1/(1-I_W\Delta_W)\).

Expand about an arbitrary \(s\) in a fresh variable \(\epsilon\), with the same \(h,\gamma\). The nonnegative majorant jets of \(i_s,w_s^2\) have coefficients \(iE(2G)^k/k!\) and \(w^2E(2G)^k/k!\), \(0\le k\le3\). The jets of \(p_s,a_s,u_s,a_{\theta,s},p_{\theta,s}\) are linear, with zeroth bounds enlarged by the absolute directions. All products use the ordinary power convolution. For a denominator with path inverse \(I\) and positive variation coefficients \(D_1,D_2,D_3\), its inverse coefficients obey
\[
 b_0=I,\qquad b_n=I\sum_{k=1}^{n}D_kb_{n-k}.
\]
For a square root use the absolute binomial coefficients \(1/2,1/8,1/16\), and for its inverse \(1/2,3/8,5/16\), applied to \(D/W\). Substitute these bounds into the exact first-jet formulas for \(P,A,V\), replacing subtraction by addition only for the majorant. No second time derivative of \(h\) or \(\gamma\) enters.

If \(C_f\) bounds the resulting third coefficient at every \(s\), Taylor's integral identity gives
\[
 \left|f(1)-f(0)-f'(0)-\tfrac12 f''(0)\right|
 =\left|3\int_0^1(1-s)^2\,{f'''(s)\over6}\,ds\right|
 \le C_f .
\]
This is the full remainder beginning at degree three, including all later orders.

## All angular modes and all time cells

The real grid has 512 points in \(X=3\theta\). Let \(M_f\) bound the same third coefficient on the full original strip \(|\Im X|\le.07158\). The actual remainder is real on the real axis and holomorphic on this strip; its square has modulus at most \(M_f^2\). Its normalized integral and grid average differ by at most
\[
 {2M_f^2\over e^{512(.07158)}-1}<3\,10^{-16}M_f^2.
\]
The last inequality is verified by 180 positive Taylor terms for the exponential with downward 160-bit integer arithmetic; the resulting exponential lower bound exceeds 8249755842740448. Consequently the sum of the grid averages of \(C_f^2\) and this alias allowance bounds the **full angular** \(L^2\) square, including every omitted mode. A separate tail entry uses
\[
 \|P_{\ge355}f\|_2<3.566\,10^{-11}M_f
\]
from the same strip. The genuine annular cut flux has independent full-angular and high-angular entries; no internal cut is introduced.

The common partition contains all original fit, scalar, quintic, metric-clock and compact-profile boundaries. Its cells cover all 4119 original elements without a selection mask. On each common cell the model is valid throughout time. Multiply its squared bounds by the outward length, sum in the containing original element, then sum the disjoint pieces. Both genuine cuts use the endpoint-containing cell bounds. All positive floating operations receive a relative buffer and an outward adjacent representable number; denominator subtraction is rounded down. The per-cell and accumulation guards of the original input reader remain active. Files record every element's squared three-slot bound, the cut entries, maximal denominator changes, parameter interval and complete source hashes.

The original complete polar Taylor bound stays separately payable. This result concerns the known path \(h,\gamma\); mixed terms involving the old response, its actual-coefficient change, narrow C2 sleeves, final polar restoration, the full inverse, strong recovery and uniform nonlinear iteration are separate obligations. The whole-path calculation does not assert a raw Gauss zero.


## Completed whole-domain certificate

All sixteen disjoint pieces succeeded in [run 48111684746](https://github.com/Rogerhu12/math-research-public/actions/runs/48111684746). They cover the 4119 original elements and 36,386 common subcells. The [receipt](2026-12-08-e68bc6c3-R607-complete-first-jet-cubic-receipt.json) pins every job, artifact, ZIP and inner array SHA-256. Adding their squared bounds with an extra relative \(10^{-8}\) buffer gives:

| Remainder slot | Full angular \(L^2\) | Entire material tail \(|j|\ge355\) |
|---|---:|---:|
| \(P\) | \(2.333817\,10^{-27}\) | \(4.795032\,10^{-30}\) |
| \(A\) | \(4.241264\,10^{-28}\) | \(8.727937\,10^{-31}\) |
| \(V\) | \(1.322329\,10^{-26}\) | \(2.722264\,10^{-29}\) |

The joint full three-slot norm is below \(1.344\,10^{-26}\). At the southern and northern genuine annular cuts the complete \(P\) remainder is below \(2.231797\,10^{-30}\) and \(3.896515\,10^{-31}\), respectively; their high tails are below \(4.594891\,10^{-33}\) and \(8.022258\,10^{-34}\). The cut covectors remain separate from the bulk norm. The largest relative denominator changes are less than \(7.858156\,10^{-10},1.731411\,10^{-9},2.435446\,10^{-7}\) for \(R,S,W\), far inside the imposed .01 limit. The original complete polar remainder is retained separately. This replaces the old selected-cell cubic obligation for the known path on the whole domain.
