# A positive proportion of the original power classes for every denominator

Use the notation of [the local calculation](R2119-one-digit-for-every-irregular-eisenstein-test-on-the-original-color-products.md), including $s=(p-1)/2$, $F=\mathbf Q(\zeta_p)^+$ and $a$ generating $\mathbf F_p^\times$. The curve is an actual non-CM curve over $\mathbf Q$ at a sufficiently large nonsplit-normalizer prime $p$. Its invariant $J$ can have **any denominator**.

Let $\mathcal T$ consist of even $2\le r\le p-3$ such that $p\nmid B_r$ and
$$
        r>s+1\qquad\text{or}\qquad
        (r<s\ \text{and}\ p\mid B_{p+1-2r}).
$$
There is no hypothesis on the class number of $F$. Write $m=|\mathcal T|$. Then
$$
 \boxed{\displaystyle m\ \ge\ \frac p{16}
       +\frac{\log 6}{8}\frac p{\log p}-O(1).}                         \tag{1}
$$
In additive notation in $F^\times/F^{\times p}$, for every $r\in\mathcal T$ we have
$$
 \boxed{\displaystyle
 e_r[V_1]=\frac{24d'_r}{a^r-1}\,e_r[C_a],\qquad
 e_r[R_0]=d'_r e_r[C_a],\qquad
 e_r[X]=\frac{d'_r-1}{a^r-1}e_r[C_a],}                                 \tag{2}
$$
where
$$
              d'_r=-\frac{r!}{(r-1)B_r}\,P_r(u)\Gamma^r .
$$
Here $P_r$ is (1) of the local calculation in the chosen frame. In particular these projections of the actual $S$-unit are all **global ordinary unit classes**. One may use every regular index when $J$ is integral.

After allowing a common translation of the colors, all simultaneous vectors $(d'_r)_{r\in\mathcal T}$ belong to a list of at most $p(p+2)$ vectors depending only on $p$ and the fixed choices in the local calculation. The list is independent of the pole primes, their number and their valuations.

## 1. Local detection in the presence of arbitrary pole ideals

Write $L=\mathbf Q(\zeta_p)$, $\Delta=\operatorname{Gal}(L/\mathbf Q)$ and $\omega$ for the Teichmüller character. We give details of the direction of the Herbrand argument needed here.

Suppose $2\le r\le p-3$ is even, $p\nmid B_r$, and $\beta\in e_r(F^\times/F^{\times p})$ has divisor zero modulo $p$ and trivial class at the place above $p$. Then $\beta=0$. Indeed passage to $L$ is injective by the norm. Otherwise the Kummer extension $M/L$ of $\beta$ has degree $p$, is split at $p$ and unramified elsewhere (locally away from $p$ one extracts the root of a unit). The extension $M/\mathbf Q$ is Galois and $\Delta$ acts on $G=\operatorname{Gal}(M/L)$ by $\omega^{1-r}$ modulo $p$ by the Kummer pairing. Artin reciprocity gives an equivariant surjection from the ordinary ideal class group to $G$.

Choose a prime $\mathfrak l$ over a rational prime $\ell$ completely split in $L$ whose Frobenius in $G$ is nontrivial. Such a prime exists by Chebotarev applied to a nonidentity element of $G$ inside $\operatorname{Gal}(M/\mathbf Q)$. Write $\chi:\mathbf F_\ell^\times\to\mu_p$ for the character reducing at $\mathfrak l$ to $x\mapsto x^{(\ell-1)/p}$ and put
$$
           \tau=\sum_{x=1}^{\ell-1}\chi(x)^{-1}\zeta_\ell^x.
$$
Then $\tau^p\in L$ by changing variables, and
$$
           (\tau^p)=\prod_{b=1}^{p-1}(\sigma_b^{-1}\mathfrak l)^b,
                    \qquad \sigma_b(\zeta_p)=\zeta_p^b .                \tag{3}
$$
In fact the absolute norm is supported at $\ell$ by $\tau\bar\tau=\ell$, which follows by summing over the ratio of two nonzero field elements. At $\mathfrak l$ in $L(\zeta_\ell)$ expand $\sigma_b\tau$ in $\zeta_\ell-1$, extending $\sigma_b$ to fix $\zeta_\ell$. The coefficient at degree $j$ reduces to
$\sum_{x\ne0}x^{-b(\ell-1)/p}\binom{x}{j}$.
Up to degree $b(\ell-1)/p$ these sums vanish except at the last degree, by the leading monomial and power sums. Each vanishing coefficient is already divisible by $\ell$ in the base completion, of valuation $\ell-1$ in the new parameter. This proves (3).

Consequently $\sum b\sigma_b^{-1}$ kills the nonzero Frobenius class. On $G$ its multiplier is $\sum b\,\omega(b)^{r-1}$ modulo $p$, which alone would give no information. To divide the multiplier by $p$ use the following **integral** principal ideal. For $c$ a positive integer prime to $p$ the element
$$
                   \tau^c/\sigma_c\tau
$$
is fixed by $\operatorname{Gal}(L(\zeta_\ell)/L)$, because both numerator and denominator transform by the same character. Its divisor at the primes in (3) has exponents $\lfloor cb/p\rfloor$, by the same computation. Its multiplier on $G$ reduces from
$$
     \sum_{b=1}^{p-1}\lfloor cb/p\rfloor\,\omega(b)^{r-1}
       = (c-\omega(c)^{1-r})\,\frac1p
                        \sum_{b=1}^{p-1}b\,\omega(b)^{r-1}.
$$
For $w=\omega(b)$ one has $bw^{r-1}\equiv w^r+(b^r-w^r)/r\bmod p^2$. The $w^r$ sum vanishes and $\sum b^r\equiv pB_r\bmod p^2$ by the ordinary power-sum identity. Thus the last factor reduces to $B_r/r$. Taking $c=a$ gives a nonzero multiplier, a contradiction. This proves detection.

For the application to $V_1$ the divisor condition on $e_r$ follows from the exact pole-row test (8) of the local calculation. The same is true at integral $J$ for every nontrivial even index. The local computation of (9) there gives the local equality in (2) for $V_1$ by the same ratio of logarithms, since its nontrivial projection has valuation zero at $p$ and the circular unit has nonzero local class on $e_r$. That ratio uses no integrality outside $p$. Subtract the right side of (2) and apply detection. The other equalities follow from $R_0^{24}=\sigma_a V_1/V_1$ and $R_0/C_a=\sigma_a X/X$ of [signed descent](R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product.md).

## 2. Counting simultaneous tests

Let $I$ be the number of irregular even indices in $[2,p-3]$. For each odd character $\chi$ of $\mathbf F_p^\times$ put $b_\chi=p^{-1}\sum_{j=1}^{p-1}j\chi(j)$. These are nonzero by the classical Dirichlet nonvanishing theorem and functional equation ($L(0,\chi)=-b_\chi$). Their product is rational by conjugation and has no denominators away from $p$. Viewed $p$-adically, the factor with $\chi=\omega^{-1}$ has valuation $-1$ and the others, with $\chi=\omega^{r-1}$, reduce to $B_r/r$ as just proved. Thus the absolute product is at least $p^{I-1}$. Odd character orthogonality gives
$$
  \frac1s\sum_{\chi\ {\rm odd}} |b_\chi|^2
        = \frac1{p^2}\sum_{j=1}^{p-1}(j^2-j(p-j))
        =\frac{(p-1)(p-2)}{6p}.
$$
By the arithmetic-geometric mean inequality,
$$
        I\le 1+\frac{s}{2}\log_p\!\left(\frac{(p-1)(p-2)}{6p}\right).
                                                                         \tag{4}
$$

Let $U$ be all even indices $r>s+1$ up to $p-3$, and $H$ the subset of $U$ with $r\equiv p+1\bmod4$. Write $I_U$ and $I_L$ for the counts of irregular indices in $U$ and below $s$, respectively. Certainly $m\ge |U|-I_U$. In addition, for each irregular $n\in H$ the index $r=(p+1-n)/2$ is even, below $s$, and passes the pole-row test. These indices are distinct, and only $I_L$ of them at most can be lost through irregularity. Counting also the regular elements of $H$ in the upper range gives $m\ge |H|-I_L$. Adding,
$$
              2m\ge |U|+|H|-I \ge 3p/8-I-O(1).
$$
Now (4) proves (1). In particular using only the high indices and the unrestricted bound on $I$ would lose the linear main term in (1).

## 3. Size of the list of global classes

Fix the local embedding, $t_0$, and the cyclotomic logarithmic parameter of the local calculation. As there, the norm map permits the choice of color one so that $\Gamma$ is fixed up to sign, by taking its defining torsion label of norm one. All exponents $r$ are even. The remaining colors follow by the same translation. Changes of scale of the good model are made **before** this choice.

For each of the at most $p-2$ reduced invariants different from $0,1728$ use the one rational reference frame of §4 of the local calculation. There are at most $p$ choices for $u$. At $0$ the supersingular case has $p\equiv2\bmod3$, and there are two sixth-power classes of units in $\mathbf F_p^\times$. At $1728$ the supersingular case has $p\equiv3\bmod4$, and there are two fourth-power classes. Use one rational reference lift per class, taking the nonunit short coefficient zero and including the representative one for the unit coefficient. In rational good models the unit coefficient can be put exactly in that frame by Hensel lifting over $\mathbf Q_p$. The other coefficient divided by $p$ gives at most $p$ choices on reduction. In the remaining ramified cases of §1 of the local calculation the unit is normalized to one, the other coefficient has valuation at least one, and its valuation is nonintegral by the displayed scalings there (or it vanishes). It therefore gives $u=0$ in that frame. The total count is at most $(p-2)p+4p$, as claimed.

This confines the classes for a single original point even with unboundedly many poles. It leaves the possibility that one of these simultaneous vectors actually occurs.
