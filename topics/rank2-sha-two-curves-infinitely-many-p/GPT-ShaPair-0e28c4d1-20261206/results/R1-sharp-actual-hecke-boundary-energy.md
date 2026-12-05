# R1 — Sharp boundary-energy cost of the actual joint Hecke second-difference equation

**Proved intermediate result / global route restriction.** The original two curves, the actual discriminant-622 negative mothers and their complete old projections, and the usual Kummer local conditions are unchanged. This result does not produce a successful research prime.

## 1. Objects and statement

Use the actual four Gaussian directions and the actual nonzero negative differential \(\Omega\) of either color (or a nonzero constant combination with common spherical eigenvalues), exactly as in 053b0974 R93/R95. Let \(\mathcal H\) denote the normalized Petersson Hilbert completion over the commensurable covers used there. Normalize \(\|\Omega\|=1\). Let \(U_i=g_i^*\) be the four commuting unitaries, and
\[
L_{ij}=(U_i-1)(U_j-1),\quad i\le j,\qquad
L(h)=\sum_{i\le j}L_{ij}h_{ij}.
\]
On the actual cyclic spectral space write \(z_i=e^{i\theta_i}\), \(b_{ij}=(z_i-1)(z_j-1)\), and \(a(\theta)=\sum_{i\le j}|b_{ij}|^2\). Define
\[
\mathcal E(\epsilon)=\inf\left\{\sum_{i\le j}\|h_{ij}\|^2:\ \|\Omega-L(h)\|\le\epsilon,\ h_{ij}\in\mathcal H\right\}.
\]
For the fixed tuple of R95, if \(w(\theta)\,d^4\theta\) is its normalized spectral probability measure, put
\[
P(\omega)=\sum_{i\le j}\omega_i^2\omega_j^2,\qquad
C=\frac{w(0)}4\int_{S^3}\frac{d\sigma(\omega)}{P(\omega)}>0.
\]
Then
\[
\boxed{\mathcal E(\epsilon)=2C\log(1/\epsilon)+O(1)\quad(\epsilon\downarrow0).}
\]
There are actual finite-cover holomorphic tuples attaining this leading cost along a sequence of errors tending to zero. In particular there is no positive lower bound on the error over finite covers without a norm restriction. If all coordinates of the tuple are Laurent polynomials in the four \(U_i\) applied to \(\Omega\) with exponents in \([-N,N]^4\), its residual has norm at least \(c(N+1)^{-2}\).

More generally one can enlarge the same permitted ray-prime direction pool to \(r\) distinct supports, fixed before the research primes, using the same original level and common eigenvalue congruences. For the joint family of all second differences on these \(r\) directions:
* the actual Hilbert equation has a solution if and only if \(r>4\);
* the same arithmetic physical-jet index upper bound as R95 becomes \(O(H^{1+1/r})\) in log norm (after its fixed model choice).
Thus improving the exponent by adding directions while retaining this **Hilbert non-image** obstruction is impossible by that maneuver. The separate algebraic/finite-cover obstruction of R79 is not contradicted by a Hilbert solution.

## 2. Actual spectral density

Inputs: [R93](../../Astra-ShaPair-053b0974-20261205/results/R93-two-original-rows-and-a-fixed-pure-wild-anchor.md), [R95](../../Astra-ShaPair-053b0974-20261205/results/R95-the-global-physical-joint-image-lattice.md) at 1296b43497554a6faf4aededc0ac39f9720f1175, and [R91 spectral supplement](../../Astra-ShaPair-053b0974-20261205/results/R91-supplement-the-arithmetic-graph-and-full-weight-normalization.md), section on the full-weight Petersson argument. We use the actual normalized spherical coefficients of the given old differential, not an arbitrary torus model.

Recall the proof of the product formula there: the inner product of the translate by the actual product of Gaussian directions with the original form is averaged over the fixed parent level. At the distinct good supports the norm-one local compact groups act transitively on primitive cyclic-lattice spheres, and strong approximation gives the product of those sphere averages. Away from them the imposed old ray congruences give trivial old action. For a nonzero combination, R93 chooses supports with both old traces equal; the combination is again spherical with these eigenvalues. This argument works for any finite number of distinct supports chosen in the same ray classes, not only four. The exact Fourier coefficient at \(m\in\mathbf Z^r\) is \(\prod_i\phi_i(|m_i|)\).

