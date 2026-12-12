# R2246. Aligned radial knots in a shared physical initial basis

**Numerical experiment.** The six initial bodies below are distinct. Start with R2151 and use a coarse quintic position space for a shared initial change. For the two radial coordinates use the same knot law
$x(s)=R(s-c\sin(2\pi s)/(2\pi))$, $s=j/n$, separately scaled to the chart. The moving space subdivides the parameter intervals of the initial space by an integer factor. This aligns every coarse interior knot with a moving one. These levels use a common material and seam but only the positions at the specified clocks are fitted.

At each radial Greville site sample the initial normal at the nearest fitting row, reversing its sign on the disk. Multiply its Cartesian components by the even cosines indexed $0,\ldots,L_0-3$, project each component into its permitted longitude space, and remove constrained rows. Use the left singular vectors above singular value $10^{-4}$ site by site, followed by the nullspace of the fixed waist evaluation. This produces the shared position directions. The moving positions keep their full independent band. Use the R2230 curvature cuts inside the Schur step and up to six R2198 quadratic projections within a factorization. Each section accepted eight factorizations. The last four reweighting exponents are $2.4,2.8,3.3,4.1$.

Audit each metric against its actual changed initial position on a shifted grid with seven radial probes per moving cell at offset $.213$ and $4L+9$ shifted longitude probes plus the axes. The table includes time zero in the count. Positive times use the R2198 prescription.

|Section|Initial counts|Subdivision|Moving longitude count $L$|$c$|Times|Peak ppb|Time|Max curvature|Max shift in $10^{-6}$|
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|0|18,12,13|6|42|.46|18|.333632|.51953125|3.014089|116.62|
|1|20,14,15|6|47|.58|20|.481018|.985471|3.013971|85.56|
|2|25,16,15|5|48|.58|21|.566812|1|3.014083|80.38|
|3|21,14,14|7|54|.71|22|.305644|1|3.014007|64.00|
|4|16,11,19|8|50|.64|22|.385782|1|3.010964|45.37|
|5|26,17,14|5|51|.67|25|.353851|.992404|3.014005|64.50|

Every peak is on the disk within .0051 of its outer normalized radius. Five are on the longitude mirror $\pi/2$. In section 3 the worst time is the terminal one, at normalized radius .9949884562596618. The sampled position cap in R2194 is missed by sections 0, 1 and 2. Sections 3–5 meet that sampled test as well as its sampled principal curvature condition. These measurements leave the length and continuum tests open. For section 3 the initial position and all 21 moving coefficient arrays are retained for independent time and material refinement.

[aligned.py](../scripts/r2246/aligned.py) prints the SECTION 0–5 computation for the R2162 environment. [Run 48902020911](https://github.com/Rogerhu12/math-research-public/actions/runs/48902020911), ZIP identifiers and SHA-256.

```
Tile 0 16588325800 15569803b6f7f7b038a38ee3d00b479a622380170e2f6f11f506434340193d13
Tile 1 16588957742 b1a405d355f44ff14a7e8458479a6575b8997ee8c0358618a891458afeb2980d
Tile 2 16589935281 eb88bec088e854a3eba8a29f87792e1750eecc6c3a33af4c06932cd1a58c7252
Tile 3 16587483860 4853291a58d2857793a65d10c609cb7e33f385aa0a736aeffdd17fba72ee40a7
Tile 4 16587343089 0412a0168b89f07af4d43562d205ac8a8129c851527971ace38686f24c0972ee
Tile 5 16588148149 9927563bd544d72d2959b5a2cc5a1a4c43fe2aabe49f8d26a15c164dc7b4f469
```
