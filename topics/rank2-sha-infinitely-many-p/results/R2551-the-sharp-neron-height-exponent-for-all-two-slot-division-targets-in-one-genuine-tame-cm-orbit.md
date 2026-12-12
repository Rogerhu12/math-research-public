# R2551 — The sharp Néron height exponent for all two-slot division targets in one genuine tame CM orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-sharp-neron-height-exponent-for-all-two-slot-division-targets-in-one-genuine-tame-cm-orbit.md)。以下保留全部证明正文。

# The sharp Néron height exponent for all two-slot division targets in one genuine tame CM orbit

Use a fixed nonconstant $f:X\to E_1$ unramified at the marked point and let $Q=f(P_{\zeta_r})$ be any primitive unweighted level-$r$ point on the [actual tame orbit with two primitive division coordinates](../notes/2026-12-12-one-unweighted-tame-cm-orbit-realizes-all-genuine-division-digits-with-height-independent-of-the-study-prime-apart-from-its-logarithm.md). Work at a sufficiently large strong ordinary study prime. Write $n=r-1$, $\Delta=\mathbf F_r^\times$, $d=\varphi(n)$ and $M_r=\mathbf Z[\Delta]Q$. Give $E_1$ its degree-one Néron–Tate height, and let $H(r,N)$ be the maximum, over all two-slot target pairs modulo $r^N$, of the minimum height of an actual point of $M_r$ realizing that pair under the two fixed division sections. The minimum exists since $M_r$ lies in a fixed number field for each $r$. Choice of Tate bases or of the primitive label has no effect on this covering problem.

There are constants $c_F>0$ and $C_f>0$ independent of $r,N$ such that
$$
 \frac{c_F}{4n^2}\big(r^{2N/d}-1\big)^2
       \ \le\ H(r,N)\ \le\
           C_f\,n^4 d(1+\log r)\,r^{4N/d}.                              \tag{1}
$$
In particular at each $r$ the sharp exponential rate for the **actual point height** is
$$
                   \lim_{N\to\infty}\frac{\log H(r,N)}N
                                 =\frac{4\log r}{\varphi(r-1)}.          \tag{2}
$$
It tends to zero with the study prime. This supplements the bound $H(r,N)\ll_f 81^N\log r$ for small and moderate windows from the bounded carry construction. Neither bound charges an index for passage to a larger wild conductor: every point belongs to the same pure tame orbit module.

## The cyclotomic ideal of the two true coordinates

Choose a generator of $\Delta$. Write $\zeta$ for a primitive complex $n$th root, $D=\mathbf Q(\zeta)$, $\mathcal O=\mathbf Z[\zeta]$. The generator acts on the two coordinates of $Q$ by a primitive Teichmüller unit and its inverse, and the starting coordinates are both units. After dividing by them, the two-slot evaluation of an integral group ring element $B$ factors through $b=B(\zeta)\in\mathcal O$ and its reductions at the two indicated embeddings $D\to\mathbf Q_r$. Since $r\equiv1\bmod n$, the two primes $\mathfrak R,\bar{\mathfrak R}$ are distinct and have degree one. Thus the residue targets correspond exactly to cosets of
$$
                       I=(\mathfrak R\bar{\mathfrak R})^N,\qquad
                             \mathrm N I=r^{2N}.                         \tag{3}
$$

Use the canonical real Euclidean embedding with squared norm $\|x\|^2=\sum_{\sigma:D\to\mathbf C}|\sigma x|^2$. Its pairing on the field is $\mathrm{Tr}(x\bar y)$. The dual lattice of $I$ is $\bar I^{-1}\mathfrak D^{-1}$ for the different $\mathfrak D$ of $D$. Every nonzero $y$ in this dual has $|\mathrm N y|\ge(\mathrm NI\,|\operatorname{disc}D|)^{-1}$. Arithmetic–geometric mean gives
$$
                \lambda_1(I^*)\ \ge\
                  \sqrt d\,(\mathrm NI\,|\operatorname{disc}D|)^{-1/d}.
