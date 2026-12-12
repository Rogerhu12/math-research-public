# From a scalar residual to an actual global position on a sphere

**Proved.** With the smooth $f,H,B$ of the [whole-sphere equations](./R940-two-scalar-fields-and-one-polynomial-gauss-equation-on-the-whole-material-sphere.md), keep (1)–(3) exact but allow a nonzero error in (4). Write
$$
 e=\max_{p,t}\frac{|\mathcal P(f,H)|}{2 f^2}
     =\max_{p,t} f\,|K_g-\det S|,\qquad
 L=\sqrt{\max f/\min f},\qquad \eta=(4+10\pi L)e .
$$
There is a reconstruction by parallel transport on two round disks, one ordinary scalar Poisson inversion per spatial coordinate and integration. It gives smooth maps $F_t$ on the **whole** closed sphere, continuous in $t$ into $C^2$. For $\eta<1$ they are immersions and
$$
 (1-\eta)^2g\ \le\ F_t^*g_{\rm Eucl}\ \le\ (1+\eta)^2g .
$$
Thus $\eta\le 4.999998\cdot10^{-7}$ suffices for a relative full tensor tolerance of $10^{-6}$. No derivative of the Gauss residual enters this estimate. It gives no numerical assurance by itself of reach, nor of agreement with the requested moving waist to second order.

## Two radial identifications

Use the metric rank-three bundle and connection $\mathcal D$ of the linked calculation. In a round orthonormal pair the curvature operator on the bundle has operator norm at most $e$, by exact Codazzi and the displayed scalar curvature block there. Identify every northern fiber with a fixed Euclidean space by transport to the north pole along a shortest round meridian. Denote this isometry by $A_N$, smooth away from the south pole. Use the analogous $A_S$ from the south pole, composing it by a constant orthogonal map to agree with $A_N$ at a fixed equatorial base point. Both are smooth at their respective starting poles by the smooth dependence of parallel transport on the initial velocity of a geodesic. A fixed choice of initial frame and this alignment give continuous choices in time.

Use colatitude $r$ and longitude $\phi$. In the induced connection on the maps $E\to\mathbb R^3$,
$$
 |\mathcal D A_N|_{\rm op}\le e\tan(r/2),\qquad
 |\mathcal D A_S|_{\rm op}\le e\cot(r/2).
$$
Here the input in the derivative direction has round unit norm. Indeed the radial covariant derivative vanishes and the angular derivative has initial value zero as $\partial_\phi$ vanishes at the pole. Its radial covariant derivative is given up to sign by composing the identification with the curvature on $(\partial_r,\partial_\phi)$, of norm at most $e\sin r$. Integration and division by $\sin r$ give the formulas.

On $\pi/3\le r\le2\pi/3$ both bounds are at most $\sqrt3 e$. To bound the difference, start at the alignment point, move on the equator for length at most $\pi$, then along a meridian for length at most $\pi/6$. In comparing the maps use parallel inputs of unit norm. The equatorial contribution is at most $2\pi e$ and the meridional contribution is zero since both identifications are parallel in that direction. Hence
$$
                     \|A_N-A_S\|\le 2\pi e .
$$
Blend them into $A=(1-\chi)A_N+\chi A_S$ with a smooth nondecreasing function of $r$ changing from zero to one in the indicated overlap and $|\chi'|\le1.1$. Such a function is obtained by convolving the clipped linear transition on the overlap shortened at both ends by .03 with a nonnegative smooth kernel of integral one and radius .02. Now
$$
 \|\mathcal D A\|\le (\sqrt3+2.2\pi)e<9e,\qquad
 (1-\pi e)|v|\le |A v|\le |v|.
$$
For the lower estimate compare with whichever identification has coefficient at least one half. Neither $A$ nor its derivative needs an inverse.

## Making the one-form exact

Let $\alpha(X)=A(X,0)$. In a round orthonormal pair the exterior derivative has Euclidean norm at most $18 e\sqrt{\max f}$ because the two connection terms cancel by symmetry of $\mathrm{II}$ and absence of torsion. Write $d\alpha=G\,d{\rm vol}_\gamma$. Its integral vanishes. Solve $\Delta_\gamma\Phi=G$ componentwise at zero mean. The round Green function, up to an additive constant, is
$$
             \frac{1}{4\pi}\log(1-\cos\theta),
