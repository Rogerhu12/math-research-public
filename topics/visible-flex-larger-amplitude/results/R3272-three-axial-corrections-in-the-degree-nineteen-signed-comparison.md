# R3272. Three axial corrections in the same degree-nineteen signed comparison

Use any R3228 admissible pair of fields on the original $P$ with the original $g_*$. This includes the enlargements permitted by R3264 and R3268. Let $N=10^9$ and take a continuous symmetric ambient matrix $S(t)$ with $\|S\|_{\rm op}\le4$, zero at both terminal times. Form the final image by multiplying the R3228 motion by
$$
                  L(t)=\big(I+S(t)/N\big)^{1/2}.
$$
The square root is taken **after** interpolation of the coefficients. In particular the three diagonal entries are independent variables. The position keeps the original endpoints and displacement witnesses, spatial $C^2$ continuity and reach $>.330655>D_0/10$.

Take $p$ in ppb bounding the absolute value of
$$
 N\big(|dP|^2-1\big)-2dX\cdot dV-2h T_P+
 \frac{|dh|^2-|dV|^2}{N}+\langle S dP,dP\rangle                 \tag{1}
$$
on the $g_*$-unit directions, at all material points and all physical times. Here the field amplitudes $h,V$ are in nanounits and $T_P$ is normalized as in R3188. The new relative Gram price in ppb is bounded by
$$
                       \frac{p+.00084}{.99979} .                 \tag{2}
$$
Thus a sufficient target on (1) is $.00915$ ppb. In the R3256 spatial test add $606\eta$ to the numerator in (2).

## Geometry of the matrix change

The R3208 comparison with the R3228 bounds gives each unscaled image reach at least $R=\min(.3308,1/3.02429)$ by its two-sided offsets. For any two image points $u,v$ the two tangent balls give
$$
 {\rm dist}(v-u,T_u)\le |v-u|^2/(2R)
$$
where $T_u$ is the tangent vector plane. For an invertible linear map $L$ the left side on the transformed surface is bounded by $\|L\|$ times the old left side. The new denominator in the reach comparison therefore allows radius $R/(\|L\|\|L^{-1}\|^2)$. Indeed the strict inner normal segments then have a unique nearest point by expanding the squared distances to any other point. Here the allowed radius is at least
$$
 R\,(1-4/N)/\sqrt{1+4/N}>.330655 .
$$
Time continuity follows by continuity of the positive definite square root and the spatial composition.

## Mixed terms with the graph

Before the change of labels let $Y$ denote the implicit graph on $P$. At a $g_*$-unit direction the R3228 height, slope and ray estimates give
$$
 \|dY-dP\|<.000021,\qquad \|dY\|+\|dP\|<2.00003 .
$$
For the first bound use
$\sqrt{1+2.035\cdot10^{-9}}\,(3.025\cdot10^{-7}+2\cdot10^{-5}+2.2\cdot10^{-9})$
on the exact rays and then the spatial $C^1$ approximation of R3208 within the strict margin. The additional numerator in ppb is exactly $\langle S dY,dY\rangle$. Replacing $dY$ by $dP$ in it costs at most $4\cdot .000021\cdot2.00003<.00017$. The label denominator does not change. Adding this to the R3228 reserve proves (2).

## Time coefficients, spatial matrices and signs

For any constant symmetric ambient matrix $B$ let $H_i(B)$ be the Bernstein controls of $dP^T B\,dP$ elevated from degree twelve to eighteen. With an affine $S$ on a clock interval and values $S_0,S_1$ at its two ends, append to the R3268 index $j$
$$
 \frac{19-j}{19} H_j(S_0)+\frac{j}{19}H_{j-1}(S_1).
$$
At either extreme omit the term with vanishing weight. This adds only linear columns to each inequality for a direction, keeping the same temporal order and quadratic line search remainder. In the R3256 notation replace $C$ by $C+D\,dP^T S\,dP$. The bounds on spatial degrees there remain unchanged.

When retaining all reflection symmetries one may restrict to **diagonal** $S$ for the objective (1). For each matrix sign change $R$ in the reflection group, the fields and coframes at reflected labels transform by the same orthogonal action. Thus the signed objective is unchanged under conjugation $S\mapsto R^TSR$. Its supremum over the sphere and all physical times is convex in the matrix function. Averaging over the three independent sign changes removes all off-diagonal entries and preserves the norm constraint and shared endpoints. This reasoning also applies to control prices on a complete reflected mesh. It does not assert optimality of a diagonal change among arbitrary nonlinear position corrections.

