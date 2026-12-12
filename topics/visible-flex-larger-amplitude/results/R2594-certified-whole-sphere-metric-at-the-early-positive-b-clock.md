# R2594. A strict whole-sphere metric bound below one part in a hundred billion at a positive B clock

**Entire sphere at a positive time.** For the exact R2578 position at the dyadic time $t_*$ represented by the binary64 literal $0.015225383132953851$, let $g$ be the original R2530 B metric and $g_*$ the induced metric of that position. Then everywhere, including the two poles, both seams and the waist,
$$
 -10^{-11}g < g_*-g < 10^{-11}g
$$
as quadratic forms. The estimate applies to the positive position with all five corrections and to the initial surface with precisely the three initial corrections. The other twelve solved positions and the intervening times are separate questions.

**Material surface.** Use the reference R2151 motion with its frozen dyadic bases and exact Hermite amendment, and the original R2506 analytic knot rule for the first three added layers. Evaluate the latter by the unique not-a-knot cubics of the stored times over the reals. Include the R2530 B higher position and R2578 part 9 increment with their respective stored dyadic knot vectors. Apply the seam, waist and pole constraints on each layer over the reals. The same endpoint equations apply for both measurement charts. In particular at the pole the constant axial term does not differentiate in the angle, and the angular derivative of the position has a factor of the radial variable. The angular harmonics and endpoint equations give precisely the Cartesian two-jet conditions of R2506. The reflections and common two-jets extend the estimate from one closed quadrant in the shoulder and the disk to the whole surface.

**Choice of frame.** Split at every radial knot of any of these fields on either surface, sorting by 640-bit ball comparisons. Identify analytic duplicates by their grading and reduced rational arguments, the exact midpoint by symmetry, and dyadics by equality. Distinct entries must be strictly separated. The calculation has 1,259 shoulder intervals and 838 disk intervals. On $r=c+dx$ with $-1\le x\le 1$ use the frame $(\partial_r,\partial_q)$ for the shoulder, $(\partial_r,c^{-1}\partial_q)$ on the disk. On the first disk interval $r=dx$, $0\le x\le1$, use $r^{-1}\partial_q$ as second vector, removing the factor algebraically. Its two limiting frame vectors form a basis of the material tangent plane. All frame changes are common to the two Grams.

**Signed integer products.** Rebuild the native degree-five position from both endpoint jets and the actual rational time weights. Sum the frozen spectral terms by forming their polynomials in the physical radius, then translating to $x$ by factorial convolution. Their degrees are at most 119. Use the de Boor recurrence in the same variable for every added field. This is ball arithmetic through the construction of both tangent fields. For each Cartesian component and each tangent we have a polynomial times Fourier modes through 209. Drop high radial powers only after checking the total absolute coefficient tail below $5\cdot10^{-20}$. At most 50 powers with 105 real modes each remain for each component. Round every coefficient to a multiple of $1/S$, $S=2^{84}$, and verify the error less than $1/S$ by balls. Each component then has uniform error below $6\cdot10^{-20}$ and retained coefficient mass below 10.

Encode a cosine mode of integer amplitude $a$ as $a(z^m+z^{-m})$ and a sine as $a(z^m-z^{-m})$, $z=e^{iq}$. Thus the encoded fields are $2S$ or $2iS$ times the quantized fields. Within a radial power use offset 209, and separate successive powers by 839. After multiplication every Laurent exponent with offset 418 lies in $[0,836]$, so no radial powers overlap. The first and third components have cosine radial derivative and sine angle derivative, with the opposite parity for the second component. Thus the diagonal entries of the Gram use sign vectors $(+,-,+)$ and $(-,+,-)$ in the encoded products, and the mixed term uses three plus signs before decoding the sine. All convolutions and both signed forms
$$
 H_\pm=g\pm10^{11}(g_*-g)
$$
are taken in integers before dividing by the common $4S^2$ and collecting equal frequencies. The entrywise uncertainty of either signed form due to tangent approximation is below $8\cdot10^{-7}$, by $3(20+6\cdot10^{-20})6\cdot10^{-20}(2\cdot10^{11}+1)$.

**Bound over a full cell.** For each signed entry use its real coefficients $a_{jm}$ multiplying $x^j$ and a sine or cosine of $mq$, $m$ even. Take an equally spaced grid of $N$ radial and $M$ angular subdivisions of this cell and quadrant. For the bilinear interpolant the uniform error for each entry is bounded by
$$
 \eta=\frac{\sum j(j-1)|a_{jm}|}{2N^2}
       +\frac{\pi^2\sum m^2|a_{jm}|}{32M^2}.