$$
where $\theta$ is distance from the source. Indeed off the source its Laplacian is $-1/(4\pi)$, and its derivative has limiting unit integrated flux on small circles. Its gradient norm integrates to
$$
 \frac12\int_0^\pi\cot(\theta/2)\sin\theta\,d\theta=\frac\pi2.
$$
This locally integrable derivative gives the same bound for differentiation of the potential, by integration away from a shrinking disk with vanishing logarithmic boundary term. Consequently
$$
 |d\Phi|_{\rm op}\le 9\pi e\sqrt{\max f}.
$$
Take the convention $d*d\Phi=(\Delta\Phi)d{\rm vol}_\gamma$. The form $\beta=\alpha-*d\Phi$ is closed and integrates on the sphere to the promised single-valued map (set it to zero at a fixed point). Poisson inversion preserves smoothness and continuity in the smooth norms by the same harmonic estimates as in the linked calculation.

For a $g$-unit input, the subtracted term is at most $9\pi Le$. The two singular value bounds follow, even with the smaller
$$
                         \eta_*=\pi(1+9 L)e
$$
in place of $\eta$. The squared bounds therefore apply simultaneously at every time for the same $g$. When $e=0$ this construction returns precisely a parallel identification and an exact isometric immersion. If a sequence at fixed $f$ has residual tending uniformly to zero, this gives genuine positions with vanishing relative metric error. Smooth compactness or further estimates on that sequence would still be needed to deduce a smooth limiting immersion.


## Retaining all three reflections in the reconstructed map

For $e\le10^{-4}$ there is also a symmetry-preserving reconstruction with the original bound $\eta$. This covers the one ppm range. Use the group $\mathcal G$ of the eight material sign changes. Write $g_\#$ for their bundle action (ordinary tangent action and identity on the real summand), using $g$ here only as a group index. This action preserves the connection because it preserves both forms. Stack the eight maps
$$
              U(p)=\frac1{\sqrt8}\big(A(gp)g_\#\big)_{g\in\mathcal G}
                  : E_p\longrightarrow \mathbb R^{24}.
$$
The resulting family is equivariant for block permutations and has the same derivative and singular value bounds as $A$. Let $P_p$ be the orthogonal projector onto its range. For any $p,q$ transport an input along a shortest round path from $p$ to $q$. The derivative estimate gives
$$
 \|(1-P_q)P_p\|\le 9\pi e/(1-\pi e)<29e
$$
when $e>0$, with zero for $e=0$. The reverse estimate gives $\|P_p-P_q\|\le29e$. Indeed decompose $(P_p-P_q)v$ into the orthogonal outputs $(1-P_q)P_p v$ and $-P_q(1-P_p)v$, and use the reverse estimate by transposition for the second.

Average $P_p$ over the orbit of one point, obtaining a constant symmetric operator $M$ commuting with the group. Its distance from every $P_q$ is at most $29e$. By the variational formula for eigenvalues it has three eigenvalues in $[1-29e,1]$ and the others in $[0,29e]$. The orthogonal projector $\Pi$ onto the top three therefore differs from $M$ by at most $29e$, hence from each $P_q$ by at most $58e$. The map $\Pi U$ into a fixed three-dimensional space has derivative norm at most $9e$ and on unit vectors has norm between
$$
              (1-\pi e)\sqrt{1-(58e)^2}\ \ge\ 1-4e
              \quad\text{and}\quad 1 .
$$
Here use $\sqrt{1-y}\ge1-y$ and $3384e\le .3384$.

Each generating reflection acts on that three-space by a plane reflection. At a fixed material point the invertible map $\Pi U$ identifies its action with the bundle action there. On the intersection of two fixed circles the product acts as minus identity on the tangent plane, so the two reflections are distinct. Since they commute their three normal lines are pairwise orthogonal. Choose these as the world coordinate axes. The spaces and lines depend continuously on time by the spectral gap, and continuous choices of unit vectors are possible along a time interval by normalized projection of the preceding vector on short subintervals.

Use the same exact-form projection on the new one-form, and choose the primitive of mean zero. The projection commutes with the group since under orientation reversal the sign in the curl cancels that in the star on one-forms. Equivalently this is the orthogonal projection onto exact one-forms by integration by parts. Consequently the positions have the three actual coordinate reflections. The new relative singular value error is at most $(4+9\pi L)e$, which is within the stated estimate. Actual curvature, tube and distance tests are still necessary.