## Joint search on the physical clock

Use the geometry and selected words of R3264. On each of the three runs tested in R3268 also allow its selected word sequence as a starting point. When making this comparison use the lower of the two highest prices across controls, direct samples and both grids, breaking ties by the sum of those four values. All applicable R3268 field scalings are checked against the new geometric budgets. Convert the previous integer lists by the ratios of the old and new scales before truncating. Order the connected runs of at most nineteen intervals by the largest control price on either of the two grids. Use the three highest. Inside each run start with the chosen word in the two R3268 budgets, with zero matrix correction. Apply the R3268 exchange with three further columns per interior endpoint, each bounded independently by one and multiplied by four in the matrix response. Keep both ends zero and use the same coefficient lattice. These three coordinates are outside both field budgets. Use the training mesh $(173,82,.237)$ with the same R3268 contacts, adding the coordinates of the largest fifteen direct samples on each previously tested run at each of three-quarter and full strength in R3268.

For the two-grid replay form $dP^T S\,dP$ independently by multiplying the affine matrix by the degree-six derivative and then by the other derivative. Elevate this degree-thirteen result to degree nineteen. Take fractions $z=1/4,1/2,3/4,1$ on the segment from the starting choice to the new solution. If $F_0,F_1$ are the two arrays of controls in (1), the fraction uses
$$
 (1-z)F_0+z F_1-z(1-z)Q(\Delta)
$$
with $Q$ the R3268 homogeneous quadratic and $\Delta$ the change in both fields. In the direct tests differentiate the graph itself and add $z\,dY^T S\,dY$ before normalizing by the label Gram. Apply the R3268 four-price comparison against the new starting point. The axial matrices are affine in time and the accepted fraction is common to the whole run. All comparisons with finite grids here require additional enclosures before applying (2).


## Results on the 392 intervals

The [source](https://github.com/Rogerhu12/math-research-public/commit/237c702aa6ba245ec71e105aea0e882f1669fce9) ran in [job 151115192483](https://github.com/Rogerhu12/math-research-public/actions/runs/49125178653/job/151115192483). The comparison starts from R3264 on all three blocks. All prices below are in ppb, rounded upward. The shifted and partition columns give the maxima over the signed time controls (1) on the two R3204 grids. The direct columns give the maxima at five physical times per interval on the corresponding grids.

Knots | Fraction | Shifted | Partition | Direct shifted | Direct partition
---|---:|---:|---:|---:|---:
169–181 | 3/4 | .822163 | .857169 | .802500 | .857169
183–198 | 3/4 | .838072 | .846493 | .818922 | .833703
200–212 | 0 | .697337 | .852141 | .697337 | .852141
All before | | .948330 | .960763 | .925469 | .939628
All after | | .838072 | .857169 | .818922 | .857169

In the first block the partition control price grows to $.947209$ at full strength. In the last block the full proposal would bring the larger of the four prices down below $.788280$, but its shifted control price exceeds $.782330$. Every positive tested step in that block fails the shifted comparison. The program keeps the old choice there.

A single selection changes 27 intervals. The rest use the same archived choices and common exterior bound as in R3264. The limiting control interval on the shifted grid is 185. On the partition grid the common boundary of 175 and 176 gives the largest value. The change from R3264 involves both the exchange of fields and the ambient matrices. These numbers measure that combined change, with no attribution to either part in isolation.

[Artifact 16681943439](https://github.com/Rogerhu12/math-research-public/actions/runs/49125178653/artifacts/16681943439) includes the integer choices and replay. The respective SHA-256 values of the coefficient and report files are

* 169 — `59fcd0fedfc38655505ef57d0d10205af5809364edc50e2146353e6c13afc062` and `6ea0fcedbacf22e9fcc89c06e02ed9db9d559adf85628e27f8e1b0f566f5f635`
* 183 — `64dafc961d35e9b62b77a16b102315963a20f3c1c3c188c993f5ab2786bfcac0` and `2c8adf65b3ff0497338cc11f296efca45b012fbeed89b860cd95666d9fceabdb`
* 200 — `bd3fd6db2f7681c7d13262387dae8298782a32869997bfb96a1c19dea3bff2d5` and `f885a52336b71a35d2e2d8dda58b10b9aae45cba193cd9ef23cea256dbecc777`
* Combined — `040e7d0b94c0cc17254251ff5a497ca16bf73fd49d004c8d4f84147c9c0b991a` and `cac761a5bb73cbfd4bce895e6296a77b97735a965ea63a14b32db9bdc84cd9e9`
