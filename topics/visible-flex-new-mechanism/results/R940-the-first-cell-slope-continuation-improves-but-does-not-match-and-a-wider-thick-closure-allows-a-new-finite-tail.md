# R940 — The actual first-cell slope continuation improves the mismatch but remains unsolved; a wider thick closure fits a changed finite installation

## The real returned first-cell profile

Run **48358216064 / J148497217043** froze the actual thirteen-control cap from48353947613 and varied nine coefficients of the physical log slope inside the first broad Morse core. It recomputed the cap's actual cut lines,3.8957716902598327 and29.205903247223766, and used exact unchanged entry and downstream endpoint germs.

The initial two-sided modal residual at X=.75 was
(-.35535974494617834,-.8544851070607241).
The first180-iteration stage and second160-iteration stage both reached their iteration limits. Their proposals were feasible on the working physical grid and were both accepted at full fraction. Every evaluated proposal was retained.

The actual final nine log-slope controls are:

    [-4.689121214599627, .23819997411982952, -1.1665296225651645,
     -1.8329798067612693, 1.6187521872474173, -2.3940196423749542,
     .5860779867396231, -2.974987092410481, 1.5930393761318706]

The independent true-ODE residual is

\[
 (-.09265224804476102,\ .0004939810738051054).
\]

The independent Jacobian singular values are313.95128225488537 and.053080749429173. Three true directional derivative checks at the initial profile differed from finite differences by at most2.36e−11. The separately integrated physical radius differed from the high-precision special-function definition by at most1.23e−15 on its independent check grid. Entry grids192 and384 printed the same normalized endpoint lines at float precision.

No subsequent true Newton correction was accepted. The source retained all24 attempted fractions, from1 down to2^(−23), including their controls and violated physical budgets. This resolves the rejected-proposal omission of the older cap-only source; it does not resolve the modal equations.

## Independent physical prices and their limits

The complete controlled core height is.010823526243932301. Charging the old directed whole-tail upper bound for everything outside the controlled core gives the conservative numerical total2.5749416656331037; the independent height quadrature differs from the working one by−1.15e−13.

On32769 independent core points:

| Quantity | Actual value |
| --- | ---: |
| Maximum slope |.10874119768831132 |
| Maximum absolute raw slope derivative |2.450031806852340 |
| Maximum meridian principal curvature |2.435025049574466 |
| Maximum parallel principal curvature |.08873671502294354 |
| Minimum log multiplier |−8.398389530422747 |
| Maximum log multiplier |1.3555643766986436 |

The raw derivative slightly exceeds the chosen2.45 working limit, so the independent sample-gate flag is false. Raw derivative and principal curvature are different quantities; the reported meridian principal curvature is below2.45. Neither sampled fact is a continuous geometry certificate. The frozen cap itself still needs its changed-profile continuous certificate.

The result is a real improvement in a new physical direction, but remains a failed match. The complete-tail prices in
[R940 — full finite-tail transition costs](R940-full-finite-tail-prices-expose-the-transition-cost-omitted-by-head-only-modal-prices.md)
also prevent using the old downstream tail's head-only prices as a nonlinear amplitude argument. This returned profile is retained as an actual result, not retried unchanged.

## A complete geometric class for a different finite installation

The same complete rolling-circle and outward-shell argument used for the earlier wide-head reference also proves the following class. Retain the original rising ramp and the stated platform lower bound nu≥.95. Require

\[
 R\le1.52,\qquad H\le2.553,\qquad
 w\ge0,\qquad |\nu_r|\le2.49,\qquad
 0\le u(r)\le.01\quad(r\ge1).
\]

Use normal shell radius rho=.4, radial rounding eta=.001 and core-shell height H_0=.01. Then rho·2.49=.996<1 gives the same complete reach bound. The entire closed diameter is less than3.971:

| Complete distance case | Proven bound |
| --- | ---: |
| Upper to upper |sqrt(4·1.52²+2.553²)<3.971 |
| Shell to shell |2(1.52+.4+.001)=3.842 |
| Upper r≤c to shell |49/60+sqrt(1.542²+(2.553−1/150)²)<3.794 |
| Upper c≤r≤d<.583 to shell |.4+sqrt(2.104²+2.588²)<3.736 |
| Upper d≤r≤1 to shell |.4+sqrt(2.521²+2.143²)<3.709 |
| Upper1≤r≤R to shell |.4+sqrt(3.041²+.42²)<3.470 |

All are strict comparisons of positive rational squares. The original ramp and platform consume more than.82 height before the third region, so its upper graph height is below1.733; this gives the2.143 vertical bound in that row.

Thus

\[
 \boxed{\operatorname{reach}\ge.4,\qquad D_0<3.971,\qquad
        .4-D_0/10>.0029.}
\]

This is a complete conditional reference class. It does not certify membership of the failed first-cell profile, whose conservative height exceeds2.553. It permits a different finite tail with small height and more radial room, while keeping the actual frozen cap.

## A physical finite-layer continuation

The next construction replaces the problematic finite Morse installation by actual positive smooth slope layers, before rejoining the literal Morse tail at cell7. Its two state variables are

\[
 v=f/r^m,\qquad z=r^m w(f_r-mf/r),\qquad
 v_r=z/(wr^{2m}),\qquad
 z_r=-m(m-1)wr^{2m-2}v.
\]

A low-slope interval changes v; a high-slope interval changes z. Their full smooth transfer and internal field derivatives will be evaluated, rather than inferring field cost from an endpoint normalization.

The prepared actual definition uses512 finite cells,
h_n=.09/n² and H_n=10^(−4) exp(1−sqrt(n)).
Its low level is L_n=H_n(h_n/r_n)². Each cell has a low plateau of width h_n, a smooth logarithmic rise of width h_n/2, a high plateau of width h_n, and a smooth logarithmic fall of width h_n/2. The entry preserves the actual original falling germ, and the final bridge must preserve the actual positive Morse7 germ, including the sub-ulp physical interval. Lambda7 is fixed to1e−7 and the already proved later ratios and literal deep joins remain unchanged.

This is a new finite physical input, not a claim that an ideal discontinuous transfer is an embedding or an all-angular inverse. The complete infinite-tail derivative upper bound, actual matching, changed reference geometry, and nonlinear construction remain separate obligations.

## Actual native receipt

Trigger **7cb00e921194801fc2a0cd5b752a20a1f1f69642**.
Source scripts/r940_change_the_first_wide_morse_cell_log_slope_while_freezing_the_actual_cap.py,
blob **a41bf74d2b7dd6155371e3a363dc9b07ac3ea55b**.
Input computations/20261209-first-wide-morse-cell-log-slope-with-frozen-actual-cap.json,
blob **94ca3f7d8750ee85826c2024cc500e1383515abd**,
SHA256 **52464f89a28cba8612b578ce5a425b756476e9cfb5c28a95307fe5566813fd9d**.

Artifact **16310273563**,1226647 bytes,
SHA256 **7641a2e492913ded29f4f197ab16028251339e4b127eb425715083c6a74dc967**.
Report SHA256 **7802e6529e93209c4dbb2aadf10bec890525bffbcab7780cce2f9a20e801e59d**.
The532-proposal history SHA256 is
**ebd9cde74ef3060a3ff78956e570a62f27eb48abc1e77d217885bb2c8a71d524**.
Actual NPZ1128661 bytes, SHA256
**1ffae0f8a22a6fdc89055745c3dba5d4fa8e57fcc268ddcfbdd840cd3dfaf2e7**.
Scientific runtime218.798051074 seconds. All generated proposal and array data remain native artifacts.
