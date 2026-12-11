# R1910 — Full integral rank after grouping by the actual first logarithm and uniform column deletions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-full-integral-rank-after-grouping-by-the-actual-first-logarithm-and-uniform-column-deletions.md)。以下保留全部证明正文。

# Full integral rank after grouping by the actual first logarithm and uniform column deletions

Keep the bounded integer diagonal table $b_{EE}(u,v)$ and the two inert primes $q,r$ of [the twelve-lift calculation](../notes/2026-12-11-one-eisenstein-norm-sum-with-twelve-lifts-per-pair-and-a-positive-proportion-in-every-row.md), using any two fixed origins. Let $n>1$ be an odd divisor of $q+1$ with all prime factors sufficiently large. It need not be squarefree. Fix a surjection $i:C_q\to\mathbf Z/n$. Group the actual columns by this logarithm:
$$
      B_v(j)=\sum_{u:\,i(u)=j} b_{EE}(u,v),
           \qquad L(v)=\sum_{j\in\mathbf Z/n}j B_v(j)\bmod n .
$$
There are constants $C,c>0$ independent of $q,r,n$ for which, for all sufficiently large $q$:

* If $r>C q^3 n$, then even after deleting any fewer than $c\,r/q$ columns, the remaining $B_v$ span the whole module
$$
                 \left\{(z_j)\in(\mathbf Z/n)^n:\sum_j z_j=0\right\}.      \tag{1}
$$
* If $r>C q^3$, the $L(v)$ generate $\mathbf Z/n$ after the same number of arbitrary deletions. For every $p\mid n$ at least $c\,r/q$ of the actual $L(v)$ are nonzero modulo $p$.

These are bounds for individual second primes, with the whole first residue fiber summed. We allow other lower bounds on $C$ and smaller choices of $c$ throughout. Both conclusions apply with $r$ simultaneously restricted by $\gcd(q+1,r+1)=24n$ whenever $24n\mid q+1$ and this exact gcd is imposed. For existence take $r+1=24n a$ with $a$ a unit at those extra primes and $24na\ne1$ modulo each such prime. This is possible by the Chinese remainder theorem since $2,3\mid24n$. Dirichlet supplies arbitrarily large such primes. A family of $q$ with the required $n$ tending to infinity is supplied by the [absolute twelve construction](../notes/2026-12-11-the-integral-tensor-of-frobenius-pairs-its-full-prime-power-bound-and-an-absolute-twelve.md).

## 1. A finite-field orbit bound

Let $P=\mathbf P^1(\mathbf F_q)$ and $G=\operatorname{PGL}_2(\mathbf F_q)$. The norm-one description of the first-neighbor lines identifies $P$ with the torsor under $C_q$ used for $i$. Let $p\mid n$ and $F:P\to\mathbf F_p$ be nonconstant with sum zero. Then its $G$-translates span the full augmentation space. To see this, move a pair of different values to finite positions and work over the algebraic closure. Some nontrivial additive Fourier component on the finite line is nonzero since $p\ne q$ and $q$ is prime. Translation projection gives the corresponding character vector extended by zero at infinity. Dilations give every nontrivial character, so the span contains all differences of finite point masses. Moving infinity gives every difference, and rank descends to the ground field.

Let $\lambda:P\to\mathbf F_p$ be any nonconstant function. Consequently
$$
                          a(g)=\sum_{U\in P}\lambda(U)F(gU)
$$
is nonzero somewhere. Its left translates as functions of $g$ span dimension at most $q+1$, since translating replaces $F$ by another vector in the same permutation space. The supports of a basis chosen from these translates cover $G$, by transitivity on itself and nonvanishing somewhere. Hence
$$
               \#\{g:a(g)\ne0\}\ \ge\ |G|/(q+1).                  \tag{2}
$$
This holds for every nonconstant $\lambda$, including those chosen after the second prime is known.

