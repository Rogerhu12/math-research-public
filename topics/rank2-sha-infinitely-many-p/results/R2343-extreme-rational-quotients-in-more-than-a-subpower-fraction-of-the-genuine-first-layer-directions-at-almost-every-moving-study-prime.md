# R2343 — Extreme rational quotients in more than a subpower fraction of the genuine first-layer directions at almost every moving study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-extreme-rational-quotients-in-more-than-a-subpower-fraction-of-the-genuine-first-layer-directions-at-almost-every-moving-study-prime.md)。以下保留全部证明正文。

# Extreme rational quotients in more than a subpower fraction of the genuine first-layer directions at almost every moving study prime

Write $e_p=p-\chi_{-3}(p)$, with the value $p-1$ at a split study prime and $p+1$ at an inert one. Let $q_n=u_{225,n}/u_{5625,n}$ in the physical target and unit-reference normalization. Fix $A,\epsilon,\eta>0$, with $0<\eta<1$. For all but $o(P/\log P)$ of the good primes $P<p\le2P$ the following holds. In one common dyadic window of weights there are indices $n=e_pk$ with
$$
 k\le p^{3+\epsilon},\qquad p\nmid k,\qquad |q_n|>(\log p)^A,
$$
and other such indices with $|q_n|<(\log p)^{-A}$. In each of the two cases the number of distinct residues of $k$ modulo $p$ exceeds $p^{1-\eta}$. One may additionally require that $k,n-1,n+1$ each have all their prime factors larger than $X^\kappa$, for a fixed $\kappa>0$ depending on $\epsilon$, where the window is $X<n\le2X$. The exceptional set has density zero separately among the split and inert primes.

On every selected direction the principal precision is genuinely $h=1$. Writing $t_p$ for the valuation of the principal normalized derivative, allowing $+\infty$, one has
$$
 v_p(q_n)=1\quad\text{if }t_p=0,\qquad
 v_p(q_n)\ge2\quad\text{if }t_p>0.                                  \tag{1}
$$
In particular, if the derivative vanishes, a small rational sample in reduced terms $q_n=a_n/b_n$ satisfies $b_n>p^2(\log p)^A$ and $p\nmid b_n$. The conclusion uses a prescribed prime as a divisor of the actual native weight through $e_p\mid n$. A prime divisor of $n-1$ or $n+1$ alone would give no such inference: for example, at a split prime with $n=mp-1$ the condition $p-1\mid n$ is precisely $p-1\mid m-1$. The theorem does not assert $k=1$.

## Selecting the moving modulus before the real weights

Choose $X=P^{4+\epsilon/2}$, put $\alpha=1/(4+\epsilon/2)$ and fix $\alpha<\theta<1/4$. We use the [quarter-level progression estimate](../notes/2026-12-12-a-quarter-level-progression-estimate-for-the-physical-theta-tests-and-two-almost-prime-neighbours-of-the-extreme-rational-weights.md) and the two positive tilt tests for the actual eigencharacters of the [rational quotient](../notes/2026-12-12-the-physical-split-prime-eigencharacters-and-two-sided-growth-of-the-original-rational-weight-quotient-on-each-fixed-native-row.md). Concretely, choose fixed $t>4A+4$ or $t<-4A-4$ and a product $T_t(n)$ of the nonnegative block polynomials with top prime cutoff $Y=\exp(h_1\sqrt{\log X})$. Its Fourier coefficient sum and frequency heights are each at most $\exp(h\sqrt{\log X})$ after decreasing $h_1$. Write $B_{c,t}=\sum_{X<n\le2X}b_{c,n}T_t(n)$ for the genuine energy of target or reference. Each $B_{c,t}$ lies between $X(\log X)^{-J}$ and $X(\log X)^J$ for a fixed $J$, and
$$
              \frac{B_{225,t}}{B_{5625,t}}\asymp_t(\log X)^{t/2}.
                                                                        \tag{2}
$$

For each good $p$ first keep $n=e_p k$. For a squarefree sieve divisor $d$, the classes with $d\mid k(n-1)(n+1)$ are $n=e_p r\bmod e_pd$. Modulo a prime $\ell\mid d$ there is only the solution $r=0$ if $\ell\mid e_p$. Otherwise there are the solutions $r=0,\pm e_p^{-1}$; in this last case $\ell\ge5$ since $6\mid e_p$. Denote the number of combined roots modulo $d$ by $\rho_p(d)$, a multiplicative function bounded by $3^{\omega(d)}$. All resulting $n$-classes are six-divisible. Their model sum is therefore exactly
$$
                   \frac{6 B_{c,t}}{e_p}\frac{\rho_p(d)}d .           \tag{3}
$$