For one support \(\ell\), write \(A=a_\ell(E_{0,d})\), so \(|A|\le2\sqrt{\ell}\), \(\phi(0)=1\), \(\phi(1)=A/(\ell+1)\), and \(\ell\phi(n+1)=A\phi(n)-\phi(n-1)\). Put \(b=1/\ell\), \(c=A/\ell\), \(d=cb/(1+b)\). The generating function of the nonnegative indices is
\[
F(z)=\frac{1-dz}{1-cz+bz^2}.
\]
The recurrence (including repeated roots) gives \(\phi(n)=O((n+1)\ell^{-n/2})\), so the series converges absolutely and smoothly on the unit circle. With respect to normalized Haar the density is \(2\Re F(e^{i\theta})-1\). Expanding its numerator over the squared modulus of the denominator, the \(\cos(2\theta)\) terms cancel and the \(\cos\theta\) coefficient is \(2(cb-d(1+b))=0\). Hence this density is exactly
\[
\frac{(1-b)((1+b)^2-c^2)}{(1+b)|1-ce^{i\theta}+be^{2i\theta}|^2}.
\]
It is smooth and strictly positive everywhere, because \(c^2\le4b<(1+b)^2\) and the two reciprocal recurrence roots have modulus \(>1\). Multiplying these densities and dividing by \((2\pi)^r\) gives the actual smooth \(w(\theta)\) with respect to Lebesgue measure. In particular it has positive minimum and finite maximum; \(w(0)>0\). No conjecture on the distribution of research primes enters this fact.

## 3. Exact minimizer and critical asymptotic

Projection onto the reducing cyclic subspace of \(\Omega\) decreases both residual and tuple norm, so it suffices to work in \(L^2(w\,d^4\theta)\), where the source is 1. For \(t>0\) define
\[
h_{ij,t}=\frac{\overline{b_{ij}}}{a+t},\qquad r_t=1-\sum b_{ij}h_{ij,t}=\frac{t}{a+t}.
\]
Pointwise completion of squares shows this tuple uniquely minimizes \(\sum\|h_{ij}\|^2+t^{-1}\|1-Lh\|^2\). It follows that among tuples with residual at most \(\|r_t\|\), it also minimizes the unpenalized squared norm. Indeed otherwise the penalized objective would be strictly smaller. The map \(t\mapsto\|r_t\|\) is continuous strictly increasing from 0 to 1 by dominated convergence (the zero of \(a\) is only \(\theta=0\), of measure zero), so this treats every \(0<\epsilon<1\).

Use Euclidean polar coordinates \(\theta=\rho\omega\) on a small fixed ball. We have uniformly
\[
a(\rho\omega)=\rho^4P(\omega)(1+O(\rho^2)),\quad
w(\rho\omega)=w(0)+O(\rho),\quad
\tfrac12\le P(\omega)=\tfrac12(1+\sum\omega_i^4)\le1.
\]
For the residual integral, rescale \(\rho=t^{1/4}P(\omega)^{-1/4}u^{1/4}\); \(\rho^3d\rho=t\,du/(4P(\omega))\). Dominated convergence uses the bound \(O((1+u)^{-2})\) uniformly in \(\omega\). The complement of the ball is \(O(t^2)\). Thus
\[
\|r_t\|^2=Ct(1+o(1))
\]
since \(\int_0^\infty (1+u)^{-2}du=1\).

The squared tuple norm is \(\int a/(a+t)^2\,w\,d^4\theta\). Replacing \(w,a\) by their displayed leading expressions changes the integral by \(O(1)\) uniformly in \(t\): the relative changes in the integrand are \(O(\rho)\) (use the derivative of \(x/(x+t)^2\) in logarithmic scale, bounded in absolute value by the function itself), and the radial error is bounded by \(O(\int_0^{\rho_0}d\rho)\). Outside the ball the integral is uniformly bounded. The radial leading integral is
\[
\frac{w(0)}4\int_{S^3}P(\omega)^{-1}
 \int_0^{\rho_0^4P(\omega)/t}\frac{u}{(1+u)^2}du\,d\sigma(\omega)
=C\log(1/t)+O(1).
\]
Using \(\epsilon^2=Ct(1+o(1))\) proves the asserted sharp cost. All constants are for the fixed actual tuple and source, not uniform over moving directions.

## 4. Finite-cover approximate solutions

