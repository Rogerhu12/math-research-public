# R2750. Strict decrease under simultaneous refinement on the late peak of the fixed clock

Take the two degree-eight motions in the first two rows of R2738. Restrict **both** to the same closed interval $J_+=[5/8,2/3]$ with the stored ends. For the maximum absolute relative Gram eigenvalue over this interval and the entire closed material sphere, in ppb,
$$
 E_1(J_+)>566.448>557>E_2(J_+)>321.785 .
$$
This refines the positions from $(164,107,62)$ to $(244,142,69)$ and the clock partition from 26 to 38, keeping the three-layer initial surface and its metric unchanged. The lower test for $E_1$ is R2726 at $.6394674583333333$, in the restricted interval even though the original piece starts earlier. For $E_2$ take the R2726 calculation with the actual second-grid control array and the label $x=2^{-40}$ on the shoulder. The 640-bit test has error below $10^{-10}$ ppb relative to the reported value.

**Second grid, continuous upper bound.** The whole of interval 21 has $d_9=16$ in R2618. Carry out R2654 at 73 cosine nodes, using the *second* endpoint grid and the seven interior positions of R2714. The correction derivative now has angular frequencies through 137, so the two matrix degrees in angle are at most 306 after inserting the degree-16 frame. The radial degrees are unchanged. Use 96 radial and 544 quarter-circle intervals on the shoulder and 72 and 480 on the disk. The direct tests of $\sec(d\pi/(2N))\sec(306\pi/(4M))$ give upper factors $1.9,1.32$ on the shoulder and $3.15,1.62$ on the disk, in the order $d=54,33$. Keep the denominator price 1.266 at positive disk radii.

The correction contractions have lengths $10,6,138$. In the R2654 arithmetic estimate the product error on an entry is at most $3(10+6+138)2^{-53}\cdot 7(.251)$ plus negligible underflow. With the same coefficient and table exports and layer sums this remains below $10^{-12}$. The other contractions and the allowances $2\cdot10^{-7}$ for the frame and $8\cdot10^{-9}$ for the correction Gram comparison still apply. The largest checked cellwise bound at the time nodes is below $.45583$ ppm, including the original 7.71 ppb allowance. The polynomial degree for R2618 is at most 24. Hence the continuous bound in ppm is
$$
 \sec(24\pi/144)(.45583+.01371)+.01371
 <1.155(.45583+.01371)+.01371<.557 .
$$
This compares the true suprema. The estimate does not cover the other intervals.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/d5520a56b3c5b36581e662e35d528d84967fc465/.github/workflows/larger-6b811939-signed-real-peaks-in-the-second-and-third-space-time-grids.yml) · [Public run 48971552528](https://github.com/Rogerhu12/math-research-public/actions/runs/48971552528) part 0 for the point, with the R2726 row convention and SHA-256 of coupled-report.json. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/463fc54130811d06cc32a536216ef9e5e3c1baa9/.github/workflows/larger-6b811939-full-continuous-bounds-on-both-peaks-of-the-second-b-grid.yml) · [Public run 48971725950](https://github.com/Rogerhu12/math-research-public/actions/runs/48971725950) parts 0 and 1 for the whole sphere with the R2654 convention and final SHA-256 of coupled-report.json. The two programs check the input archives against the embedded hashes.

```
[21, 8, 0.6424354166666666, 0, 0.0, 0.9513899983942268, 321.78511250770487]
5f99aea8d121f3885838f747bc76492c6799d4a1f878f1932a07ecce039729e0
0 21 1044 0 [1043.0, 351.0, 3.1987407361470757, 3.2, 1.7892066321357292, 0.0006966120327743623, 4.666402221197082, 3.2815197239797434e-07, 0.013416395989673813, 0.000574968072519298, 2219877.0, 0.025491532380380245, 4.558229421073672e-07] 2b9cf41814280a5bcc7e3874eab9aa6c21e7ba610d583a19f94096daa4709e07
1 21 669 0 [668.0, 223.0, 1.1832427996397041, 1.1839549258101194, 7.190586993714548, 0.01232593031140352, 1.5580572307037608, 1.6060326097051994e-09, 0.022333368911089148, 0.0017597702292474343, 2598021.0, 0.0890640394605324, 2.828180303110523e-08] 7629acf639cd431fd09b2c73460455b27270f38b34d59bb912e8994e042be2cd
```
