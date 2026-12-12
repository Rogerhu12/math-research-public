# Thirty-two of the new short cubics certified at 161 ppm on the seventeen-pose metric

**Proved.** Take the physical sphere and the one fixed middle metric $g$ of the [third correction at seventeen times](./R940-seventeen-closed-poses-strictly-improved-on-the-same-center-to-127-ppm.md). There are new spatially $C^2$ cubic connections, continuous in that topology, on
$$
               36t\in[4,9]\cup[14,22]\cup[27,32]
$$
such that **throughout** these intervals the full material error is strictly below $161$ ppm and the embeddings have reach at least $.298648$. This certifies 16 first-half cubics and their 16 exchanged partners. We specify the common construction for the other intervals as well, leaving their verification separate.

## Exact physical positions

For consecutive time labels $i,j$ among $0,2,4,6,9,11,14,16,18$ let $X,Y$ be the full third-level positions, and $s=(36t-i)/(j-i)$. For any two spatial maps and two fields write
$$
        L(X,Y,A,B;s)=(1-s)X+sY+4s(1-s)(A+(2s-1)B).
$$
Use the two old $40$-angle fields $A,B$ from the corresponding port of the [sixteen-interval solve](./R940-one-thick-closed-sphere-motion-on-sixteen-cubic-time-intervals-at-764-ppm.md), now on the new endpoints. Form the five physical positions
$$
        Z_w=L(X,Y,A,B;w/4)+Q_w,\qquad w=0,1,2,3,4,
$$
where $Q_0=Q_4=0$ and the interior offsets are the three $80$-angle fields of the quarter solve. The actual path on the $w$-th subinterval is
$$
        L(Z_w,Z_{w+1},U_w,V_w;4s-w),\qquad 0\le w\le3 .
$$
Here $U_w,V_w$ are the **last two** entries of each triple from the short solve. The first entry was an intermediate quadratic control. Only for $(i,j,w)=(0,2,3)$ use the two fields from the [separate repair](../notes/R940-actual-two-sided-projections-on-physical-motions-with-fixed-metric-and-nonzero-width-collars.md#an-independent-repair-strictly-inside-the-fourth-subinterval) in their place. This repair lies outside the intervals proved here. Use the signed quarter exchange and time reversal on the second half. The middle map has the extra symmetry for this join.

* [Quarter positions](https://github.com/Rogerhu12/math-research-public/blob/5079614698746a160f311087319fc7c87175b8f6/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5079614698746a160f311087319fc7c87175b8f6/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48974729167, archive 16619333440 SHA-256 3333b3aa54d91bd271804064e4bac09fb368306274a1f5eb7440bd337c95a633.
* [Short cubics](https://github.com/Rogerhu12/math-research-public/blob/c3b6e5d384c77c291b1d00b4ded57640c2103b70/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c3b6e5d384c77c291b1d00b4ded57640c2103b70/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48980876759, archive 16622131412 SHA-256 a8d11ffbabd1fce24ea5c53b3ce4e3d02ffb09e4345b115c36d2f8d4c8ef148c.
* The file suffix $l$ for both new solves and the original port number $p$ are in the table. All SHA-256 values of quarters-$l$.npz and short-$l$.npz are in the parameter file of the verifier, in the arrays named subfiles and shortfiles. Original ports and exact parent fields are in the two cited proofs. All increments use the recorded binary64 coefficients as exact dyadic values after parent scaling, the nominal decimal knots and the signed cubic operators of the third-level proof.

| $l$ | $i,j$ | $p$ | covered here |
|---:|:---:|---:|:---:|
| 0 | 0,2 | 2 | separate |
| 1 | 2,4 | 4 | separate |
| 2 | 11,14 | 6 | separate |
| 3 | 9,11 | 0 | separate |
| 4 | 4,6 | 5 | yes |
| 5 | 16,18 | 1 | yes |
| 6 | 14,16 | 7 | yes |
| 7 | 6,9 | 3 | yes |

These linear combinations preserve the mirror jets and the required order of vanishing at the poles. The pole jets of the corrections vanish through order two, so the positive pole heights interpolate between those of the original poses and exceed the tube radius. Every junction evaluates the very same physical map from both sides.

## Interval computation

[Spatial and time verifier](https://github.com/Rogerhu12/math-research-public/blob/8a5740b884f500b1136ed040b09dae85bff412fd/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8a5740b884f500b1136ed040b09dae85bff412fd/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48989837738, archive 16629755959 SHA-256 1dd81e55e05a575449f497901e1c3e55ea6917c05a06a05a0e3acfae5144e75e, disks.json SHA-256 611c0c642ef2093babde6dc6cf527ce8548124c9df227cadf265b77f053388b2. Its half-open index range $4\le l<8$ includes every interval marked yes. It uses 240 equal panels per quadrant, the common 70 radial spans, angular Taylor degree 17 and all $24,40,80$ correction levels. The coefficients of each $Z_w$ and its spatial jets are formed first in these spatial polynomial bases. This preserves cancellations when the actual Gram is formed.

The four time Bernstein controls on each short interval are $Z_w,(2Z_w+Z_{w+1}+4U_w-4V_w)/3,(Z_w+2Z_{w+1}+4U_w+4V_w)/3,Z_{w+1}$. Subtract the unchanged degree-zero-in-time metric from the degree-six time Gram. The exact conversion uses seven evaluations at $j/6$ and the inverse Bernstein matrix in ball arithmetic. Apply the angular, radial and time subdivision argument and rounding enclosures of the sixteen-interval proof to these controls. Require positive definite matrices $.000161 g\pm H$ for every local time Bernstein coefficient $H$ of the Gram difference, together with positive area, positive height derivative, the cylindrical radial inequality and both signed focal inequalities at the stated physical radius. Pole divisions are made before enclosure. These tests imply the full tube and embedding by the [cylindrical criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md).

The run completed all 240 panels with **490,170,199** accepted leaves, maximum time depth ten, additional radial depth thirteen and angular depth eight, with zero uncovered cells. This proves the displayed intervals without any assumption on interpolating errors between sampled times. The omitted intervals affect the full path and its two simultaneous displacement tests.
