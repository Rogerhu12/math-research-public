# A fixed finite set of rational torsion translates gives an exact connected tame leading term and an opposite étale unit at every large split prime

Let $E:y^2=x^3+225$ with invariant differential and $K=\mathbf Q(\sqrt{-3})$. For each fixed positive integer $r$, there exists a fixed finite list of rational functions $H_i\in\mathbf Q(E)$ with at most simple poles at fixed torsion points and vanishing to order at least $r$ at $O$. For every sufficiently large split prime $p=\pi\bar\pi$, choose a place $\lambda$ over $\pi$ and let $\lambda^c$ be its complex conjugate. Write $e=p-1$, $\omega$ for the character tautological at $\lambda$, and $T$ for a generator of $E[\pi]$. One of these functions has
$$
 v_\lambda\left(\sum_{a\ne0}\omega(a)^{-r} H_i([a]T)\right)=r/e,
 \qquad
 v_{\lambda^c}\left(\sum_{a\ne0}\omega(a)^{-r} H_i([a]T)\right)=0.    \tag{1}
$$
The sum is over $\mathbf F_p^\times$. The first value is on the connected line. At the second place the very same point and character reduce to an étale point and the polynomial weight $a^r$. The choice in the list is independent of the primitive generator. In particular, taking $r=2$ in the [positive Hermitian first-layer test](2026-12-13-the-exact-two-prime-valuation-of-a-positive-hermitian-first-layer-test-for-the-original-ordinary-derivative.md) removes its complementary $j$ exactly, without enlarging the field of the group-ring coefficients or the archimedean exponents.

## An additive coordinate on the ordinary étale cover

Work at $\bar\pi$, so $[\pi]:E\to E$ reduces to a separable isogeny with constant geometric kernel of order $p$. Let $E_1^*(X)$ denote the completed Weierstrass zeta of the fixed equianharmonic lattice and set
$$
       Z_\pi(X)=E_1^*([\pi]X)-\bar\pi E_1^*(X).                       \tag{2}
$$
This is an odd rational function on the elliptic curve. In fact the completed distribution $\sum_{U\in E[\pi]}E_1^*(X+U)=\pi E_1^*([\pi]X)$ follows from the residues, cancellation of the antiholomorphic terms and oddness. The addition formula expresses (2) as
$$
 \frac1{\pi}\sum_{U\in E[\pi]\setminus O}
              \frac{\wp'(X)-\wp'(U)}{2(\wp(X)-\wp(U))}.
$$
Here the completed zeta values at opposite $U$ cancel. Since $\pi$ is a unit and the nonzero kernel sections remain distinct, the expression has integral reduction as a rational function. Equivalently, on any open disjoint from their poles the individual addition functions have good reduction for all primes in question. Every kernel point is a simple pole of the reduction, with principal coefficient $1/\pi$ in an invariant local parameter. At zero this is the reduction of $1/\pi-\bar\pi$; at every other point it follows directly from the first term of (2), or the addition formula. No other pole occurs.

Translation by $T$ thus takes the reduction $Z$ to $Z+c$ for a constant $c$. This constant is nonzero: invariance would descend $Z$ to the target elliptic curve, with only a single simple pole at $O$, impossible by Riemann–Roch. Consequently $Z(X+[a]T)=Z(X)+ac$ for all $a\in\mathbf F_p$. If $V$ is any member of a fixed finite set of nonzero old torsion points, (2) also gives
$$
                     Z(V)=\widetilde{E_1^*([\pi]V)}.                  \tag{3}
$$
Tildes denote reduction. Both original completed zeta values at the old points are algebraic and integral outside a fixed finite set. Algebraicity here already follows from the fixed multiplication and addition formulas: for $[n]V=O$, compare $E_1^*([n-1]V)$ with $E_1^*(-V)$ by successive additions or their tangent limits. This expresses $nE_1^*(V)$ algebraically.

## Uniform degree after tracing the polynomial weight

Take $H=1/x$, with two distinct simple poles at fixed nonzero three-torsion points. For $0\le k\le r$ define functions on the target elliptic curve in the residue field by
$$
          C_k([\pi]X)=\sum_{a\in\mathbf F_p}
                               Z(X+[a]T)^k H(X+[a]T).
$$
The source sum is invariant under the full étale kernel. Since $[\pi]$ is étale, the pole divisor of every $C_k$ is bounded by the fixed divisor
$$
                 \mathcal D=r[O]+\sum_{U\in E[3]\setminus O}[U].
