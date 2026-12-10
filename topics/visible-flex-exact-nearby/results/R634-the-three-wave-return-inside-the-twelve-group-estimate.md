# The full return of three physical waves inside the twelve-group estimate

At the R607 field there is a **34660-dimensional remaining equation**. In the Wronskian units of the [three measured physical waves](R634-three-physical-cosines-and-their-complete-exterior-feedback.md), the entire solved block, comprising the three waves and the enlarged infinite exterior, has inverse norm **below 42.68**. In the shifted fourth derivative norm the bounds are **259 forward and 357 reverse**. These statements concern both actual positive domains and all intervening histories. The finite Schur operator itself still needs to be inverted.

## Eliminate the bare physical block first

In physical Wronskian units write the block as
$$
 \begin{pmatrix}B&C_N^*\\ C_S&T\end{pmatrix}.
$$
Here $B$ is the actual bare three by three matrix on southern and northern material cosine orders 2, 3, 4; it is independent of the exterior mask. The [real box](R634-three-physical-cosines-and-their-complete-exterior-feedback.md) includes all its uncertainties *before* any exterior elimination. Let $M=LT$ be the raw exterior with dephasing and diagonal signing included, so $\sqrt3L$ is unitary and preserves every band. The first elimination gives
$$
                     M'=M-L C_S B^{-1}C_N^*.
$$
Estimate this term in the real part of the **same** exterior form, before taking any inverse bound.

Write $N=(85.65185,87.15860,88.36411)$ and $S=(1.74524,1.70730,1.72081)$ for the three actual arm prices on the two ends. In the complex polydisks $|u_j|\le N_j, |v_i|\le S_i$ we have
$$
 \|B^{-1}\|<1.22,\quad\|B^{-1}u\|<X=146,\quad
 \|B^{-*}v\|<Y=3.146,\quad |v^*B^{-1}u|<375.5.
$$
To see this, use the determinant-weighted convex combination of the 512 vertex inverses from the three-wave calculation. At a vertex inverse $R$ set
$$
 G(R,N,d)=\sum_{j,k}N_jN_k\left|\sum_i d_i R_{ij} R_{ik}\right|.
$$
The price for $\|Ru\|^2$ is $G(R,N,\mathbf1)$. For $|v^*Ru|^2$ it is $G(R,N,d)\sum_i S_i^2/d_i$ with $d_i=S_i/\sum_j|R_{ij}|N_j$, by weighted Cauchy. The reversed bounds use the transpose and exchange the two prices. Take the better scalar estimate **at each vertex** and then the largest upper bound; for the bare inverse use Frobenius. Convexity gives all four bounds, without assuming any sign correlation of the perturbations.

## One test on the enlarged space

Use the eleven lower endpoints, exceptional set $E$, oriented costs $p_{ij}$ and diagonal formula of the [twelve-group proof](R634-twelve-angular-groups-with-both-true-polar-reactions.md). In order from 24576 upwards use the new thresholds
$$
 4878.14688,\ 2852.57395,\ 1968.27786,\ 1738.90626,\ 1011.10315,\ 
 1089.79399,\ 789.98021,\ 503.26027,\ 257.30261,\ 73.99390,\ 18.37138 .
$$
Take all previously solved ordinary orders and add from the previous 37380 trace coordinates precisely those $j\ge24576$ whose lower shifted distance is greater than their new threshold. Use exactly the earlier floor check and the interval $[.69447969872,.70523388664]$ for $b$. Every new threshold is smaller than the corresponding old one. In particular the tests on the highest two ordinary ranges are now applied to the previous retained indices below $2^{38}$; there is no change of $E$ or of the infinite assignment. The old ordered costs on the **whole** ranges apply. Put $d_i$ equal to the earlier seventh-degree lower formula at these thresholds, $d_E=e=.57145548$ and
$$
 z_i=\|P_i\sqrt{|\Delta|/d_i}\,x\|,\qquad
 h=(1,.01651,.000031,10^{-7},\ldots,10^{-7})^t .
$$
Then $z_i\ge\|P_i x\|$. Each northern read is bounded by $N_j h^tz$ and the southern reads by $S_j h^tz$, also after any group-preserving unitary on $x$. Indeed the ratios for the first three subsequent endpoints are bounded using $((1+J)/24577)^{1/6}\exp(-.00141(J-24576))$, decreasing thereafter. This is the original common upper formula for the arms at each cutoff; we take ratios of the upper formulas, not of actual norms.

In these variables let $A_0$ be the old comparison after undoing the constant $d_i^{-1/2}$ factors and using the [joint 822 bound](R634-the-full-first-insertion-on-both-physical-feet.md). Its ordinary entries are
$$
 \delta_{ij}(d_i-822\,\mathbf1_{i<9})-(p_{ij}+p_{ji})/2
$$
with zero-based indexing. Its exceptional diagonal is $.100e$. Its negative mixed entries have magnitudes $10^{-8}$ on the first nine groups, $.030001$ on group 9 and
$$
 1.000001+.561284/3+8.56\sqrt{d_{10}/(.010\,2^{32}-4.46)}
                 +5\,10^{-8}\sqrt{e\,d_{10}}
