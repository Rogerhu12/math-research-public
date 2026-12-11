# R1916 — An explicit nonzero annular derivative and infinitely many exterior primes on the marked 67-ray

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-explicit-nonzero-annular-derivative-and-infinitely-many-exterior-primes-on-the-marked-67-ray.md)。以下保留全部证明正文。

# An explicit nonzero annular derivative and infinitely many exterior primes on the marked 67-ray

On the coefficient-$225$ curve let $A_{n,1}(67)$ be the signed rational integers of the original trivial tame character on the split $67$-ray. Then every sufficiently high $|A_{n,1}(67)|$ is greater than one. Given any finite set of rational primes, every sufficiently high such integer has a prime divisor outside that set. The study prime throughout this assertion is $67$.

Use the [cyclotomic divisibility of the original annular sum](../notes/2026-12-11-an-explicit-cyclotomic-factor-of-the-annular-sum-forced-by-infinitely-many-unit-layers-of-the-original-determinant.md). Its irregular character is $\psi=\omega^8$ for $q=67$, with $\psi^{-1}(x)\equiv x^{58}\pmod q$ on units. The real cyclotomic base has class number one. At this component the integral unit generator has zero augmentation modulo $q$ because $q$ divides the numerator of $B_{58}$. The necessary test for unit layers of unbounded index is therefore
$$
  \left.(X\partial_X)^{58}\log\bar U(X-1)\right|_{X=1}=0,\qquad
  \bar U(T)=T^{-\kappa}\overline{F^-}(T),\quad
  \kappa=\operatorname{ord}_T\overline{F^-}.
$$
It suffices to determine through degree $\kappa+58$ the genuine opposite étale Mellin series in characteristic $67$. Multiplication by a nonzero field scalar or a mark phase $X^c$ leaves this particular derivative unchanged.

## The old function and the complete second ray level

Let $\mathcal A$ be the arithmetic conductor-$90$ orbit on $E:y^2=x^3+225$ and $S=x^3$. In the trivial six-unit average the $S$-dependent part of the marked function, up to its common nonzero scalar, is
$$
                \sum_{A\in\mathcal A}
                \frac{x(A)^2 y(A)}{S-x(A)^3}.
$$
Indeed the zeta addition formula contributes $(y(P)-y(A))/(x(P)-x(A))$. Changing the sign of $P$ cancels the numerator $y(P)$, and averaging the three rotations of $x(P)$ changes $1/(x(P)-x(A))$ into $x(A)^2/(x(P)^3-x(A)^3)$. The sum of the old constants is zero at the original central zero. This is also the proper partial-fraction expansion with its original simple residues and value zero at infinity. A different $\mathcal O_K$-primitive base mark rotates the entire complement orbit by a single sixth root of unity and rescales the numerator uniformly.

Write $\mathcal O_K=\mathbf Z[w]$ with $w^2+w+1=0$. To identify the actual complement subgroup in $(\mathcal O_K/90)^\times$, use arithmetic Frobenius. At good split primes of norm $\ell$ the two elements have sum equal to the trace from point counting and product $\ell$. Both conjugate prime ideals occur; at inert rational primes the generator of the degree-two Frobenius is $-\ell$. The generators that enlarge the subgroup in this calculation have coordinates $(89,2),(87,88),(87,1),(88,3)$ modulo $90$ at norms $7,7,13,19$. The subgroup orders after adjoining them are $24,72,216,648$. Its six rotations cover $3888$ distinct unit classes. Together with the known degree of the old orbit this certifies the full original marking.

