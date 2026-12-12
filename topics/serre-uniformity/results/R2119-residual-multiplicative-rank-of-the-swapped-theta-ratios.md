# Residual multiplicative rank of the selected theta ratios in the original degree-twelve field

**Theorem (proved).** Let $(E,p)$ be an actual exceptional pair as in [the matching theorem](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md), $F=K\mathbf Q(E[2])$, $[F:\mathbf Q]\le12$, $H=h(j(E))\gg p$. Suppose $\log^+|j(E)|_\infty\ge c_0 H$ for fixed $c_0>0$, in particular for all integral $j$. In any subfamily of $M\ge p^\nu$ retained profiles for fixed $\nu>0$, use the swapped ratios $R_\lambda$ with the fixed pair of free marks of [the matching theorem](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md). Then
$$
 \dim_{\mathbf F_p}\langle R_\lambda\rangle\ \text{in } F^\times/F^{\times p}
                  \ \ge M p^{-o(1)}.                                      \tag{1}
$$
In particular this dimension is at least $p^{1/2-o(1)}$ in the entire family. No assumption is made on the real signs of any of the ratios or their possible $p$th roots. The argument applies to roots that have absolute value one at the archimedean place under consideration.

It follows that either $\dim_{\mathbf F_p}\mathrm{Cl}(F)[p]\ge M p^{-o(1)}$ or there is a matching of $M p^{-o(1)}$ distinct profiles to distinct rational primes $q\nmid2p$ where the matched theta valuation difference is nonzero **modulo $p$**, using normalized discrete valuations in $F$. Every such $q$ satisfies the support restrictions of [the matching theorem](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md). More precisely the sum of the class-group dimension and twelve times the maximum size of such a matching is at least the dimension in (1) minus an absolute constant. This alternative concerns an ordinary ideal class group of absolute degree at most twelve, without adjoining $E[p]$ or any contact field.

## 1. A bounded-degree logarithmic-form bound

For fixed $d$ there is $C_d$ such that for a nonzero complex algebraic number $w$ of degree at most $d$, an integer $t\ge2$ and $w^t\ne1$,
$$
         -\log|w^t-1|\le C_d (1+h(w))\log(2t).                    \tag{2}
$$
For $|w^t-1|\ge1/2$ enlarge the constant. Otherwise take the principal logarithm of $w$ and choose an integer $k$ so $\Lambda=t\log w-2k\log(-1)$ has imaginary part in $(-\pi,\pi]$. Then $|2k|\le t+2$, $e^\Lambda=w^t$ and $\Lambda$ is the small logarithm of $w^t$, so $0<|\Lambda|\le2|w^t-1|$. The modified height of $w$ for this logarithm is $O_d(1+h(w))$, because $|\log |w||\le d h(w)$ and its argument is bounded by $\pi$. The modified height of $-1$ is constant. The Baker–Wüstholz lower bound for a nonzero form in at most two logarithms, of bounded algebraic degree and coefficient size $O(t)$, yields (2). If one logarithm vanishes or the two are dependent, one may use the nonzero-form version of the theorem, or separately treat a root of unity; their orders are bounded at bounded degree. See A. Baker and G. Wüstholz, *Logarithmic forms and group varieties*, J. reine angew. Math. 442 (1993), 19–62, and the same application in [the zero binary branch, §2](R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch.md). In particular (2) makes no assumption on the distance from $w$ to a specified individual root of unity.

## 2. Deep profiles and binary products

Let $G=\lceil(\log p)^2\rceil$. The depth $a_\lambda=(n+1+l_1)/2$ lies on the quarter-integer lattice, and the maximal multiplicity $T_p$ of one depth satisfies $T_p=p^{o(1)}$ by the congruence calculation of [the matching theorem](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md), uniformly in the subfamily. With $D=M/(20T_p)$, for large $p$ fewer than half the given profiles have $a_\lambda<D$, since their number is at most $(4D+1)T_p$. From the rest retain one per depth, then a most frequent residue of $4a_\lambda$ modulo $4G$. This gives $m\ge M/(8G T_p)$ up to an absolute harmless constant, with depths at least $D$, and adjacent gaps at least $G$. In particular both $D$ and $m$ are $\ge M p^{-o(1)}$.

Use the common complex embedding chosen in [the matching theorem](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md). Put $L=p^{-1}\log|Q|^{-1}\asymp_{c_0}H/p$. For the small logarithms $\xi_i=\log R_i$ of the retained ratios, [the depth theorem](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md) gives
$$
              \log|\xi_i|=-a_iL+O_{c_0}(L+\log p).
$$
Choose any $k\le m$ profiles. In any nonzero combination with coefficients $c_i\in\{-1,0,1\}$ the first active term dominates, because successive magnitudes decrease at least geometrically by $\exp(-GL/2)$ for large $p$. The sum is nonzero and has modulus at most $\exp(-DL/2)$, since $D\ge p^{\nu-o(1)}$. Hence for $U=\prod R_i^{c_i}$ we have
$$
            U\ne1,\qquad -\log|U-1|\ge DL/3                         \tag{3}
