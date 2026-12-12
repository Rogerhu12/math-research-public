# R2619. A surface-normal starting curve reduces the physical return cost on a complete shoulder ring

At $x=.25$ change the original physical starting curve by a graph $P+f n$ in the actual surface unit normal. For $B=n\cdot P_{qq},\ c=|n_q|^2,\ R=|P_q|^2-(g_0)_{qq}$, its angular Gram equation is $2Bf=R+c f^2+f_q^2$. The exact first variation contains no $f_q$ term, even for a radial cutoff. Use eight periodic fixed-point updates initialized at $R/(2B)$, then impose the radial Cauchy data and integrate both ways as in R2611. The samples below independently evaluate the three physical Gram components of the Cartesian positions. They do not require convergence of that scalar iteration to an exact fixed point.

Across the entire ring $.19\le x\le.31$, every positive-clock unconstrained development has held-grid peak below **.000146 ppb** at the fine resolution. A closed $C^2$ taper from the complete developed core $|x-.25|\le.005$ back to the old exterior lowers the worst of the seven positive-clock transition peaks from **15.556673 to 3.073201 ppb** when compared with the R2611 arclength starting curve and its .03 core. At the same .03 core width the surface-normal choice alone lowers that worst peak to 7.325363 ppb. Even with the narrower core, every positive-clock whole-ring maximum in this experiment exceeds its own original held-grid value.

| Clock | Original ring | Normal-start development | R2611 .03 core | Normal start, .03 core | Normal start, .005 core |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.000000 | 0.00000143 | 0.000003 | 0.000003 | 0.000002 |
| 0.015225380246798 | 1.523965 | 0.00014528 | 10.233788 | 5.210146 | 2.807063 |
| 0.5 | 0.410296 | 0.00006306 | 3.767844 | 2.043991 | 0.942496 |
| 0.972 | 0.321688 | 0.00008145 | 5.765195 | 4.759885 | 1.939151 |
| 1 | 0.545429 | 0.00010969 | 12.936416 | 6.721838 | 3.030526 |
| 0.07050112985249479 | 0.546739 | 0.00006035 | 4.770422 | 2.062460 | 1.072512 |
| 0.9288468826073166 | 0.454735 | 0.00007114 | 10.684564 | 6.070620 | 2.655290 |
| 0.9857955337261094 | 0.497033 | 0.00011683 | 15.556673 | 7.325363 | 3.073201 |

All entries are in ppb. Each is the larger measured value over the inward and outward halves. The initial mathematical field can be taken identically zero. The reconstruction at $t=0$ shows its floating floor.

The same run constructs a separate pure-normal candidate at every radial interpolation knot. Differentiating the angular equation gives
$$
 (2B-2cf) f_x-2f_q\partial_q f_x=R_x-2B_x f+c_x f^2.
$$
Use eight further angular updates. Interpolate the resulting actual $fn$ and $f_xn+fn_x$ by radial quintics with shared second derivatives. This gives spatial $C^2$ even when the surface normal of the piecewise native body has less regularity at a radial knot. The stored tables include the pure-normal candidate, two .03-core tapers, and eight alternatives that either taper the Cauchy field directly or pass through this normal field. Within the eight alternatives the .005-core direct gate has the smallest complete-ring fine maximum at every listed positive clock. All gates are applied to true 3D positions before computing their Gram matrices. Each reported path here is a finite-clock physical candidate, with no continuum bound on the resulting exterior correction.

Reconstruct with angular counts 144 and 224 and 48 and 96 steps per radial side. Audit at the shifted angles and all radial quarter steps as in R2611. [Public run](https://github.com/Rogerhu12/math-research-public/actions/runs/48960595757) · [Immutable program](https://github.com/Rogerhu12/math-research-public/blob/aff004ea813c4fca95db7bb464e1ef020a8b58dd/.github/workflows/larger-6b811939-surface-normal-and-cauchy-gluing-on-a-full-physical-ring.yml). The eight JSON SHA-256 values in table order are

```
0cf58ce60c807e4e032ff45d6efb839de367cfae0794854e129f9df1dc2a61fd
eeb0bfd0d458cfa1b039af94fceb75e212586fd7536e548ede12105d65d4def3
2c82b6e84a7479715f3cb13f131cf7a3f7a1a514556963b1b3507032874c69d5
99f648a8ba1c34c18f4cadd4eb95d5c134474a9d715747d412f60640d6490daa
300cd36cf8a84e64f035ffb90fd9d4f92bcc41c45fd3f744e7120979bce002f6
e25d3f8c0ebc0fb9fab7501a8ea1014b0626c16a3b9d6a954b6f9d0f3637685f
d2fce847f51665cd57c62eaa6511120cbb0e3303f15203b1087ee5d781e35fe9
adf6c1192e6c030404feb721ff50bfc13df3dbb261b6e67bb60b8f33882c4f12
```
