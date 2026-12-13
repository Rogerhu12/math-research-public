# R3161. Fifteen accurate positions on one thick motion and an interval around the R2645 midpoint

Keep the R3162 motion with the R3157 extension. Let $m$ be the stored midpoint $b+(c-b)/2$ of R2645, with $b=.703125,c=.735$ interpreted as binary64. Add the exact R2645 position at $m$. The error relative to the same R2698 metric $g'$ is below $.01$ ppb throughout
$$
 [m-2^{-34},m+2^{-34}]
$$
for all material points and directions. Across the larger interval $[m-2^{-18},m+2^{-18}]$ the marked half-distance decreases strictly, with forward speed between $.65746601$ and $.65746681$. The same path is continuous into spatial $C^2$ through embeddings of reach $>.3307>.1D'_0$ throughout $[0,1]$, retains $\delta_{\rm mat}>.66289$, $\delta_{\rm E}>.06459$ and has global error below $21.80$ ppb. All fourteen earlier prescribed maps, the accurate R3157 and R3153 intervals and the R3126 terminal interval are unchanged. Uniform accuracy between the new and earlier intervals remains open.

## Actual chords

Use $F$ from R2645 exactly, including the frozen derivative rows of its archived formula. On either side put $f=m\pm2^{-18}$ and take $B(f)=Y_R(f)$ on piece 16 of R2874. At time $(1-s)f+sm$ use
$$
 M_s=(1-s)B(f)+sF,\qquad r=\min(1,s/(1-2^{-16})).
$$
Apply the R3162 change of material labels at fraction $r$. The fraction zero at $f$ matches the unchanged motion, and one gives the identity, so both ends fit. The R3162 spline field has the same reflections as the six-distance normal. Therefore the modified ray origin in R3106 and the unique intersection are equivariant under the two reflections fixing the horizontal axis. As in R3085, continuity fixes the two common fixed marks individually. No dilation is used.

By ball evaluation of the native amplitudes, the spectral sums and the horizontal spline columns at the marks, the half-distance lies between $.88719266306$ and $.88719266307$ at $m$. Subtract before dividing by the width. The two rates of decrease from left to right lie in $(.65746680,.65746681)$ and $(.65746601,.65746602)$ respectively. The positions of these opposite marks remain on their original rays, so each rate is constant on its own chord.

## Whole-sphere geometry

Use the R2710 test on $F$ for both curvature signs at $k=3.02378$. The radial and angular interpolation charges and final $2\cdot10^{-6}$ reserve leave these strict lower bounds.

Chart | Cells | Stretch | Signed margin
---|---:|---:|---:
Shoulder | 1234 | .21736 | .00011724
Disk | 812 | .81765 | .29383

Subtract the complete positions to form $D=F-B(f)$ separately on the two sides. Use the R3153 subtraction before summing absolute local powers and harmonics, with the two polar cancellations at the origin and the disk rescaling away from zero. Include the mixed Hessian entry twice. The following upper bounds hold for the actual differences.

Side | Chart | Position | Differential | Hessian
---|---|---:|---:|---:
Left | Shoulder | $.000004192$ | $.000016611$ | $.0007455$
Left | Disk | $.000001065$ | $.000007974$ | $.003739$
Right | Shoulder | $.000004292$ | $.000016760$ | $.0007446$
Right | Disk | $.000001095$ | $.000008112$ | $.003744$

On the same cells verify $g-2\cdot10^9(dD)^TdD>0$ for the original B metric $g$ by the R2698 integer convolution with radial tail below $5\cdot10^{-20}$, entry rounding within $2^{-84}$, tangent coefficient mass below ten and $2\cdot10^{-5}$ reserve. This bounds $|dD v|$ by $.000023$ on unit vectors of **every** segment metric, by the triangle inequality and the B bound $16.2$ ppb.

Adding the table to R2798 at $f$ fits the R3157 nonlocal budgets. Both Hessian norms are below 400 by R2778 with disk scaling and the table. Apply R3010 at $3.02380$ to the physical chords. The loss in either signed form is bounded above by
$$
 s(1-s)\big(3.02380(.000016760)^2+.000023(.003744)+600(.000023)^2\big)
 \le 5\cdot10^{-7}s(1-s).
$$
The term is absorbed by the B contribution alone, using the R2986 piece 16 margins $.0000654,.2204/(17/16)^2$ with weight $1-s$. This gives both curvature signs throughout, hence the required tube. Relabeling preserves the images.

## Metric and width

On $1-s\le2^{-16}$ the labels are unchanged. Against $g'$, R2645 costs below $1/180$ ppb, while the B endpoint costs below 185 ppb by R3026. The signed difference test and $|g'-g|_g\le1/6000000$ bound the quadratic term by $.501s(1-s)$ ppb. Thus the price is below
$$
 1/180+186\cdot 2^{-16}<.01
$$
in ppb throughout the stated neighborhood.

For every $s$, the R3026 straight initial metrics satisfy $\|g_r-g_s\|_g\le(1/6000000+10^{-14})|r-s|$ with $|r-s|\le s/(2^{16}-1)$. Against $g_r$ the pretransport error in ppb is therefore below
$$
 \frac{16.2(1-s)+.006s+.501s(1-s)+168s/(2^{16}-1)}{1-1/6000000-10^{-14}}
 <16.201.
$$
This fits R3162. More sharply, R3166 allows $12.19$ in place of $16.2$ in this last display. The new numerator is at most $12.19$ since $.006+.501+168/(2^{16}-1)<12.19$. Multiplying with the R3162 transport factor of cost below $9.6025$ ppb gives less than $21.80$ ppb as asserted.

[Shoulder verifier](https://github.com/Rogerhu12/math-research-public/commit/de4805db864467a80997b2cbff512ac593bf0726), [run 49064691217](https://github.com/Rogerhu12/math-research-public/actions/runs/49064691217) parts 0 and 2. [Disk verifier](https://github.com/Rogerhu12/math-research-public/commit/b4662a3d95405af4bcbe14bf761d045ed20391c1), [run 49056386914](https://github.com/Rogerhu12/math-research-public/actions/runs/49056386914) parts 1 and 3 only. The left pair also checks the common endpoint curvature. The right pair is used only for differences. Report SHA-256 in difference table order

    caff1c0d548be6ccd771302534d685d80307d132f65b8b148cead10470c35992
    c0d6bd8b934370e0e0a42a55b4a73927223d9640ce17c85820e459f25a1ed6a6
    e12af7cc71e1c74787060e97e1533ab787d10723c18b0e0a60033c1e8d1a56e6
    14786cbc0313014231bc7b37e0f6580062b8d1c032b1cc56bad94cb4f7adc0b8
