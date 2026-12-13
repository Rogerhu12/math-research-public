# R3143. An actual moving displacement carrying the thirteen-position initial change

Start from $Y=Y_R$ of R3006, $X=Y(0)$ and the R2698 field $W$ at zero. Use exactly $g'=(X+W)^*e$ throughout. This test solves for a new field $D(t)$ on the whole movie, with $D(0)=0$, and evaluates the positions
$$
 Y(t)+W+D(t).
$$
Only the **initial** position of R2698 is prescribed here. The thirteen moving fits, including the endpoint, are free to change.

**Numerical comparison.** The entries are sampled spectral peaks in ppb, using two new spatial grids. The first application of the inverse at 53 times gives the best full-motion test. Both maxima occur at $t=.871$ between solve clocks.

Time knots | Fitted residual | Iterations | Shift .317 | Shift .863
---|---|---:|---:|---:
None | $D=0$ | 0 | 80.66763 | 80.81470
27 | transfer | 1 | 31.36434 | 31.43188
27 | full | 1 | 32.50591 | 32.53349
27 | transfer | 3 | 72.01079 | 72.76692
27 | full | 3 | 119.52768 | 119.76207
53 | transfer | 1 | 4.17353 | 4.16655
53 | full | 1 | 4.14487 | 4.11764
53 | transfer | 3 | 29.97325 | 29.98298
53 | full | 3 | 252.60126 | 253.31665

On the last grid the largest measured absolute principal curvature for the 53-knot full first iterate was below $3.01972$, and the largest measured positional change from $Y$ was below $5.0\cdot10^{-8}$. On the short piece $[.697,.703125]$ the sampled cost there fell from $53.7121$ to $.61884$. The measured errors exceed $.01$ ppb. These figures neither certify a continuum maximum or reach nor show improvement over the best paths with the original B metric.

**Exact reuse on refined B positions.** For a B position $V$ with the same material coordinates let $A=W+D$. Write $G(F)=dF^T dF$. The additional cost tensor on a B motion is
$
 C_A(V)=G(V+A)-g'-(G(V)-g_B).
$
It satisfies the identity
$
 C_A(V)=C_A(Y)+2\operatorname{sym}(dV-dY)^TdA .
$
Indeed the term $dA^TdA$ is identical in both expansions. The transfer row therefore tests a correction reusable at a changed position with a price increment at most $2\|d(V-Y)\|_{g'}\|dA\|_{g'}$ in dimensionless operator norm. This estimate needs the two differential bounds on the changed region, with no derivative in time.

**Physical dictionary and solve.** Use the R2698 stored initial row 1 and the exact graded $(102,69,44)$ moving quintic space with binary64 parameter $.76$ and the R2546 sewing rules. The 27 times are the knots of $Y$. The other 26 are their stored midpoints. At each positive knot fit a Cartesian field with free waist mark. Take $U=Y(t)+W$, $J$ the Gram differential at $U$ and $Q$ the homogeneous quadratic Gram term, always in a $g'$-orthonormal frame. In the transfer column take
$$
 r=2\operatorname{sym}d(Y(t)-X)^T dW.
$$
This isolates exactly the additional strain in passing from the B pair $(Y,X)$ to $(U,X+W)$. In the full column take $r=U^*e-g'$. The sign convention is such that the current residual is $R=r+Jz+Q(z)$ for field $z$.

Start both solves at zero. For the successive pairs $(\mu,p)=(8\cdot10^{-10},0),(5\cdot10^{-12},.325),(3\cdot10^{-13},.51)$ take the R3099 regularized inverse $T$ with parameters $\mu,p$, using the sum of both squared residual norms at each material point in the common weight, capped at 20, with $10^{-25}$ added to the mean. Keep $J$ fixed. Update each field by
$$
 v=T(R),\qquad z\ \longleftarrow\ z+v+T\big(Q(z+v)-Q(z)\big).
$$
The training grid uses four midpoint radii per interval on the new band and 155 interior angles per quadrant. For each table row use not-a-knot cubic time interpolation of its dyadic position vectors, keeping all 53 or just the 27 original times. In particular the position increment is evaluated before computing the true Gram.

The independent grids use the original $(164,107,62)$ partition, with respectively 3 and 4 shifted samples per radial cell, 195 and 241 shifted interior angles, and all chart and angle ends. Test the five equispaced times including endpoints on each piece, adding $.63012809,.6378843750000001,31/48,.650625,5/8,.7$ wherever interior. A low price at the fitted clocks alone is insufficient. For example the full third iterate had training peak below $.791$ at the piece 13 midpoint $.6443333333333333$, yet the 53-knot interpolation exceeded $253$ at $.6331666666666667$ on the second check.

[Run 49058231567](https://github.com/Rogerhu12/math-research-public/actions/runs/49058231567), [source](https://github.com/Rogerhu12/math-research-public/commit/9a6782a1bc9a300f97d5b926341d645b2a0dd1cc), artifact 16656214669. SHA-256 of archive, state and report

```
9c2dc867d1291f742677ceb260f2fd7ad8b011215ca009822bf6baecbb1a94b1
9895eafa748daaef4f32220a13011f0b94fad40485fcedd54ac09415f94cfb3f
eb3565b716faeebdf605ef05b06d9b8f0cc22dbcbf64355e590a266af66d1922
```

