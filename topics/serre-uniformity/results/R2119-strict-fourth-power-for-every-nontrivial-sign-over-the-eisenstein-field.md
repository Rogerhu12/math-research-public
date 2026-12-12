# A strict fourth-power bound for every nontrivial rotation character on the Eisenstein field

Let $E/\mathbf Q$ be non-CM, $J=j(E)$ a noncube, and $M=\mathbf Q(\sqrt{-3})$. Choose any attained nonsplit normalizer levels at distinct primes $p>37$ with actual quotient fields $K$. Write $P_K$ for the product at each field, $P=\prod P_K$, and $T,V$ for the radicals of [the real product comparison](R2119-real-product-character-of-two-moving-noneisenstein-rotation-fields.md). Let $G$ be the Galois group of the compositum of the fields $K$ over $\mathbf Q$. Its sign characters are denoted by $\chi_K$.

Take **any** character $\lambda\in\widehat G$ whose restriction to $G_M$ is nontrivial. Equivalently, as a rational character it is neither $1$ nor $\chi_M$. Put
$$
             D_\lambda=\operatorname{cond}(\lambda),\qquad
             W_\lambda=\min_{\substack{g\in G,\ \lambda(g)=-1\\
                              g|_{M\cap L}=1}}
                    \prod_{\chi_K(g)=-1}P_K ,
$$
where $L$ denotes the compositum defining $G$. In particular the condition at $M$ has no effect if $M$ is not in $L$. The minimum is over a nonempty set. We may take a minimum over a larger set by ignoring the condition at $M$ if desired.

**Theorem (proved).** There is an absolute $b>0$ such that simultaneously
$$
                        D_\lambda T\gg W_\lambda^{4+b}.             \tag{1}
$$
The implied constant is absolute and may be ineffective. There is no bound on the number of selected fields or restriction on denominators. In particular for every $K\ne M$ one has $D_K T\gg P_K^{4+b}$. The bound also improves the exponent four in the real product comparison for any two distinct fields, with $W_\lambda$ at least their smaller product.

## 1. Removing all poles before choosing a sign lift

Use [positive reciprocal mass of simultaneous primes](R2119-positive-reciprocal-mass-of-simultaneous-primes-in-a-strictly-shorter-interior-interval.md) with the cubic Kummer character $\gamma$ of $M(\sqrt[3]J)/M$ and the norm pullback of $\lambda$. Both are nontrivial. Their rational conductor supports outside six are bounded by $T$ and $D_\lambda$, respectively. The cubic character is the true ternary partition character by [the original cubic partition comparison](R2119-the-original-cubic-partition-character-and-the-fourth-power-of-every-noneisenstein-same-field-level.md). Choose $X=C D_\lambda T$ with an absolute $C$ large enough to cover the conductor product, the additive constant and the absolute threshold of the positive mass theorem. With a fixed $0<\eta<1/10$ this gives reciprocal mass at least $\eta$ of rational primes $q>3$ split in $M$ with
$$
     X^\eta<q<X^{1/2-\eta},\qquad
               \gamma(\mathfrak q)\ne1,\qquad\lambda(q)=-1 ,
$$
unramified for the indicated characters. Common factors of the two conductors are allowed.

If $X> P^5$ then (1) already holds for $0<b<1$. Otherwise every true pole prime satisfies $q\equiv\pm1$ modulo each attained prime power, hence $P\mid q^2-1$. There are at most $2^{\omega(P)}$ residue classes and the first possible prime is $\ge\sqrt P$. Their reciprocal mass up to $X$ is therefore
$$
                   \ll 2^{\omega(P)}(P^{-1/2}+P^{-1}\log(2X))=o(1).
$$
For sufficiently large $P$ there remains a prime with potentially good reduction. Bounded $P$ is harmless.

## 2. The simultaneous divisibility

Take one degree-one good-model Frobenius lift at this prime, with its actual signs $g$ on $L$, as in the real product comparison. It has $\lambda(g)=-1$ and $g|_{M\cap L}=1$ even if some individual fields ramify. Its projective action on the four three-lines is even and has nontrivial image on their partitions, so is a three-cycle. Its true integral trace $a$ is nonzero modulo three, since a trace-zero invertible matrix would have scalar square. In particular $q$ cannot be any selected coefficient: the own-prime good fibre would be supersingular over the prime residue field and have trace zero. At every field with negative sign its full level has outer-Cartan trace zero. Hence
$$
           W_\lambda\le\prod_{\chi_K(g)=-1}P_K
                        \le |a|\le2\sqrt q<2X^{1/4-\eta/2}.
$$
This proves (1) for any fixed $0<b<\min(1,4/(1-2\eta)-4)$.

## 3. Combining a space of characters

For any subspace $U\subseteq\widehat G$ of dimension $r\ge1$ not containing $\chi_M$, one obtains
$$
    \left(\prod_{1\ne\lambda\in U} W_\lambda\right)^{(4+b)/(2^r-1)}
                    \ll T V^{\,2^{r-1}/(2^r-1)}
$$
with an absolute constant independent even of $r$. At each odd prime outside six the restriction to inertia has dimension at most one in the quadratic character group. It is zero outside $V$ by [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). Thus at most half of $U$ pays one conductor factor there. At two and three the conductor factors per character are absolutely bounded. Multiply (1) and take the indicated root.
