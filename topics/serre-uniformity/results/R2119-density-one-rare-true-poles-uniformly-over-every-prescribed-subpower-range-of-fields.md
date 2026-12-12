# Density-one rare true poles uniformly over every prescribed subpower range of fields

**Theorem (proved).** Let $F(p)\ge1$ be any fixed function with $\log F(p)=o(\log p)$. There is a set $\mathcal P_F$ of relative natural density one among primes $p\equiv3\bmod4$, and for each $p\in\mathcal P_F$ a Chebotarev set $\mathcal B_p$ of primes $q\nmid6p$, such that the following hold for all sufficiently large $p$ in the set.

* The relative density of $\mathcal B_p$ in every nonempty Frobenius condition from any finite solvable Galois extension of $\mathbf Q$ is at most
$$
                         \exp(-p^{1/\sqrt{\log\log p}}).             \tag{1}
$$
* For every non-CM actual exceptional pair at that $p$, with Cartan field $K$ of absolute discriminant $D\le F(p)$ ramified at two and with the dyadic matching of row 3 of [the odd quartic cancellation theorem](R2119-nearly-quadratic-conductor-barriers-and-cancellation-of-all-odd-quartic-contacts.md), there is a $q\in\mathcal B_p$ with $v_q(J)<0$ odd. There is no integrality assumption and no exception for $q\equiv\pm1\bmod p$.
* For any nonintegral actual pair with $D\le F(p)$ satisfying the more general quadratic character hypotheses of [the uniform physical rank theorem](R2119-a-uniform-physical-rank-bound-at-true-poles-for-moving-fields-and-every-large-principal-order.md), the product of the conductor primes in $\mathcal B_p$ exceeds $F(p)$.

For any fixed $\delta>0$ one can instead use $F(p)=p^{c_\delta}$ and replace the exponent $1/\sqrt{\log\log p}$ in (1) by $c_\delta$, for some constant $c_\delta>0$, outside a set of upper relative density at most $\delta$. These assertions are necessary conditions on the actual primes dividing an individual conductor. They do not assert that a curve cannot have such prime factors.

## 1. A large prime factor in a two-sided unit

Use $\ell=2$ in the uniform physical rank theorem, and let $C$ be its absolute exponent. Write
$$
  Z(p)=2^{\omega(p-1)+\omega(p+1)}\tau(p+1),\qquad
  u(p)=(\log\log p)^{-1/2}.
$$
The divisor bound gives $Z(p)=p^{o(1)}$. On a dyadic range $X<p\le2X$ choose $\rho_X\to0$ at least $1/\sqrt{\log\log X}$, large enough that for every such $p$
$$
             (6 F(p)^2)^C Z(p)\le X^{\rho_X},\qquad
                         p^{u(p)}\le X^{3\rho_X/2}.
$$
Here we may take disjoint dyadic intervals $X=2^j$.

For all but $o(X/\log X)$ primes $p\equiv3\bmod4$ of this interval, [the period theorem, §§3–4](R2119-a-five-term-identity-and-the-period-of-the-paired-binary-sums.md) gives a character $\chi$ with
$$
           \chi(2)\ne1,\qquad b(\chi)b(\chi^{-1})\ne0,\qquad
                     r\mid\operatorname{ord}\chi
$$
for some prime $r>X^{8\rho_X}$. To see the prime factor assertion directly, the part of $p-1$ supported on primes $\le X^{8\rho_X}$ has logarithm summing to $O(\rho_X X)+o(X)$ by the same Brun–Titchmarsh calculation (the larger-prime-power error there is uniform for $8\rho_X<1/8$). Outside the indicated exceptions it is $<X^{1/5}$ in size. Once the autocorrelation is nonzero this cannot contain the entire lcm, by the first inequality of (1) there.

Additionally discard those $p$ with any $r>X^{8\rho_X}$ dividing $p-1$ and dividing some $2^j\pm1$ with $1\le j\le X^{3\rho_X}$. The logarithm of the product of $2^{2j}-1$ up to this cutoff is $O(X^{6\rho_X})$. Each potential $r$ accounts for $O(X^{1-8\rho_X})$ values of $p$. This costs $O(X^{1-2\rho_X})=o(X/\log X)$. Summing dyadically proves the required density.

## 2. A set independent of the curve and its field

Lift $\chi$ as $\bar\alpha^2$ with $\alpha$ of odd order $m=\operatorname{ord}\chi$ at a chosen place above two. In this principal type all but one complex line of the binary sign model are residually irreducible by [the one-line theorem](R2119-one-reducible-line-from-two-binary-sums-in-the-dyadic-sign-module.md). For every such irreducible line the simple projective field size is $2^j$ with $m\mid2^j\pm1$ by [the dihedral exclusion](R2119-excluding-every-dihedral-residue-in-characteristic-two-by-the-tame-cubic-good-reduction-field.md). Thus $j>X^{3\rho_X}$.

Use for $\mathcal B_p$ the union, on these irreducible lines, of the Frobenius conditions
$$
                  \bar a_q=z+z^{-1},\qquad z^{p+1}=1 .
$$
This includes zero. We can fix a single successful $\chi$ and place for each $p$ before considering any curve. The projective matrix count and simple-group argument of §3 of the dihedral exclusion give a relative proportion $\ll p/2^j$ per line after any solvable conditioning. There are $O(p)$ lines by the principal model dimension. Chebotarev gives (1) since $X^{3\rho_X}$ dominates $p^{u(p)}+\log p$.

In the nonintegral setting, suppose the product in the last assertion were at most $F(p)$. Let $Q$ be the product of those primes and also three if three occurs. The conductor away from $2p$ is squarefree by quadratic tameness, so $Q$ is an exact divisor. Then $2DQ\le 6F(p)^2$ and $m\ge r>X^{8\rho_X}$. The uniform physical theorem gives at least $p/(2DQ)^C>1$ failing lines outside $Q$. At least one is irreducible, and its failing prime would belong to $\mathcal B_p$ and divide $Q$. This contradiction proves the product assertion.

For row 3 the character of rotation order $(p+1)/(3,p+1)$ meets the quadratic hypotheses and the conductor support outside $6p$ consists exactly of odd-depth true poles. If $J$ were integral, the bound $D^3\ge p^{2-o(1)}$ there would contradict $D\le F(p)$. Thus the nonintegral conclusion applies.

## 3. Fixed loss

For upper relative density loss at most $\delta$, take a sufficiently small fixed $\rho>0$ in place of $\rho_X$. The small-prime-part loss in §1 is at most $O(\rho)$ with an absolute constant, and the other losses tend to zero. Choose $0<c_\delta<\min(\rho/(4C+4),1/3)$. Then the inequalities of §1 hold for $F(p)=p^{c_\delta}$ with $u(p)$ replaced by $c_\delta$, and $p/(2DQ)^C>1$ still holds. The integral contradiction persists since $3c_\delta<2$. This proves the final variant.
