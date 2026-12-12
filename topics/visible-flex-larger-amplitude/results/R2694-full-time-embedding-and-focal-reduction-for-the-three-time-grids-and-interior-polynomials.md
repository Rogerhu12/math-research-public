# R2694. Full-time embedding and focal reduction for three time grids and interior polynomials

**All times, all labels.** The R2642 polynomial movie with both degree-sixteen pieces is a continuous path of spatial $C^2$ embeddings of the fixed R2530 B material sphere. It satisfies
$$
 D_0<3.306938,\qquad
 \delta_{\rm mat}>.66289>.2D_0,\qquad
 \delta_E>.06459 .
$$
At every time its reach truncated at $.3308$ equals its focal radius truncated at $.3308$. Thus the only remaining reach test for this motion is local curvature. A global upper bound $3.0238$ for the absolute principal curvatures would suffice. This conclusion by itself does not give such a curvature bound.

**Larger simultaneous family.** To the exact R2151 position $P(t)$ add the following four types of corrections, one from each set. Choose continuously in the spatial $C^2$ topology and impose the B initial position. Use the same material labels throughout.

1. Any convex combination of values of the three-layer B displacement from R2506, at arbitrary times. This includes the secant of any two such displacements.
2. Any convex combination of zero and the 26, 38 and 62 positive-clock displacement vectors of the three R2606 spatial configurations. Take these as the corresponding Cartesian functions, over and above the three B layers.
3. Any convex combination of zero and the thirteen further displacement functions from R2634 on the tripled native knots.
4. Any sum of the R2642 internal Cartesian corrections $C_j$ with total absolute coefficient at most $\sqrt{32}$. Use all 26 intervals, degrees eight except for 8 and 13, and omit the zero endpoints. Different intervals are allowed in the sum.

In particular this covers all three broken secant paths of total correction, as well as the additional position refinement on the thirteen clocks joined by secants of total correction. A metric estimate for a selection must use that selection itself. The fourth allowance concerns the polynomial pieces, with no assumption that the individual rational cardinal weights in R2682 satisfy that same absolute-sum condition.

**Why the internal polynomial fits.** At cosine index angles $\theta_j=j\pi/h$ put $p_j=1/h$ with the two endpoint masses halved. For evaluation at angle $\theta$ the cardinal weight is $p_j K(\theta,\theta_j)$ with
$$
 K(\theta,\phi)=1+2\sum_{k=1}^{h-1}\cos(k\theta)\cos(k\phi)+\cos(h\theta)\cos(h\phi).
$$
By discrete cosine orthogonality $\sum p_j K(\theta,\theta_j)^2=K(\theta,\theta)\le 2h$. Cauchy-Schwarz gives the required bound for $h\le16$. Each endpoint correction to the secant vanishes. Continuity across intervals follows in the full spatial norm.

**Chart estimates.** Here are uniform upper bounds in units of $10^{-6}$. Columns are position and both regular derivative columns. Entries for set 4 are for one control, before applying the absolute coefficient budget.

Set|Shoulder|$x$|$q$|Disk|$r$|$q/r$
---|---:|---:|---:|---:|---:|---:
2, all 126 entries|52|203|1245|3|15|4.3
3, all 13 increments|.025|.2|1.7|.03|7|1.7
4, all internal controls|22|92|571|1|4.6|1.4

For these three rows use exact dyadic knots, R2506 endpoint equations, and 192-bit ball operations on each control. For a row of Fourier coefficients take absolute sums in each world component and combine the three sums in quadrature. Apply this to the quintic B-spline control rows $P_i$, to $5(P_i-P_{i-1})/(H_{i+5}-H_i)$ in the clamped knot vector $H$, and to angular derivative coefficients with the actual integer frequencies. These estimates use positivity and partition of unity, including on repeated knots. For the last column on the disk, the first differentiated angular row vanishes at zero. Divide the norm of each remaining angular row by its positive Greville abscissa $\sum_{j=1}^5 H_{i+j}/5$. The resulting maximum is valid by linear reproduction of $r$ and passage to the limit. For every exported norm add $2\cdot10^{-13}\max(1,|x|)$ to its midpoint rounded to binary64 and check domination by ball comparison before taking maxima.

**Global geometry.** Add set 1 using the uniform R2506 estimates $.000194,.003,.0082$ for position and the two derivative operator norms. For the remaining sets combine the columns in quadrature, then add the bounds including $\sqrt{32}$ for row 4. The total position change from $P$ is below $.00038$, the derivative changes below $.0077$ and $.0083$ respectively. Divide by the R2159 singular value lower bounds $.22777,.86250$. Throughout the spatial straight homotopy the differential stays injective and the sine of the angle of the normals is below $.034$. Indeed projection of an old unit tangent on the new normal costs at most the derivative error times the old inverse norm. The normals stay consistently oriented and their distance is below $.0341$. The support surplus for R2155 at radius $.3308$ remains positive since
$$
 .11476-.00038-(1.987947+2\cdot.3308)\,.0341>0.
$$
Apply that weighted-flow argument to get embedding and the focal reduction. The initial diameter bound is R2506 unchanged. Each displacement comparison loses less than $.00076$ by comparing both maps in the same ambient isometry tests with R2151.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/b0263ab381d3f3e27eadcc74df6a6fde608be1e9/.github/workflows/larger-6b811939-support-and-normal-angle-of-the-three-physical-meshes-and-interior-corrections.yml) · [Public run 48964051079](https://github.com/Rogerhu12/math-research-public/actions/runs/48964051079). Parts 0–7 cover set 4 by interval index modulo eight. Parts 8–13 cover the four groups of stored positions by archive index modulo six. SHA-256 of coupled-report.json in part order follows.

```
466ea02abc1e81ad1c89e8ea8651d501b5974941fb8c9297b33fc97d5b7d32cc
59459c4bf348dcbf7fa03376e53bb52a3aef3c500357cf4403fb762b8eab27a8
e6ed489c7e01cbaa25d924d32a120f4c35e83bb832f9e388b6bde89230ea2560
4ca2e1a88df241a490e76095a9c16d5b35ace94ed1064ecf0eac07273593886f
62a6b0b8df26820de83f1c78b2e67a27cc4470fde17fcbff2efe33b70d27e69b
8b1a15672de3db6d61827b5e768ee7268b40d0521c14a6c299fe7cdd3ae6661d
4c2b98e56d976e7c12285b1248bd9ef5abb03ad85c0a03f5456b19bf3ff500a9
9fe8487afd4018ec3e388f2af52c1c2d06f72b46e40be4777986b48230583d66
769dbc957269edad1e91209e3f18c5343288f99cc62fb7f2fcce6873c2d06362
71c5b571b31b70bac9b9bb95889fa52eff01896346505aed663b25f7f93f9be5
af09beae338985532ce5563119f5cb2c495792a7f48c6c5ae70f737ad3a0695d
f423ae662b378a0c1fdaea41fa9fbc8534533f6de0dd41ecead01c2b6e594f47
ad965f9c4dd1ec2b00d647f0f7a91e220f65607eb15f5f6052e4ee51b7c8dd46
dff53cb69794043ffa13ddf4751d62351861c6fd752745c1ad2bdc3f05c38bcd
```
