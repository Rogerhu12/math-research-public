# R3203. The fifteen retained B intervals are all below .84 ppb

On the same $Y_R$ and $g_B$ as R3111, the **whole-time, whole-material** peak on the union of its fifteen closed intervals is below $.84$ ppb. The disk contribution is below $.49$ ppb. This reuses exactly the two R3111 reports. The key improvement is to approximate the quadratic spectral term directly on each radial cell.

**Two radial approximations.** Use the notation and the exact test matrices $W$ of R3111. At a test time decompose the tangent as $U+S$, where $U$ is the sum of the native and correcting parts, and $S$ is the spectral contribution from R2151. In the R2654 global normalized radial coordinate the local interval has center $c$ and half-width $h<.005$, with $|c|\le1-h$. On the local ellipse of parameter $R$ the sum of distances to the global foci is at most
$$
 2+h(R+R^{-1}-2).
$$
Indeed write a point as $(1-h)v+h z$ with $v=c/(1-h)\in[-1,1]$ and $z$ on the local standard ellipse. Use convexity of the sum of distances. For $R=35,15.5$ the right side is below $s+s^{-1}$ for $s=1.5,1.3$ respectively.

Each entry of $S$ has angular and radial Chebyshev coefficient mass below $.03$ at every test time and at zero. The reported combined masses are below $.007624,.021896$ on the two charts. The clock contractions in R3111 give the same error bound on the sum of absolute coefficient errors before summing the remaining modes, so the relaxed threshold covers exports and arithmetic.

In the proof only, approximate $S$ in the two mixed terms of the Gram by local degree 22. Approximate $S^TS$ **as a matrix polynomial** by local degree 32. For real longitude, the entrywise errors are respectively at most
$$
 \frac{2(.03)1.5^{120}}{35^{23}(1-1/35)}<3\cdot10^{-16},\qquad
 \frac{6(.03)^2 1.3^{240}}{15.5^{33}(1-1/15.5)}<9\cdot10^{-15}
$$
by the Chebyshev coefficient estimate on the indicated ellipses. The transpose is algebraic when extending off the real axis. Before clearing denominators the Frobenius norm of $U$ is bounded by $5,19$ on the two charts. Indeed the native row masses are below $1.90,7.23$, the correction row masses below $.0008,.0131$, and the correction clock mass below seven. All compensating disk factors of R2654 are bounded by one. For either Gram multiply the sum of twice the $U$ bound times $\sqrt6(3\cdot10^{-16})$ and $2(9\cdot10^{-15})$ by the squared $W$ bound, using $4.67,1.56$ respectively. For the difference of two Grams this gives a uniform cost below $2\cdot10^{-12}$. The same estimate works for the initial defect.

Multiplication on positive disk cells by $(r/f)^2$ as in R2654 now leaves radial degree at most 34. The mixed terms cost at most $5+22+2$ and the pure $U$ terms at most $12$. Angular degree is still at most 278, with the same reflection parity. Thus the spatial factor before undoing the disk multiplier is below
$$
 \sec(34\pi/168)\sec(278\pi/1536)<1.48.
$$

**Grid arithmetic.** On the shoulder use $u=2^{-53}$ and the R3111 contraction lengths. The native entry error is at most $343(1.90)u$, and the spectral error at most $18960(.008)u$ since the single-control mass is also below $.008$ there. The correcting contractions cost at most $3(10+6+124)7(.0008)u$. Even charging the seven contributions separately before cancellation, the layer sums and exports cost below $2\cdot10^{-14}$ by $7\cdot7\cdot10(.251)u$ for the layers and the R2654 table estimates. With the additions the raw tangent entry error is below $1.2\cdot10^{-13}$. The full raw tangent has Frobenius norm below six. Using $2\cdot10^{-14}$ for evaluating $W$ as in R3111, the transformed tangent error is below $1.8\cdot10^{-12}$. Its operator norm is below $1.11$ by the R3111 comparison. The two Grams therefore cost below $10^{-11}$ together including the short arithmetic. On the disk retain $5\cdot10^{-11}$ from R3111.

**Full interval.** In the R3111 formula use the following upper inputs. Both $m$ and the grid reserve $d$ are in ppb. The reserve includes the change to the truncated expression. The initial defect $k$ and the denominator undoing factor $b$ are dimensionless.

Chart | $m$ | $d$ | $k$ | $b$
---|---:|---:|---:|---:
Shoulder | .37825 | .012 | .01341 | 1
Disk | .11975 | .055 | .02234 | 1.266

Here $m,k$ are outward bounds on the largest grid measurements in the archived cell summaries over all fifteen intervals. The physical price on each whole chart in ppb is at most
$$
 1.415\left(\frac{1.48 b(m+d)+.002}{1-1.48 b(k+2\cdot10^{-7})}+.000201\right)+.000201.
$$
The $.002$ restores the full spectral contribution. The time extension and its two changes of background are exactly R3111. Substitution gives the stated bounds. This does not address the remaining eleven intervals or claim the $.01$ ppb target.

[Run 49053077033](https://github.com/Rogerhu12/math-research-public/actions/runs/49053077033), [source](https://github.com/Rogerhu12/math-research-public/commit/f9e2ddcfbbe03a7558b08ed2740992818ebfefe9), jobs 150886479229 and 150886479450. Use the TANGENT_MASS and SPECTRAL_COMBINED lines and the SURFACE_SLAB rows with the report digests in R3111.
