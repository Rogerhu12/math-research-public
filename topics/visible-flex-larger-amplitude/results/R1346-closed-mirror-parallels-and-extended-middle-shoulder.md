# R1346. Closed mirror parallels and a C² extension of the measured middle shoulder

Use the R1324 meridional coefficient $A$, the material clock $q$, and $g=A(v)^2\,dv^2+r(v)^2\,dq^2$. Starting from the R1339 radius, add the compact cubic B-spline in `full-q3.npz`. Its first and last three coefficients vanish. Its support is [.224,.440]. The three successive shoulder design steps leave $A$ and all waist and cap data fixed. The resulting metric key is `61eac05bf02afe9bf64999cec839fff548cf632ce9ee84c29c2f928cf94d6511`. The key hashes the sorted compact JSON of the R1339 parent key, binary64 knots and binary64 coefficients in Python hex syntax, with a final newline. The exterior donor is the R1330 counterrolled physical epoch. The following surfaces have the same target and different physical definitions.

**Quarter-circle reconstruction.** Write $ds=-A\,dv$, $p=r_s$, and let $B,T,N$ be the oriented meridional, angular and normal orthonormal frame. For each $v$ integrate the closed-curve equations in the material angle
$$
 X_q=rT,\quad B_q=pT+rmN,\quad T_q=-pB+rnN,\quad N_q=-rmB-rnT.
$$
Here $n=-\sqrt{1-p^2}\exp(z)/r$. The function $z$ is a cosine sum of even frequencies, and $m$ is a sine sum of even frequencies. Freeze every nonconstant coefficient of the given two-boundary field and vary the constant of $z$ to solve $T(0)\cdot T(\pi/2)=0$. The reflection planes through the two endpoints with normals the two tangents are then perpendicular. Each endpoint has $m=0$. The curve derivative is normal to the matching plane and its second derivative is tangent. The same parity applies to the frame by its differential equations. Reflecting the arc across each plane produces a closed $C^2$ parallel with matching frame. Indeed the composition of these two affine reflections is a half-turn about their intersection, so four quarters close in position as well as orientation. This is the conditional geometric lemma behind the scalar shoot. The reported floating-point shoots below give their actual ending residuals.

Rigidly register the two planes of each parallel to the common mirror planes. Select the remaining axial translation derivative by least squares against $X_v=-AB$, then select its one additive constant with both actual donor ends in the same frame. The output is a physical Fourier surface with quintic radial Hermite interpolation of the positions and two radial derivatives. Test its actual first and second derivatives in the prescribed coframe. The sampled principal modulus and radius are evaluated on this same surface.

The J20 field on [.184,.510] uses 316 Lobatto stations and the first six nonconstant log-normal boundary coefficients at each end. The donor space parallels were smoothed at angular scales 10 and 18 and reparametrized by arclength. On this same field, reconstruction by transporting from the left along each meridian gave relative Gram peaks .00270833 and .00270257. The quarter-parallel reconstruction with 630 radial stations and 256 angles gave .000064659131 and .000070604848 on two offset grids of 631×175 and 631×241. The maximum principal modulus was below 3.798880, the origin radius below 1.286675, the maximum stored terminal tangent dot product was 1.081e−15 and the largest mean correction was 1.158e−6. The output SHA-256 is `e7e1b20690848736c05e186742fe15d061e06b8824df704c284a29ef4ad41a9c`. At the two exterior interfaces the registered maximum positional gaps against the actual donor are .010993 and .002434 (rounded up).

Holding the field fixed, 1,173 radial stations and 768 angular RK4 substeps per quarter yielded .000067595371 and .000067360360, with output `55113220f24558971f9bed088693eb3a81b487a3fff5fdb66efda56ef38e53f1`. Holding the same boundary data and 20 angular modes but refining the nonlinear field mesh to 991 stations, the physical errors on those two 1,174-row grids became .000054050499 and .000054134248. The peak moved to the left neighboring mixed-type region near $v=.198$. The new field hash is `6409751ece828a8f91f011d94f75a7346ee58ede465e77de848fc3823986c5cf` and the new physical hash is `49fdf86b2c1da23b6a942a47ad9ceaaab0c05dfc6e98a9308b0b41954617e0de`.