If $\lambda$ factors through $i$, the function $a$ is unchanged under right multiplication by $J=\ker i\subset C_q\subset G$. For the first moment $\lambda=i\bmod p$ it is unchanged under the **whole** $J=C_q$ because adding a constant to the weight contributes zero. In both cases $J$ contains an element of nonsquare determinant: on $C_q$ the determinant square class is the norm modulo squares, surjective, and the first kernel has odd index.

## 2. A controlled cover of the fixed definite set

Let $\mathcal Y$ be the fixed double quotient in Section 3 of the twelve-lift proof. Replace the maximal compact at $q$ by the inverse image of $J$ under projective reduction, giving $\mathcal Y_J$. Its relative index is
$$
                         I=[G:J]=q(q-1)[C_q:J].
$$
With the probability measures defined by inverse stabilizer masses, projection to $\mathcal Y$ preserves measure. Over any old point one may compute conditional probabilities by uniform counting on $G/J$. Indeed the old stabilizer acts on that finite set, with the mass of each orbit proportional to its size by orbit-stabilizer. In particular the mass of any specified lift of the identity is $\gg 1/I$.

There are still just two norm characters, $1$ and $\chi_K\circ\operatorname{nrd}$. At $q$ the new compact has all unit norms because it contains scalars and a lift of nonsquare determinant. At the other places the character calculation is unchanged. Consequently the probability masses of the two parts are equal. For a subset $D$ in the negative component and the standard lift $o$ of the identity, the Jacquet–Langlands and Deligne estimate, now with the explicit evaluation norm, is
$$
           \left|(T_r 1_D)(o)-2(r+1)\mu_J(D)\right|
                           \le 2\sqrt{r\mu_J(D)/\mu_J(o)} .         \tag{3}
$$
It follows by subtracting the projection to the two characters and bounding evaluation in the weighted $L^2$ norm. The bound on the complement is independent of the level since $r\ne q$ is a good prime.

## 3. Actual columns

At each negative old point $y$ form $F_y$ by evaluating the cleared diagonal row at all its first $q$-neighbors. It sums to zero. By (2) of the twelve-lift proof and the two signs on the positive part of the fixed set, this list contains both signs for large $q$, uniformly in $y$. The integer alphabet is bounded, so reduction modulo any sufficiently large $p$ is nonconstant. The value $a(g)$ at a frame over $y$ is well defined modulo the old stabilizer and $J$. For the former, changing the representative by a stabilizer permutes the first-neighbor coordinates without changing the corresponding values of the old function. For the latter use Section 1. Thus the nonzero locus is a subset $D$ of the negative part of $\mathcal Y_J$. By (2) its mass is at least $1/(2(q+1))$.

An $r$-neighbor of $o$ carries the unchanged $q$-frame. Its $a$-value is exactly
$$
                        \sum_{u\in C_q}\lambda(u)b_{EE}(u,v)
$$
for the corresponding second label $v$, since the two local modifications commute. This uses every actual multiplicity in $T_r$. Equations (2) and (3) show that at least $c\,r/q$ of these values are nonzero whenever $r>C I q$, uniformly in $\lambda,p$. With $\lambda=i\bmod p$ this proves the second assertion, including robustness under deleting columns and generation by the gcd criterion.

For the full grouped table take an arbitrary linear functional on $\mathbf F_p^n$ nonzero on the augmentation space. Its coefficient function on the $n$ labels is nonconstant, and pulling back along $i$ gives the required $\lambda$. The same estimate with $[C_q:J]=n$ shows that no such functional kills all surviving columns. Hence they span the augmentation space modulo every $p\mid n$. Since the integral column sums are zero, Nakayama over each prime-power factor and the Chinese remainder theorem give (1).

The remaining scalar on such a pair is $\sum_v i_r(v)L(v)$ modulo $n$ for the prescribed second logarithm $i_r$. The span assertion tests arbitrary first-side functionals while retaining the second labels. It does not replace the prescribed second contraction by a choice of coefficients.
