# R2506. Full time embedding and both displacements for six spline spheres

**Whole-time result on six actual moving spheres.** Add the spline layers below to the exact R2151 movie $P_t$. Each comes with its own induced initial metric. In the R2159 regular frames, for every row the added field $V$ satisfies
$$
 |V|<.000194,\qquad
 \|DV\|_{\rm op}<.003\ \text{on the shoulder},\qquad
 \|DV\|_{\rm op}<.0082\ \text{on the disk}.
$$
In particular the six predictors, including their time interpolation, are spatial $C^2$ embeddings throughout, continuous in that norm, and satisfy
$$
 D_0<3.306938,\qquad
 \delta_{\rm mat}>.6632665>.2D_0,\qquad \delta_E>.0649665.
$$
For each section the reach truncated at .3308 equals the focal radius truncated at .3308. No curvature or one ppm conclusion is inferred from samples here.

All rows begin with R2246 section 3. Use the indicated R2354 section and optional third layer, with every saved node. Entries bound the two **position** norms in microunits, followed by the four individual derivative column norms in milliunits. They cover the entire material charts and closed time interval.

R2354|Third layer|Shoulder|Disk|$x$|$q$|$r$|$q/r$
---:|---|---:|---:|---:|---:|---:|---:
0|none|79.96|153.44|.625|2.035|2.647|4.818
1|none|74.68|171.62|.624|1.702|2.783|5.792
1|R2434 section 2|93.16|193.66|1.132|2.747|5.353|6.089
1|R2426 section 2|84.50|177.74|.693|2.153|2.922|5.924
0|R2438 section 1|90.19|155.07|.744|2.769|2.659|4.820
1|R2386 fine|78.71|172.12|.665|1.965|2.786|5.793

**Definition.** Interpret stored binary64 coefficients, times, seam parameters, gradings and chart lengths as dyadics. In each radial interval $[0,R]$ use the exact knots $R(s-\beta\sin(2\pi s)/(2\pi))$ at the uniform parameter fractions, with the layer's own grading $\beta$. Use clamped quintics. Apply all R2162 endpoint equations exactly. In particular, if the disk's first three position controls at the rim are read from the rim inwards, use the matrix in the program to set the shoulder's final three controls by the exact transformed disk two-jet. The clamped right-end derivatives with last spans of lengths $a,c$ are
$$
 5(P_n-P_{n-1})/a,\quad
 20[(P_n-P_{n-1})/a-(P_{n-1}-P_{n-2})/(a+c)]/a .
$$
The two ends away from the seam use the reflected waist and regular Cartesian pole equations. In particular horizontal order-one modes have zero value and second radial derivative at the pole, higher horizontal modes vanish through order two. The vertical order-zero mode has zero first derivative, order two can begin quadratically and higher vertical modes vanish through order two. This gives a $C^2$ pole and a $C^2$ seam. Interpolate each layer by the not-a-knot cubic through the initial and positive-time coefficients, treating the initial spatial field as a separate cardinal term. The third layer in the last row has zero initial field. No further off-node solve is included.

**Enclosure.** Solve for the cardinal second derivatives with 256-bit Arb. Form the four Bernstein controls of each piece of width $d$. For endpoint values $x,y$ and second derivatives $a,b$, the inner controls are $(2x+y)/3-d^2(2a+b)/18$ and $(x+2y)/3-d^2(a+2b)/18$. Contract with the actual spatial coefficients before taking absolute values. Treat the initial term and positive-time sum separately. In space use the convex hulls of the position and of the first derivative spline, taking the sum of absolute Fourier coefficients within each Cartesian component before the Euclidean norm. For the disk angular derivative divide each control bound by its Greville abscissa, omitting the first, whose angular derivative vanishes exactly. Linear reproduction then bounds the derivative divided by $r$, including the limiting frame at zero.

For each position control one may also use the 322 equally spaced quadrant endpoints and interior angles. The distance to a probe is at most $.786/321$. At a maximum take the fixed unit projection along the maximizing value. Unless the maximum is an endpoint, its scalar derivative vanishes. Add half the squared probe distance times the second derivative bound obtained by the componentwise frequency-squared sums. Take the smaller position bound. Use convexity in space and time and add layer prices, even for incompatible time knots.

**Roundoff allowances.** Each Arb midpoint exported for multiplication is checked within $10^{-13}\max(1,|x|)$ of its dyadic export $x$. Positive differentiation and division factors are exported upwards with an explicit Arb comparison. There are fewer than 40 terms per time dot product and the absolute exported weights are below 160. For maximum absolute input $u$, the sum of weight conversion errors is below $6.4\,10^{-10}u$ and even 80 binary64 rounding steps on absolute sum $6400u$ cost below $6\,10^{-11}u$. The code pays $10^{-9}u+10^{-30}$ per ordinary coefficient. The collapsed ratios get an extra $2\,10^{-9}u$. For the three-term seam matrix product with matrix $R$ propagate these radii by $|R|$ and add $3\,10^{-9}(1+\max|R|)u$, covering three midpoint errors against controls of size at most $6401u$ and six rounding steps. In each angular dot product augment the propagated errors by $3\,10^{-12}$ times the absolute coefficient mass and $10^{-26}$, covering the checked trigonometric exports and at most 200 rounding steps. Remaining positive sums, differences (charged relative to the absolute difference), products and square roots are enlarged by a final factor $1+2\,10^{-9}$ after adding $10^{-18}$ per layer, more than needed for 2,000 steps with unit roundoff $2^{-53}$. The table uses additional outward decimal slack.

**Geometry.** Combine the two column bounds in quadrature in each chart. The R2159 singular value bounds .22777 and .86250 give immersion and sine of the normal angle below .0132. The same holds along the linear homotopy, so the consistently oriented unit normals differ by less than .0133. At radius .3308 the R2155 weighted support surplus is still at least
$$
 .11476-.000194-(1.987947+2\cdot.3308)\,.0133>0.
$$
Apply its weighted-flow argument. Both endpoint positions may change, so add .000388 to the R2194 diameter and subtract .000388 from each R2151 displacement lower bound.

[Program and all layer identities](https://github.com/Rogerhu12/math-research-public/blob/20236784e46ff6a1fab32b5cbb4393eef97fbd42/.github/workflows/larger-6b811939-exact-radial-endpoint-and-time-hulls.yml) · [Run 48942647436](https://github.com/Rogerhu12/math-research-public/actions/runs/48942647436) · artifact 16603845598. SHA-256 of report c08772b2efe344bc3f24b4a16567ea153f12eec74ad37775cbb44442bcae04ac, ZIP ae510d664bcfb10c1446168a5c4c9ff83b83c345bddb6c6175d40c2557957cf4. Reproduce the coefficient layers at the runs of the indicated results.
