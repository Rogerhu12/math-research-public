# R2903 — Linear disjointness of the actual real division closures and the distribution of exterior root failures at a common strong prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-linear-disjointness-of-the-actual-real-division-closures-and-the-distribution-of-exterior-root-failures-at-a-common-strong-prime.md)。以下保留全部证明正文。

# Linear disjointness of the actual real division closures and the distribution of exterior root failures at a common strong prime

Fix $h\ge1$, $r\ge h+1$. For each strong ordinary prime $q$ in the almost-all set of the [native prime-power column theorem](../notes/2026-12-12-the-actual-native-kummer-extensions-at-prime-power-indices-and-their-exact-inertia-at-the-ordinary-prime.md), take $n=q^h$ and
$$
 U_q=(Q_{q^r}Q_{q^{r-2}}/Q_{q^{r-1}}^2)^2,\qquad
 P_q(X)=C_n(X)-(U_q+U_q^{-1}),
$$
where $C_n(Z+Z^{-1})=Z^n+Z^{-n}$. Let $S_q$ be the splitting field of $P_q$ over $\mathbf Q$. The following statements concern these genuine fields for $y^2=x^3+225$.

1. Their Galois groups are the full affine groups $\operatorname{Aff}(\mathbf Z/q^h)$, acting in the indicated degree. For distinct $q$ these fields are jointly linearly disjoint. The conclusion also holds with different depths for the different $q$ whenever each retained angle has an exterior valuation prime to its own $q$.
2. At a single varying rational prime $l$, the events that $P_q$ has no root in $\mathbf Q_l$, for any finite set of distinct retained $q$, have the joint densities of independent Bernoulli variables with respective probabilities
$$
              \delta_{q,h}=\sum_{j=1}^h q^{1-2j}.                       \tag{1}
$$
This holds also relative to strong $l$, omitting a fixed finite set of $q$. On strong $l$ unramified in $S_q$ failure requires $q\mid l-1$. Among split $l\equiv1\bmod q$ it has relative probability $(q-1)\delta_{q,h}$, and imposing the strong condition gives the same conditional answer. Among all rational $l\equiv1\bmod q$ with no splitting condition it has probability $(q-1)\delta_{q,h}/2$.
3. In any window $q\le Y(l)$ with $Y(l)\longrightarrow\infty$, the number of these failures tends to infinity in prime-density probability, also relative to strong $l$. With unramified tests only, every single fixed strong $l$ has just finitely many candidates $q$, namely strong prime divisors of $l-1$.

**The actual affine splitting field.** Write $K=\mathbf Q(\sqrt{-3})$, $z^n=U_q$, $L=K(\mu_n,z)$. A prime-to-$q$ exterior valuation survives unramified base change to $K(\mu_n)$, giving degree $n$ there. The field $L$ is Galois over $\mathbf Q$, since the conjugate of $U_q$ is its inverse, and $[L:\mathbf Q]=2n\varphi(n)$. Fix a primitive $\zeta\in\mu_n$ and label the real roots by $x_j=z\zeta^j+z^{-1}\zeta^{-j}$. They are distinct by the [native real field degree calculation](../notes/2026-12-12-the-full-discriminant-of-the-native-totally-real-division-field-and-its-exact-excess-at-the-original-ordinary-prime.md). Over $K$ the automorphisms fixing $z$ and sending $\zeta$ to $\zeta^a$, and the translations $z\mapsto z\zeta^b$ fixing $\zeta$, give the full affine action $j\mapsto aj+b$. Complex conjugation fixes all $x_j$ and acts nontrivially on $K$. Hence its order-two group is the entire kernel and $S_q=L^{\langle c\rangle}$. The commutator subgroup of the affine group is the translation group: conjugating by $a=2$ and taking commutators gives all translations, and the multipliers commute. Thus the full abelian subfield of $S_q$ is
$$
                     B_q=(K(\mu_n))^{\langle c\rangle}.
$$
It is totally ramified at $q$, since $q$ splits in $K$ and $\mathbf Q_q(\mu_n)$ is totally ramified of degree $\varphi(n)=[B_q:\mathbf Q]$.

Inductively the intersection of $S_q$ with a direct compositum of earlier $S_{q'}$ is Galois. The derived group of its Galois group is a quotient both of a $q$-group and of a product of the translation groups at distinct $q'$, so is trivial. Its abelian part embeds field-theoretically into $B_q$ and into the compositum of the earlier $B_{q'}$. The latter is unramified at $q$ for $q\ne 3,q'$, while $B_q$ is totally ramified there. This proves trivial intersection. In particular exterior ramification of $S_{q'}$ at $q$ does not require any exclusions. One can start the induction with a fixed finite Galois field $J$ in place of the trivial field, discarding $q\mid|\operatorname{Gal}(J/\mathbf Q)|$ and the primes ramified in $J$. This proves the same independence after fixing any nonempty conjugacy-stable Frobenius condition on $J$, in particular splitting in the fixed ray class field for strong primes.

**Fixed points.** For an unramified $l$, the polynomial has a local root precisely when its Frobenius fixes a geometric root. Conditional on multiplier $a$, the proportion in the affine group with a fixed point is $1/\gcd(n,a-1)$ by the equation $(1-a)j=b$. For $1\le i<h$ there is proportion $q^{-i}$ of multipliers with $v_q(a-1)=i$, and for $a=1\bmod n$ the proportion is $1/\varphi(n)$. Averaging the complementary probabilities gives (1), also at $h=1$ when the first sum over $i$ is empty. On rational primes splitting in $K$ the multiplier is the usual residue of $l$ modulo $n$, giving the divisibility assertion. The independence of the fields and Chebotarev give the product law. For the conditional statement with $l$ strong the field imposing that condition may be taken to contain $K$. Although $S_q$ is disjoint from this field, an individual congruence $l\equiv1\bmod q$ is then precisely the restriction to multipliers $a\equiv1\bmod q$, of probability $1/(q-1)$. Over all $l\equiv1\bmod q$ the split and inert halves have equal density, by the disjointness of $K$ and $\mathbf Q(\mu_n)$. On the inert half the affine multiplier is $-l$, since the action on $U_q$ is inversion, and thus cannot give failure at odd $q$ when $l\equiv1\bmod q$.

**Growing windows.** The retained strong primes have divergent reciprocal sum: the full strong set is a positive-density Chebotarev class and the sampled exceptional set has summable reciprocals by the dyadic bound with $B>1$. Thus the Bernoulli count over a growing fixed finite set has mean $\sum_q\delta_{q,h}\to\infty$ and variance at most the mean. For any fixed threshold $m$ and any $\varepsilon>0$, choose a finite initial set with probability of count $\le m$ less than $\varepsilon$. For all large $l$ this finite set occurs in the given window, and its ramified primes make just finitely many exceptions. The finite-set Chebotarev law bounds the upper density of count $\le m$ by $\varepsilon$. This argument requires no interchange of Chebotarev with an infinite product.

The non-root tests here use a common exterior prime and their support is explicitly restricted by $q\mid l-1$ when $l$ is strong. The original self-reading at $l=q$ is ramified and is evaluated by the excess in the degree-$q^h$ discriminant; the exterior product law supplies no self-reading density.
