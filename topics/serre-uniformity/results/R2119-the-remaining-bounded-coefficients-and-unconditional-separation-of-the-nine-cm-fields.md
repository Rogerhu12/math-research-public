# The remaining bounded coefficients and unconditional separation of the nine CM fields

**Proved.** Continue with the notation, hypotheses and equation numbers of [the simultaneous quotient theorem](R2119-gaussian-eisenstein-depths-and-all-other-attained-normalizer-quotients.md). We remove its lower threshold on the special coefficient for a polynomial estimate. We also verify its final CM comparison hypothesis for all nine labels of ordinary class number one. In particular, among the actual exceptional primes above 37 of any one non-CM rational curve, at most one such label occurs.

## An absolute polynomial without a lower threshold on the special coefficient

For **every** attained Gaussian or Eisenstein coefficient $p>37$, including the bounded primes omitted by the threshold in (6), one has effectively
$$
                            Q\ll(2V)^{40}.                        \tag{7}
$$
Apply (6) with a fixed positive tolerance for all sufficiently large $p$. This leaves a finite, effectively specified list of $p$ at which fixed-field prime ideal theorems are uniform with effective constants. The following argument is for such a fixed $p$, using just its first layer. Write $k$ for the Gaussian or Eisenstein field and let $\pi$ be a generator of a split prime ideal. At any possible zero trace the ratio $\pi/\bar\pi$ belongs to the sixth roots of unity modulo $p$, by the twelfth-power comparison used below. At a split pole we have $N\pi\equiv1\bmod p$. These two conditions define a union of ray classes modulo $(p)$, independent of the unit multiplying $\pi$. Indeed the square of a Gaussian or Eisenstein unit has order dividing six. Since $p$ is inert in $k$, the maps $z\mapsto z/\bar z$ and $z\mapsto z\bar z$ of $\mathbf F_{p^2}^\times$ are onto groups of respective orders $p+1$ and $p-1$. Passing to the quotient by the global units preserves these proportions. The union has prime-ideal density at most
$$
                  \rho=\frac6{p+1}+\frac1{p-1}<0.17.
$$
Finite primes at the modulus and at two and three can be discarded. Inert prime ideals of degree two have zero density. The fixed ray-class prime ideal theorem gives both the ordinary counting and weighted partial-summation versions of this density bound. Effectivity for the bounded list of ray fields follows by effective zero-free regions with the possible real zero retained: for the finite real characters their nonzero values at one are computable to certified precision, giving an effective separation of any real zero from one. Equivalently one can use effective Chebotarev with an effective degree/discriminant-dependent bound for the possible exceptional zero on this fixed list.

Put $X=(2V)^4$, with a fixed large lower cutoff allowed, and $z=X^{1/3}$. Normalize $h$ by $\int h=1$. The dimension-one lower linear sieve with level $X^\gamma$, $\gamma=17/20$, applied to the **nonnegative** sequence $h(N\mathfrak a/X)(1-e_j(\mathfrak a))/2$ gives the uniform bound
$$
 \sum_{\substack{\mathfrak a\ {\rm rough}\\e_j(\mathfrak a)=-1}}
      h(N\mathfrak a/X)
       \ \ge\ \left(\frac{\log(3\gamma-1)}{\gamma}+o(1)\right)
                    \frac{X}{\log X}.
$$
Here rough means that every prime ideal factor has norm at least $z$. The coefficients have the usual dimension-one densities $1/N\mathfrak d$ to this level: $X/N\mathfrak d\ge X^{3/20}\ge V^{3/5}$, so the power-saving filled-character bound and the ordinary ideal lattice error have a power saving on summing the remainders. The linear-sieve factor is $f(3\gamma)=2e^{\gamma_E}\log(3\gamma-1)/(3\gamma)$, where $\gamma_E$ is Euler's constant. The main ideal mass is $(\operatorname{res}_{s=1}\zeta_k(s))X/2$ and Mertens' product over prime ideals is asymptotic to $e^{-\gamma_E}/((\operatorname{res}\zeta_k)\log z)$. These factors give exactly the displayed constant. See the [Rosser–Iwaniec linear sieve formula](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/).

A rough ideal in this support is prime or a product of two prime ideals. Its total smooth count is $(1+\log2+o(1))X/\log X$. Indeed choose the smaller prime ideal of a product with norm between $X^{1/3}$ and $\sqrt X$; partial summation of the prime ideal theorem gives the integral $\int_{1/3}^{1/2}dt/(t(1-t))=\log2$. Squares and the bounded-width endpoint effects from the support of $h$ give $o(X/\log X)$. The same calculation with one factor in the fixed union of exceptional ray classes gives the upper bound $(\rho(1+2\log2)+o(1))X/\log X$ for rough ideals with at least one such factor. For ordered sizes the fixed-modulus prime ideal asymptotic applies uniformly on the powers of $X$ in the integral, either when the smaller prime or when the larger one is restricted. Bad primes carrying neither sign nor weight may be included in this upper bound.

Sum the sieve lower bound over $j$ with weights $\log W_j$ and delete these exceptional rough ideals at cost at most $\log Q$ per ideal. On every remaining ideal (3), or its Eisenstein version, bounds $d$ by $\tfrac12\log X+2\log2$. The difference of lower and discarded coefficients is at least
$$
    \frac{20}{17}\log(31/20)-0.17(1+2\log2)>0.10 .
$$
The total rough count has coefficient below $1.7$ for large $X$. Thus $\log Q\le10\log X$ for all sufficiently large $X$, uniformly over the bounded list of special coefficients. A fixed lower cutoff for $X$ handles bounded $V$. This proves (7).

## The class-number-one CM labels

For every class-number-one actual label, [R21, Theorems A and B](R21-twelfth-power-signature-and-cm-twists.md) gives the oriented twelfth-power character. More explicitly, the ideal character on ideals prime to the inert coefficient $p$ given by $(\pi)\mapsto\pi^{12}\bmod p$ is well defined because all the units have order dividing twelve. Its local inertia at $p$ is the twelfth power of the level-two fundamental character (or its conjugate for the conjugate orientation), by local reciprocity, and it is unramified everywhere else. R21 Theorem A and class number one identify the oriented $\lambda^{12}$ with this character: after matching the inertia, their quotient is an everywhere unramified ideal-class character. In particular at **every** split prime away from $p$, including two and three, $\lambda^{12}(\mathrm{Fr}_{\mathfrak q})=\pi^{12}$ for a generator of $\mathfrak q$, independent of the Frobenius lift. This is precisely the hypothesis of the final section of the simultaneous quotient theorem, including at the dyadic and triadic test primes. Its split-prime table and pairwise separation therefore apply unconditionally. This places no bound on the number of primes with that one label or the number with larger class numbers.
