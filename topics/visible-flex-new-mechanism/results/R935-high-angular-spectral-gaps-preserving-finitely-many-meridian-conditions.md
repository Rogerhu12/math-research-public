# High angular spectral gaps on one analytic metric preserving finitely many meridian conditions

**Proved with the rank hypotheses below.** Given a positive even analytic meridian, one can preserve a finite independent list of shape conditions and select arbitrarily nearby analytic meridians on which *all sufficiently large* angular operators have distance at least $(\log(2+m))^{-2}$ from zero. Each selection is a single fixed metric. In particular its meridian linearization has only finitely many angular kernel indices. We give the compensating shape directions and the measure estimate. It works for both equatorial parities at once.

The two simple $3,13$ spectral conditions of [the mixed construction](R935-three-mixed-fourth-order-bendings-near-the-certified-octic-double-resonance.md) satisfy the rank hypothesis. Preserving the fifth work as a third condition requires an additional rank test at its zero. The sign-change construction of [H120](R935-a-strictly-thick-analytic-mixed-sphere-with-a-complete-isometric-jet-through-degree-six.md) by itself does not prove that test. The conclusion concerns the angular operators at the selected reference, and leaves nonlinear closure open.

## Shape conditions that can be held exactly

Let $V(z)>0$ be real analytic on a neighborhood of $[-1,1]$, even in $z$, with $z=\tanh X$. Write $W(X)=\log V(\tanh X)$, $\ell=W'$, and
$$
 p=W''+(W')^2,\qquad H_m=-\partial_X^2+m^2-(m^2-1)p(X).
$$
Primes on functions of $X$ denote $X$ derivatives. On the half-line use either Neumann or Dirichlet at zero. The potential correction decays at infinity. We vary $W$ by even height functions, retaining its pole value. An allowed analytic direction is $(1-z^2)P(z^2)$ with $P$ a real polynomial. For a log-profile direction $h$ one has
$$
 \delta p=h''+2\ell h'.
$$

Let $\mathcal F$ be a finite vector of real shape conditions defined in a smooth neighborhood of the seed, or extended there from a finite spectral chart. Assume the following precise hypotheses.

1. On the finite-dimensional smooth and polynomial profile families used below, $\mathcal F$ is continuously differentiable, and its differential at the seed is continuous in some finite $C^k([-1,1])$ norm on log-profile directions. Analytic dependence on the finite-dimensional parameters is sufficient.
2. On smooth variations compactly supported in the *interior* $0<X<\infty$, each component of $D\mathcal F$ is integration against a real-analytic density in $X$. The components are linearly independent on these interior variations. Equivalently for this proof, one can directly exhibit full rank with control functions supported in a fixed open interval in the strongly elliptic tail. In that version no analytic-density assumption is needed.

A condition already constant or algebraically dependent should be removed before applying the rank test. In particular independence on arbitrary distributions at an endpoint would not suffice for condition 2.

For a simple isolated eigenvalue of $H_j$ the density can be displayed directly. Normalize its real eigenfunction $y$ in $L^2$. Hellmann–Feynman and integration by parts on interior tests give the density
$$
 -(j^2-1)\left((y^2)''-(2\ell y^2)'\right).
$$
It is real analytic. At zero energy the decaying solution has a nonzero leading multiple of $e^{-jX}$ with differentiated asymptotics, so the density has a nonzero leading multiple of $e^{-2jX}$. This follows also from the pole-regular power series at $z=1$. Distinct zero-energy indices therefore give independent densities on every open interval: continuation sends a linear relation to infinity, where the slowest exponential forces its coefficient to vanish, and one repeats. Thus the theorem applies unconditionally when the conditions are any finite list of distinct simple zero-energy kernels of the indicated parities. One index cannot have both parities at zero because the decaying space at infinity is one dimensional.

For the mixed fifth work choose a regular principal ray with nonzero quartic determinant $B P_{xx}$ and the stated finite complementary gaps. In a neighborhood one can extend the finite calculation by the two continued simple primary eigenfunctions, bordered inverses at the primaries and regular inverses elsewhere, and by the simple quartic-root chart. On the exact-primary slice it is the actual principal fifth work. For interior shape variations its derivative has the stated analytic-density form. Here is why this property is local in $X$. Each of the finitely many meridian equations has analytic coefficients on $0<X<\infty$. Differentiating a meridian equation introduces analytic coefficients times the variation of the field, plus a finite sum of derivatives of $h$ times analytic known fields. Its contribution to a differentiated scalar integral is obtained by solving the transposed linear boundary problem with the integral's known density and integrating by parts. Bordered equations use the transposed finite border as well. Equivalently, on an interior subinterval one can vary constants with the two analytic fundamental solutions. The kernel for an integral output on each side of the source is a linear combination of those solutions, and the varying-endpoint integrals of analytic functions are analytic there. The finite normalization integrals and the algebraic derivatives of the quartic root give additional terms of this same kind. Use the equatorial or global integral gauges, with no evaluation inside the test interval. The spectral gap or finite bordered inverse supplies the actual end conditions; integration by parts against compact interior $h$ produces no endpoint terms. This gives an analytic density there for the complete scalar work. Whether this density is independent of the two spectral ones is a separate hypothesis. A nonzero fifth-work differential along an interior profile variation holding both eigenvalues fixed is sufficient. A zero on a continuum of profiles alone gives no such derivative.

## A direction that moves every high nearly resonant level the same way

Choose $R$ large enough that $p\le1/4$ on $X\ge R-1$, with $R>2$. On $0\le X\le R$ solve $(e^{2W}h_0')'=e^{2W}$ with $h_0'(0)=0$, and choose any finite $h_0(0)$. The even extension is smooth and $\delta p=1$ there. Cut it off smoothly farther out within the strongly elliptic tail. On a fixed open interval in $X>R+1$ one can choose $\dim\mathcal F$ compactly supported smooth directions $h_i$ with invertible matrix $D\mathcal F(h_i)$. Otherwise a nonzero linear combination of the densities would vanish on that interval, hence on the entire connected interior by analyticity. This contradicts the rank assumption. The direct tail-rank version uses its specified tail interval, taking the edge of the region where $\delta p=1$ just before those control supports and beyond all possibly nonelliptic points.

For these smooth trial functions the constrained tangent is
$$
 h_0-\sum_i h_i\left[(D\mathcal F(h_i))^{-1}D\mathcal F(h_0)\right]_i ,
$$
with the matrix notation meaning that the $D\mathcal F(h_i)$ are its columns. Its induced $\delta p$ is identically one on the first interval, independently of the size of the compensation coefficients.

For an analytic family approximate all these directions first. A smooth even height function vanishing near both poles has the form $(1-z^2)b(z^2)$ for smooth $b$ on $[0,1]$. Smoothness at zero follows by evenness and Taylor's theorem to arbitrary order. Polynomials approximate $b$ with any fixed number of derivatives, for example by approximating its highest required derivative and integrating. The chosen $h_0$ is smooth in height at zero, since $X=\operatorname{artanh}z$ is analytic there; every cutoff vanishes near the height poles. Take the approximations in $C^{\max(k,2)}$ sufficiently close. The control matrix remains invertible, its inverse and the compensation vector remain close, and the induced constrained $\delta p$ exceeds $3/4$ on $[0,R]$. All the analytic directions retain the pole value. Write them as $\widetilde h_i$.

Use the finite-dimensional implicit function theorem to solve exactly
$$
 W_\theta=W+\theta\widetilde h_0+\sum_i d_i(\theta)\widetilde h_i,\qquad
 \mathcal F(W_\theta)=\mathcal F(W),\quad d_i(0)=0 .
$$
For a small fixed closed parameter interval $I$ about zero the associated $p_\theta$ and $\dot p_\theta$ are bounded uniformly on the whole half-line. They satisfy
$$
 \dot p_\theta\ge1/2\quad(0\le X\le R),\qquad
 p_\theta\le1/2\quad(X\ge R-1).
$$
The first inequality follows by differentiating the implicit chart and continuity, the second by the initial tail bound and smallness of the chart. Thus the source of the monotonicity is a real profile change, and compensation is achieved on the actual constraint manifold. Each $V_\theta=\exp W_\theta$ in height coordinates is analytic and has the original positive pole value. Strict initial thickness, any fixed finite spectral gaps and strict quartic inequalities persist on shortening $I$ when they hold at the seed. The affine stretch belonging to a continued simple mixed ray is then chosen at that reference and held fixed.

## Avoiding small denominators in all large angular modes

Let $\|y\|_2=1$ and suppose $H_{m,\theta}y=\lambda y$ with $|\lambda|\le1$, for either boundary condition. Take a fixed smooth cutoff $\chi$, zero on $[0,R-1]$ and one on $[R,\infty)$. Integration by parts against $\chi^2y$ gives
$$
 \langle H_{m,\theta}\chi y,\chi y\rangle
 =\lambda\|\chi y\|_2^2+\|\chi' y\|_2^2 .
$$
On the support of $\chi$ the potential is at least $m^2/2-C$ uniformly. It follows that $\int_R^\infty |y|^2\le C'/m^2$. In particular
$$
 \int_0^\infty \dot p_\theta |y|^2\,dX
 \ge \tfrac12(1-C'/m^2)-\sup|\dot p_\theta|\,C'/m^2
 \ge\tfrac14
$$
for sufficiently large $m$ independent of $\theta$. Simplicity of the bound state in this separated scalar problem and Hellmann–Feynman now give $\dot\lambda\le-(m^2-1)/4$ everywhere that this branch belongs to $[-1,1]$. This estimate does not require a WKB expansion at a turning circle.

Uniformly in $\theta$, only the first $C m$ ordered eigenvalue indices can enter $[-1,1]$. To see this, insert an additional Neumann boundary at $R$, lowering the comparison operator. On the tail its potential is greater than one for large $m$. On the compact initial interval compare from below with the Neumann Laplacian minus $C' m^2$, whose eigenvalues are explicit. The essential threshold of the original half-line problem is $m^2$. The ordered variational levels, extended by that threshold when needed, are continuous in the parameter because the bounded potential varies continuously. Each is simple and differentiable while near zero. It can cross a subinterval $[-b_m,b_m]$ of $[-1,1]$ only once in the decreasing direction: to return after leaving below would require an upward crossing at a level where its derivative is strictly negative. Its parameter residence time in that subinterval is therefore at most $8b_m/(m^2-1)$.

For any choice $0<b_m\le1$ with $\sum_{m\ge2} b_m/m<\infty$, the sum over $m$ of the measures of the bad parameter sets is finite. Indeed the estimate for one level times the $O(m)$ bound is $O(b_m/m)$, and taking the union of both parities costs only a factor two. The first Borel–Cantelli lemma implies that for almost every $\theta\in I$,
$$
 \operatorname{dist}(0,\operatorname{spec} H_{m,\theta})\ge b_m
 \quad\text{for all sufficiently large }m .
$$
Taking $b_m=(\log(2+m))^{-2}$ proves the claim, including the weaker polynomial gap. Every neighborhood of zero in this same constraint chart contains such a parameter. This is an existence statement and supplies neither a numerical value of $\theta$ nor an effective first good index. Finitely many remaining kernels can include the deliberately retained ones; no claim of their absence is needed.

At a selected fixed reference, for these large $m$ the exact $L^2$ inverse has norm at most $(\log(2+m))^2$. For example if $H_m y=f$ then the equation and its energy identity give
$$
 \|y'\|_2\le C(1+m)(\log(2+m))^2\|f\|_2,\qquad
 \|y''\|_2\le C(1+m)^2(\log(2+m))^2\|f\|_2 .
$$
The first follows by bounding the negative part of the potential by $C m^2$, the second directly from the differential equation. Higher interior derivatives follow by differentiating the same equation. These are reference meridian estimates. They do not establish a uniform inverse for nearby noncircular deformed embeddings.

## The finite nonlinear equation still needed

For the [exact northern-hemisphere construction](R935-exact-northern-hemisphere-and-the-nonlinear-equatorial-closing-trace.md), reflection closes the fixed metric exactly if the whole equatorial height trace $\mathcal T(v)$ vanishes after subtracting its mean. The spectrum just estimated is that of the reference meridian problem underlying the linearized closing condition. A Nash–Moser argument would additionally need a suitable function space and inverse estimates for the linearizations at the iterated *deformed* states, or another convergent scheme handling the same issue. The operators on those states need not separate in $p$. The measure argument chose one reference; it gives no such near-state estimates.

Even if one had a nonlinear complementary solve, the finite projected equation would remain. Concretely, let $K$ denote the real kernel after rigid gauges and use a complementary subspace for boundary traces. If the complementary trace equations can be solved by $v=a+w(a)$, $a\in K$, there remains the genuine finite equation $\Pi_{\mathrm{coker}}\mathcal T(a+w(a))=0$. In a principal reflection sector with precisely the two primary cosine kernels, write $a=t(1,x(t))$ near a mixed ray. Provided the reduction exists with the needed regularity, the nonzero transverse quartic Hessian selects the ratio via one divided projected equation. The remaining radial scalar must vanish along the entire load interval. H120 establishes its compatibility through degree six only. Extra finite kernel directions would require their own coupled equations. Varying $\theta$ successively with the load would vary $g$ and would not solve this fixed-material problem. A closed nontrivial branch with the requested amplitude and reach is still open.