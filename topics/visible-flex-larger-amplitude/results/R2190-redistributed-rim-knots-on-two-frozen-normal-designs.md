# R2190. Refine the rim knots on two frozen normal designs

**Two fixed initial forms, tested separately.** Take the archived positions of [R2186](R2186-fitting-common-initial-directions-by-their-normal-content.md) sections 2 and 3. The initial correction uses its own frozen matrices with the R2151 six-jet repair. Each moving correction retains its original complete physical quintic basis. Interpolate the **position corrections** (including the different initial basis) with the not-a-knot cubic spline on the stored time knots. Add this predictor to the R2151 base. For each test time fit a new field on top of that sum by the seven steps of [R2178](R2178-two-frozen-initial-surfaces-on-eight-unseen-time-sections.md). Freeze the actual induced initial metric throughout each pair of tests. At zero take the new field to be zero.

For the new field use radial knot fraction $s-c\sin(2\pi s)/(2\pi)$ at equal fractions $s$. The two settings $(n_x,n_y,L,c)$ are $(163,111,60,.42)$ and $(223,155,73,.78)$. Training takes five probes per cell, audit seven with offset .183, retaining both end lines. The angular counts in the open quadrant are $3L+5$ and $4L+9$ respectively. Each column gives the independent relative spectral maximum, in units of $10^{-12}$. A, B and the endpoint belong to both design sets. All six decimal times below are separate.

|Clock|2 first|2 second|3 first|3 second|
|---|---:|---:|---:|---:|
|A|111.789|46.094|101.015|54.106|
|.106|1947.186|1928.00|151.995|142.461|
|.247|659.831|639.587|132.851|57.995|
|B|231.162|86.124|206.377|89.930|
|.421|750.852|739.262|183.330|110.724|
|.644|246.674|126.285|247.513|125.446|
|1|420.407|207.602|399.148|203.643|
|.3164|1666.798|630.084|523.625|314.842|
|.926|383.262|186.198|342.064|191.301|

Here $A=.015225383132953851$ and $B=.51953125$. The measured maximum falls in all eighteen fixed-time comparisons. A limited gain remains at .106 in both designs. The best observed value, at A on the first design, is still above $4.6\cdot10^{-11}$. On the second design the better-resolved endpoint curvature modulus reaches 3.0297894, above the R2245 sufficient ceiling. Hence that second row of design choices also needs a new thickness argument or a changed design. These finite sections give no full-time claim about the open intervals.

[rim.py](../scripts/r2190/rim.py) prints the program. Use the R2162 environment, SECTION 0 to 11. Each table column is three sections and every three consecutive rows form one section. [Run 48895307344](https://github.com/Rogerhu12/math-research-public/actions/runs/48895307344) output ZIPs and SHA-256 follow.

```
Polar 0 16580122236 fdc9ebb6a13f561bb5dc6d7c7fa0a5e132fdfd28a6983c888509b616c466350b
Polar 1 16580136831 5a52077c05cf7bc7ce684d003d25433c0497a3d1c432b7a3e2dff123bc2a9f6e
Polar 2 16580172040 e900527e901c873cb1f1bfcf73108157124b12487b2bc0b9ec6f2d7f42d940b1
Polar 3 16579954468 54805b33746d220625de91c097fdd018b0092ad65e8ef3f7ab2240c1e871cc3c
Polar 4 16578504844 6c1ed3bf07468539734c85095294f3e093f323d8ca3ee1dfee60ede1283dd9fc
Polar 5 16581275180 e01bc18c40129cc131c3739301cf87bb5638d6344f87e9d157ec980cd4c7f71e
Polar 6 16580246907 4a8fc41a0d0ce33821cd26961429c2444dd6603afbf7c606daff28a0b4b5de08
Polar 7 16578999890 abf93a885f1a6d25555e042fff1d7265ea6a8649ef1415249299bf780e98d33e
Polar 8 16579349713 808317174910091a266bb3a04118667197a154a5b01d73c3ddd383db6a8fd338
Polar 9 16579204858 0aca89099a018ef3315d04e3402b72a4bc3c3c9e3eaecf7ac8eb390b002f6152
Polar 10 16580650568 46a40e8f62e2fe2b6a784637f6ce614655ca87ab08d011453be0de80b4b2c1dc
Polar 11 16580302398 c9f8c2d4fb7d5788b6f46210c650251b38a7ebb324d7f9611c6a39e69f9eee07
```