**A longer physical shoulder below one ppm on three grids.** Start with the 26-mode, 264-station two-boundary field on [.224,.440] and the registered 256-angle, 550-station meridionally reconstructed middle surface. Its ten nonconstant donor controls at each end differ from the six controls of the preceding experiment. At the left end take all the old field coefficients, extend them by zero to 44 modes and use the actual physical $X,X_v,X_q$ to initialize the transported frame. Solve the nonlinear projected Codazzi equations together with all the Cartesian meridian equations $X_v=-AB,B_v=-A\ell N,T_v=-AmN,N_v=A(\ell B+mT)$, where $\ell=(K+m^2)/n$. The target remains fixed as the left Cauchy solution continues through the change in sign of $K$. The new exterior Hermite panel and the original middle panel share exactly the same Cartesian Fourier coefficients for position and both radial derivatives at .224, so all six two-jets agree along the seam. Before the shared endpoint assignment the respective maximum coefficient differences were 5.60e−17, 8.43e−17 and 1.32e−12.

The retained [.169,.440] world is `435b9cb5ab9b246be28459689fb70dca0bac6995bab3d29c387f5c0a7cceba03`. Three 714-row full-angle evaluation grids gave the following maxima.

| Angles | Relative spectral Gram | Principal modulus | Origin radius |
|---:|---:|---:|---:|
| 175 | 8.475307e−7 | 3.779407 | 1.286352 |
| 241 | 8.806557e−7 | 3.779415 | 1.286358 |
| 277 | 8.825273e−7 | 3.779426 | 1.286358 |

Each Gram maximum was at $v=.440$. The added [.169,.184] interval reached 1.176e−7 and principal modulus 3.734 on its separate grid. The corresponding rightward Cauchy trial [.440,.449] reached 2.459e−6 and is excluded from the retained surface. The retained left/right boundary-jet differences in the order $X,X_v,X_q,X_{vv},X_{vq},X_{qq}$, in the common donor frame and rounded up, are (.008405,.104842,.101785,6.919370,.908322,1.923724) and (.006039,.069281,.071839,8.316595,1.203908,1.313778). A full closed candidate must still join these actual interfaces. The tabulated Gram, curvature and radius statements are numerical tests over the specified grids. Continuous Gram, global tube injectivity and the complete closed problem remain open for these constructions.

**Inputs and replay.** The two source files use the published R1335 GC profile, R1339 retuning and R1324 physical input loader. Place the public original R1324 parent files under `continuation-inputs/`. The following generated input objects are identified by SHA-256.

| Object | SHA-256 |
|---|---|
| Extra compact radial design `full-q3.npz` | `806062c05054b26a5e8a9776a671ba8a6bbf031e22f48398291f79b513548376` |
| 24 true R1330 donor traces `donor-interface.npz` | `d4aa07b313174d3df630c7612b51ea74afabd6dcbf96b9ff4d649f2b8bbeafcf` |
| Coarse six-control J20 wide field `wide.npz` | `6ed52c1fe16a3f5f134520d5ef565553494a123730f5b084d06a614e04b35086` |
| Ten-control J26 center field `q3-j26.npz` | `5dc3fda224f734aa14dc43dbc3c6d6988f83e13497499fca05995927eb89abf7` |
| Cartesian center `q3-j26world.npz` | `45e73ddcfe3572c490964e1e4022d1e5bf497c206c80eeb8d367859032859a6a` |

Run with the computations directory on `PYTHONPATH` and one OpenBLAS thread.

```sh
python 199e704e_normal_quarter_rings.py wide.npz full-q3.npz donor-interface.npz rings.npz
python 199e704e_normal_reach_cauchy.py q3-j26.npz q3-j26world.npz full-q3.npz donor-interface.npz middle.npz --modes 44 --left .169 --right .449 --step .00035 --keep .169,.44
```

Both commands consume generated numerical parents. Their source and hashes identify the replay boundary independently of artifact availability.
