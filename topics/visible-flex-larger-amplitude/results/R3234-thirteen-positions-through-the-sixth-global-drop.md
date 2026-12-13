# R3234. Thirteen prescribed positions through the sixth global drop

**Proved.** Append one further actual movie to the six time refinements with the R3230 positions on the B material sphere. All seven keep all thirteen prescribed positions, exactly eleven of which pass the $.01$ ppb test. The sixth strict drop is on the full domain, from above $3.10349449$ to
$$
 1.20<M<1.496067\quad\text{in ppb}.
$$
Here $M$ is the supremum over all material points, unit directions of the original $g_B$ and the full interval $[0,1]$. The last step uses the actual simultaneous material and time refinement of R3227. This last movie is continuous into spatial $C^2$, embedded, and has reach $>.3307>.1D_{\rm old}$ on the whole interval. Its displacements are those of R3230, in particular above $.66289,.06459$ respectively. This is separate from the two-window refinement. The last positive knot at $1$ uses the R2718 pose, so the old R2862 end mesh belongs to the unmodified R3227 construction.

## New motion

Start from $Y_*$ of R3179 and R3227. At each of the thirteen clocks $e$ let $Z$ be the prescribed R3230 position. Use the R3230 cutoff $s$ with the background $P$ and this starting motion. Set $D=Z-Y_*(e)$, including the changes already made by R3179 at $.697,.703125$. On the disjoint supports take
$$
 \widehat Y(t)=\frac{Y_*(t)+sD}{\sqrt{1-10^{-9}C\,s(1-s)}} .
$$
Use $C=3$ at $.622$, $C=4.65$ at $.703125$ and $C=0$ elsewhere. The denominator is one at each prescribed knot and wherever the cutoff vanishes. These two small similarity changes center a bound on the segment variance without changing the prescribed maps.

For each $g_B$-unit direction $v$ the table bounds $10^9 |dD(v)|^2$ by $B$. The column $A$ bounds the price of $Y_*(t)$ in ppb on the support.

Knot | $A$ | $B$
---|---:|---:
$.622$ | .86 | 6
$.697$ | .50 | .40
$.703125$ | .50 | 9.30
All others | .86 | .41

Indeed the two changed knots lie on the closed pieces 14 through 16, with bound $.480$ by R3227. Each other knot is on at least one piece priced below $.84$ by R3203 or R3227, including the left endpoint of piece 13 by piece 12. The old price rises by less than $.02$ under the jet cutoff. The price of $Y_*(t)+D$ is below $.04$ by R3230 and the R3134 live estimate.

## Differential costs

Use millionths for differential norms. From a regular shoulder or disk bound divide by $.22477,.79$ respectively to get a bound on $g_B$-unit vectors. In addition to R3134, R3182, R3206 and R3230, read the shoulder columns separately in the R3134 run, [49060829450](https://github.com/Rogerhu12/math-research-public/commit/14600ae994636429450846de94dceb9343d38d0c). For the difference from the first-grid map the following upper bounds follow by quadrature of the two columns.

Knot | Shoulder | Disk
---|---:|---:
$.622$ | 17.30 | 7.50
$.703125$ | 19.86 | 10.32
$.776$ | 2.40 | 10.75
$.856$ | 1.42 | 10.75

The R3179 correction at either changed knot costs at most $1.69$ in the regular charts, hence at most $7.53$ on material unit directions. This proves the $.703125$ row since $19.86/.22477+7.53<96$ and $96^2/1000<9.30$. At $.697$ the first-grid difference costs at most $10.32$ on the regular disk, and the R3179 addition costs at most $1.69$ there, giving a material bound below $16$. For the shoulder use [run 49071283111, part 0](https://github.com/Rogerhu12/math-research-public/commit/539e341619749a9a9e0c241a3c1fe91f23916220). The R3090 test of $g_B-M_0 dD_{\rm old}^T dD_{\rm old}$ for $D_{\rm old}=Z-Y_R(e)$ on all 848 cells admits $M_0\ge10^{10}$, so $D_{\rm old}$ costs at most $10$ on material unit directions. Together with $7.53$ this gives the second row. Report SHA-256

    e8aa96aa62b3aeb74fc4a41e76efe188fe5f876bb31be9f4aa8bbe6cc3efe4aa

All other rows use the unmodified first-grid difference. In particular at the first and two last knots use $1.50,15.60$ from R3134, and at $.916$ use R3230.

## Peak and geometry

The squared chord identity gives a price at most
$$
 \frac{(1-s)A+.04s+\max(C,B-C)s(1-s)}
 {1-10^{-9}C s(1-s)} .
$$
Maximizing the numerator quadratic on $[0,1]$ and bounding the denominator below by $.999999998$ gives upper bounds $1.26,.51,1.45,.87$ in table order. The unmodified maximum above $1.20$ is attained off these supports since their old costs are below $.86$. This proves both sides of the price claim, using R3227 elsewhere. The previous six peaks are those of R3230.

For the reach estimate work before the similarity. At every knot except the two changed by R3179 the frozen segment is the one already verified in R3134, R3182, R3206 or R3230. The live jet allowance is identical. At the two changed knots the R3179 and R3134 endpoint signs hold at $k=3.02378$. Between these endpoints use
$$
 p=.000026,\quad q=.0122,\quad b=.199,\quad h=400
$$
in R2830. Indeed R3134 allows $.0000239,.0073$ for the jet differences and R3179 adds at most $.00000169,.004$. The Hessian bound follows from the endpoint mass tests there. For the common stretch one can use the R3179 singular bounds at the changed endpoints, subtracting $.000025$ for the rational change, undoing disk factors and subtracting the jet difference. The interpolation loss
$$
 (2kp^2+2pq/b+3h(p/b)^2)/8
$$
including a further $3\cdot10^{-8}$ for live jets is below $.0000031$. Raising $k$ by $.00010$ covers this at live stretch above $.198$. For the global reduction use the two frozen endpoints relative to $P(e)$. At the old shared knot use sets 1 and 2 of R2694, at $Z$ add the R3134 positions and jet estimates, and at the changed knot add the R3179 corrections to the old one. These stay within $.00038,.0077,.0083$ for position and regular differentials, also after taking a convex combination and adding the two live differences of size $10^{-12}$ as in R3230. Equivalently for the R2718 endpoints use sets 1 through 3 of R2694. Hence the reduction to focal radius applies everywhere on the supports. The similarity has factor at least one and preserves embedding while increasing or preserving reach. The initial map and the final prescribed position are unchanged from R3230.
