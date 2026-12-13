# R3188. Actual material normal graphs with the complete gradient square on the full 393 motion

Use $X=F_0$, $g_*=X^*e$ and the unscaled $P$ of R3116. Use a scalar on the **material sphere** with no ambient height budget. This permits the gradient square to contribute to the useful strain. The following test needs no interpolation of ambient heights and no spatial third derivative of the tangent correction. The tube test includes a third derivative of the fixed background, multiplied by the product of the height and its first derivative.

## A sufficient physical construction

Write $a=P^*e$, $n$ for its oriented unit normal, $S$ for the shape operator with $dn=-dP\,S$ and $b=aS$ for the second form. Let $h$ be a spatial $C^2$ scalar on the material sphere and $V$ a spatial $C^1$ tangent field along $X$, continuous in these norms in time and supported on $[t_{12},t_{27}]$. In ordinary units require
$$
 |h|\le H\le10^{-7},\quad |dh|_a\le10^{-4},\qquad
 |V|\le m\le 2\cdot10^{-8},\quad \|dV\|_{g_*}\le L\le10^{-7}.
$$
Consider the two simultaneous maps $Y=P+hn$ and $U=X+V$ before smoothing or projecting. Use $K=3.025$, $e=2.035\cdot10^{-9}$. For $g_*$-unit directions $\xi$ their squared-speed difference is exactly
$$
 (a-g_*)(\xi,\xi)-2dX\xi\cdot dV\xi
 -2h b(\xi,\xi)+|dh\xi|^2-|dV\xi|^2+h^2|S\xi|_a^2 . \tag{1}
$$
The cross terms involving $dh$ vanish by normality. There is no requirement that the gradient square be negligible.

Use $T$ of R3136, the triple product relative to $g_*$. Let $p$ bound in absolute value the first five terms of (1), replacing $b$ by $T$. If the curvature test below holds with strict uniform margin, a continuous spatial $C^2$ motion starting at $X$ has relative Gram error at most
$$
 \frac{p+2H K(1+e)e+H^2K^2(1+e)+2\cdot10^{-14}}{(1-L)^2-2\cdot10^{-14}} . \tag{2}
$$
It has the R3116 endpoint maps, reach $>.330655>D_0/10$, and the R3116 displacement witnesses. For the entire motion the supremum in (2) must include the unmodified exterior. The computation below addresses a local time band. A refinement to the target would also have to reduce the exterior errors.

For the metric, the area ratio differs from one by at most $e$, which proves the two $H$ charges. For the label change let $Q$ be the projection of $U$ to $X$ and $h_0=Km^2/2$. By R3092 the distance to $X$ is at most $h_0$ and the normal changes by at most $Km/(1-Kh_0)$. Since $V$ is tangent, the normal component of $dV\xi$ at $X$ is at most $Km$. The normal component of $dU\xi$ at $Q$ is thus at most $N=Km+(1+L)Km/(1-Kh_0)$. Projecting tangentially and using the inverse offset differential gives
$$
 \big||dQ\xi|^2-|dU\xi|^2\big|
 \le N^2+(1+L)^2((1-Kh_0)^{-2}-1)<1.9\cdot10^{-14}.
$$
These estimates hold throughout the homotopy $\theta V$. Approximate $Q$ by $X\circ\psi$ as in R3092, where $\psi$ is a diffeomorphism continuous in spatial $C^2$. Use the spare margin in (2) for this approximation and for smoothing $Y$ as below. The actual motion uses the smoothed position composed with $\psi^{-1}$. Both modifications preserve zero corrections off the time support.

## Curvature of the actual graph

Write $B=I-hS$, $z=B^{-1}\nabla_a h$, $w=\sqrt{1+|z|_a^2}$. The first form of $Y$ is
$$
 g_Y(v,v)=|Bv|_a^2+|dh(v)|^2.
$$
It is nonsingular since $HK<1$. Its oriented normal is $(n-dP z)/w$. At any interior smooth material point, covariantly differentiate in the background metric $a$ and contract with this normal. For $a$-unit $v$ the result is
$$
 b_Y(v,v)=\frac{ b(v,Bv)+\nabla_a^2 h(v,v)
 +2dh(v)\langle z,Sv\rangle_a+h\langle z,(\nabla_v S)v\rangle_a}{w}.
$$
The second derivative of $P$ contributes $b(v,v)$, and differentiating the normal derivative contributes both $-h|Sv|_a^2$ and the derivative of $S$. If $J$ bounds $|(\nabla_v S)v|_a$ on this region and $d_1=|dh|_a$, it suffices that
$$
 \sup_{v\ne0}
 \frac{|b(v,Bv)+\nabla_a^2h(v,v)|}{g_Y(v,v)}
 +\frac{(2Kd_1+|h|J)d_1}{(1-K|h|)^3}
 <3.02429 \tag{3}
$$
with a common strict margin across all smooth pieces. Bounds may vary by box or by time. A computation of the first quotient divided by $\sqrt{1+d_1^2}$ must be multiplied by this factor before using (3).

Here is why the test permits smoothing. For $P$ in regular charts the second derivatives are locally Lipschitz with uniform bounds in time. The analytic pieces have bounded third derivatives up to the edges. At the disk center each finite angular remainder after subtracting the compatible Cartesian two-jet starts in radial order three. Its Cartesian derivatives through order three are bounded on the punctured disk by differentiation in polar coordinates. The continuous second derivatives match on all faces, so the Lipschitz bounds persist across them. Hence $hn$ is uniformly spatial $C^{1,1}$ and continuous in spatial $C^1$. It has bounded weak second derivatives and (3) bounds the normal contraction almost everywhere.

