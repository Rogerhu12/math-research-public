# R2723 — A nearly linear rank of the original prime angular values modulo the entire group of short directions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-nearly-linear-rank-of-the-original-prime-angular-values-modulo-the-entire-group-of-short-directions.md)。以下保留全部证明正文。

# A nearly linear rank of the original prime angular values modulo the entire group of short directions

Let $X<q\le2X$ run through the strong split ray $\pi\equiv1\bmod720\mathcal O_K$ for the original coefficient-$225$ table; an additional fixed exterior progression $q\equiv u\bmod H$, $(H,30)=(u,H)=1$, is allowed. The actual norm-one lifts $W_q$ of $Z_q^2$ have multiplicative rank
$$
                            \gg_{H,u} X/(\log X)^2                   \tag{1}
$$
even modulo **all** elements of $K^\times$ supported on prime ideals of norm at most $\sqrt{3X}$. In particular this rank is visible above the support of every one of [the periodic short-direction lifts](../notes/2026-12-12-every-split-angular-product-from-periodic-directions-of-norm-at-most-the-square-root-of-three-halves-times-the-prime.md) in the interval. Its proof uses the spectral norm of a single weight-one cusp theta series.

There is a matrix $M_X$ of complete signed exterior valuations of the $Q_q$ on this prime interval, with rational rank $r\gg_{H,u}X/\log^2 X$. Writing $r_t$ for its rank over $\mathbf F_t$, one has
$$
                  \sum_{t\ {\rm prime}}(r-r_t)\log t
                             \le r\big(\tfrac12\log X+O(1)\big).    \tag{2}
$$
In every interval $U\le t\le2U$, the number losing a prescribed proportion $\epsilon$ of the rational rank is $O(\log X/(\epsilon\log U))$. The same rank bounds give independence of $W_q$ modulo short directions and $t$th powers at $t>3$.

## A convolution matrix of complete valuations

Take $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\mu_3]$, and let $(a_0,\beta_0)$ be an active row of [the first logarithmic coefficient](../notes/2026-12-11-the-first-ordinary-logarithmic-coefficient-and-nonvanishing-after-every-finite-difference.md). Thus $A=Na_0$ is $144$ or $48$, $\beta_0$ has prime norm $721-A$, and $w(a_0,\beta_0)\ne0$. Use column primes $X<\ell\le2X$ which have a generator $\rho\equiv\beta_0\bmod720\mathcal O$, orienting the column by $(\rho)$. Such a prime is outside the strong ray, already by its norm residue, so no row prime is a column prime. Put
$$
    b(n)=\sum_{Na=n}\sum_{\eta\in\mu_6}w(a,\eta\beta_0)
                    \quad(n>0),\qquad b(n)=0\quad(n\le0).
$$
For all the rows and columns,
$$
                       M_X(q,\ell)=v_{(\rho)}Q_q=b(q-\ell).         \tag{3}
$$
If $\ell<q$, then $\ell>q/2$, hence the only norm of a coordinate divisible by $(\rho)$ is $\ell$ and that coordinate is $\eta\rho$. If $\ell>q$, no coordinate is divisible by $(\rho)$. This proves (3) everywhere in the rectangle, allowing any fixed exterior progression on the row indices.

The scalar series $B(z)=\sum_{n>0}b(n)e^{2\pi i nz}$ is a holomorphic **cusp** theta series of weight one on a fixed congruence group. Here are details of cuspidality. The function $a\mapsto\sum_\eta w(a,\eta\beta_0)$ on the Eisenstein lattice is periodic modulo $720$. The associated binary positive-definite theta series is the pairing of this function with the vector of coset theta series, with quadratic form $N$. Their modular transformation under inversion is the finite Fourier transform by Poisson summation, and translation acts by the diagonal quadratic phase after using the discriminant group of the sublattice $720\mathcal O$. This is the finite Weil action on that discriminant group and gives modularity on the kernel of a fixed finite congruence action. View the weight as a function there by extending it by zero outside $\mathcal O/720\mathcal O$. An isometry on the fifth primary part commutes with both modular operations: it preserves the quadratic phase and its polar pairing. The fifth norm-one residue units are such isometries (lift locally with norm one and use identity at the other places). On the original first coordinate the [two angular characters](../notes/2026-12-11-two-angular-characters-of-the-entire-ordinary-table-and-its-exact-possible-valuation-strata.md) have nontrivial fifth frequency on every component, also after conjugation or exchanging slots. Here $\beta_0$ is an old unit, so the nonzero strata have $\sqrt{-3}\mid a$. Thus the finite coefficient vector has zero projection to the invariant fifth-frequency subspace. After applying any modular transformation it still has this property. The constant term of a positive-definite coset theta series is its coefficient at the zero coset, which is fixed by the fifth group. All cusp constant terms therefore vanish. This proves the claim, including the identity cusp.

It follows that $\sup_z(\operatorname{Im}z)^{1/2}|B(z)|<\infty$ by compactness away from the cusps and exponential decay there. The convolution on $\ell^2(\mathbf Z)$ with kernel $b(n)e^{-2\pi n/X}$ for $n>0$ has Fourier multiplier $B(\alpha+i/X)$ and operator norm $O(\sqrt X)$. Restrict its row and column coordinates to the indicated prime sets, then multiply each row by $e^{2\pi q/X}$ and each column by $e^{-2\pi\ell/X}$. Both diagonal operators have bounded norm on this interval. Equation (3) proves
$$
                                  \|M_X\|_{\rm op}\ll\sqrt X.       \tag{4}
