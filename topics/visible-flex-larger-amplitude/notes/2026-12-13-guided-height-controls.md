# Numerical comparison on the actual 19–20 interval

Use the [guided control test](../results/R3160-guided-height-controls.md) on the R3116 motion. [Workflow source](https://github.com/Rogerhu12/math-research-public/commit/382eca4cab547a27e4927f2a7325af103e6f9fa4).

[Run 49076037044](https://github.com/Rogerhu12/math-research-public/actions/runs/49076037044/job/150960185038) uses the full $P$ on the closed interval from knot 19 to 20 and the actual inverse tangent columns from the R3108 replay. At each label the guide is formed from thirteen scalar minimizers for the central slope $B_9$ with its spectral uncertainty charge. The resulting polynomial is multiplied by all nineteen slopes before extracting the 31 coefficients. The physical chord comparison also uses the R3164 curve itself. For this version the program subdivides the squared shifted chord in Bernstein form. Only an evaluated point can supply a violating cut, while a lower bound on distance can certify a pass in exact arithmetic.

The table gives floating point values in ppb on two independent material grids. The free columns allow unrelated heights at all labels within the scalar bounds. The paired columns include the two-point searches. The guided columns use 31 controls. In this experiment the final reported maxima with the simultaneous chord hull and with the actual curve agree to the displayed precision. No improvement of these maxima was obtained in the limited gradient search. The reported paired values retain the search tolerances and do not establish lower bounds.

Grid | Tangent level | Free, 13 | Free, guided | Paired, 13 | Paired, guided
---|---|---:|---:|---:|---:
$(160,70,.328)$ | Zero field | 1.490026 | 1.489980 | 1.490151 | 1.490105
Same | 0 | 2.046105 | 2.036563 | 8.874853 | 8.850557
Same | 1 | 1.342989 | 1.306699 | 39.643710 | 39.621254
Same | 2 | 1.009050 | .986239 | 51.252076 | 50.811350
$(293,133,.781)$ | Zero field | 1.490026 | 1.489980 | 1.490151 | 1.490105
Same | 2 | 1.024727 | 1.006131 | 50.068693 | 49.482402

The uncorrected input price at knot 19 on these grids is $1.492808$ ppb. Thus the apparently favorable free prices for the finest tangent do not transfer with the tested ambient height budget. For comparison the explicit material height in `full-thirteen.npz` at the start of the interval gives $1.025115$ ppb in the R3108 linear replay on its second held grid. This latter price omits the height-gradient square and the tube check. Artifact 16663015956 contains `chord-results.json` with SHA-256 `5276bca1a4bd27f4458a334c339f5cf78e095b354949baa7461a5fb065192d29`.