$$
Moreover $C_0\ne0$: the images of the two simple poles are distinct, and above each image exactly one translated summand has the corresponding pole at any given point in the fiber. Thus the polynomial
$$
       \mathcal P(W,Y)=\sum_{k=0}^r {r\choose k}(-Y)^{r-k} C_k(W)     \tag{4}
$$
is nonzero, with highest coefficient $(-1)^rC_0(W)$. Substitution $W=[\pi]V$, $Y=Z(V)$ gives exactly $c^r\sum_a a^r H(V+[a]T)$.

We now choose finitely many old torsion points that detect (4) for all large $p$. In characteristic zero $L(\mathcal D)\otimes\mathbf C[Y]_{\le r}$ is finite dimensional. A nonzero member cannot vanish on the entire torsion graph $(W,E_1^*(W))$: the torsion is analytically dense and, off the poles, $\partial_{\bar z} E_1^*(z)$ is a nonzero constant. Applying the antiholomorphic derivative as many times as the degree in $Y$ kills all lower terms and detects the top coefficient. The same argument works on the $\ell$-power torsion for any fixed rational prime $\ell$. Choose $\ell>3$ such that no nonzero $\ell$-power torsion belongs to the finite zero divisor of $\partial^rH$. This is possible because only finitely many orders occur among its torsion zeros and $\partial^rH$ has a pole at each old simple pole of $H$.

Choose finitely many nonzero $\ell$-power torsion points $W$ giving an injective evaluation matrix for this finite-dimensional space. The matrix is algebraic by the old torsion formula. Its full-rank minor stays a unit outside finitely many primes. A fixed basis of $L(\mathcal D)$ reduces to a basis for all sufficiently large primes, by good reduction and Riemann–Roch, or by clearing fixed denominators of a basis and using its independent reductions and the unchanged degree. Thus the same test detects every nonzero (4), including polynomials with arbitrary residue-field coefficients. Enlarge the fixed set to all nonzero $E[\ell^b]$ for one fixed $b$. As multiplication by $\pi$ permutes this set, (3) and (4) produce some $V$ in it such that
$$
             \sum_{a\in\mathbf F_p} a^r H(V+[a]T)\ne0                \tag{5}
$$
in the residue field at $\lambda^c$. All choices of $V$ in this set have $\partial^rH(V)$ a unit at every place over every sufficiently large $p$. The sums in (5) are defined: the old points avoid the old poles and a point of exact order $p$ cannot move one such old point onto another.

## A fixed list over the rationals

For each candidate $V$ form the finite difference
$$
 F_V(X)=\sum_{b=0}^r (-1)^{r-b}{r\choose b} H(V+[b]X).
$$
Its poles are simple and lie in a fixed finite torsion set. The Taylor expansion in the invariant parameter has no terms below degree $r$ and coefficient $\partial^rH(V)$ at degree $r$, since $\sum_b(-1)^{r-b}{r\choose b}b^r=r!$. In (5) the étale sum $\sum_a a^r F_V([a]T)$ is the sum there times the rational constant
$$
            \sum_{b=1}^r(-1)^{r-b}{r\choose b}b^{-r}\ne0.
$$
Indeed, up to the sign $(-1)^{r-1}$, this is the integral of $(1-(1-e^{-t})^r)t^{r-1}/(r-1)!$ on the positive axis. The $b=0$ term of the trace vanishes since $p-1>r$. Hence the integral model of a single selected $F_V$ has both a unit leading coefficient at $\lambda$ and a unit étale moment at $\lambda^c$. The connected sum projected by $\omega^{-r}$ has exact valuation $r/e$: its leading term on a primitive formal parameter survives with multiplier $p-1$ modulo the maximal ideal.

To descend the list, express every $F_V$ in a fixed rational basis of the number field of the old torsion, viewed as a coefficient expansion with functions in $\mathbf Q(E)$. These components are fixed rational linear combinations of Galois conjugates, have only simple torsion poles and still vanish to order at least $r$. Omit the fixed primes dividing basis denominators. At least one component has unit degree-$r$ coefficient at $\lambda$, and at least one has a nonzero étale moment at $\lambda^c$, since the selected $F_V$ has both. From every pair of components $F_1,F_2$ include $F_1+dF_2$ for $d=0,1,2$. Each of the two required nonzero conditions excludes at most one residue $d$ when it is not constant, and neither linear expression is identically zero for the pair just chosen. Since $p>2$, a single combination gives both properties. This proves (1) over $\mathbf Q$. The reference supplies the exact two local auxiliary factors independently of any nonvanishing assertion for the original marked derivative.