Smooth $hn$ in a finite regular atlas by local nonnegative mollification and a fixed partition of unity. Keep $P$ itself unchanged. The new positions converge uniformly in spatial $C^1$, including uniformly in time. In each chart the normal contraction of their second derivatives differs by $o(1)$ from the corresponding local averages of the old contractions. Indeed the normals vary uniformly continuously and the second derivatives are uniformly bounded. Derivatives falling on the partition cancel on the limiting common value and derivative, and second derivatives of chart transitions give tangential terms for the full position. The unchanged second derivatives of $P$ can be put inside the same averages by uniform continuity. Since the first forms vary uniformly continuously, both signs of $b_Y\le (3.02429-\eta)g_Y$ in quadratic form order pass to the smoothed maps with at most $o(1)$ loss, for a fixed margin $\eta>0$. For each fixed smoothing radius the fields are continuous in spatial $C^2$ since the inputs are continuous in spatial $C^1$. The R3116 weighted support at $.3308$ remains positive. The position changes by at most $10^{-7}+o(1)$ and the normal changes by less than $.00021+o(1)$ from $P$, against the support surplus inherited there from R2151. Thus the smoothed maps are embeddings with the asserted reach by the same two-sided offset argument. The change of material labels preserves both image properties.

## A finite time calculation

Choose $h,V$ affine in time on each of the native intervals, with zero end coefficients at knots 12 and 27. The signed matrix of the first five terms with $T$ has degree at most **nineteen**. The old Gram uses degree twelve. The tangent term is affine, the two gradient squares quadratic and the exact product $Th$ has degree at most nineteen. Use Bernstein products before elevation. For a common multiplier $s$ on the two fields the degree-nineteen coefficients have form
$$
 G_j+sL_j+s^2 Q_j .
$$
The spectral maximum over coefficients on spatial boxes bounds the entire interval. Subdivision can be restricted to inconclusive intervals. The exact $h^2$ term and normalized second form can also be used directly in (1) at individual real times.

The floating point experiment uses the R3108 level-two tensor cubics, projecting a Cartesian field onto the fixed initial tangent plane. The scalar height has even reflection parity and uses its own polar two-jet. Reuse the sparse normal matrix at knot 19. In each static fit replace its slope contribution by the correct slope for the current knot, carrying the difference times the previous height into the right hand side. This is a proposal iteration. Only recomputed values with the actual slopes are used in selecting coefficients. The replay uses all 15 complete intervals on three separate spatial grids. It also evaluates the actual (1) by differentiating the physical graph and compares the two induced metrics relative to $U^*e$ at five physical times per interval. The sampled curvature diagnostic reports the first quotient of (3) divided by $\sqrt{1+d_1^2}$. It does not bound the derivative-of-shape term. Exterior intervals have no new fields.


## Actual grids and the uncovered remainder

[Run 49078374181](https://github.com/Rogerhu12/math-research-public/actions/runs/49078374181/job/150967536305) reports the following values for multiplier one, rounded up in ppb. The original price on each grid is below $1.492808$ and above $1.492807$. The last column includes both transitions back to zero displacement.

Grid | Controls on $[t_{18},t_{20}]$ | Direct metric samples there | Controls on $[t_{12},t_{27}]$
---|---:|---:|---:
$(269,129,.819)$ | .702849 | .702707 | 1.324875
$(491,233,.347)$ | .717708 | .717708 | 1.347611
Level 2, three shifted by $.823$ | .690649 | .690648 | 1.356450

The last grid gives a price below $.714253$ in the control calculation on the entire interior $[t_{13},t_{26}]$. At the training knot 19 the original linear calculation had reached $.569020$ on its own grid. The differences between grids make a spatial enclosure necessary. Over the three replays the largest observed norms in nanounits for $V,dV,h,dh$ are below $3.345,68.896,49.267,2180$. The largest sampled scalar Hessian norm is below $.000327$ in ordinary units, and the sampled curvature diagnostic is below $3.006103$.

In each of the three trials the largest price on the complete fifteen intervals occurs on the final interval and is the same for all four tested multipliers. The separate calculation on the other 377 intervals uses the unchanged degree-twelve control matrices of $P$, on grid $(69,35,.511)$. Resampling the ten largest outside intervals on $(378,172,.213)$ gives a maximum of $1.3603049169$ ppb rounded up, at the unchanged knot 27 near $(1.841268035,1.008742955)$. The next interval gives $1.335149$ ppb rounded up. A second region around knot 190 gives $1.074955$ ppb rounded up. Consequently extending the time region of the fit is necessary for a much lower observed price.

These figures test the actual unsmoothed graphs and the stated coefficient prices at finite spatial sets. They do not establish the spatial supremum, the missing term of (3), or the full tube. In particular the observed change of the largest reported grid price from $1.492808$ to $1.360305$ is not a certified continuum decrease.

Artifact 16664763893 contains `full-normal-band.npz` with SHA-256 `ec308c6549a41c71cb7152c76bfed85db86fec585b49c028a84ce8cc62b2dd44` and `full-normal-report.json` with SHA-256 `81b4918f8092df2dbcba03b7cbd7db66967981fae029060ddc272c3c8df5bdf6`.

