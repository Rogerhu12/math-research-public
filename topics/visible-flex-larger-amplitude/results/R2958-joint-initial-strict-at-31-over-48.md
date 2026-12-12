# R2958. Strict whole-sphere refinement past the target at 31 over 48 on one joint initial surface

At the hard clock $t_*=31/48$ take the joint initial surface $X$ and the two successive physical fits $Z_3,Z_4$ of the [joint input construction](../notes/2026-12-12-joint-initial-surface-fine-stress.md). For the actual maximum over the whole closed material sphere and all directions relative to $g_X=X^*e$, in ppb,
$$
 E(Z_3)>1/35>.01>E(Z_4)>1/110 .
$$
Both use **identical** $X$. The fixed-input refinement adds the $(1229,768,92)$ layer to the positive position only. This crosses the threshold at the same clock at which R2802 found $.166389$ and $.029077$ ppb lower witnesses on two other inputs. Those inputs are separate.

**Exact objects.** Use the B layers of R2530. At zero add both the $.76$-graded $(46,33,27)$ field w and the $(434,284,83)$ field W on its stored knots, from part 0 of run 48982063191. At the positive clock use the B layers and that run's Z vector at $t_*$ for $Z_3$. Add the Z vector from run 48988349993 part 0 for $Z_4$. See the linked note for scripts, jobs and hashes. The stored time is the binary64 value. The second archive has identical w and M equal to the first W.

**Proof over the closed charts.** Apply R2698 to $g_X\pm10^{11}(Z_4^*e-g_X)$ on the common radial partition. The two new initial terms enter the same power expansion before exact Gram convolution. The angular frequencies are below 210 for each derivative. Use the $5\cdot10^{-20}$ tail, $2^{-84}$ rounding, component mass below ten, tested coefficient mass below 1000 and final reserve $2\cdot10^{-5}$ as there. The smaller margins after both interpolation and rounding are above $.00006974$ on 1278 shoulder cells and $.002224$ on 834 disk cells. Both signs give the upper claim and also positive definiteness by averaging.

For strict lower witnesses use the same computation at a single grid point, before subtracting the interpolation remainder. In local radial coordinate on $[-1,1]$ use the following points of the same shoulder partition with cells numbered from zero. The angles label the nearest program grid angle. At the indicated multiplier the **plus** form has negative minimum eigenvalue even allowing the rounding reserve.

Position|Multiplier|Cell|Local radius|Angle|Eigenvalue below
---|---:|---:|---:|---:|---:
$Z_3$|$35\cdot10^9$|415|.5|1.5033011721279284|$-.0616$
$Z_4$|$110\cdot10^9$|581|−.75|1.4664856332186729|$-.0022$

**A single embedded extension.** In $Y_R$ add $X-Y_R(0)$ and $Z_4-Y_R(t_*)$ with the respective continuous weights $(1-10^4|t-t_i|)_+$ for $t_i=0,t_*$. For these actual differences the R2818 spatial power sums give the following bounds in millionths. In the second row subtract the complete rational interior on piece 13 using its exact weighted cardinals, in addition to the two endpoint terms.

Time|Shoulder cells|Position|Radial|Angular|Disk cells|Position|Radial|Regular angular
---|---:|---:|---:|---:|---:|---:|---:|---:
0|478|.027|.416|.992|332|.013|.824|.214
$t_*$|1234|42.19|170.02|1018.56|812|2.44|15.70|3.43

The supports are disjoint. Adding the column norms in quadrature to the R2694 and R2742 allowances gives position change below $.000423$ from R2151 and derivative changes below $.00874,.00832$. Divide by $.22777,.86250$ from R2159. Along the straight homotopy the sine bound is below $.0384$, so the normal distance is below $.0385$. The surplus
$$
 .11476-.000423-(1.987947+2\cdot.3308)\,.0385>0
$$
gives embedding and the same focal reduction by R2694. This is a path continuous in spatial $C^2$ with $D_X<3.306939$ by R2506 and row zero. Each displacement loses below $.000846$ from R2151, leaving material displacement $>.6628>.2D_X$ and image change $>.06450$. Curvature and full-time metric control for this path are separate.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/5e668363da88eb34e07282ef50795182c0c8ee16/.github/workflows/larger-6b811939-both-fine-stressed-spheres-on-the-entire-material.yml) · [Public run 48997982571](https://github.com/Rogerhu12/math-research-public/actions/runs/48997982571) parts 0–1 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/aece0c63794f53fa7e257aa9daf5a059211b31e4/.github/workflows/larger-6b811939-joint-initial-derivative-and-moving-jet-changes.yml) · [Public run 48998573623](https://github.com/Rogerhu12/math-research-public/actions/runs/48998573623) parts 0–1, with the pinned inputs. Report SHA-256 in that order

```
7f3be9185151571f9fc595e64ea2d88088176a2d861e7520c7648f0ce6a17b4f
9f977dacd6a26cf04246c5cbc5e0092eec39f26d956bdc19d545adfde5b880d7
8e843ec2327e86bf8fcc7a0ce9efd8ac8cdca6b5742150f0ae5415bdd0f76d98
20eea33d60566b91f50e8f28485cd8af8461066f8d88d6341b22870f2ef91666
```
