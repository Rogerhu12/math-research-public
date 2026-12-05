# A simultaneously tame and principal-unit generator for the original ordinary measure

This note combines the [R35 sifted set](../results/R35-a-fixed-division-source-at-infinitely-many-split-primes.md) with a published bound on the least non-Wieferich base. The resulting base may vary with the study prime. The same base works for both original curves. The last section accounts for prime divisors of a fixed-base inverse before cancellation by the actual CM numerators.

## What the two existing inputs give

For every sufficiently large $X$, R35 gives $\gg X/(\log X)^2$ primes $X<p\le2X$ with $p\equiv5\bmod 8$, all prime divisors of $m=(p-1)/4$ at least $X^{2/9}$, and a rational integer $b_0\le41$ generating $G_p=\mathbf F_p^\times/\mu_4$. Its proof imposes no condition on the Fermat quotient of $b_0$.

For $q_p(b)=(b^{p-1}-1)/p\bmod p$, let $\ell_p$ be the least positive $b$ prime to $p$ with $q_p(b)\ne0$. Bourgain, Ford, Konyagin and Shparlinski, Theorem 1, give $\ell_p\le(\log p)^{463/252+o(1)}$ unconditionally as $p\to\infty$. Their Theorem 4 gives, for each $\epsilon>0$, some $\delta>0$ such that $\ell_p\le(\log p)^{5/3+\epsilon}$ for all but $O_\epsilon(Y^{1-\delta})$ primes $p\le Y$. [Michigan Math. J. 59 (2010), 313–328](https://doi.org/10.1307/mmj/1281531459) · [Author's text, Theorems 1 and 4](https://ford126.web.illinois.edu/wwwpapers/FermatQuot.pdf)

The 27 November 2026 formalization of Bachmann's separate result proves infinitely many non-Wieferich primes for the single base $2$. Its Wieferich theorem quantifies over all rational primes. It supplies neither a prescribed congruence class nor an intersection with the particular R35 sifted set. The contradiction assumes a whole tail of Wieferich primes, including its separately chosen prime $q=24m+1$ and all primes in $(6m+6,24m)$ used in the rank sum. [Fixed Lean main theorem](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Main1.lean) · [Verification job](https://github.com/henrik3141/NonWolstenholmeWieferichLean/actions/runs/46077929353/job/140769938642)

The [053b R14 calculation](../../Astra-ShaPair-053b0974-20261205/results/R14-common-dyadic-coordinate-for-the-original-gaussian-trace.md) already uses Theorem 1 at every sufficiently large split prime. Its anchored difference formula works across different tame cycles and controls the loss of a digit. Here one base has both generator properties at the same primes, so the fourth power of its difference operator has precisely the required augmentation factors.

## Simultaneous generation

Fix $\epsilon>0$. For $\gg_\epsilon X/(\log X)^2$ primes in the R35 set, there is an integer
$$
  2\le b\le 41^4(\log(2X))^{5/3+\epsilon}
$$
whose class topologically generates $\mathbf Z_p^\times/\mu_4$. For every prime of the original R35 set without removing the power-saving exception, one has the corresponding bound $41^4(\log p)^{463/252+o(1)}$.

Indeed, $m<X/2$ for the primes in this dyadic range. A product of five of its prime factors counted with multiplicity would be at least $X^{10/9}>m$, so there are at most four; all exceed five for large $X$. Choose $b_0$ as in R35 and $a=\ell_p$. If $q_p(b_0)\ne0$, take $b=b_0$. Otherwise express the residue class of $a$ as $b_0^c$ in $G_p$. For each prime $\ell\mid m$, at most one of $i=0,1,2,3,4$ has $\ell\mid c+i$. Thus some $i$ avoids them all and $b=ab_0^i$ generates $G_p$. The congruence $q_p(uv)=q_p(u)+q_p(v)\bmod p$ gives $q_p(b)=q_p(a)\ne0$.

Writing $b=\omega(b)\langle b\rangle$ with $\langle b\rangle\in1+p\mathbf Z_p$, this last condition gives $v_p(\log \langle b\rangle)=1$, so $\langle b\rangle$ generates the principal units topologically. Its finite quotient orders are powers of $p$, coprime to $m$. Surjectivity onto both factors therefore gives generation of their product in every finite quotient and then density in the inverse limit. Finally the $O_\epsilon(X^{1-\delta})$ exceptions in Theorem 4 are negligible relative to the R35 lower count.

## Division on the original unit measure

Use the bounded integral measure of [053b R6](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md). Restrict it to $\mathbf Z_p^\times$ and push forward to $\mathbf Z_p^\times/\mu_4$ to retain the moments of exponents divisible by four. For an infinite original usual primary group the trivial tame component is divisible by $T^4$ in the power-series lattice, by the ordinary Selmer comparison in [93e R24, final section](../../Astra-ShaPair-93e06dda-20261205/results/R24-uniform-complex-sizes-and-degree-of-the-original-centered-trace.md) and the [ordinary fixed-depth reading](../../Astra-ShaPair-93e06dda-20261205/results/R30-every-fixed-depth-of-the-original-ordinary-quadratic-coefficient.md). Equivalently one may first use order at least four over the coefficient field: vanishing of the first four coefficients of an integral series implies divisibility by $T^4$ in its integral ring.

Decompose the bounded measure algebra over the tame characters, after an unramified coefficient extension if necessary. Its idempotents are integral since $p\nmid m$. For each nontrivial character $\theta$ the constant term $1-\theta(b)$ of $1-[b]$ is a unit. In the trivial component $1-[b]=1-(1+T)^u$ for $u=\log\langle b\rangle/\log(1+p)\in\mathbf Z_p^\times$, so it is $T$ times a unit. Consequently the original pushforward measure of each failed curve is divisible by $(1-[b])^4$ in this bounded integral algebra. This conclusion concerns the unit measure; values from $p\mathbf Z_p$ in a full raw derivative require their own distribution relation or error estimate. With only the R35 tame generator, $u$ might be divisible by $p$. In that case $1-(1+T)^u$ has additional nontrivial $p$-power character zeros and $T^4$ divisibility alone does not supply bounded division.

## The global fixed-base denominator budget

For a single fixed rational integer $b>1$, consider the raw array
$$
 \frac{D^{4k}g_d(O)}{(b^{4k}-1)^4},
 \qquad k=L+i+j,\quad 0\le i,j<L .
$$
For $4\mid n$ in $[7L,9L]$ the anti-diagonal $4k=n$ has length at least $3L/4-O(1)$. The logarithm of the part of $\prod_n\Phi_n(b)$ at primes $Q>12L$ is $\gg_b L^2$; these parts are pairwise coprime. To see this, the cyclotomic product expansion gives $\log\Phi_n(b)=\varphi(n)\log b+O_b(1)$, since $\sum_{d\ge1}|\log(1-b^{-d})|<\infty$. Moreover $\sum_{4\mid n\le Y}\varphi(n)\sim Y^2/(2\pi^2)$, by summing $\varphi(4r)=2r\sum_{s\mid r,\ 2\nmid s}\mu(s)/s$. A prime $Q\mid n$ contributes at most one factor $Q$ to $\Phi_n(b)$ in these degrees: for odd $Q$ this follows by lifting the exponent from the order of $b$ modulo $Q$, and for $Q=2$, with $b$ odd and $4\mid n$, reduction of cyclotomic polynomials modulo $2$ leaves only $n=2^a$, when $\Phi_{2^a}(b)=b^{2^{a-1}}+1$ has valuation one. Their total logarithm is $O(L\log L)$. Every other prime divisor has multiplicative order $\operatorname{ord}_Q(b)=n$. If $Q\le12L$, only $Q=n+1$ is possible. There are $O(L/\log L)$ such prime values, each costing at most $\log\Phi_n(b)=O_b(L)$. This proves the lower bound for the remaining prime powers and their disjointness follows from the exact order.

Each $Q>12L$ just found hits exactly one anti-diagonal of the whole matrix, since $2n>12L$. A determinant permutation can use all entries on that anti-diagonal. Thus the sum of the worst possible per-prime denominator exponents multiplied by $\log Q$, computed before the actual numerators and cofactors, is $\gg_b L^3$. By comparison the logarithm of the single common denominator of the individual **unraised** factors for $n\le12L$ is $O_b(L^2)$ by their product. At these $Q$, the weight $n$ lies on a nontrivial tame component because $Q-1>n$. Also the class of $b$ has order $n/4<(Q-1)/4$ in $G_Q$. Simultaneous failure of the two original usual groups at $Q$ supplies a trivial-component vanishing order, which does not itself cancel these denominators. The lower bound is on the unreduced arithmetic cost, not on the denominator of the genuine determinant: a nonzero numerator or cofactor can still be divisible by $Q$. No horizontal nonvanishing of an original quadratic coefficient is proved here.

The [421 R47 supplement](../../Astra-TwoSha-421b40c0-20261203/results/R47-supplement-quadratic-large-prime-mass-and-common-gaussian-divisors.md) proves the preceding large-cyclotomic-mass mechanism for the different Gaussian ratio $\alpha/\bar\alpha$ and the angular theta source with a single inverse. The rational fourfold inverse here retains different numerators, the full ordinary character requirement and the anti-diagonal multiplicity.