For a root $x$ of the old division polynomial, write $d=x^3+225$. The quadratic twist with coefficient $225d^3$ has the point $(dx,d^2)$, representing $(x,\sqrt d)$ on the original curve. The tests on $[45]P,[18]P$ and $[30]P$ select a point primitive over $\mathcal O_K$: the last point is nonzero and has nonzero $x$ coordinate, excluding the kernel of $1-w$ at the ramified prime over three. Distinctness of all $648$ values $x(A)^3$ is additionally checked. Undoing the twist gives each $x(A)^2y(A)$ up to the same nonzero square-root factor. Normalize all residues by the first nonzero sum $\sum_A x(A)^{3j}x(A)^2y(A)$. The Frobenius action on the resulting residues and the residue of the rational function at every conjugate pole are checked in the residue field.

In the study fibre $[q]$ factors as Verschiebung after Frobenius. Taking $q$th roots of the exponents of the $x$-coordinate multiplication map and passing to $S$ gives the degree-$67$ map $V$ on the six-unit quotient. The étale kernel off zero has eleven quotient coordinates. The pullback by $V$ of that kernel polynomial has degree $737$, is square-free and disjoint from the first kernel. These are precisely the primitive order-$67^2$ coordinates modulo six rotations. Multiplication by $2$ visits every one from a root, and no pole of the original function meets this orbit. The computation independently verifies Frobenius compatibility of the evaluations. Each old function value is used in exactly one of the $67$ wild masses $a_i$. Each mass sums eleven values. For a unit $x\bmod 67^2$ its index is
$$
                   i=-\frac{x^{66}-1}{67}\pmod {67},
$$
the exponent relative to $1+67$ after deleting its Teichmüller factor. Consequently $\sum_i a_iX^i$ modulo $(X-1)^{67}$ is the original finite Mellin reading up to its common unit scalar and marking phase. The old normalization and the opposite-axis normalization introduce no variable-dependent coefficient beyond that phase.

## Three computations of the same derivative

Expand $F(T)=\sum_i a_i(1+T)^i$. Its first nonzero coefficient has index $2$, so the required last index is $60<67$. Divide by $T^2$ and the leading scalar to form $U_0(T)$ with constant one. The logarithm through degree $58$ requires divisions only by units. The first computation takes its ordinary Taylor coefficients and uses Stirling numbers of the second kind to apply $(X\partial_X)^{58}$. The second expands the truncated $U_0(X-1)$ in powers of $X$, takes moments and recursively extracts their cumulants.

For a check starting directly from the original masses let $M_k=\sum_i i^k a_i$. For $j\le58$ put
$$
                  b_j=\frac{j!\,2!\,M_{j+2}}{(j+2)!\,M_2}.
$$
These are the normalized exponential Taylor coefficients of $F(e^z-1)/z^2$. The cumulants are $l_k=b_k-\sum_{j=1}^{k-1}\binom{k-1}{j-1}l_j b_{k-j}$. At $k=58$ the extra factor $((e^z-1)/z)^2$ contributes $2B_{58}/58=0$ in the residue field. Thus all three computations give the original test. Their common residue is
$$
                     57\in\mathbf F_{67}.
$$
Shifting the primitive mark by the generator gives $57$ again. Doubling the wild coordinate gives $12=2^{58}\cdot57\bmod67$; its extra coordinate-change term is likewise a multiple of $B_{58}$.

The independently rerunnable [SageMath script](../scripts/verify_marked_annular_obstruction_67.py) and [path-triggered workflow](../../../.github/workflows/rank2-sha-annular-67.yml) compute these quantities from the curve equation. With SageMath 10.6 the command from the repository root is
```
sage -python topics/rank2-sha-infinitely-many-p/scripts/verify_marked_annular_obstruction_67.py
```

The nonzero residue contradicts the cyclotomic divisibility forced by unit layers of unbounded index. The [individual exterior-prime bound](../notes/2026-12-11-a-linear-lower-bound-on-the-teichmuller-congruence-of-every-exterior-prime-of-the-actual-marked-determinant.md) excludes each fixed exterior prime at every sufficiently high level; the original normalization also excludes the fixed vertical primes there. This gives the asserted infinite set of exterior divisors on this single study ray.