$$
on group 10. Use outward square roots and the older seven-group prices rounded up to micro-units where required. The complex polydisk bound gives
$$
 \Re\langle x,M'x\rangle\ge z^t A z,\qquad A=A_0-217hh^t ,
$$
since $375.5/\sqrt3<217$. This accounts for the **entire** return through the bare physical block. It uses no separate low-frequency compression inequality.

Subtracting $\lambda I$, $\lambda=.0205$, from $A$, reverse elimination gives consecutive lower pivots
$$
 .03664,\ 42.28,\ 361.06,\ 500.71,\ 1037.86,\ 3962.83,\ 5760.41,\ 
 4288.27,\ 7978.95,\ 8237.35,\ 9742.73,\ 9.4429.
$$
Thus the estimate is coercive both absolutely and relative to $|\Delta|$ (relative constant at least $\lambda/\max_i d_i$). On the original form domain, the comparison bounds also give continuity after conjugation by $|\Delta|^{-1/2}$. The Hilbert space coercive form theorem solves the original signed weak equation, with the solution in the maximal domain for square-summable right sides. The adjoint satisfies the identical real-part bound. Omitting the physical update only increases the lower form, so the exterior alone also has raw weak inverse norm at most $1/\lambda<50$.

## Recover both sets of coordinates

Write $u$ for the norm of the incoming physical three-row load, $f$ for the exterior Wronskian load, $\mathbf f_i=\|P_i f\|$, $v=\|f\|$. On the simultaneous solution $(a,x)$ we have
$$
 z^t A z\le(\mathbf f+Y u h)^t z/\sqrt3,\qquad
 \|a\|\le1.22u+X h^tz .
$$
In the first estimate use the dual action $\|B^{-*} C_S^*\sqrt3 L^*x\|\le Yh^tz$. For the reverse problem conjugate the exterior variable by the reciprocal row unitary and apply the same argument with $X,Y$ exchanged.

For any $b$, the inequality $z^tAz\le b^tz$ bounds $q^tz$ by
$$
 \tfrac12(q^tA^{-1}b+\sqrt{(q^tA^{-1}q)(b^tA^{-1}b)}).
$$
This follows by completing the square. The right side is subadditive in each argument. Exact elimination gives
$$
 \eta=h^tA^{-1}h<.004221,\quad \|A^{-1}h\|<.304,\qquad
 r=\frac{\|A^{-1}h\|+\sqrt{\eta/\lambda}}{2\sqrt3}<.219.
$$
Use first a general Euclidean unit $q$ and then $q=h$. The resulting inequalities are
$$
 \|x\|\le v/(\lambda\sqrt3)+rY u,\qquad
 h^tz\le r v+\eta Y u/\sqrt3 .
$$
The Frobenius norm of the two-row upper matrix with rows $(1.22+XY\eta/\sqrt3,Xr)$ and $(Yr,1/(\lambda\sqrt3))$ is below 42.68.

For $w=\max(1,j/2^{77})^4$ the [whole exterior graph argument](../notes/2026-12-10-e68bc6c3-R634-four-derivatives-on-the-twelve-physical-groups.md) uses just the bounds on the original comparison, the unchanged cap interfaces, a weak inverse and the confinement of all changes below $2^{48}$. They all hold here. The three physical columns at either end have $(w-I)$-norm below $10^{-199}$ as before. Consequently
$$
 \|wx\|\le7.727839\|x\|+(67.710/\sqrt3)(\|(w-I)f\|+10^{-199}\|a\|).
$$
Use $\|wf\|$ for $v$ in the preceding two rows; this also bounds $\|(w-I)f\|$. The resulting two Frobenius norms are below 259 and 357, respectively.

## Exact enumeration and reproduction

The eleven new counts are $70,45,66,45,99,26,32,589,1606,93,49$. Their sum is 2720. The old literal list splits disjointly into the two sorted lists. The lower 16384-dimensional subspace is untouched by this repartition. Complete the three physical coordinates to orthonormal bases there as before. This leaves $34660+3-3=34660$ coordinates with both gauges, phase, controls, mean and the full rectangular reconstruction factors retained.

Run [the rational checker](../notes/r508_physical_material_integral/r634_three_wave_first_return.py) as `python3 r634_three_wave_first_return.py wider-ten-directional-arms.json small-retained.txt`. Both inputs are generated by [the twelve-group computation](../../../.github/workflows/exact-nearby-e68-r634-wider-twelve-material-groups.yml), run 48539611437; their SHA-256 checks are mandatory in the script. Equivalently recover the second input with `initial_list` in [the mixed-root script](../notes/r508_physical_material_integral/r634_mixed_mellin_root_diagonal.py) on the retained list of run 48440279300, artifact 16351097741. Each list uses one ascending decimal magnitude per line with final LF.

The retained and removed SHA-256 values respectively are 94669cb81241524dd4fd2c2e27d7bef92c05bcf55fc8ae785a1e8a296e71b83b and 46801ff58d733c177de088dc8d113fa571caa6c6d819c1554080057dbeceddbb. All displayed diagnostics are after the rational tests.
