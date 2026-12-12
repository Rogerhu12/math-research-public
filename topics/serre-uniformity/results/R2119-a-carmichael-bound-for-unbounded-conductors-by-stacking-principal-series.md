# A Carmichael bound for unbounded conductors by stacking principal series

**Theorem (proved).** Use the original exceptional pair, $K=\mathbf Q(\sqrt{-3})$, characters and low-place hypotheses of [the norm-seven theorem](R2119-an-unbounded-conductor-exclusion-from-the-norm-seven-pairing-of-ternary-periods.md) or [the Hurwitz theorem](R2119-unbounded-products-in-the-hurwitz-pairing-including-the-wild-ternary-lattice.md). Replace their restrictions on the primes of the conductor away from $6p$ by the following test. The local unit character is cubic at each such prime $q$ and (2) of [the simultaneous inversion theorem](R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels.md) holds at $q$ for the relevant family and **every** principal character of order
$$
                     m=(p-1)/A,\qquad A\mid p-1,\quad A\le p^{1/3}.   \tag{1}
$$
There is no restriction on the number or size of such primes. Put $N=p+1$, let $d$ be the order of the residual angular character at $p$ and put $g=N/d\le108\cdot3^{v_3(N)}$. Then for an absolute constant $C$,
$$
                   \lambda(d)\le (g\,\tau(p-1)\log p)^C,              \tag{2}
$$
where $\lambda$ is the exponent of the unit group (Carmichael function) and $\tau$ counts positive divisors. This includes integral $J$. No large power of two dividing $N$ is assumed.

## 1. The uniform upper ranks

Fix a primitive $\xi$ of $\mathbf F_p^\times$ and index principal characters by $\xi^s$. For each $A$ in (1) and each admissible $s$ of that index, the good systems at a given angular exponent have common cardinality $t_A\ll\log p$. We justify the extension from primitive characters. The joint vanishing implications for genuine toric supports in the two cited proofs use only the regular local principal type with order greater than four, which holds here for large $p$. For the short operator use exactly the orbit of types of order $m$. The dimension per type is $O(p)$, and the box count in [the cyclic operator theorem, §2](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md) uses the ratio of the number of systems to the number of good ones, with the orbit size cancelling. The low labels and the inverse exponents are as in the two pairing proofs. The fields of $m$th and $N$th roots are disjoint over $\mathbf Q$, so a surviving pair still sees every combination of these primitive orders. The first coefficient test of [the exact-order theorem](R2119-simultaneous-primitive-frequencies-by-isolation-of-a-single-cusp-direction.md) has loss at most
$$
                     12 A\cdot 2^{\omega(p-1)+\omega(N)}=o(p)
$$
before the ternary residue prescription, since the **original** rotation has index at most six. Prescribing a nonzero ternary exponent if necessary changes this by a bounded factor by [the ternary direction proof, §1](R2119-the-ternary-direction-of-the-first-coefficient-and-a-nearly-linear-mixed-conductor.md). Thus the finite pole and complex logarithm arguments still give integrality and $1+h(J)\ll p^2\log p/t_A$ whenever $t_A>0$. The fixed-field lower bound in R2065 gives the claim.

Use $\Gamma=(\mathbf Z/N)^\times$ or its subgroup fixing $1\bmod3$ as appropriate. It surjects onto $G=(\mathbf Z/d)^\times$, since $3\nmid d$. For a fixed $A$ the systems are permuted as the angles are multiplied in $\Gamma$, and the incidence sets are identical up to permutation as $s$ varies at that index, by the above disjointness. Let $R=\lambda(d)$, and take a cyclic quotient of $G$ of order $R$ by the structure theorem. We may assume $R>(g\,\tau(p-1)\log p)^C$ with $C$ as large an absolute constant as needed, seeking a contradiction.

Use [the stabilizer count](R2119-a-rank-conflict-between-two-prescribed-residue-classes-of-primitive-angles.md) for every $A$. A system whose angular incidence set has multiplicative stabilizer of order less than $R^{1/2}$ has that set contained in at most $t_A$ cosets of its stabilizer. By translating a common incident exponent to one, all possible ratios of exponents incident to such a system project into at most $t_A^2$ cosets of subgroups of order at most $R^{1/2}$ in the cyclic quotient. Here one takes all systems at one, not all pairs of translates separately. Combining indices and adjoining the images of $1,-1$, let $\mathcal E$ be the resulting union of at most
$$
                            O(\tau(p-1)\log^2p)
$$
such cosets. The number of remaining systems for any fixed $s$ is at most $t_A N/R^{1/2}$, by total incidence. On any two angular sets whose ratios (right divided by left) avoid $\mathcal E$ after projection, the pairing matrix therefore has rank
$$
                             \ll N\log p/R^{1/2}.                    \tag{3}
