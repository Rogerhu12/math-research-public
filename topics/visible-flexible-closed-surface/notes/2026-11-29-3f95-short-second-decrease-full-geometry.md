# Complete strong geometry for the 96-span member of the twice-refined fixed target

The actual position is `8ec5e27e9e40e5d7459933f91324b238561410b75c52821f774e4183f71d8a76`, coefficient `e1df6cff8acf9a581b14a879cac77349737686dca80017e92a283ef3e1d8c57b`, from the whole-packet SHA256 `b9841f9550467665df4d3f0a946d84224707c78818acdb0281ac601147633498`. The target `a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275` and the original physical cuffs are exactly the ones in the two strict full-domain comparisons of R369. This is a direct geometric proof for its 96-span field.

The public driver `scripts/3f95_short_toroidal_geometry_rows.cjs` uses the genuine R351 material curve and the complete R358 Hermite inlet with all 960 angular harmonics. Its signed curvature tests intersect the direct normal form with the normal residual estimate of R368. Each accepted row pays every closed angular cell and all eight predicates. Independent control hashes and the byte-identical reconstruction of the original 4,735,642-byte field packet are recorded in the companion second-decrease note.

| Radial subdivisions | Angular subdivisions per sector | Rows checked | Accepted | Remaining |
|---:|---:|---:|---:|---:|
| 320 | 512 | 320 | 194 | 126 |
| 640 | 1024 | 252 | 56 | 196 |
| 1280 | 2048 | 392 | 208 | 184 |
| 2560 | 4096 | 368 | 227 | 141 |
| 5120 | 8192 | 282 | 177 | 105 |
| 10240 | 16384 | 210 | 165 | 45 |
| 20480 | 16384 | 90 | 90 | 0 |

All **7,140,352 closed rectangles** in the final covering passed. Successive unresolved rows were replaced by both children. Each child covers a complete angular sector, so the common angular resolution on the last two levels leaves no gap. Independent row-index verification gave
$$
64(194)+32(56)+16(208)+8(227)+4(177)+2(165)+90=20480.
$$

| Whole physical bridge quantity | Directed bound |
|---|---:|
| $|U\times V|$ | $>.08377693414$ |
| Horizontal radius | $>.44546905028$ |
| Height | $>.72302679550$ |
| Toroidal support $W_{.60}\cdot\nu$ | $>.12248074042$ |
| Position norm | $<1.70757031060$ |
| Mixed diameter comparison | $<3.63485815973$ |
| Both signed Sylvester tests for $8.65I\pm II$ | $>1.7594113953\,10^{-7}$ |
| Normal-offset comparison ratio | $<.04910514134$ |

In particular every absolute principal curvature on the full bridge is below $8.65$. For $|v|\le.115$, the horizontal radius of the normal offset is also greater than $.44546905028-.115>.60/2$. Hence the derivative of the R365 comparison field has operator norm at most one on those offset segments; the displayed positive support leaves a strict transverse margin even after subtracting $.115$. The arm-to-bridge separation and degree-one offset projection are the ones of R365. The genuine noncircular tube, the whole rigid-arm mother, and the reflected half have the registered two-jets. Consequently this same closed embedded family has all-time reach $\ge.115$, $D\le3.759$, reach ratio $>.03059324$, held ratio $>.22137004$, Euclidean quotient ratio $>.06480047$ (including reflections), and $\operatorname{diam}(H)/D>.38828677$.

For this field R369 bounds the whole metric error by $[.0010736036632193208,.0015001692753284258]$, strictly below a true lower witness on the 48-span parent. The rigorous point witness keeps this particular field above the requested $10^{-6}$.

The production-format receipt from the evaluated rows has SHA256 `3a13af0b4561045287e44e99a93160c20775b1d270dd711adc4fddaf0c6d7f84`. The independent row-by-row coverage summary has SHA256 `1f8f27a6e425ecb9e2cdfcbba2fdf7e7423c670ced8b79840bab06639cb875d9`. The registered driver source SHA256 is `0145ed0d23c27adf9488fdbf8f3e30ab9cdf0a4c8af39326fd8e0652decb1f17`. Recompute with `node --max-old-space-size=1000 scripts/3f95_short_toroidal_geometry_rows.cjs R358-manifest.json original-96-fitted-packet.json new-work-directory - 7 16384`.
