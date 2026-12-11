# R1888 — The fixed unit obstruction at one short reflection prime and simultaneous ray characters at several such primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-fixed-unit-obstruction-at-one-short-reflection-prime-and-simultaneous-ray-characters-at-several-such-primes.md)。以下保留全部证明正文。

# The fixed unit obstruction at one short reflection prime and simultaneous ray characters at several such primes

Let $K=\mathbf Q(\sqrt{-3})$, $A=K(\sqrt[3]{10})$, $c$ a fixed complex conjugation, and $\sigma$ a generator of $\operatorname{Gal}(A/K)$. Write $F=A^{\langle c\rangle}=\mathbf Q(\sqrt[3]{10})$ in the chosen complex embedding. At a rational prime $q\nmid30$ inert in $K$ there is one place $w_c(q)$ of $A$ with decomposition group $\langle c\rangle$. All three places over $q$ have residue field $\mathbf F_{q^2}$ and are permuted transitively. We consider the one-place tame character used in [the reflection-prime computation](../notes/2026-12-11-reflection-primes-a-rational-descent-of-the-two-robert-cups-and-a-single-ideal-in-a-division-point-field.md), and its extension to several auxiliary rational primes. No simultaneous primality conjecture is used.

## One fixed algebraic unit bounds the covered modulus

Fix a nontorsion unit $\varepsilon$ of the real cubic $F$ and put
$$
                    \alpha=\frac{\sigma\varepsilon}{\sigma^{-1}\varepsilon}.
$$
Since $c\sigma c=\sigma^{-1}$, one has $c\alpha=\alpha^{-1}$. If $\alpha^j=1$ with $j>0$, then $\sigma\varepsilon^j$ would lie in $F\cap\sigma F=\mathbf Q$. Its being a rational unit contradicts the choice of $\varepsilon$. Thus $\alpha$ is a fixed nontorsion algebraic unit.

Suppose $p^a\mid q+1$ is an odd prime power prime to the fixed old data. If a global additive $\mathbf Z/p^a$ character of $A$ is ramified at just one place over $q$, with inertia image of full order $p^a$ and no other ramification, every ordinary unit of $A$ reduces to a $p^a$th power at that place. This follows by the ray exact sequence: local units receive no contribution elsewhere, and the kernel of a surjection from the cyclic residue group onto order $p^a$ is its subgroup of $p^a$th powers. The same condition holds at every conjugate place over $q$, as conjugation permutes the global units. In particular at $w_c(q)$ one has
$$
       \alpha\bmod w_c(q)\in T_q^{\,p^a},\qquad
                      T_q=\ker(\mathbf F_{q^2}^\times\to\mathbf F_q^\times).
$$
Indeed $\alpha$ is in $T_q$ by anti-invariance, and $p$ is prime to $q-1$, so membership in $p^a$th powers is the same in the full group and in its norm-one subgroup on this element.

Let $m$ be the product of the prime powers so covered at this $q$. Different places and different ray characters are allowed for different factors. Cyclicity and the Chinese remainder theorem give the single bounded-order condition
$$
            \operatorname{ord}_{w_c(q)}(\alpha)\mid \frac{q+1}{m},
       \qquad q^2\ \bigm|\ 
           \left|N_{A/\mathbf Q}\left(\alpha^{(q+1)/m}-1\right)\right|.       \tag{1}
$$
The norm is nonzero and $q^2$ is the norm of the specified place. Thus for $q=dn-1$ and $m=n$, every such $q$ divides the fixed integer $N(\alpha^d-1)$, also when the primes dividing $n$ and their chosen markings vary. The union over any fixed finite set of $d$ is finite. If the actual covered part is only $m\mid n$, the exponent in (1) is $dn/m$. In particular first-layer tests alone cover at most the squarefree part. A finite set of exceptional study primes with bounded valuations can be absorbed into a bounded factor of $d$; arbitrary exceptional valuations cannot.

More quantitatively, with $h$ the absolute logarithmic height, the nonzero norm has upper bound $2^6\exp(6h(\alpha)(q+1)/m)$ by the product over the six embeddings. Consequently $(q+1)/m\ge(2\log q-6\log2)/(6h(\alpha))$. If $q_i=d_i n-1$ are distinct and the same $m\mid n$ is covered at each one, put $D=\mathrm{lcm}_i d_i$. Then $\prod_i q_i^2$ divides $|N(\alpha^{Dn/m}-1)|$. These bounds precede the definition of the individual native cup tests. Failure of (1) for a chosen covered modulus prevents the one-place ray character from existing; it gives no vanishing or nonvanishing assertion for a cup at the missing prime power.

## Several auxiliary rational primes and exactly four anti-invariant unit rows

Fix one sufficiently large inert study $p$ and $b=p^a\mid n$. Take any distinct inert primes $q_i=d_i n-1$ outside $S_0$, and keep just the place $w_i=w_c(q_i)$ above each. Now a character may ramify at several of the $w_i$ together. Normalize a tame generator at each and identify the order-$b$ quotient of its residue units with $R=\mathbf Z/b$. Since $q_i\equiv-1\bmod b$, the residue quotient is anti-invariant under $c$. This definition only requires $b\mid q_i+1$.

