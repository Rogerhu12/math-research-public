# Two continuous wide annulus families attain the target area, and both saved near roots fail a radial band test

Run [47312753530](https://github.com/Rogerhu12/math-research-public/actions/runs/47312753530), job [144971988181](https://github.com/Rogerhu12/math-research-public/actions/runs/47312753530/job/144971988181), completed on December 4, 2026. The reference metric has SHA-256 `a6fae966e9e45c866a9935dab5b1bc10fe383365ce5a3557b0f27f4f8d1898a9`. Its annulus area lies in [7.731161002743807, 7.738809793166345]. Both continuous families of finite Cartesian positions contain a member of exactly that area and preserve the two finite registered rim jets through order two. The stored near roots fail a necessary area condition on the shoulder side for every registration that keeps the two boundary circles and asks for relative metric error at most one part per million.

## Existence along two physical paths

Each path linearly interpolates the full position and its jets in a common finite representation. The high endpoint is the existing radial-speed shoot `96ef9f600af06e94ab880c1bd4916036aae53c0e3e35e9bdbc27fd9ded3ddeb3`, whose new directed area interval is [8.140677349513881, 8.179815251444458]. Across both complete paths the upper origin norm is 1.5305144189347244. Bernstein and Fourier enclosures give positive azimuth, positive cylindrical Jacobian, positive height and degree one for every interpolation fraction. The two finite hard ends agree in all six Cartesian quantities. Continuity of area and the strict opposite endpoint signs prove existence independently of the root quadrature.

| Low endpoint | Directed low area | Whole-path flow lower bound | Coarse root | Fine root | Fine area residual at coarse root | Root origin upper bound |
|---|---:|---:|---:|---:|---:|---:|
| meridian | 7.64787469 to 7.67822754 | 0.02157615 | 0.17352180363475428 | 0.17352182014353668 | -7.658e-9 | 1.53006567 |
| latitude | 7.60844372 to 7.63853567 | 0.01908189 | 0.23979455988291942 | 0.2397945749868205 | -7.658e-9 | 1.53011891 |

The low SHA-256 values are `2d6d1c8c7899bde8e81458cc7a492e9b355e42f11d2d596e68750020361e2c9f` and `f2759ed46460285276c8b657257501e2a063475521bd258c5a5d4d809a1b85b7`. The numerical target areas on the two quadratures are 7.7349871342071275 and 7.73498713420713. The generated physical files have SHA-256 `fef81fcb8ce30d443b46cafaecb8d7d54dde1798212f589099939c67b051b630` (1604896 bytes) and `f8e0fbc36436f81f3fc39865e1a3597bdde1390984e78fc92bd211bb39eefc84` (1604822 bytes).

## Radial distribution of the physical area

For each saved curve family member, the calculation tested all 528 pairs of 33 radial boundaries, with 192 angular cells and three angular subdivisions. The first band needs at least 0.3147051023383017 units of target area. Its available physical upper bounds are 0.2197093897156077 and 0.22322500654351007. With the allowed area distortion, the respective deficits remain greater than 0.09499539 and 0.09147978. On the meridian family the band [1,31]/32 also has forced excess greater than 0.12489920. On the latitude family the band [1,27]/32 has excess greater than 0.12215557. The lower limits on an inconsistent radial window exceed its upper limits by 0.05265620 and 0.05071453 respectively.

The directed whole-area intervals at those numerical roots are [7.726651788993889, 7.758127503028102] and [7.726581344876475, 7.758320907329282]. The strict band statements apply to those stored positions. The existence statement above concerns exact area roots somewhere on the respective certified paths.

## Actual material maps and independent physical readings

Five admissible material maps were applied to each of two geometries. A positive cubic radial density and periodic angular density produce two invertible changes of material coordinates and retain the hard collars. The tabulated lower controls concern these finite densities. All reported Gram, angular phase and determinant errors use the Cartesian surface and the target metric at the actual mapped coordinates.

| Geometry | Density fraction | Lowest control | Relative metric error on two grids | Ordered phase on two grids | Mean absolute area error on two grids | Score |
|---|---:|---:|---:|---:|---:|---:|
| meridian | 1 | 0.45649830 | 0.47284592 / 0.47271891 | 0.94824054 / 0.94825762 | 0.03594737 / 0.03441847 | 0.50901373 |
| meridian | 0.64 | 0.45649830 | 0.41034544 / 0.41041776 | 0.79176924 / 0.79276365 | 0.03941001 / 0.03827478 | 0.44715686 |
| meridian | 0.32 | 0.45649830 | 0.36415992 / 0.36415734 | 0.69754375 / 0.69868068 | 0.04380644 / 0.04325151 | 0.40144364 |
| meridian | 0.14 | 0.45649830 | 0.34044361 / 0.34055116 | 0.69888193 / 0.70009319 | 0.04632765 / 0.04610731 | 0.37814406 |
| meridian | 0 | 0.45649830 | 0.32355761 / 0.32353381 | 0.70028443 / 0.70120728 | 0.04829467 / 0.04833891 | 0.36141336 |
| latitude | 1 | 0.45649830 | 0.47115019 / 0.47088942 | 0.97322195 / 0.97175529 | 0.03580562 / 0.03427255 | 0.50718925 |
| latitude | 0.64 | 0.45649830 | 0.41152219 / 0.41167164 | 0.81766809 / 0.81797396 | 0.03914760 / 0.03799317 | 0.44826609 |
| latitude | 0.32 | 0.45649830 | 0.36761883 / 0.36764880 | 0.71259058 / 0.71328541 | 0.04341571 / 0.04282341 | 0.40478341 |
| latitude | 0.14 | 0.45649830 | 0.34519781 / 0.34515483 | 0.69295411 / 0.69424936 | 0.04586380 / 0.04559675 | 0.38264050 |
| latitude | 0 | 0.45649830 | 0.32865410 / 0.32882001 | 0.69400597 / 0.69504287 | 0.04777699 / 0.04776069 | 0.36651456 |

The selected material file has SHA-256 `4b34d4e643780c156047e9d45c39e33cbefe36f4cafbb797f85cf3614e56e009` (45426 bytes). Its density fraction is zero on the first physical branch. The stronger density corrections decrease the mean determinant discrepancy and increase the peak relative metric error. The third row below is the independent full circle.

| Grid | Registered relative metric error | Ordered phase | Registered / physical peak curvature | Registered inward / outward penetration | Max determinant error | Trace-free excess |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 0.32355761 | 0.70028443 | 4.56193141 / 4.56266876 | 0.01887092 / 0.00613882 | 0.15142300 | 0.06398640 |
| 1 | 0.32353381 | 0.70120728 | 4.55806132 / 4.56224571 | 0.01892766 / 0.00631593 | 0.15125874 | 0.06418511 |
| 2 | 0.32361175 | 0.70174113 | 4.56413071 / 4.56635646 | 0.01904301 / 0.00626003 | 0.15141579 | 0.06419160 |

These curvature and normal-ball values are readings on the stated grids. The fixed physical annulus, the finite rim data and the analytic donor have distinct certification requirements. A true equally distributed small Gram error, a global reach bound and the required complete motion remain open.

## Reproducibility

The three paired six-jet files in grid order have sizes and SHA-256 values

- Grid 0, 2070108 bytes, `19b9f52e1574c585315d2982bf70ae5b7d9ce2ffdeb0005d23a79210c031d01b`.
- Grid 1, 2861969 bytes, `dea44f08bd4142281b5839714f1355648a9cb5a844d1e18ec472ce7a4298e584`.
- Grid 2, 8447661 bytes, `aa991cd58b66fc380f1356467137979ffb86a782f482f50eb3d2e281e0bffe4c`.

The trigger was `098f3c5711f3bff5f9685d343175781dfe704b66`, and the configuration SHA-256 was `dda7a49ba0926d874fa7191452f87b728bbae8cd0d97bd86761475bbe0dba2d2`. The official summary has 49958 bytes and SHA-256 `90876710fb6f667bbabc2d75861b04bf373bd22b609e65de0dc76b10bf313b2b`. Artifact 15828649868 has 16805435 bytes and SHA-256 `aafc0e5e502faab11e4a6c2ea154d3127dd1886f36390c6f16e342dd35179513`. The timed scientific portion used 345564520999 ns within 346332779921 ns outer elapsed. This run performed two new physical path enclosures and root solves, two sets of 528 band comparisons at the roots, a new high endpoint area and band reading, and ten material-map evaluations. It reused the completed shooting, angular reconstruction, Green integrations and spatial directions.