Set the level $D_0=X^\theta/(3P)$ and $z=X^\kappa$ with $\kappa>0$ sufficiently small compared with $\theta-\alpha$. Then every modulus $e_pd$ for $d\le D_0$ is at most $X^\theta$. The sum over all $P<p\le2P$ and $d\le D_0$ of the absolute errors in (3) is $O(Xe^{-\gamma\sqrt{\log X}})$, with some $\gamma>0$. To check the divisor multiplicities, for $m=e_pd$ there are at most $2\tau(m)$ choices of $p$ since $p=e_p\pm1$, and each $d$ supplies at most $\tau(m)^2$ residues. The quarter-level estimate allows the weight $\tau(m)^3$ here just as it allows $\tau(m)^2$: in its last grouping use $\tau(m)^3\le\tau_8(m)$ and $\sum_{k\le D}\tau_8(k)/k\ll\log^8(2D)$, while on a reduced denominator block $\tau(d')^3=D^{o(1)}$. The prime-power inequality follows, for instance, by injecting triples of divisors of a prime power into the corresponding eight-fold ordered factorizations, counting the eight membership patterns at each exponent layer. This argument works for every fixed divisor power.

The local sieve density $\rho_p(\ell)/\ell$ is $1/\ell$ or $3/\ell$, and never one. It satisfies a dimension-three upper bound for all its partial products uniformly in $p$ by Mertens' theorem, since the first two primes have density $1/\ell$. In particular
$$
 V_p(z)=\prod_{\ell\le z}(1-\rho_p(\ell)/\ell)\gg(\log X)^{-3}
$$
uniformly. The fundamental lemma for upper and lower beta-sieve weights quoted in the quarter-level calculation applies with $s=\log D_0/\log z$ uniformly large. Summing the individual remainder bounds just proved, all but $o(P/\log P)$ of the primes have their sum of absolute errors smaller than $X/(P\log^{J+6}X)$. This follows directly by Markov's inequality and the exponential saving. For those primes the positive weighted energy on the sifted native row is bounded above and below by fixed positive multiples of $B_{c,t}V_p(z)/e_p$. Do this for both rows and both fixed signs of $t$. The level constants and dimension bound are uniform in $p$.

## Removing prescribed residues of the multiplier

For each $p$ let $\mathcal B_p\subset\mathbf F_p$ be any set of at most $2p^{1-\eta}$ residues; the sets may depend on $X$ and all the samples. We show that removing $k\bmod p\in\mathcal B_p$ from the sifted row does not affect the two-sided estimates just obtained outside a further $o(P/\log P)$ primes. Write $w(n)$ for the number of these moving primes with $e_p\mid n$ and $n/e_p\bmod p\in\mathcal B_p$. Then
$$
 w(n)\le2\tau(n)=X^{o(1)},\qquad
 \sum_{X<n\le2X}w(n)\ll XP^{-\eta}+P^{2-\eta}.
$$
Indeed for fixed $p$ each residue of the multiplier selects one class modulo $e_pp$, with at most $X/(e_pp)+1$ representatives. The true second moment for either nonzero physical section is $O(X\log X)$ by the angular calculation, or by [the exact second moment](../notes/2026-12-12-the-exact-second-moment-of-the-original-theta-energy-and-separation-of-its-weighted-and-unweighted-distributions.md) whose cusp proof applies to either section. Cauchy–Schwarz, the supremum bound $|T_t|\le\exp(h\sqrt{\log X})$, and $\sum w(n)^2\le\max w(n)\sum w(n)$ now bound the total discarded mass over all the primes by
$$
 \sum_{X<n\le2X} w(n)b_{c,n}|T_t(n)|
    \ll X^{o(1)}\big(XP^{-\eta/2}+X^{1/2}P^{1-\eta/2}\big).
$$
Since $P=X^\alpha$ with fixed $0<\alpha<1/4$, this saves a fixed positive power of $X$. Markov's inequality again permits a loss smaller than $X/(P\log^{J+6}X)$ for every remaining prime apart from $o(P/\log P)$. This is uniform over the chosen forbidden sets. In particular take zero as one forbidden residue.

For each remaining $p$, (2) and the common sieve factor in (3) show that the large-tilt energy ratio is $\gg(\log X)^{t/2}$, and for the negative tilt it is $\ll(\log X)^{t/2}$. Positivity and eventual nonvanishing of the reference, established in the physical eigencharacter calculation, give a large quotient and a small quotient outside the forbidden residues as claimed. The multiplier satisfies $k\le2X/e_p\ll P^{3+\epsilon/2}\le p^{3+\epsilon}$ for large $P$. To obtain the stated cardinalities, if a prime has at most $p^{1-\eta}$ residues providing large quotients on the sifted set, forbid them all together with zero. For the other primes forbid only zero. Such a prime must be in the exceptional set for this choice. Repeat for small quotients and take the union. The prime number theorem in the two classes modulo three gives the separate density statements.

Finally the principal quotient law for $h=1+v_p(n)$ is
$$
           (2h-v_p(q_n))_+=(h-t_p)_+
$$
on $e_p\mid n$, by the true unit-reference comparison for both local types used in [the native-weight correction](../notes/2026-12-12-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md). Our weights have $p\nmid k$ and $p\nmid e_p$, so $h=1$ and this identity gives exactly (1). At a bad center a reduced numerator is divisible by $p^2$. Combining this with the strict small real quotient proves the claimed exterior denominator bound, with no normalization of the rational sample. The valuation identity establishes the same test on the many selected residues; a real extreme does not determine the outcome of that test.
