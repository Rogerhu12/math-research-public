# R1824 — The entire finite flat division algebra and the exact two-variable order without a character projection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-entire-finite-flat-division-algebra-and-the-exact-two-variable-order-without-a-character-projection.md)。以下保留全部证明正文。

# The entire finite flat division algebra and the exact two-variable order without a character projection

Let $E=E_{225}$, $K=\mathbf Q(\omega)$ and $G=B\circ w$ be the [fixed old rational function](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md). Let $q$ be any sufficiently large split prime, $q=\pi\rho$ with $\pi,\rho$ the arithmetic CM generators. At the place $(\pi)$ work on
$$
     A_n=\mathcal O(E[q^n])\otimes_{\mathcal O_K} \mathcal O_{K,(\pi)}
$$
using the good model locally. Write $\mathcal I$ for the augmentation ideal of $(\mathcal O_K/q^n)^\times$ acting by CM substitution. Every character and every nonprimitive point is retained. In particular $A_n$ has rank $q^{2n}$ and $G$ is regular on it.

Use the actual simultaneous unit measure of [the ordinary axes construction](../notes/2026-12-11-the-connected-and-etale-ordinary-axes-of-the-fixed-rational-function-at-every-large-split-prime.md), pushed to both principal-unit groups with coordinates $1+X,1+Y$. Write its power series as $\mathcal B=\sum b_{ij}X^iY^j$. It has zero constant coefficient. For $2\le d\le q$ define $c_d=\min_{1\le i+j<d}v_q(b_{ij})$ with infinity allowed. The order of the class of $G$ in $A_n/\mathcal I^d A_n$ is exactly
$$
                           q^{\max(0,n-1-c_d)} .                   \tag{1}
$$
The same order holds at $(\rho)$. In particular if the entire usual $\Sha(E/\mathbf Q)[q^\infty]$ is infinite, $G$ belongs to $\mathcal I^4 A_n$ for all $n$. A finite $c_3$ gives failure already at level $2+c_3$ and forces finiteness. The test with $\mathcal I^3$ is an equivalence whenever the anticyclotomic nondegeneracy comparison (10) of [the mixed-height calculation](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) applies. Indeed in that case usual finiteness gives exact anticyclotomic order two and hence finite $c_3$. The order assertion (1) itself does not use a height theorem.

## The full ring as an integral permutation module

Extend scalars faithfully to the completed unramified integers $W$. Over this base the $\pi^n$-kernel is the multiplicative kernel $\mu_{q^n}$ in an ordinary formal coordinate, and the $\rho^n$-kernel is the constant cyclic group of order $q^n$. These identifications follow from the ordinary height-one formal isomorphism and the splitting of the étale kernel over the strictly henselian base. In the first coordinate use the basis of multiplicative monomials $U^x$ for $x\bmod q^n$. In the second use the point idempotents indexed by $b\bmod q^n$. This is an integral basis, although evaluating the first basis on all roots in characteristic zero gives a matrix of nonunit determinant.

With primitive points $P_n,Q_n$ as in (3) of the ordinary axes construction the coefficient array in this basis is the finite additive Fourier transform in the first variable of $G([a]P_n+[b]Q_n)$. Equivalently, replace $P_n$ by $[\rho^{-n}]P_n$ as generator, and use the basis dual to this generator. Then it is precisely $\rho^n\beta_{n,n}(x,b)$ of that construction. This reindexing is integral and the scalar is a unit. The two local unit groups permute the two indices independently, one of them by inverse multiplication. Inverting a group action does not change the augmentation ideal.

## All shells and the two missing axes

Write $p=q$ in the following elementary index calculation only. Directly from the formula for $\beta$ and the two distributions for $G$ one has
$$
 \begin{split}
 \beta_{u,v}(p x,b)&=\rho^{-1}\beta_{u-1,v}(\rho x,\pi b)
                                                 &&(u\ge1),\\
 \beta_{u,v}(x,p b)&=\rho^{-1}\beta_{u,v-1}(\rho x,\pi b)
                                                 &&(v\ge1).
 \end{split}                                                       \tag{2}
$$
In the first line average the last digit of the summation variable. The sum over the connected kernel gives $\pi$ times the value after $[\pi]$. Since $[\pi]P_u=[\rho^{-1}]P_{u-1}$, the new Fourier variable is $\rho x$. In the second line $[p]Q_v=[\pi]Q_{v-1}$ and the same change of summation variable gives $\rho x$. The multipliers $\rho$ on the first index and $\pi$ on the second are units in their respective rings. These identities include the conventions for a zero index at depth zero. Thus by iterations every pair of nonzero shells is a unit times a translate of the primitive unit array at lower, possibly unequal, depths. When one index is zero the result uses the **full** one-variable marginal on the remaining units. Both zero give $G(0)=0$.

On the unit arrays the prime-to-$q$ group idempotents split off the trivial tame part. On all other parts some augmentation difference is a unit. This statement is about both unit groups, so it also deals with the characters that cancel only on the six simultaneous rotations. At depths $u,v>0$ the trivial tame array on the two units is the finite image of $\mathcal B$, up to multiplication by units and group translations. The marginals on the one-dimensional axes are the two corresponding specializations divided by units, as proved by the two unit restrictions in the ordinary axes calculation. Hence their orders modulo $\mathcal I^d$ cannot exceed that of the top primitive array at $(n,n)$. The direct summands on every shell have now been accounted for. The full order is attained on that top array.

## Calculation of the order

The primitive trivial tame part is a regular permutation module for the two principal-unit groups. Its quotient by $\mathcal I^d$ is
$$
  W[X,Y]/\big((X,Y)^d,(1+X)^{q^{n-1}}-1,(1+Y)^{q^{n-1}}-1\big).
$$
For $d\le q$ the two binomial relations here are equivalent to $q^{n-1}X=q^{n-1}Y=0$. Indeed after factoring the respective linear terms the remaining truncated factors are integral units. This gives (1). Passing from the scalar extension back to the integral model preserves all exponent tests. Conjugation takes $G$ to a fixed unit multiple of itself and exchanges the two primes and the CM actions. Hence (1) holds at both. The ordinary two-variable determinant bound and even parity give the assertion for infinite primary groups.

This calculation makes no assumption that integral point values interpolate at the connected prime. It is the integral monomial basis, including all nonunit indices, that permits a single test in the ordinary finite flat algebra.
