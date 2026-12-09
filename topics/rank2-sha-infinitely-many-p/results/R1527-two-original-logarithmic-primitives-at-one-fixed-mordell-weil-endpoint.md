# R1527 — 同一固定MW端点的两个原对数原函数及精确首个Cartier分母

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-fixed-mordell-weil-endpoint-for-the-two-complete-dyadic-primitives-and-their-first-cartier-denominator.md)。以下保留全部证明正文。

# A fixed Mordell–Weil endpoint for the two complete dyadic primitives and their first Cartier denominator

Let $E/\mathbf Q$ be $y^2=x^3+225$, with $\nu=dx/(2y)$, $K=\mathbf Q(\delta)$, $\delta^2=-3$ and $\omega=(-1+\delta)/2$. Use the field $M=K(E[180])$ and the old orbit $\mathcal A$ of $648$ primitive conductor-$90$ points in [the three dyadic pencils](../notes/2026-12-09-three-dyadic-pencil-maps-and-four-digits-from-fixed-division-coordinates-for-the-native-holomorphic-trace.md). Write $G_s\nu$ for its complete differential (7), for each of the two original weights $s=1,5$. Both differentials exist over the same fixed field in characteristic zero.

There is a single nontorsion $Q\in E(K)$ for which, for every sufficiently large rational prime $p$ and every embedding of $M$ in $\mathbf C_p$, the matrix
$$
 \begin{pmatrix}
 \displaystyle\int_O^Q G_1\nu & \displaystyle\int_O^Q G_5\nu\\[3pt]
 \displaystyle\int_O^{[\omega]Q}G_1\nu & \displaystyle\int_O^{[\omega]Q}G_5\nu
 \end{pmatrix}                                                     \tag{1}
$$
has nonzero determinant. The integrals are the normalized logarithmic primitives with $\log_p(p)=0$. The same point and the same algebraic functions work at the ordinary and supersingular primes. The two endpoints in (1) lie on one CM Mordell–Weil line.

At $p\equiv s\bmod6$ there is also an unconditional statement about all the initial coefficients of the full primitive in the original Néron parameter $t=-x/y$ at $O$. Its Taylor coefficients through degree $7p-1$ are $p$-integral. Its coefficient at degree $7p$ has valuation exactly $-1$. This concerns the complete differential on $E$ after summing the three pencils.

## Two algebraic functions for each primitive

Use all poles $a$ in (8) of the pencil formula, including both members of each sign pair. For each $s$ that formula gives
$$
 G_s\nu=\sum_{i,a}d_{s,i,a}\,d\log(1-t_i/a),\qquad d_{s,i,a}\in K.
                                                                    \tag{2}
$$
Fix one positive integer $c$, divisible by six, clearing all coefficient denominators in the basis $1,\delta$ for both weights. Write $c d_{s,i,a}=b_{s,i,a,0}+\delta b_{s,i,a,1}$ with $b_{s,i,a,j}\in\mathbf Z$. Put
$$
 R_{s,j}=\prod_{i,a}(1-t_i/a)^{b_{s,i,a,j}}\in M(E)^\times.
$$
Each factor has value one at $O$. Thus the actual normalized primitive at an algebraic point $B$ away from these divisors is
$$
 I_{s,p}(B)=c^{-1}\big(\log_pR_{s,0}(B)+\delta\log_pR_{s,1}(B)\big).
                                                                    \tag{3}
$$
In particular its differential is (2), and the logarithm distribution is independent of choices of local primitives. For any geometric point $D$ of $E$,
$$
 \operatorname{ord}_D R_{s,0}+\delta\operatorname{ord}_D R_{s,1}
                     =c\,\operatorname{res}_D(G_s\nu).             \tag{4}
$$
As the two orders are rational integers, their joint support is precisely the set of poles of the original differential. The poles are the points $-vA$ with $v\in\mu_6$, $A\in\mathcal A$, each with residue $v^s/6$. They are distinct since the old character restricts to an isomorphism on $\mu_6$. Formula (4) in particular removes any extra divisors of the individual pencil factors over infinity.

## Choosing the point once

Take $P=(4,17)\in E(\mathbf Q)$. It is nontorsion since $x(2P)=(24/17)^2-8$ is nonintegral and rational torsion has integral coordinates by the Nagell–Lutz theorem. Set $P'=[\delta]P$. Apply [the fixed-point marked reduction theorem](../notes/2026-12-09-prime-power-reductions-of-a-fixed-mordell-weil-point-with-its-full-conductor-ninety-marking.md) at depth one. It supplies primes $p_0=-1\bmod 360$ as large as required, a good inert prime $\ell$ with $90p_0\mid \ell+1$, and a marked place above $\ell$ at which $P'+A$ has exact reduction order $p_0$ for some $A\in\mathcal A$. Extend the place to $w$ of $M$. Choose $p_0$ so large that $\ell$ avoids the finite set of bad primes of the four fixed rational functions in (3), including all vertical components of their divisors on a good model. We can do so because $\ell\ge 90p_0-1$. Fix these choices. With
$$
                            Q=[p_0]P'
$$
we have $\widetilde Q=-[p_0]\widetilde A=\widetilde A$ at $w$. The point $Q$ itself is nontorsion and is therefore distinct from every pole and zero in (4). In particular all four evaluations in (3) lie in $M^\times$.