$$
Indeed the reduced initial pairing has integral lifts supported on the actual good systems, by the inversion hypothesis and the two cited proofs, including the inert-prime extension in §3 of the simultaneous inversion theorem. Only common systems contribute, each at most one rank. No compatibility of the integral lifts across $s$ is required.

## 2. Thin sets in a cyclic quotient

For any fixed $0<\theta<1$ there is a subset $Z$ of a cyclic group of order $R$ such that
$$
          R^{1-\theta}\le |Z|\le R^{1-\theta+o(1)},\qquad
                    |ZH|\le |Z|\cdot |H|^\theta                     \tag{4}
$$
for **every** subgroup $H$. In the component of order $r^a$ for a prime $r$ use additive base-$r$ digits from most significant to least. With $b_0=1$, allow $s_j=\lceil r^{1-\theta}/b_{j-1}\rceil$ choices for digit $j$, putting $b_j=b_{j-1}s_j/r^{1-\theta}$. These counts are between one and $r$, and $1\le b_j\le(1-r^{\theta-1})^{-1}$ by the recursion. Adding the subgroup of order $r^i$ frees the first $i$ digits, costing exactly $r^{i\theta}/b_i$. Take the product. The product of the upper bounds for the final $b_a$ is $R^{o(1)}$, since for all sufficiently large primes each individual bound is at most $r^\epsilon$ for any given $\epsilon>0$, and the finitely many others cost a constant. This proves (4).

The two initial pairing formulas, off equality and inversion, are of form (1) of [the radial sampling theorem](R2119-linear-rank-from-sampling-the-principal-series-exponent-on-two-angular-sets.md) with an absolute bound $M$ on the number of graphs. Indeed in homogeneous coordinates each pairing contributes the angular factors and a power of the normalized norm ratio of the projectivity, using $\xi^{-1}$ instead of $\xi$ if necessary. The scalar coefficients are independent of $s$: in [the three Hurwitz double cosets](R2119-three-isolated-hurwitz-double-cosets-at-the-ramified-cubic-prime.md) the polynomial at three depends only on the angular sign and depth, and for the norm-seven formula (6) the two $j$-expansions use the actual operator $\pi(j)$ with its determinant multiplier already included. The off-normalizer double coset isolated in each proof stays isolated. The angular character is the same throughout. The lifts to $\Gamma$ can be chosen arbitrarily for a given unit exponent modulo $d$, because the initial angular formula depends only on that reduction. The sign at the ramified three is unchanged by odd powers.

Set $l=2M$, $\theta=1/(8l)$, $D=\prod_{r\mid d,\ r\le l}r$ over primes. There are at least $d/(\log p)^{C_1}$ starts $a\equiv1\bmod D$ with all $a+jD$, $0\le j<l$, units modulo $d$, for an absolute $C_1$. Indeed the count is $(d/D)\prod_{r\mid d,\ r>l}(1-l/r)$ by the Chinese remainder theorem; the bound follows by summing $1/r$ over at most $O(\log p)$ distinct integers, treating the bounded primes separately.

For each $j$ take an independent uniform multiplicative translate of $Z$ in the cyclic quotient. Let $U$ be the preimage in $G$ of their union. By averaging, one can retain at least
$$
                        d R^{-1/8}/(\log p)^{C_1}
$$
starts with their whole progression in $U$, since the condition at position $j$ need only use translate $j$. Fix such translates. Let $V$ be the preimage of the complement of the union of these translates multiplied by $\mathcal E$. By (4) the excluded proportion in $G$ is at most
$$
                  O_l(\tau(p-1)\log^2p)\,R^{-\theta/2+o(1)} .
$$
For $C$ sufficiently large this excludes fewer than half the candidate starts even after taking all $l$ positions into account, since each position is injective in the start. Thus at least $d/(2(\log p)^{C_1})$ starts have their whole progression in $V$. The two sets avoid every forbidden ratio.

## 3. Stacking the matrices

Apply the radial sampling theorem to these progressions. Its two list lengths have product
$$
               k_1 k_2\ll_M g^2 R^{1/8}(\log p)^{2C_1}\le R^{1/4}
$$
on increasing $C$. The excluded indices $\gcd(s,p-1)>p^{1/3}$ have proportion at most $\tau(p-1)p^{-1/3}$ by the divisor union bound. This is $o(1/(k_1k_2))$ since $R\le N$ and $\tau(p-1)=p^{o(1)}$. Consequently all sums can be chosen admissible in (1), giving a stacked matrix of rank $\gg_M p$. But by (3) its rank is at most the sum of the ranks of the $k_1 k_2$ rectangular blocks, hence
$$
                   \ll k_1 k_2 N\log p/R^{1/2}=o(p).
$$
This contradiction proves (2).
