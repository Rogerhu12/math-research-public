# R3238. A full terminal refinement with all twenty-one prescribed positions

**Proved on R2698.** Keep the three full joint motions of R3173 including the R3218 improvement at the fine end. On the coarse motion replace the part $[.972,1]$ by the degree-four terminal fit of R2918 with the endpoint changes below. Leave the fine motion with the R3126 terminal fit. The middle motion can take either of these terminal pieces. Thus **either** joint transition can include a strict simultaneous refinement of this entire fifth interval, in addition to the two drops on each of the four R3178 domains. For the two terminal choices the true prices in ppb satisfy
$$
 21.51>E_{\rm coarse}>3.471223>.409>E_{\rm fine}.
$$
The terminal decrease exceeds $3.062$ ppb. These estimates impose no comparison at all between the two identical copies of the same terminal fit.

All three movies keep all twenty-one positive positions and their common initial and final maps. They use one metric $g'$, have continuous spatial $C^2$ dependence on time, and consist of embeddings with reach $>.3307>.1D'_0$. Both displacement bounds and the R3165 accurate arc persist. Both global drops and the extra R3218 decrease persist by their prior upper bounds and unchanged lower witnesses. The two new portions never interact with the R3178 windows, the central arc or the exterior strips. The fine terminal upper bound still exceeds the target.

## Two physical meshes

For the coarse arc $V$ take FixedLate part 0, mesh $(164,107,62)$ with the three interior controls at the degree-four cosine extrema, and the secant of total endpoint displacements added to $P$ of R2151. Use the same stored binary64 clocks as R2918. For the fine arc take R3126, mesh $(434,284,83)$ with fifteen interior controls. Keep the actual R2151 time law in both cases.

On the coarse mesh the R2990 test on 85 cosine extrema of order 84 uses multiplier $10^8$ on $1009+658$ radial cells at each extremum, with time rounding below $10^{-13}$ in the unit interval. Both signs pass everywhere with residual margins above $.04438$. This costs $10$ ppb at each node. In the R2990 notation
$$
 |A+V'|^2-1-|A-B|^2
$$
has degree at most 58 on each fixed $g'$-unit direction since the added tangent $V'$ has degree four. Use the same R2618 approximation, subtraction and restoration errors as R2990, including the R2818 transfer. Thus a bound on the actual coarse price is
$$
 \sec(58(\pi/168+10^{-6}))(10+.000201)+.000201
 <2.15(10+.000201)+.000201<21.51.
$$

## Geometry on the whole time slab

The following also supplies the interior geometric check for the unmodified degree-eight **middle** mesh in R2990. Use the R3126 time conversion and focal tests with 46 retained background rows and $k=3.02378$. In both cases the conversion mass is below $6.845$ and the discarded mass below $4\cdot10^{-51}$ in the reported spatial expansion. The retained time coefficient tail test has cutoff $1.01\cdot10^{-24}$ as in R3126. The contraction lengths for the added fields are only 5 and 9. The R3126 roundoff allowances apply with spatial masses below 100 per input component and time weight errors below $2^{-52}$. Both signs pass. Here are lower bounds for the stretch and margin and upper bounds for position and the two regular derivative columns of the difference from $P$, using the absolute coefficient sums and disk scaling of R3126.

Mesh | Chart | Cells | Stretch | Margin | Position | First | Second
---|---|---:|---:|---:|---:|---:|---:
0 | Shoulder | 965 | .22710 | .000122 | .000063 | .000333 | .000560
0 | Disk | 634 | .81764 | .01514 | .000104 | .000973 | .002540
1 | Shoulder | 1044 | .22710 | .000123 | .000063 | .000333 | .000560
1 | Disk | 669 | .81764 | .01514 | .000104 | .000973 | .002540

## Restoring the prescribed ends on mesh 0

At $e=.972,1$ subtract the respective FixedLate part 0 endpoint increment from the sum of the third and fourth R2846 increments to obtain $D_e=X_4(e)-V(e)$. Use the exact R3126 cutoff with this $V$. On both sets of $892+592$ cells the difference bounds are
$$
 |D_e|<4\cdot10^{-8},\quad \|dD_e\|<.0000105,\quad
 \|\nabla^2D_e\|<.0045
$$
in regular frames, by quadrature of the first columns and addition of the two Hessian charges. The R3010 test of $g'-M dD_e^T dD_e$ passes at least at $M=150\cdot10^9$. Thus R3126 applies unchanged to the signed curvature margins, with frozen loss below $.0000006$, live loss below $3\cdot10^{-8}$ and $k$ raised by $.00010$. The displacement table with these corrections fits R2694. For the cutoff $s$ the price is bounded by
$$
 (1-s)21.51+.022s+s(1-s)/150\le21.51.
$$
The witness of R2918 at $.9808425555555556$ is outside the two cutoff supports. This proves the strict lower bound. At $.972$ the exterior part of the old movie already meets $X_4(e)$, so pasting the closed pieces is continuous in the full spatial norm.

[Run 49061244531 source](https://github.com/Rogerhu12/math-research-public/commit/a451b90c315097f2cc75bdcec4dc776ea26fbd34), parts 0–3

[Run 49056865976 source](https://github.com/Rogerhu12/math-research-public/commit/da5fecd5f97220cb19054d8dffe15dc245aed73a), parts 0–3

[Run 49062359813 source](https://github.com/Rogerhu12/math-research-public/commit/6880dd52cf1f18d83353044254b7f14ad5a9e1b8), parts 0–3

Report SHA-256 values in that order

```
80b836b9ab753fe83cda3381100ae52198a076ec1797f5beba021c87686075a2
267a918354306d4f932ac65201f867d178e1dcb03aeac03b6cf6506bac7e1ebb
0c20adc76d6c04aa8c78d08893d76e232d047096c93be3f33e9466f065e1eed6
fc6008c0996aafb0d54299b23c7f139f982c0430776d6c9b6b4ef89b88143e86
c127964ab79129d0133f7cc867561edba585fbae4619872dcffd13030d5f6ed8
a3d624af8d8da161ce056a58cfcccea9456713712c299150dfd1ef0c290e5624
fe94a9a8a1816bd5f976a6847fbf2a90eb2b9b5a8604606592f25b20d19d3d7a
43f07cd107224826bcc1a591b22217f49c552bdf0201d96014e2c0c69fca4aaa
c16b706e488e777d43c11e1314ee7c55316886dcb59bc05a3a358d3cd4ac9678
bd392cacd24b239863df14cd1356d460218e3a09de0ab90321c47350e7f48478
3bc166b98703c51d0fd7fcf432ddf24664ef0d86b8e5e02756f2fee2c0635b1c
2b56bc5cb0a33233fe9b50dac1bc6ab54b9c21b7660db7afd401f17d00abdf98
```
