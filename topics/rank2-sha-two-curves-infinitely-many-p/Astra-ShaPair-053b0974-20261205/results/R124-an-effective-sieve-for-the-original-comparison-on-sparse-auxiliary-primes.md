# R124 — An upper-bound sieve for the actual plus comparison at a sparse set of auxiliary primes

Let $E=E_{137}$, $k=\mathbf Q(i,\zeta_8,\sqrt{137})$, and use the rational generalized Jacobian $J$, the corrected rational point $v$, and the Miller value $Z_Q=[\#E(\mathbf F_Q)]\bar v$ of R112. Write $\mathcal Q$ for the good rational primes splitting completely in $k$. Define $\mathcal A\subset\mathcal Q$ by the actual oriented R108/R112 plus comparison

$$

       \mathcal B_{\mathrm{Im},Q}^{\,4}= Z_Q^{\xi_Q}

$$

in its stated normalization. All our upper bounds apply to any subset on which this holds. Let $A(X)=\#\{Q\le X:Q\in\mathcal A\}$ and $\mathcal S=\{p:\Sha(E/\mathbf Q)[p^\infty]=0\}$.

There are fixed constants $C,\kappa>0$ such that for all sufficiently large $X$,

$$

 \boxed{\quad
 A(X)\le C\,\frac{X}{\log X}
   \exp\!\left(-\sum_{\substack{p\le(\log X)^\kappa\\p\notin\mathcal S}}\frac1p\right).
 \quad}                                                        \tag{1}

$$

In particular,

$$

 \limsup_{X\to\infty}\frac{A(X)\log X\log\log X}{X}=\infty
 \quad\Longrightarrow\quad \sum_{p\in\mathcal S}\frac1p=\infty.       \tag{2}

$$

This comparison hypothesis permits relative density zero among the auxiliary primes. A positive upper natural density implies the stronger conclusion $\sum_{p\notin\mathcal S}1/p<\infty$. That qualitative strengthening also follows by choosing only unsuccessful $p$ in (3) of the earlier [finite-window density result](../../GPT62-ShaPair-72d3b519-20261206/results/R1-fixed-generalized-Jacobian-density-and-positive-density-comparison.md). We obtain the scale in (1) from a joint distribution and a uniform sieve. Neither a lower bound for $A(X)$ nor cofinite success follows here.

The stronger full-depth independence and the singular-Cartan distribution were already registered by [GPT62-ShaPair-6f31c8b2, R1, §§1–3](../../GPT62-ShaPair-6f31c8b2-20261206/results/R1-full-depth-independent-Kummer-and-singular-cofactor.md) at commit [ea01c4b64d316660dde1b7e675c91a507e40e3b9](https://github.com/Rogerhu12/math-research-public/commit/ea01c4b64d316660dde1b7e675c91a507e40e3b9). In particular (3) below is its depth-one consequence. The new assertions here are the effective polylogarithmic cutoff, the discriminant estimate and the sparse-window upper-bound sieve; the qualitative distribution is cited from that prior result as well as from R112.

## Joint distribution on the marked one-motive

Discard the fixed finite set of study primes excluded by R112. Let $C_p=(\mathbf Z[i]/p)^\times$ be the full Cartan over $k$, and $H_p$ the division representation of the one-motive $M=[\mathbf Z\to J],\,1\mapsto v$ on its four-dimensional $M[p]$. We use $H_p$ for the finite image. Its graded terms are $\mu_p,E[p],\mathbf F_p$, and its quotient acting on the middle term is $C_p$. Over $k(E[p])$, the two off-diagonal coordinates are the Kummer translations of $P$ and $2[i]P'$, identified via Cartier duality on one side. Their joint image is all of $E[p]\oplus E^\vee[p]$ in the corresponding additive coordinates (equivalently replace the latter by its Weil-dual shear). Their commutator has central entry $b(a')-b'(a)$ and realizes every element of the central group $U_p=\mu_p$; these are the calculations of [R112](R112-auxiliary-primes-detecting-the-fixed-generalized-jacobian-point.md). In particular $|H_p|\le p^7$.

Let $G=G_k$, and take the closures when forming commutator subgroups. Because the Cartan is abelian, $G'$ maps into the unitriangular kernel at every $p$. Its image in the two translation coordinates is surjective: choose a lift of the scalar $-1\in C_p$. Conjugation acts by $-1$ on both coordinates (determinant one on $\mu_p$). Commuting that lift with a lift of any translation yields $-2$ times the translation in the quotient by the centre. Now commuting elements of $G'$ with two pure, complementary translations gives the full $U_p$ from $G''$. At every other study prime the image of $G''$ is also central. For any finite set of distinct primes, a subgroup of $\prod U_p$ surjecting onto each factor is the full product: these cyclic groups have pairwise coprime orders. Thus we can translate all the central entries independently while retaining every other coordinate. The joint Cartan quotient is also the full product. Indeed the inertia above $p$ giving $C_p$ in R112 is trivial on $E[p']$ for every $p'\ne p$ by good reduction. For split $p$ use both $k$-places above the two Gaussian primes, and for inert $p$ use the full height-two inertia.

For a rational $Q\in\mathcal Q$ unramified in the indicated finite fields, call it good for $p$ when $Q=1\bmod p$, $p\nmid\#E(\mathbf F_Q)$, and $Z_Q\notin(\mathbf F_Q^\times)^p$. This condition on a Frobenius over $k$ is invariant under the rational conjugations: $E,J,v$ are rational, and changing the split torus orientation inverts its value. Put $m_p=p-(\frac{-4}{p})$. The determinant-one Cartan has size $m_p$, and only its identity has a fixed vector. Fix any tuple of determinant-one nonidentity Cartan elements. At each $p$ the elliptic division fibre of $P$ has a unique Frobenius-fixed point. In the $\mu_p$-torsor above it exactly one of the $p$ central translations admits a fixed lift of $v$. Failure to admit a fixed lift is exactly the stated nonpower, by the split-torus sequence and invertibility of $\#E(\mathbf F_Q)$ modulo $p$. The independent centre translations prove that for squarefree $d$ the relative Chebotarev density of simultaneous goodness at all $p\mid d$, among $\mathcal Q$, is the multiplicative function

$$

 g(d)=\prod_{p\mid d}g(p),\qquad
 g(p)=\frac1{p-1}\left(1-\frac1{m_p}\right)\left(1-\frac1p\right)
     =\frac1p+O(p^{-2}).                                             \tag{3}

$$

All products here refer to the same corrected $v$. The single-prime density agrees with the earlier finite-window result.

## Uniform counting over polylogarithmic moduli

For squarefree $d$, take $L_d=k(M[p]:p\mid d)$. This field is Galois over $\mathbf Q$ because $M$ is defined over $\mathbf Q$, and $n_d=[L_d:\mathbf Q]\le8d^7$. Its ramification is confined to $d$ and a fixed finite set: after deleting finitely many primes the marked elliptic scheme, its semiabelian extension and the section $v$ extend, and all prime-to-residue-characteristic multiplication kernels and the division fibre of this section are finite étale. Consequently, for $\Delta_d=|\operatorname{disc}(L_d)|$,

$$

       \Delta_d^{1/n_d}\le C_1 d\,n_d,\qquad
       \log\Delta_d\le n_d\log(C_1 d n_d).

$$

In fact at each ramified rational $\ell$, the different exponent over the maximal unramified subfield is at most $e_\ell-1+e_\ell v_\ell(e_\ell)$. This bound follows by differentiating an Eisenstein uniformizer polynomial; its nonzero derivative terms have distinct valuations modulo $e_\ell$. Thus $v_\ell(\Delta_d)/n_d\le1+v_\ell(n_d)$ and the displayed bound follows by multiplication.

Use the published effective Chebotarev estimate of Pomerance and Shparlinski, *Rank statistics for a family of elliptic curves over a function field*, Pure Appl. Math. Q. 6 (2010), Lemma 6, p. 28. Its hypotheses are $L/\mathbf Q$ Galois and $\log X\ge10[L:\mathbf Q](\log|\Delta_L|)^2$. The error for a union of conjugacy classes is bounded by a constant times $\operatorname{Li}(X^\beta)+[L:\mathbf Q]X\exp(-c\sqrt{\log X/[L:\mathbf Q]})$, with $1-\beta\gg1/\max(|\Delta_L|^{1/[L:\mathbf Q]},\log|\Delta_L|)$. See [journal PDF](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806164855352668161-1806164855352668161-54b44f474777e7ad855b961d69aa9246.pdf) and [author manuscript](https://arxiv.org/abs/0903.2866). With the bounds just proved, for every fixed $A>0$, uniformly for $d\le D=(\log X)^{1/100}$,

$$

 N_d(X):=\#\{Q\le X: Q\in\mathcal Q,\ Q\ {\rm good\ for\ all}\ p\mid d\}
     =\frac{\operatorname{Li}(X)}8g(d)+O_A(X(\log X)^{-A}).            \tag{4}

$$

The simultaneous predicate is a union of conjugacy classes in $\operatorname{Gal}(L_d/\mathbf Q)$ contained in the subgroup over $k$, of relative size $g(d)$ there. Deleting the finitely many bad primes and those dividing $d$ costs $O(1+\log d)$. No Riemann hypothesis or disjointness assertion for the full one-motive fields is required.

## Sieve and consequence

Take $R=D^{1/2}$, $y=R^{1/8}$, and let $\mathcal P$ be the product of all eligible $p\le y$ outside $\mathcal S$. For each $Q\in\mathcal A$, no prime dividing $\mathcal P$ is good for $Q$: if one were, the original comparison and the full Fitting implication in R107–108 would put it in $\mathcal S$.

Here are details of the upper-bound sieve to specify the uniformity in the unknown set $\mathcal S$. For squarefree $d\mid\mathcal P$ let $h(d)=\prod_{p\mid d} g(p)/(1-g(p))$ and $G_R=\sum_{d\mid\mathcal P,\ d\le R}h(d)$. Choose real coefficients $\lambda_d$ supported on these divisors, with $\lambda_1=1$. Square the sum of $\lambda_d$ over those $d$ all of whose prime divisors are good for $Q$, then sum over $Q$. This majorizes $A(X)$. Its main quadratic form from (4) is $\sum_{d,e}\lambda_d\lambda_e g([d,e])$. Writing $u_l=\sum_{l\mid d}g(d)\lambda_d$ diagonalizes this as $\sum_l u_l^2/h(l)$, because $\sum_{l\mid(d,e)}1/h(l)=1/g((d,e))$. Choose $u_l=\mu(l)h(l)/G_R$ and invert by Möbius: this has $\lambda_1=1$, gives quadratic form $1/G_R$, and satisfies

$$

 |\lambda_d|\le \frac{h(d)}{g(d)}=\prod_{p\mid d}(1-g(p))^{-1}\le d .

$$

The cumulative contribution of the errors in (4) is $O_A(R^4 X(\log X)^{-A})$, since $[d,e]\le D$.

Give each prime $p\mid\mathcal P$ independent probability $g(p)$ of inclusion in a random squarefree divisor. Its expected logarithm is at most $\sum_{p\le y}(\log p)/p\le 2\log y+O(1)$ by the elementary Mertens estimate. Thus with probability at least $1/2$ the divisor is $\le R$. This yields

$$

 G_R\ge\tfrac12\prod_{p\mid\mathcal P}(1-g(p))^{-1}
      \gg\exp\!\left(\sum_{p\mid\mathcal P} 1/p\right),

$$

uniformly for every subset of eligible primes, by (3). Take $A$ sufficiently large to absorb the error. This proves (1) with $\kappa=1/1600$, after restoring the fixed exceptions in the constant. By Mertens' reciprocal-prime asymptotic the same inequality reads

$$

 A(X)\ll \frac{X}{\log X\,\log\log X}
          \exp\!\left(\sum_{\substack{p\le(\log X)^\kappa\\p\in\mathcal S}}1/p\right).

$$

This proves (2). A positive upper relative density also bounds the increasing unsuccessful reciprocal sum along an unbounded sequence, so its full sum converges. The key outstanding arithmetic input is a lower bound on the occurrence of the original Brandt–Miller comparison at this scale, or another proof of nonvanishing of the actual Brandt coefficient. The sieve supplies an upper bound on its possible frequency for a given successful set; it does not supply that lower bound.

## Comparison only at geometrically effective primes in the sieve window

There is also a version that uses the original Brandt coefficient directly. Put $y=(\log X)^{1/1600}$, and let $A^*(X)$ count $Q\in\mathcal Q$, $Q\le X$, with the following property for every eligible study prime $p\le y$:

$$

 Q\equiv1\bmod p,\quad p\nmid\#E(\mathbf F_Q),\quad
 Z_Q\notin(\mathbf F_Q^\times)^p
 \quad\Longrightarrow\quad
 \mathcal B_{\mathrm{Im},Q}^{\,4}\notin(\mathbf F_Q^\times)^p .

$$

A prime counted by $A^*(X)$ avoids the good-for-$p$ event at each $p\le y$ outside $\mathcal S$, by the original rank-two augmentation and finite-factor implication used above. Therefore the very same squared divisor sum majorizes $A^*(X)$, even though the defining set varies with $X$. Equations (1), (2) and the positive upper density consequence hold with $A^*(X)$ throughout. Good primes outside the window play no role. The oriented pointwise identity implies this implication since $\xi_Q=\pm1$. A lower bound for the occurrence of the displayed implication is still required.
