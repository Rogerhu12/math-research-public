# R1518 — 一层较深原值同时界整个通常主部的阶与指数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-one-deeper-noncentral-value-bounds-the-entire-usual-primary-group.md)。以下保留全部证明正文。

# A single deeper noncentral value bounds the entire usual primary group

**Status: proved, as an intermediate criterion.** The depth in this statement may depend on the study prime. It permits a nonzero finite primary group.

Let $E/\mathbf Q$ be $y^2=x^3+225$, let $p>11$ be an inert prime to which [R1507](R1507-a-fixed-rational-derivative-sequence-bounding-the-whole-usual-selmer-group.md) applies, and use its exact marked noncentral values $V_{p,j}$. These are the original values with their Betti basis, smoothing and study Euler normalization. Suppose that for integers $a,j\ge1$ with $p^{a-1}\mid j$ one has the finite valuation
$$
                   v=v_p(V_{p,j})<4a .
$$
Then the entire usual group $A=\Sha(E/\mathbf Q)[p^\infty]$ is finite and satisfies
$$
 \exp A\mid p^{a-1},\qquad
 \#A\le p^{\,2\lfloor (v-2a)/2\rfloor}\le p^{v-2a}.                \tag{1}
$$
In particular no assertion that the normalized value is a unit is required.

## Proof for the entire primary group

The usual primary group is cofinitely generated: this follows from the usual Selmer group, or from the finiteness of its first $p$-torsion. Write it as
$$
 A\simeq(\mathbf Q_p/\mathbf Z_p)^d\oplus B
$$
with $B$ finite. The corank $d$ is even. Indeed the Mordell–Weil rank of $E$ is two, its global root number is $+1$, and the rational $p$-parity theorem applies without a finiteness assumption on $\Sha$; see Tim Dokchitser and Vladimir Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Annals of Mathematics 172 (2010), Theorem 1.4. [Published theorem](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf)

The finite quotient of the usual group by its divisible subgroup has the nondegenerate alternating Cassels–Tate pairing at odd $p$. Its elementary divisors therefore occur in equal pairs. There are integers $e_i\ge1$ such that
$$
                \log_p\#A[p^a]=da+2\sum_i\min(a,e_i).
$$
R1507, equation (2), gives the actual integral inequality
$$
                2a+da+2\sum_i\min(a,e_i)\le v.                       \tag{2}
$$
If $d>0$, then $d\ge2$ and the left side is at least $4a$, a contradiction. Thus $d=0$ and $A$ is finite. If any $e_i\ge a$, the same left side is again at least $4a$. Consequently all $e_i\le a-1$, so $A[p^a]=A$ and its exponent divides $p^{a-1}$. Now (2) bounds its full order, whose valuation is even. This proves (1).

For instance, $a=2$ and $v=6$ allow $A=0$ or $A\simeq(\mathbf Z/p)^2$. The first-depth criterion $a=1$ forces $A=0$, as before. Thus deeper witnesses are a genuinely weaker sufficient condition than first-depth vanishing of the entire primary group.

## How a finite-order zero supplies a deep witness

Let $F_p(X)$ be the restricted integral interpolation of the same values in [R1508](R1508-two-fixed-rational-traces-reading-all-first-layer-noncentral-tests.md), so $F_p(j)=V_{p,j}$ for positive integers and $F_p(0)=F_p'(0)=0$. Suppose
$$
           F_p(X)=c_m X^m+c_{m+1}X^{m+1}+\cdots,\qquad
                       c_m\ne0,\quad 2\le m\le3 .
$$
For sufficiently large $a$, the $m$th term is the unique term of smallest valuation at $X=p^{a-1}$. To verify this uniformly over the infinitely many higher terms, use their common lower valuation bound from integrality. As soon as $a-1>v_p(c_m)$, every higher term has strictly larger valuation. Hence
$$
                   v_p(V_{p,p^{a-1}})=m(a-1)+v_p(c_m).
$$
Since $m<4$, this is less than $4a$ for all sufficiently large $a$. Applying (1) gives the full usual finiteness conclusion, even if the first nonzero coefficient has arbitrarily large finite valuation. In particular either $F_p''(0)\ne0$ or $F_p'''(0)\ne0$ is sufficient at that study prime.

The unresolved assertion is that infinitely many different study primes admit a witness in (2), or some other established criterion for usual finiteness. The integer $a$, the index $j$ and the finite valuation may all vary with the study prime. Neither this corollary nor the known single-prime witness at $89$ proves that remaining infinitude.