All conductor-$90$ torsion sections remain disjoint at $w$, since $\ell\nmid90$. Let $e>0$ be the local intersection multiplicity of $Q$ and $A$, calculated with the integer-normalized valuation of $M_w$. In the polar labeling, $A=-(-1)A$ has the single coefficient $-1/6$ for both weights. Formula (4) and the absence of vertical components give
$$
       v_w(R_{s,0}(Q))=-ce/6,\qquad v_w(R_{s,1}(Q))=0
                  \quad(s=1,5).                                    \tag{5}
$$
No other marked point contributes to these orders. In particular $R_{s,0}(Q)$ has infinite multiplicative order.

For every $p$ outside the finite support of these four fixed numbers, both entries of each pair are units at every place over $p$. Their logarithms belong to the usual multiplicative-group logarithm domain. A unit in a finite extension of $\mathbf Q_p$ has zero logarithm exactly when it is a root of unity. If (3) were zero, the algebraic point $(R_{s,0}(Q),R_{s,1}(Q))$ would have nonzero logarithm on the line $x+\delta y=0$. The first logarithm is nonzero by (5). The $p$-adic analytic subgroup theorem would put a positive-dimensional algebraic subgroup of $\mathbf G_m^2$ inside this line on Lie algebras. Every one-dimensional subtorus has tangent generated by a nonzero integer vector, while $x+\delta y=0$ contains no such vector. This proves $I_{s,p}(Q)\ne0$ for both weights. Here the theorem applies after any choice of the indicated embedding. See [Fuchs–Pham, Theorem 2.2](https://arxiv.org/pdf/1502.00768).

Finally $[\omega]^*(G_s\nu)=\omega^s G_s\nu$. The normalized logarithmic primitives satisfy $I_{s,p}([\omega]Q)=\omega^s I_{s,p}(Q)$. One can also obtain this identity just from (4): after clearing the two rational coefficients of $\omega^s$ in the basis $1,\delta$, the resulting rational functions have zero divisors and value one at $O$. Thus (1) has determinant $(\omega^5-\omega)I_{1,p}(Q)I_{5,p}(Q)\ne0$.

## The full Cartier calculation at the origin

At a prime $p\equiv s\bmod6$ of good reduction for the pencil decompositions, let $\mathcal C$ denote Cartier over the perfect residue field of a place of $M$. For a rational function $f$, $\mathcal C(d\log f)=d\log f$. The operator is inverse-Frobenius semilinear. In (2) the residues $d_{s,i,a}$ arise by the same real dyadic signs from $v^s/6$ at the same points $a$. The inverse residue Frobenius takes each such coefficient to $v/6$. Therefore
$$
                             \mathcal C(G_s\nu)=G_1\nu                \tag{6}
$$
on the elliptic curve. This uses every old label and commutation with the pencil pullbacks.

In characteristic zero $G_1(O)=0$ by the original central zero used in the pencil formula. Its rotation and parity restrict its additive Taylor exponents to multiples of six. The coefficient of $z^6$ is nonzero. Indeed $\zeta^{(6)}(z_B)/6!=\sum_{\lambda\in\Lambda}(z_B+\lambda)^{-7}$, with absolute convergence. In (7) of the pencil formula the rotation factor on this coefficient is $v\,v^{-7}=1$. Writing $\Lambda=\Omega\mathcal O_K$ and $A_*=\Omega/90$, the coefficient is exactly
$$
 \left(\frac{90}{\Omega}\right)^7
 \sum_{\substack{\alpha\in\mathcal O_K\\ \alpha\bmod90\in\Delta}}\alpha^{-7},
 \qquad \Delta=\ker\eta.                                            \tag{7}
$$
Each ideal prime to $90$ has exactly one generator in these residue classes by $h_K=1$ and the restriction of $\eta$ to $\mu_6$. The choice of generator is multiplicative. Thus the sum is a convergent Euler product with local terms $(1-\alpha_{\mathfrak l}^{-7})^{-1}$ and $\sum_{\mathfrak l}|\alpha_{\mathfrak l}|^{-7}<\infty$. In particular (7) does not vanish. Since $t=z+O(z^7)$ and $\nu=dz$, the coefficient $c_6$ of $t^6dt$ in $G_1\nu$ is the same, and is algebraic by (2).

Write $G_s\nu=\sum_{n\ge0}c_{s,n}t^n dt$. For every sufficiently large unramified prime all coefficients are integral, as (2) is regular along the zero section over the localized ring of integers. Also $c_6$ is a unit. By the formal coefficient formula for (6),
$$
 c_{s,kp-1}\equiv c_{1,k-1}^{\,p}\pmod{\mathfrak p}
 \qquad(k\ge1).
$$
The right side vanishes for $1\le k\le 6$ and is nonzero at $k=7$. Termwise integration divides the coefficient of $t^{n-1}dt$ by $n$. For $p>7$, none of the integers through $7p$ is divisible by $p^2$. This proves the asserted first denominator.

The two tests distinguish exact nonvanishing and finite precision. The value (3) records a nontorsion evaluation with the extra fixed valuation (5). The original Robert construction uses torsion arguments and its specified twist and derivative. The original trace $T_p$ reads degree $p-1$ in the additive coordinate via the truncated elliptic integral in (3) of the pencil formula. The coefficient at degree $7p-1$ in the Néron coordinate has a different weight. Neither calculation identifies the specialized Robert class with (3) or gives the third or fourth digit of $T_p$. The question of finiteness of the whole usual primary group for infinitely many study primes is still open.
