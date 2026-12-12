# R2558. Common clock grids for the whole metric of the actual polynomial position corrections

**Whole-time reduction for the actual new positions.** Write $P$ for the exact physical R2151 movie. On any closed subinterval of a native slab add a spatial $C^2$ vector field $V$ of polynomial time degree at most eight. It may include several unrelated spatial bases, held fixed on that interval. Glue the total fields continuously at the joins and take $g$ to be the R2530 B initial metric, requiring the correct initial surface. The following are sufficient tests with a common clock grid for **all** material points and directions. Each sampled bound in this statement must hold on the whole spatial surface.

* At 307 clocks per interval a relative spectral error of $P+V$ of at most $.69$ ppm implies less than $1$ ppm throughout.
* At 581 clocks per interval an error of at most $.00707$ ppb implies less than $.01$ ppb throughout, with no additive R2259 floor.

This includes the 26 intervals obtained by splitting the twelve equal time intervals at the twelve interior R2530 clocks and at $7/512$ and $5/256$, with a degree-eight polynomial displacement relative to $P$ and the cubic positions of R2546 B after splitting at all layer knots. The hypotheses still have to be verified for the particular movie. In particular clocks close to the two ends of an interval need not be equispaced in physical time.

**Phase rule.** For a rational scalar $p/D$ in an affine interval variable $x$, let $D>0$ and both degrees be at most $n$. Set $x=\cos\theta$, $0\le\theta\le\pi$. Write $D(\cos\theta)=|q(e^{i\theta})|^2$ with real $q$ of degree $k=\deg D$ having no zero in the closed unit disk. Indeed the nonzero roots of $z^k D((z+z^{-1})/2)$ occur in reciprocal and conjugate sets. The outside roots give $q$ up to the positive scale fixed at $1$. Use the continuous phase
$$
 \phi(\theta)=n\theta-2\arg q(e^{i\theta}),\qquad \phi(0)=0
$$
with $q(1)>0$. Factoring $q$ gives
$$
 \phi'=n-k+\sum_{\alpha}\frac{1-|\alpha|^2}{|e^{i\theta}-\alpha|^2}>0 ,
$$
where $\alpha$ are the reciprocal conjugates of the roots, including multiplicities. For $n>0$ the phase runs from $0$ to $n\pi$ by symmetry and zero winding. Use the $N+1$ nodes where $\phi=j n\pi/N$, $0\le j\le N$, $N>n$.

For completeness the uniform norm factor is $\sec(n\pi/(2N))$. Divide the rational function by a number strictly greater than its sup norm and write the resulting function as $u(\theta)$. On the full circle $|u'|\le\phi'\sqrt{1-u^2}$. Otherwise choose a translate $\cos(\phi-\beta)$ agreeing at the offending point, with slope of the same sign. Multiplying the difference by $D$ gives a trigonometric polynomial of degree at most $n$, because $D e^{i\phi}=e^{in\theta}\overline q^2$ on the circle. At the $2n$ cyclic extrema of the comparator the difference has strictly alternating signs. The offending crossing has the opposite orientation from that forced between its adjacent extrema, giving at least three distinct zeros in that interval. This contradicts the degree bound. Thus $\arccos u$ changes by at most the phase distance. At an absolute maximum choose the sign first and use the nearest phase node, then let the divisor decrease to the norm. The zero function is immediate. A node location error at most $\tau$ in phase is covered by adding $\tau$ inside the secant.

**Two applications.** On each slab the degree 25 rational Bernstein field and the two barycentric corrections on 17 and 97 times give a common positive denominator $D$ of degree at most $25+16+96=137$, with numerators of degree at most 137. Use R2150 and R2151's nonvanishing and exact endpoint repairs. Fix any material vector of unit $g$-length and let $A=dP$, $B=dV$ applied to it. The direct residual $|A+B|^2-1$ has denominator $D^2$ and numerator degree at most $290$. Hence $N=580$ costs only $\sqrt2$ and proves the second test.

For the first test write $g_P$ for the initial metric of $P$ and subtract $|A|^2-g_P(v,v)$ from the direct residual. The difference $2A\cdot B+|B|^2+g_P(v,v)-1$ needs only **one** $D$, with numerator degree at most 153. Use $N=306$. R2546 and R2159 give
$$
 g_P(v,v)\le\max\{(1-.00418/.22777)^{-2},(1-.0082/.86250)^{-2}\}<1.038 .
$$
Thus R2259 prices the subtracted term by $.0077$ ppm at every time, including all phase nodes. Restoring it gives at most $\sqrt2(.69+.0077)+.0077<1$ ppm. Applying both arguments along every real unit vector proves the spectral bounds. One can instead certify the signed difference directly at the first grid and pay the subtracted term only once.

[Construction and interval verifier for the phase clocks](https://github.com/Rogerhu12/math-research-public/blob/f6e8e946db7cee79e913bc2821e95b37a0813157/.github/workflows/larger-6b811939-verified-common-phase-grids-for-the-physical-position-movie.yml). The analytic implication above is independent of the numerical grid generation.