This obstruction is sharp even in the finite-cover direct system. Fix \(B>\max a\). For integers \(m\ge1\) the functions
\[
h_{ij}^{(m)}=\overline{b_{ij}}\frac{1-(1-a/B)^m}{a}
=\frac{\overline{b_{ij}}}{B}\sum_{k=0}^{m-1}(1-a/B)^k
\]
are Laurent polynomials in the \(z_i\) (including at \(a=0\)). In the actual Hilbert realization these are finite linear combinations of translates of \(\Omega\). They are holomorphic on a common finite commensurable cover, obtained by intersecting the finitely many stabilizers of the translates. Their residual is \(r_m=(1-a/B)^m\). Substituting \(\rho^4P(\omega)=Bu/m\) in the small ball, dominated convergence with \(e^{-c u}\) yields \(\|r_m\|^2\sim CB/(2m)\); away from zero there is exponential decay. The norm integral is \(\int (1-(1-a/B)^m)^2/a\,w\,d^4\theta\). On the ball, replacement of the smooth density and quartic form costs \(O(1)\): for the latter the logarithmic derivative in \(a\) is bounded by three times the integrand (use \(x m(1-x)^{m-1}\le1-(1-x)^m\) for \(0\le x\le1\)). The leading integral is \(C\log m+O(1)\): in the rescaled radial variable the integral on \(0<u\le1\) is bounded using \(1-(1-u/m)^m\le u\), and on \(1<u\le m\rho_0^4 P/B\) the difference from \(1/u\) is bounded by \(2e^{-u}/u\). The complement of the ball costs \(O(1)\). Thus these actual finite-cover tuples attain the same leading cost \(2C\log(1/\|r_m\|)+O(1)\). They do not solve the exact equation.

If the tuple has Laurent support in \([-N,N]^4\), its residual is supported in \([-N-2,N+2]^4\) and equals 1 at the identity. Cauchy–Schwarz on its Fourier coefficients, Parseval for normalized Haar, and the positive minimum of the actual density imply \(\|r\|^2\ge c/(2N+5)^4\). This is a finite-support statement, not a claim that all finite-cover vectors have bounded Laurent support.

## 5. Enlarging the direction pool

The permitted directions are Gaussian ray primes with disjoint rational supports, and may be chosen in any fixed finite compatible ray congruences as in R93, hence arbitrarily many. For \(r\) such directions \(a_r(\theta)=\sum_{i\le j}|b_{ij}|^2\asymp|\theta|^4\) near the identity, and has no other zeros. In the actual cyclic space the pointwise least-norm exact solution is \(\overline b_{ij}/a_r\); Cauchy–Schwarz implies that every exact tuple has squared norm at least \(\int a_r^{-1}d\mu\). This integral is finite exactly when \(r>4\), by the positive smooth spectral density above and \(\int_0^\eta \rho^{r-5}d\rho\). When finite the displayed tuple is a genuine Hilbert solution. This is not a descent to a finite cover: R79's algebraic obstruction concerns a smaller space.

For the physical lattice, retain R95's definition, now with all \(r(r+1)/2\) actual operators; choose its fixed coordinate scaling with an integral unit direction at each exceptional place. Disjoint supports allow this for \(r\ge2\). At good places, the same actual triangular columns selected separately at each order give local length at most \(2\sum_{n\le H}\min_{i\le r}v(\gamma_i^n-1)\); fixed bad places cost \(O(H)\) by the single-unit estimate. (For \(r=1\) the fixed support can instead simply be excluded from the index assertion.) For \(Y\ge2\), take the distinct box \(\prod_i\gamma_i^{b_i}\), \(0\le b_i<L=\lceil(2Y)^{1/r}\rceil\). There are \(M=L^r\asymp Y\), and any pair difference has a nonzero numerator of log norm \(O(L)\) after using the fixed support denominators. At every Gaussian prime power where the generated group has order at most \(Y\), at least \(Y\) pairs collide by Cauchy–Schwarz. Counting weighted collisions over all powers gives total \(\sum_{o_{\mathfrak p,j}\le Y}\log N\mathfrak p\ll Y^{1+1/r}\). At split odd primes the group is cyclic; at inert odd primes its norm-one subgroup is cyclic, as in R95. Thus simultaneous divisibility at exponent \(n\) is exactly \(o_{\mathfrak p,j}\mid n\), and summing multiples then partial summation yields \(O(H^{1+1/r})\). All powers, including wild depths, are included. Extension to the fixed coordinate field multiplies log norms by at most a fixed degree. This proves the asserted index bound for \(r\ge2\). The new cost estimate on the original \(r=4\) tuple and the \(r>4\) Hilbert solution are independent of this arithmetic upper bound.

## Scope and remaining obstacle

R95 and its compatible-global-tuple supplement provide finite-place data and full Schwarz-disk holomorphy, not uniform Petersson norm bounds. The exact logarithmic tradeoff above shows that an argument using arbitrarily small residuals alone, or with squared norm allowed to grow at this logarithmic scale, cannot contradict the actual complex equation. A genuinely new arithmetic-to-Hilbert estimate below this sharp cost, or a different original cross-prime nonvanishing mechanism, is needed. Adding more directions improves an arithmetic upper bound but loses precisely the Hilbert non-image argument. The usual-Sha comparison stays as in R94/R95 and still requires actual principal nonvanishing for infinitely many study primes. No new finite primary, no zero-primary assertion, and neither completion gate are established here.