$$
This follows by the linear interpolation remainder twice, since each interpolation has norm one. Convexity of the positive cone now gives a lower bound for the smaller eigenvalue on the entire cell by the minimum nodal value less $\max(\eta_{11},\eta_{22})+\eta_{12}$ and an arithmetic allowance.

In detail, the exact integers are divided by powers of two, with one rounding to binary64. The program checks that the absolute coefficient sum for each entry is below 1,000 in binary64. Use 1,001 for the true sum. Radial nodes are dyadic, their powers use at most 98 multiplications, and all sampled trigonometric factors have absolute error below $2\cdot10^{-16}$ verified by balls. A dot product through 99 powers followed by one through 210 frequencies has coefficient and summation error bounded by $1001(\gamma_{1000}+4\cdot10^{-16})$ per entry, where $\gamma_n=n2^{-53}/(1-n2^{-53})$. Even bounding the nonnegative remainder sums by sequential summation over all $99\cdot210$ terms gives error below $10^{-6}$ at the smallest $N=8,M=256$, using $j\le98,m\le418$. Rounding in the two-by-two eigenvalue formula with the Euclidean norm is negligible at this scale. The subtracted absolute allowance $2\cdot10^{-5}$ covers these errors in row sum and the previous tangent uncertainty. Both signs are checked independently.

**Cover and reproducibility.** The 16 residue classes all passed. The least retained margins in the specified local frames are greater than $.0000428$ on the shoulder and $.5033$ on the disk. Thus the two strict inequalities are uniform in material coordinates at this clock. To reproduce, use R2530 B higher part 0 and R2578 part 9, including the archived initial maps and the frozen geometry spaces as pinned in the following public workflow.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/d764958f06e8a9522cfa999de93c132729ef2670/.github/workflows/larger-6b811939-signed-integer-gram-convolution-on-the-early-b-sphere.yml) · [Public run 48956267973](https://github.com/Rogerhu12/math-research-public/actions/runs/48956267973). Rows give part, chart (0 shoulder, 1 disk), intervals, smallest lower margin over both signs, unresolved count, first unresolved indices and SHA256 of coupled-report.json. The radial subdivision counts in these reports refer to each cell individually.

```
0 0 158 0.0007851661789973494 0 [] 86efb59a812f4f9a73736eb5f69089ab44906063edb544c45c6e86f21acce6a1
1 1 105 0.5391703661768664 0 [] a7bd563f49ef9a5f5795b1305fcdaed0565d1b68000eb71c3d79e9073787f1d2
2 0 158 0.0006541813034246528 0 [] 5eb05de134705db58401053676a28d3fad45e3c2b3f4ca4cd843fdbc77751ad5
3 1 105 0.5247569259358511 0 [] 16e15aca85b0b0921e4cf74c20e353a599f5239713cf3ce2f743c9ab97ffd562
4 0 158 0.00016555109762958362 0 [] b6646afed91b373d548a38b6c14864c03f112be07f172ac96547560cf2d19570
5 1 105 0.5033188289750757 0 [] 3a15c3c0ec1a57dbc04ff82e09233bba57a1fae77aa50041e167f3b3d7dff085
6 0 157 9.275260833271041e-05 0 [] f79a5891d1f353d4891e7da02fd360126f3402ba1e36ea375111af8648052756
7 1 105 0.5679707344285584 0 [] 266b31ce3120ee6628971b16150a71c37ba528a0d78f64d44cc7a634a779f266
8 0 157 4.2819744640275206e-05 0 [] 1f684979eb4d64b5f3939dfa6659ea4b3a6ca7de549911b5bb1793c623cc417e
9 1 105 0.565603195225797 0 [] bcb617c8209076af0aacd60328226c504ace9643df3aa727ecb9c6c51a462568
10 0 157 8.071972471240986e-05 0 [] 250b5c88b7827fa71e8f7f64d59c36c497270081df3242841829ae8db2e17320
11 1 105 0.5663625338950553 0 [] 8b6e80c1cfa56895b9f16a35c155dcd17305e70de14f4a9e299416879cf53ac9
12 0 157 0.000361886090253942 0 [] 940368c59e493e21cfbe1788eb40f9ec7f8dd14af95508aad345b5b41e23b423
13 1 104 0.5429227182501389 0 [] efad67e7e21129d7c3fa9daea9c8657e15a80baa21f4592def1a000ea0e85676
14 0 157 0.0001981572864950578 0 [] c59ec3bd728da28fe92a35cd0f66b1bf1074d8eda6d684a1924cffb04c0fb383
15 1 104 0.5671848502571444 0 [] 1711abf35c741ff01f6586f8db0260c15d0247c20e51702e82b2e3361ad3008e
```
