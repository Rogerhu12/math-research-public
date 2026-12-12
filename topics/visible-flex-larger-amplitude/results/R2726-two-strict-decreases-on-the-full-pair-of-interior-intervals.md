# R2726. Two strict decreases of the actual maximum over both high intervals

**Comparison in continuous time.** Let $I$ be the **union** of intervals 8 and 13, numbering from zero in R2586. For the same fixed B initial surface and $g$, write $M(Y)$ for the maximum in ppb of the physical relative spectral Gram discrepancy over all material points, all directions and **all real times** in $I$. Let $Y_8,Y_{16},Y_R$ be the R2586 degree-eight, R2642 degree-sixteen and R2682 third rational positions. These agree on the endpoints. We have
$$
 M(Y_8)>566.448>350>M(Y_{16})>125.586>20>M(Y_R).
$$
These are two actual decreases. This argument would extend unchanged to all of $[0,1]$ if the common remaining 24 pieces have maximum below $125.586$ ppb. Their bound is a separate calculation. The last upper bound here is still far from $.01$ ppb.

**Upper bound for the last interval of the pair.** R2654 and R2662 already bound $M(Y_{16})$ by 350. R2706 bounds $Y_R$ by 16 ppb on interval 8. On interval 13 from the stored $.622$ to the stored $2/3$, take all 101 coarse phase nodes of R2686 and use the same directed and floating computation as R2706. The third fit satisfies the same $D>.0019$ and absolute interior cardinal sum below 25 at all test times. The largest combined coefficient row mass is again below $.013$ and the maximum frame mass below $4.8$. The sampled transformed correction has Frobenius norm below $.00176$ and the extended frame defect is below $.09$. In particular all entrywise and product error allowances of R2706 still apply. The direct measured transformed symmetric correction $H$ of R2706 has maximum below $3.144$ ppb on the grid. As there, discard the final diagnostic column. Its replacement uses $.5$ ppb of absolute arithmetic reserve.

The entire correction price at test clocks is at most
$$
 1.266(1.62)(3.144+.5)/.91<8.24
$$
in ppb. For the tangent itself the R2686 factor gives $|B|<.0064$ in each unit direction for all times, so the same $.013$ ppb reserve applies each way for the cross term with $A_9$. The numerator degree over $D^2$ is now at most $17+1+2(16)=50$. Extending by phase and adding the original drift once gives
$$
 1.415(8.24+.013)+.013+7.71<20 .
$$

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/0a0de686923e2b36d2b8332db870c22d68e5ff68/.github/workflows/larger-6b811939-rational-slabs-on-the-entire-sphere-with-exact-cosine-phase-controls.yml) · [Public run 48967313230](https://github.com/Rogerhu12/math-research-public/actions/runs/48967313230), parts 2 and 3 with the row convention of R2706. Last column is SHA-256 of coupled-report.json.

```
2 13 965 0 [964.0, 351.0, 3.1974814722941507, 3.2, 1.7892066321357292, 0.0006929722873910498, 4.666424739549786, 3.1429186467588468e-09, 0.013409320006384506, 0.0005750393483247319, 2248278.0, 0.0422399880201112, 1.3060135441921506e-08] 61f99452f6fa33a4ac42e2c5bdf67ced1ba7ec032cecf6d2808ffd743332894e
3 13 634 0 [633.0, 223.0, 1.182530673469289, 1.1839549258101194, 7.190586993714548, 0.012325930311403518, 1.5580572307022096, 6.44806511725751e-10, 0.022335311171498826, 0.001759605937384064, 2866530.0, 0.08907178500082015, 9.241658398541622e-09] b43f8ff084e0004821d1e13597415bff01366c0b6efff58d52b50e7f088e7e31
```

**Lower bounds.** Use the exact R2586 or R2642 control array of the indicated degree, taking the physical endpoint displacement secant and evaluating the cosine cardinal expansion of the *interior displacements* with $1-2(t-a)/(b-a)$ at the given binary64 time $t$. No rounding of the original normalized time is used in this evaluation. Apply the R2678 generalized eigenvalue formula directly to the real tangent expansions of the initial and moving positions. The listed radius label $x$ is increased by $2^{-40}$ before evaluation. Both points are on the shoulder. The first is within $2^{-40}$ of the waist, where there is no ambiguity about the segment. All stored numbers here are binary64 and the final absolute errors at 640 bits are less than $10^{-10}$ ppb.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/9695eec8cfcf89224d28d7059e54a7f45ee06f1a/.github/workflows/larger-6b811939-separating-the-real-interior-peaks-by-material-directions.yml) · [Public run 48968979344](https://github.com/Rogerhu12/math-research-public/actions/runs/48968979344), parts 1 and 2 using the R2586 and R2642 inputs and the indicated signed calculation. Rows give interval, degree, time, chart, $x$, angle and ppb. The last lines are SHA-256 of coupled-report.json in part order.

```
[13, 8, 0.6394674583333333, 0, 0.0, 0.9497633572502434, 566.4483249436316]
[8, 16, 0.37080092592592595, 0, 0.0017543344419602787, 0.7238987367818442, 125.58652300234853]
92868f9fbc0a7743ca248a501edc5d4056d5d69d28bb5e44e4caea08378df87d
c2db3821fc290d6937d6589acda66609ceb98285a69b26541fffbcb87e87bc74
```
