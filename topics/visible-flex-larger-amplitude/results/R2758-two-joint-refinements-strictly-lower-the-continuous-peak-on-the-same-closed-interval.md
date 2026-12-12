# R2758. Two joint refinements strictly lower the continuous peak on the same closed interval

**Two simultaneous strict steps.** Restrict the three degree-eight motions in R2738 to the same closed set $I=[5/8,31/48]$ with the original binary64 endpoints. In ppb, their maxima on $I$ over all positions and material directions satisfy
$$
 E_1>566.448>557>E_2>321.785>10.3>E_3>.78190 .
$$
This is a comparison of exact suprema. Both changes refine the radial meshes on the two charts, the angular frequencies and the clock partition, on the same B material sphere. The spatial meshes and numbers of positive clocks are as in R2738. The first two bounds follow from R2750 since its two peak witnesses both lie in $I$. On the third mesh, keeping its endpoints and taking alternate interior controls gives the quartic, with error **above 59.482 ppb** on $I$. Thus raising the degree from four to eight on that mesh is also a strict improvement. The result is local in time and the upper bound is still above the solver tolerance.

**Upper on the third mesh.** Here $I$ is exactly interval 36. Use the full third-grid endpoint fields of R2606 and the seven interiors of R2738. At the 41 cosine nodes of R2618 one has $d_9=12$, $h=8$ and maximum degree 20 in the approximate correction Gram. Use R2654 on every common radial cell. The highest angular frequency in the derivative is 165. Both matrix degrees are at most 362, while the radial degrees stay at 54 and 33 after clearing denominators. At $N=72,M=480$ the factors $\sec(d\pi/144)\sec(362\pi/1920)$ are checked below $3.15,1.62$. The extra factor on the positive radial disk cells remains 1.266.

Use the direct correction estimate of R2706. The combined row mass is below .013, the frame mass below 4.8, and the absolute sum of the seven interior coefficients below six. With $10,6,166$ contractions the error from products in a correction entry is at most $3(10+6+166)2^{-53}\cdot7(.0131)$ plus negligible underflow. The R2706 export and layer sum estimates still fit the $2\cdot10^{-13}$ entry reserve. The initial matrix defect with the arithmetic and extension factors is below .09. The sampled transformed correction norm is below .00176. Consequently $|dV(v)|<.0045$ on the whole sphere at each node for $g(v,v)=1$, and below .0064 on $I$ by the cosine factor. Allow $.013$ ppb each way in replacing the background derivative by its degree-twelve approximation in the cross term.

The largest sampled $\|H\|$ is below 1.294 ppb. Discard the last diagnostic column and allow .5 ppb in the direct comparison, as in R2706. The original motion contributes less than 4.51 ppb, by R2292 and the factor 1.038 of R2558. The final price in ppb is at most
$$
 1.415\left(\frac{1.266(1.62)(1.294+.5)}{.91}+.013\right)+.013+4.51<10.3 .
$$

**Lower tests.** Apply R2726 with the indicated degree, the same physical displacement secant and the R2738 array sampled at stride $8/h$. The quartic label is the displayed value plus $2^{-40}$. The degree-eight label is its displayed value **minus** $2^{-40}$, as it exceeds $.8$ in the point evaluator. At 640 bits the absolute discrepancy from each reported value is below $10^{-10}$ ppb.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/d5520a56b3c5b36581e662e35d528d84967fc465/.github/workflows/larger-6b811939-signed-real-peaks-in-the-second-and-third-space-time-grids.yml) · [Public run 48971552528](https://github.com/Rogerhu12/math-research-public/actions/runs/48971552528) part 2 for both witnesses with SHA-256 of coupled-report.json. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/d9e3db0aef8cb8dc00675b0c592e08ff38f75fb6/.github/workflows/larger-6b811939-the-full-physical-time-and-sphere-on-the-third-b-grid-at-both-peaks.yml) · [Public run 48971834449](https://github.com/Rogerhu12/math-research-public/actions/runs/48971834449) parts 0 and 1, with the R2654 row order and SHA-256 of coupled-report.json last. Both programs verify the archived input checksums.

```
[36, 4, 0.631634375, 0, 0.001680577559146116, 0.9704434984228963, 59.48205008930168]
[36, 8, 0.6378843750000001, 0, 1.6409703524926336, 1.477151990937379, 0.781909822613452]
d7e9a5701a84c5cc5e0692faaa3a925b63e803da4a33fbbd3440deedb0119d75
0 36 1234 0 [1233.0, 351.0, 3.199370368073538, 3.2, 1.7892066321357292, 0.001078191101573998, 4.666409457065197, 1.2938081735512384e-09, 0.013414122062538114, 0.0005948186990958664, 1474734.0, 0.04225511449699506, 2.3230612957948623e-08] 891a3817e4349e9e8d27034ee88190c047581b32140fb5f52eda848484bfd3f5
1 36 812 0 [811.0, 223.0, 1.1835988627249119, 1.1839549258101194, 7.190586993714548, 0.012199641353655293, 1.5580576210394261, 6.56240658293142e-10, 0.019549004990798258, 0.0017597702292474343, 1474737.0, 0.07796027458280436, 2.6728720408884023e-08] 66887ac1d9fae4f03c65167f5e8b142c9e338523c08d5a253aaae85186ff05ed
```