$$
for sufficiently large $p$. Absolute values and the geometric triangle bound apply to arbitrary complex phases.

If $U=w^p$ in $F^\times$, then $p h(w)=h(U)\le\sum_i h(R_i)\ll kH$ by [the matching theorem](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md). Apply (2) with $d=12$ and $t=p$, then (3). The result implies
$$
                D\le C_{c_0}(p/H+k)\log(2p).
$$
Choose $k=\min(m,\lfloor D/(4C_{c_0}\log(2p))\rfloor)$, which is $\ge M p^{-o(1)}$. Because $p/H\ll1$ and $D$ grows faster than any fixed power of $\log p$, this contradicts the displayed inequality. Thus the $2^k$ binary products from the selected profiles represent distinct classes modulo $F^{\times p}$. A subspace of dimension $d_0$ has $p^{d_0}$ elements, proving (1).

## 3. Finite valuations and the class group

For a finite place use its discrete ideal valuation $\operatorname{ord}_v$ with value group $\mathbf Z$. The kernel of all the finite valuation maps modulo $p$ fits into the exact sequence
$$
  0\longrightarrow \mathcal O_F^\times/\mathcal O_F^{\times p}
   \longrightarrow \ker\big(F^\times/F^{\times p}\longrightarrow
                  \bigoplus_{v\ {\rm finite}}\mathbf F_p\big)
   \longrightarrow \mathrm{Cl}(F)[p]\longrightarrow0.
$$
Map an element $u$ with $(u)=\mathfrak a^p$ to $[\mathfrak a]$. The other exactness assertions follow directly from the fractional ideal and principal ideal definitions. For large $p$, $F$ has no $p$th root of unity other than one. Its unit rank is at most eleven and there are at most 24 places over $2,p$ together. After these places are omitted, the rank over $\mathbf F_p$ of the finite valuation matrix is at least $d_0-35-\dim\mathrm{Cl}(F)[p]$. A nonsingular minor gives a matching to distinct places by a nonzero determinant term. Pass to rational primes losing a factor at most twelve. Since [the depth theorem](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md) makes the ratios units at genuine poles, this proves the assertions. Ordinary ideal-valuation and $v(q)=1$ normalizations differ by an integer at most twelve, invertible modulo $p$.

## 4. A finite mass version and the swap eigenspace

Remove the archimedean hypothesis. Suppose a set $T$ of $s$ true poles carries a fixed positive proportion of the height, so
$$
                   \sum_{q\in T}h_q\log q\ge c_0 H,\qquad h_q=-v_q(J).
$$
Then the dimension $d_0$ in (1) satisfies $d_0+s\ge M p^{-o(1)}$. The same valuation estimate of §3 holds with this actual $d_0$.

Take the $m$ ratios and depth threshold $D$ of §2, and use $k=\min(m,\lfloor cD\rfloor)$ for $c>0$ sufficiently small depending only on $c_0$. Choose one place above each $q\in T$ with the common prescribed toric label as in the matching theorem. At each selected place $v$ use $v(q)=1$. A nontrivial quotient $U$ of two distinct binary products has
$$
             v(U-1)=a_i h_q/p\ge D h_q/p
$$
by the unique smallest active depth $a_i$ and the coefficient $\pm1$ there. In particular $U\ne1$.

Within any one class of binary products modulo $p$th powers, fix a product $U_0$. For another such product $U_i$ choose $w_i\in F$ with $w_i^p=U_i/U_0$. At each chosen place $w_i$ is a unit reducing to a $p$th root of unity. There are at most $p^s$ residue lists. If two distinct products have the same list then $w=w_i/w_j$ reduces to one at every chosen place. Since $q\ne p$, the derivative of the $p$th power at one is a unit, so $v(w-1)=v(w^p-1)\ge D h_q/p$. Using the height of $1/(w-1)$ gives
$$
        \frac{D c_0 H}{12p}\le h(w-1)\le h(w)+\log 2
                    \le C k H/p+\log 2.
$$
This is impossible for sufficiently small $c$ and large $p$, as $DH/p\to\infty$. Thus $2^k\le p^{d_0+s}$, as claimed. More generally, in place of $s$ one may use the base-$p$ logarithm of the maximum number of residue lists in a single such class.

Finally, when the pure swap $\sigma$ exists, each $R_\lambda$ is inverted by $\sigma$. The sequence of §3 is equivariant and taking the negative eigenspace for $\sigma$ is exact since $p$ is odd. Consequently the class group term throughout may be replaced by $\dim_{\mathbf F_p}\mathrm{Cl}(F)[p]^{\sigma=-1}$.
