# R2232. Five physical meshes with the three calibrated mirror lengths and a fourth independently tested area constraint

A material-preserving change of the actual R2204 image supplies a fourth scalar parameter. On all 29 distinct tested clocks, fixing it with one quadrature and reevaluating on the finer native quadrature left a relative total-area discrepancy below $8.446\,10^{-18}$. The actual positions on every mirror and their first derivatives are exactly those of the three-length calibration for every value of the fourth parameter. Five downloadable binary64 meshes carry the new positions at the quarter clocks.

For $P=D_t F_t$ on the [R2204 sphere](R2204-three-exact-marked-mirror-lengths-on-one-complete-thick-sphere-throughout-the-fixed-motion.md), set
$$
 b_w(P)=\prod_{i=1}^{3}\frac{P_i^2}{P_i^2+w^2},\qquad
 Y(P)=\exp(\sigma b_w(P))P.
$$
On each coordinate plane both $b_w$ and its gradient vanish. Thus the transformation keeps the three physical marked lengths fixed and preserves the whole first jet of the calibrated map there. At time zero $D_0=I$ and $\sigma=0$. The physical images change at positive times. For tangent unit normal $n$,
$$
 \frac{dA_Y}{dA_P}=e^{2\sigma b_w}
 \big|n+\sigma[(P\cdot\nabla b_w)n-(P\cdot n)\nabla b_w]\big|.
$$
This identity follows by taking the cross product of the two transformed tangents. The root program uses an exponential difference and a difference of squares to evaluate the area increment near $\sigma=0$. The finite affine calibration itself has independent normalized log-length residual below $1.918\,10^{-17}$ in the 103 slab evaluations of the separate [mirror run](https://github.com/Rogerhu12/math-research-public/actions/runs/48934839379).

## The fourth parameter on the actual sphere

The physical test used $w=.18,.29,.44,.65$. The released meshes use $w=.29$. The three native quadratures use $2,4,7$ Gauss nodes on each original radial interval and $28,48,80$ angular nodes per octant. The independent area column uses the middle root on the finest integral. The parameter column is the finest root. The positions and curvatures were separately differentiated on $219$ shifted radial labels and $113$ shifted angle labels per octant using the middle parameter. The true native charts include the complete polar disk.

| Clock | Fourth parameter | Relative area error on independent quadrature | Sampled full Gram error (ppb) | Sampled maximum absolute principal curvature |
|---|---:|---:|---:|---:|
| .015225383132953851 | $4.7479039741\,10^{-11}$ | $8.445913\,10^{-18}$ | 2.541881 | 2.991172 |
| $5/256$ | $4.9133539052\,10^{-11}$ | $-1.549365\,10^{-18}$ | 2.409018 | 2.988197 |
| .5 | $7.6363950801\,10^{-13}$ | $1.164494\,10^{-18}$ | .880563 | 2.812449 |
| 1 | $-1.1514209829\,10^{-11}$ | $-9.138345\,10^{-19}$ | 1.111376 | 3.010015 |

Across the 29 distinct clocks, the finest roots satisfy $|\sigma|<4.914\,10^{-11}$, the tested relative-area derivative lies between .93227140 and .97271003, and the maximum sampled full Gram error is below 2.542 ppb. The derivative and whole-interior accuracy here are quadrature results. A continuous-time interval lower bound on the area derivative and a quantitative root enclosure would promote this experiment to an exact four-constraint motion. The independently proved mirror-length identity of R2204 applies throughout.

## Reproduction and the meshes

The [pinned program](https://github.com/Rogerhu12/math-research-public/blob/fc00dc9c35d4db6226dd87d6eade095d9f817188/.github/workflows/larger-6b811939-osc-frozen-metric.yml) contains the complete $\mathtt{area\_movie.py}$, native source restoration, and the mesh decoder. The public [Actions run 48936736388](https://github.com/Rogerhu12/math-research-public/actions/runs/48936736388) used Python 3.12, NumPy 2.2.6, SciPy 1.15.3, and python-flint 0.8.0. Each of the three time slabs used nine equally spaced clocks and every listed additional clock lying in its slab. The additional clocks were .015225383132953851, $5/256$, .2730435313490123, and .7566990905482439. The shared slab boundaries are listed twice in the 31 output rows. Each mesh has the original connectivity and 18,306 ordered vertex positions, with the R2204 multipliers and the finest fourth root applied in that order. The first mesh is byte-identical to the R2204 initial mesh.

| Slab, job, downloadable material | Summary JSON SHA-256 | Download ZIP SHA-256 |
|---|---|---|
| 0, 150511734726, [quarter clocks 0 and 1](https://github.com/Rogerhu12/math-research-public/actions/runs/48936736388/artifacts/16601964032) | 0b6770fc09cfd01d35a549ad8d9a67088af99d09bd5c984ad665b7141a3612e1 | 1732f1cbe5e98c3811456802dc76a35c4c3dac327e1fb5da4e15afad7d4ffc86 |
| 1, 150511735012, [quarter clocks 2 and 3](https://github.com/Rogerhu12/math-research-public/actions/runs/48936736388/artifacts/16603146372) | 4d2ea79be0f395cac7002a5e50e6ca4d9cbcc2ee84bff82181c4d63ecb107cd1 | 594f43a98b75bbb758fc336256ecf89d8afe656f38aba73dc2f2fa522623511a |
| 2, 150511735009, [quarter clock 4](https://github.com/Rogerhu12/math-research-public/actions/runs/48936736388/artifacts/16602623893) | 9c49269134ede934bf62fc5242d1c4558b1c617366c109a824d23ad59a51e4b0 | ec53318814aca870427219bc081bbea4916945dd53f9c1847d750dc25e90d352 |