$$

## A positive second moment on the prime rectangle

We verify
$$
                        \sum_{q,\ell}|M_X(q,\ell)|^2
                                          \gg_{H,u} X^2/\log^2 X.   \tag{5}
$$
Use $T(n)=b(An)$ on $(n,720)=1$, so $T(1)=36w(a_0,\beta_0)\ne0$. The identity follows from the unique old ideal of norm $A$. By [the binary Chebotarev difference and fixed Hecke translations](../notes/2026-12-12-a-square-root-logarithmic-lower-bound-for-the-mean-height-of-the-original-angular-values-in-every-exterior-progression.md), there are fixed positive integers $L,b_1,\ldots,b_h$ and a non-genus ray character $\chi$ such that, off their fixed prime divisors and the old places,
$$
                    |r_\chi(n)|^2\ll\sum_{i=1}^h |T(L b_i n)|^2.
$$
Here primes dividing $H$ divide $L$, and the square inequality follows from the original finite translation inequality by Cauchy–Schwarz. For every sufficiently small fixed $c>0$,
$$
        \sum_{cX<n<2cX,\ n\ {\rm avoiding\ the\ fixed\ primes}}
                                           |r_\chi(n)|^2\gg_c X.  \tag{6}
$$
At inert primes the degree-one coefficient is zero. At split primes its absolute square is $|1+(\chi/\chi^c)(\mathfrak v)|^2$. Averaging over ray prime ideals and counting the two conjugate primes gives prime harmonic coefficient one because the nontrivial character has mean zero. The positive squarefree Euler product up to $X^\eta$ therefore has size $\gg_\eta\log X$ for the coefficients $|r_\chi(m)|^2/m$. The normalized mean of $\log m$ is at most $4\sum_{v\le X^\eta}\log(v)/v$, so at least half the mass lies at $m\le X^{1/3}$ if $\eta$ is sufficiently small. Attaching one completely split prime in $[cX/m,2cX/m]$ as in the cited translation argument proves (6) since its coefficient has absolute square four. The exceptional $O_D(X/\log^D X)$ shifts in [Kane's binary theorem](https://cseweb.ucsd.edu/~dakane/chebGold.pdf) lose $o(X)$ on the left of (6), by Cauchy–Schwarz and $\sum_{n\le X}|r_\chi(n)|^4\ll X\log^{15}(2X)$, using $d(n)^4\le d_{16}(n)$.

Choose $c$ so all shifts $N=A L b_i n<X/4$. Count pairs $q-\ell=N$ with $3X/2<q\le2X$. Both primes then belong to $(X,2X]$. The two cutoffs in the binary theorem have archimedean length difference $X/2$. Whenever $T(Lb_i n)\ne0$ all local factors admit a uniform positive lower bound by the local compatibility in the square-root logarithmic lower bound, also for the imposed exterior progression. Each nonexceptional active shift thus has $\gg_{H,u}X/\log^2 X$ pairs, and the multiplicity from the finite translates is bounded. This proves (5). Combining (4) and (5), the sum of squared singular values is at most $r\|M_X\|_{\rm op}^2$, proving (1) for the exterior matrix.

## Short directions, integral relations and reduction of the rank

Every column in (3) is above $X$, so every short lift used in the periodic-direction formula, whose support is at norms $\le\sqrt{3q/2}\le\sqrt{3X}$, has zero entries in all these columns. The same holds for the entire short-support group. Since $W_q^{12}=Q_q^{\pm4}$, the row of $W_q$ is the row of $Q_q$ up to the common factor $\pm1/3$. This proves (1) in the stated quotient and gives the mod-$t$ interpretation for $t>3$.

For a second formulation, choose one short lift $V_q$ of $Z_q^2$ for each row, squaring the short representative of $Z_q$ if necessary. Their subgroup has rank $s_X=O(\sqrt X/\log X)$ by counting prime ideals and finiteness of global units. On the lattice of exact relations $\prod_q V_q^{n_q}=1$, the corresponding long products $\prod_q W_q^{n_q}$ still have rank at least $r-s_X$ in the exterior valuation matrix. Indeed the relation lattice has codimension at most $s_X$ after tensoring with $\mathbf Q$; torsion only changes its index in its saturation. Directly over $\mathbf F_t$, one may use the kernel of the short map modulo $t$th powers to get exterior rank at least $r_t-s_X$ for $t>3$.

Finally fix a nonzero $r$-rowed square minor of $M_X$. Each singular value of that submatrix is at most $\|M_X\|_{\rm op}$, so its determinant has absolute value at most $(C\sqrt X)^r$. Its integer Smith invariants show that its $t$-valuation is at least $r-r_t$ for every $t$. Taking logarithms proves (2). This controls almost all varying large residue characteristics simultaneously at the level of global multiplicative rank. Testing multiplicative orders after reducing each long product at its own prime is still required for the original primary-group problem.