$$
The Euclidean covering-radius transference inequality $\mu(I)\lambda_1(I^*)\le d/2$ therefore gives
$$
          \mu(I)\le \tfrac12\sqrt d\,|\operatorname{disc}D|^{1/d}
                       r^{2N/d}\ \le \tfrac12\sqrt d\,n\,r^{2N/d},
$$
using the cyclotomic discriminant formula for the last inequality. Here $\mu$ is a lattice covering radius. [Banaszczyk, New bounds in some transference theorems in the geometry of numbers](https://doi.org/10.1007/BF01445125)

To obtain a short integer **orbit** operator, choose $x\in\mathcal O$ in the target coset scaled by $n^{-1}$ modulo (3) with $\|x\|\le\mu(I)$. Put $b_j=\mathrm{Tr}(x\zeta^{-j})\in\mathbf Z$ for $0\le j<n$. Orthogonality of the $n$th roots gives
$$
            \sum_j b_j\zeta^j=n x,\qquad
                          \sum_j|b_j|^2=n\|x\|^2 .
$$
Indeed expand the traces over the primitive embeddings and sum the finite Fourier characters, retaining the embedding corresponding to $\zeta$ in the first equality. Hence $\sum |b_j|\le n\|x\|$. The operator with coefficients $b_j$ realizes the prescribed actual pair and has length at most $\tfrac12 n^2\sqrt d\,r^{2N/d}$. All translates of $Q$ have height $\ll_f1+\log r$. The triangle inequality for their canonical height norm proves the upper bound in (1).

## Packing in the actual Mordell–Weil height lattice

Let $e\in\mathbf Q[\Delta]$ be the rational idempotent of the faithful cyclotomic component $\mathbf Q(\zeta)$. Then $ne\in\mathbf Z[\Delta]$ since its coefficients before division by $n$ are the sums of the primitive complex characters, which are rational algebraic integers. In the real Mordell–Weil space modulo torsion, the action of $\Delta$ preserves the Néron–Tate inner product. As $e$ is invariant under inversion, it is an orthogonal projection.

The cyclic rational module $e(\mathbf Q[\Delta]Q)$ has dimension exactly $d$. Its dimension is at most $d$ by cyclicity. It is nonzero: if $neQ$ were torsion, its full $r$-adic division difference would be zero in the torsion-free Tate module. But its two evaluations are $n$ times the primitive readings of $Q$, because both Teichmüller characters belong to the faithful component. Since the faithful component is a field, the nonzero cyclic module over it is the whole component. More generally, if $eP=eP'$ in the real space for $P,P'\in M_r$, then $ne(P-P')$ is torsion. Its division difference is $n$ times that of $P-P'$. Thus $P,P'$ have identical target values at every depth.

The projected lattice $eM_r$ is separated in dimension $d$ by distance at least $\sqrt{c_F}/n$. Indeed $ne(P-P')$ is an actual point over the abelian extension $F_{r,1}/F$, and it has canonical height at least $c_F$ whenever it is nontorsion. This is the uniform positive lower bound over $F^{\mathrm{ab}}$ for the fixed elliptic curve. [Baker and Silverman, Theorem 0.1](https://arxiv.org/abs/math/0312393)

Represent all the $r^{2N}$ targets by points of height at most $H(r,N)$ and project them by $e$. Their images are distinct by the preceding division comparison and are in the Euclidean ball of radius $\sqrt{H(r,N)}$. Disjoint open balls of radius $\sqrt{c_F}/(2n)$ about these points fit in the ball with radius increased by that amount. Comparing volumes gives
$$
                 r^{2N}\le(1+2n\sqrt{H(r,N)/c_F})^d .
$$
This proves the lower bound, including the genuine Mordell–Weil norm rather than the length of a chosen group-ring presentation. Formula (2) follows by fixing $r$ and letting $N$ tend to infinity. The decay with $r$ follows, for example, from $\varphi(n)\gg\sqrt n$. These height estimates are exact in their precision exponent for arbitrary assigned targets. They do not determine the target of the prescribed original numerator.
