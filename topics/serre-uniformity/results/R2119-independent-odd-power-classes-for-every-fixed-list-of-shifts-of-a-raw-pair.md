# Independent power classes of every fixed list of shifted raw pair quotients

Use [the equivariant sixteenth roots](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md) on the unmodified good profiles. Put $r=R_i/R_j=X^{16}$ for **any one ordered pair** of distinct labels, $L=K\mathbf Q(E[2],\mu_3)$.

**Theorem (proved).** Fix a number field $M$, an odd prime $l$, and any finite list $\mathcal A$ of distinct nonzero elements of $M$. For all sufficiently large exceptional primes $p$ depending only on these fixed choices, throughout the retained profiles the elements
$$
                         r-a,\qquad a\in\mathcal A
$$
are independent in $(LM)^\times/(LM)^{\times l}$ even modulo the image of any **fixed finitely generated** subgroup of $M^\times$. The threshold may depend on that subgroup. No uniformity in the subgroup is claimed.

## 1. A low-degree lemma

Let $M$ be a number field, $l$ a prime, $C/M$ a smooth projective geometrically integral curve with a degree-$l$ map $x$ to a line, and
$$
                          g(C)>(l-1)(2d-1).
$$
There are only finitely many closed points of degree at most $d$ over $M$ whose geometric conjugates have distinct $x$-coordinates. Indeed we may ignore all ramified fibres. For a degree $e\le d$ take the divisor $D$ of the conjugates. A nonconstant function of degree at most $2e$ must factor through $x$: otherwise the two functions generate the full geometric function field by primeness, giving a birational model on the product of two lines of arithmetic genus at most $(l-1)(2e-1)$. Thus $|2D|$ is a singleton since the poles would contain a full fibre. The classes $[D]$ are distinct for distinct divisors. By the Faltings argument of [the fixed genus-fifteen obstruction, §2](R2119-a-fixed-genus-fifteen-obstruction-to-cubic-radicals-over-the-actual-label-fields.md), infinitely many would put some $[D]$ on a positive-dimensional abelian translate in $W_e$. Adding representatives of $[D]+b$ and $[D]-b$ along that translate makes $|2D|$ move, a contradiction.

## 2. Two or more nonzero shifts

Enlarge $M$ by the fixed constants and their $l$th roots if needed, and by $\mu_3$. The orbit of $X$ is contained in the six ordered pair values, and contains at least three elements over $\mathbf Q$ by the cubic coordinate theorem. Those six values are distinct: the three unordered pairs have distinct $X+1/X$, and $X=\pm1$ is impossible. The action on ordered pairs is through binary permutations followed by reversal at negative sign. Its stabilizer in $\operatorname{Gal}(K\mathbf Q(E[2])/\mathbf Q)$ has order at most two since for each sign the permutation is determined. Hence
$$
         [M(X):M]\le6,\qquad [LM:M(X)]\le2.
$$
In particular by the norm, any relation modulo $l$th powers in $LM$ for these values already holds in $M(X)$.

For fixed exponents $0\le e_a<l$ with at least two nonzero, take the fixed cover
$$
                      Y^l=\prod_{a\in\mathcal A}(x^{16}-a)^{e_a}.
$$
Over the algebraic closure at least $32$ distinct finite points have valuation prime to $l$, since all nonzero shifts have disjoint simple roots. Thus this is a geometrically irreducible cover and the genus of the smooth model is at least $15(l-1)$ by Riemann–Hurwitz. A relation gives a point over $M(X)$ with $x=X$ and hence with distinct images for its conjugates. Section 1 with $d=6$ applies, contrary to the uniform height growth of $X$ as $p$ grows.

## 3. The last possible shift

If exactly one exponent is nonzero, the relation says $X^{16}-a$ is itself an $l$th power in $M(X)$. With only $16$ finite branch points the genus bound is $7(l-1)$, enough if $[M(X):M]\le3$. In all other cases the degree is six: the possible orbit sizes divide the order of a subgroup of $S_3\times C_2$ acting on ordered pairs, and more directly the stabilizer of the unordered pair cuts out a field of degree at most three, followed by at most a quadratic extension. The unordered label degree over $M$ can also be two if $M$ was not normal; we may and do take $M$ Galois before this argument, so its image on the three labels is normal in the transitive binary group and has orbit sizes one or three.

Thus $X^{-1}$ occurs among the conjugates over $M$ in the remaining case. Conjugating the relation inside $LM$, we find that $r^{-1}-a$ is also an $l$th power. If $a\ne a^{-1}$, multiplying the two relations gives an $l$th power value of
$$
                        (x^{16}-a)(x^{-16}-a)
$$
at $X$. This descends to $M(X)$ and has $32$ distinct simple zeros, so exactly the argument of §2 excludes it. For $a=\pm1$ dividing the two relations shows that $r$ is itself an $l$th power (the extra sign is an $l$th power). As $(16,l)=1$ we have $X=s^l$ in $M(X)$ by Bézout. Now use the curve $Y^l=s^{16l}-a$, with at least $16l$ branch points. The point obtained has distinct conjugate images on the $s$-line since $M(s)=M(X)$. Its height is unbounded and §1 applies again.

The finitely many exponent vectors can be excluded simultaneously. This proves the assertion, with no effectivity in $p$. The exclusion requires a fixed list; it does not itself bound the number of independent power classes available in the changing field.