For $S_0$ consisting of $2,3,5,11,p$ and the infinite places, the anti-invariant part of the $S_A$-units modulo $b$, apart from fixed prime-to-$p$ torsion, is free of rank four over $R$. The ordinary units have rank two over $\mathbf Z$ and the fixed cubic has unit rank one, giving anti-rank one. In the prime divisors at $S_A$, only a pair interchanged by $c$ contributes one further anti-rank. There is one place of $A$ over each of $2,5$: both are inert in $K$ and the valuation of $10$ is prime to three. At $3$ the number $10\in1+9\mathbf Z_3$ is a cube by the $3$-adic logarithm, so there are three places in $A$ above the unique place of $K$, one fixed and one pair interchanged. At $11$ and at $p$ the rational Frobenius is a reflection and the same orbit count holds. The valuation lattice of the $S_A$-units has finite index dividing a power of $h_A$ in the permissible divisor lattice. After excluding its prime divisors this gives the stated integral rank. The three rows coming from ordinary units and the old primes can be fixed in advance; the remaining principalizer row involves the study prime. With a larger old set one adds one row per extra exchanged pair.

Let $D_p$ denote the resulting four-by-$t$ matrix. Its $(j,i)$ entry is the discrete residue of the $j$th anti-invariant $S_A$-unit in the order-$b$ quotient at $w_i$. An inertia array $(t_i)\in R^t$ comes from an additive character of $A$, unramified outside these $w_i$, locally zero on $S_A$, if and only if
$$
                                  D_p(t_i)_i=0 .                          \tag{2}
$$
The ordinary unit row is required by the ray exact sequence. Conversely, any row killing all ordinary units gives a character because the remaining ideal class group has order prime to $p$. The extra principalizer rows set its unramified Frobenius at the old and study primes to zero: evaluate generators of the principal ideals $w^{h_A}$ and divide by the unit $h_A$ in $R$. Equivalently one may use $S_A$-class field theory directly. All plus-unit rows vanish identically by the opposite $c$ signs. There is no further additive character with these inertia readings unramified everywhere, so the character obtained is unique and is $c$-odd.

For $t\ge5$ the kernel of (2) contains a primitive vector, by Smith reduction over $R$, and more precisely contains a free summand of rank at least $t-4$. Some coordinate is a unit; all coordinates need not be units. For a product $m\mid n$ of mutually coprime eligible prime powers one may choose independently in these kernels and combine by the Chinese remainder theorem. This produces a genuine character of order $m$, allowing the nonzero inertia coordinate to depend on the factor. Its $p$-part is locally zero at that same $p$. Requiring the **entire** character to split at every prime dividing $m$ would impose additional rows. No uniform bound of the shape (1) follows from the multisite construction.

## Using the actual two native columns without assuming equal readings

Use the $c$-invariant normalized Robert columns $z_+^+,z_-^+$ of the reflection-prime construction. Fix compatible markings with the square of each auxiliary Frobenius acting trivially on $T_b$ and its rational Frobenius acting as $c$ on $T_b$ and $A$. In fact for inert $q_i$ of good reduction the square acts as $[-q_i]$, hence trivially on $T_b$. A compatible reflection marking on $T_b$ exists by Hilbert 90 for the unramified quadratic coefficient ring modulo $b$: a semilinear involution on its free line is conjugate to the chosen $c$. It can be combined with the selected marking on $A$ since $A$ is disjoint from the inert $p$-division field over $K$. Write
$$
       s_{+,i}=z_+^+(\operatorname{Fr}_{w_i}),\qquad
       s_{-,i}=z_-^+(\operatorname{Fr}_{w_i})
$$
as scalars in $R$ relative to the same real basis. Reality follows from the square Frobenius as in the reflection formula. We make no assumption that the two readings agree.

Take $v=(v_i)$ in the common kernel of the two matrices
$$
                 D_p\,\mathrm{diag}(s_{-,i}),\qquad
                 D_p\,\mathrm{diag}(s_{+,i}).                           \tag{3}
$$
By (2) there are actual anti-invariant ray characters $\eta_+,\eta_-$ with the respective inertia arrays $(s_{-,i}v_i)$ and $(s_{+,i}v_i)$. Form the two transfers of $z_+^+\cup\eta_+$ and $z_-^+\cup\eta_-$, inserting the opposite cubic projector on each $\eta$ if desired. At the $i$th prime they have the same finite–tame invariant
$$
                                 s_{+,i}s_{-,i}v_i.
$$
The old and study localizations vanish. Thus their difference is globally defined in the locally zero part of $H^2(G_{K,S_0\cup\{q_i\}},T_b)$ and descends after multiplication by $\delta$ to the rational coefficient. This calculation works prime power by prime power with the actual Frobenius readings. If both readings are units at at least nine positions, one may restrict (3) to these positions. At most eight equations then leave a primitive kernel vector and at least one primitive common local contribution. Without this explicit unit hypothesis the equations still hold, but the two characters or their local evaluations may vanish. Neither the primality of the $q_i$ nor their affine relation to $n$ evaluates the Robert readings by itself.

Finally, imposing the vanishing of the two local contributions in a difference supplies no bound on the fixed usual primary group. Adding several auxiliary primes also imposes several restrictions on its strict dual. To use (1) as a contradiction to infinitude of bad study primes would require proving that bad usual primary groups force the one-place ray characters for a sufficiently large part of $n$, with bounded remaining cofactor. Such an implication is not supplied by the several-place linear equations.