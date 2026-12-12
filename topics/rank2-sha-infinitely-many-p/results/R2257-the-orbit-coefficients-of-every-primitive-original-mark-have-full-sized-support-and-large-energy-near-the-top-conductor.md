# R2257 — The orbit coefficients of every primitive original mark have full-sized support and large energy near the top conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-orbit-coefficients-of-every-primitive-original-mark-have-full-sized-support-and-large-energy-near-the-top-conductor.md)。以下保留全部证明正文。

# The orbit coefficients of every primitive original mark have full-sized support and large energy near the top conductor

Fix $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and a sufficiently large prime $p$ split in both $F$ and the CM field of $E$. Use a joint choice of the binary moment and full-spectrum point-index fields, with the bounded-error upper construction in the latter. Write $G=C_q^2$, $q=p^B$, $R=\mathbf Z_p[G]$, $I=\ker(\operatorname{aug})$, $P\in E(D)$ for the actual Heegner trace and $L=(\mathbf Q_p[G]P)\cap E(D)^\wedge_p$. Put $\delta=\operatorname{corank}\Sha(E/\mathbf Q)[p^\infty]$, $r=\delta+1$ and $w=\tfrac12\ell(\Sha[p^\infty]/\Sha[p^\infty]_{\rm div})$. At thickness $b$ the available group depth is $B=b+w+\lfloor\log_p r\rfloor$. The degree $r$ and $w$ are fixed when $b$ varies at a fixed $p$.

For **any** primitive order-$p^b$ element in the original divisible finite Selmer packet, consider an actual point $Q'\in E(D)$ representing its restricted Kummer class and admitting an expression
$$
               Q'=\frac1n A P,\qquad A=\sum_{g\in G}a_g g\in\mathbf Z[G],
                 \quad n=p^c n',\quad (n',p)=1                    \tag{1}
$$
in the rational point space. There are constants depending only on $p$ and the fixed curve data, with the following consequences as $b$ grows.
$$
 \#\{g:a_g\ne0\}\gg_p |G|,\qquad
 \|A/n\|_1\gg_p |G|p^b/n',\qquad
 \|A/n-\operatorname{mean}(A/n)\|_2\gg_p\sqrt{|G|}\,p^b/n'.      \tag{2}
$$
The first estimate holds regardless of the rational denominator or coefficient sizes. The power of $p$ in the denominator causes **no loss** in either norm estimate. The energy assertion already holds on a specified part of the actual spectrum within $O_p(1)$ of the largest conductor on a chosen axis. In particular modifying a representative by arbitrary integral $p^b$-multiples in the *saturated* point lattice cannot compress a primitive marked orbit expression into a small number of conjugates. Replacing the actual generator, or using points outside its rational orbit, is a different question.

## The global saturation estimate controls all differences of the coefficient array

The [binary moment theorem](../notes/2026-12-12-arbitrary-simultaneous-quadratic-blocks-and-two-actual-tame-generators-for-the-whole-divisible-group.md) produces integral points $D_{ij}P/p^w$, $i+j=r$, whose reductions give a basis of the divisible packet at thickness $b$. In the chosen integer coordinates on $0\le x,y<q$ the coefficients of $D_{ij}$ are $\binom xi\binom yj$, up to reversing one or both group coordinates; choose their orientations accordingly. A given primitive mark has a representative $D_yP/p^w$, where
$$
                  D_y=\sum_{i+j=r}u_{ij}D_{ij},\quad u_{ij}\in\mathbf Z,
                         \qquad p\nmid u_{ij}\ \text{for some }(i,j).
$$
The letter $y$ in $D_y$ denotes the mark. The integral coefficients $u_{ij}$ may depend on it and on $b$.

In the full-spectrum construction of R2244 let $\mathfrak f_R$ be the ideal of the coordinates of $P$ in the integral Selmer graph. The comparison with $I/I^r$ has bounded kernel on these fields. Equivalently $\mathfrak f_R\subset I^r$ and
$$
                           p^{C_p}I^r\subseteq\mathfrak f_R          \tag{3}
$$
for some $C_p$ independent of $B$. This is the bounded-error conclusion, not just the leading coefficient of the point-index asymptotic. Multiplying a Pfaffian generator by its actual group-ring unit does not change the ideal. Every integral point in $L$ has integral graph coordinates. Therefore $XP\in p^k L$ implies $X\mathfrak f_R\subset p^k R$ for $X\in R$.

In (1) we can arrange $c\ge w$ by multiplying numerator and denominator by the same power of $p$. Equality of the finite Kummer classes means that $Q'-D_yP/p^w\in p^b L$, by saturation and injectivity on points modulo $p^b$. Multiplication by $n$ and (3) give
$$
           (A-n'p^{c-w}D_y)I^r \ \subseteq\ p^{b+c-C_p}R .          \tag{4}
$$
This is valid for every choice of actual representative (1), not only for changes made by $p^b$ multiples in $\mathbf Z_p[G]P$. Changing the rational expression for the same point preserves (4) as well.

Multiplication by a product of $r$ group differences, with arbitrary steps, gives an ordinary cyclic finite difference of the coefficient array, up to translation and sign. Choose a pair $(i,j)$ with $u_{ij}$ a $p$-unit. Take $i$ horizontal and $j$ vertical differences. Use unit steps except for one of length $T$ in a direction with positive multiplicity. On each ordinary rectangle of starting positions on which these steps do not wrap modulo $q$, the difference of $D_y$ is **exactly $u_{ij}T$**. All other degree-$r$ monomials have smaller degree in at least one of the two variables and disappear. For the specified monomial, the unit difference of $\binom xk$ is $\binom{x}{k-1}$ and its last degree-one difference of length $T$ is $T$. This computation does not divide by $r!$ or require $r<p$.

Put $N=p^{b+w-C_p}$, taking $b$ sufficiently large that $N\ge p$. Choose $T=aN/p$ with $1\le a\le 2p/3$ such that the distance of $n'u_{ij}a$ modulo $p$ from zero, measured by the least absolute integer representative, is at least $p/4$. Such an $a$ exists for sufficiently large $p$: the indicated input interval occupies two thirds of the residues while the desired output interval occupies one half, and multiplication by the unit permutes the residues. Then $T\le2q/3$. For large $b$ a rectangle of cardinality at least $|G|/8$ is free of wrapping, since the remaining steps have total length at most $r-1$. By (4), on this rectangle the absolute value of the corresponding integer difference of $A$ is at least
$$
                              p^{b+c-C_p}/4.                         \tag{5}
$$
The estimate is taken on an actual integer coefficient, by reduction modulo $p^{b+c-C_p}$ and the choice of $T$.

A product of $r$ differences has operator norm at most $2^r$ on the coefficient $\ell^1$ and $\ell^2$ spaces. Its value uses at most $2^r$ coefficients and each point of the support can influence at most $2^r$ starting positions. Equation (5) gives all three inequalities (2). In the $\ell^2$ assertion any real constant can be subtracted because the differences kill constants; choose the mean. In fact the $\ell^1$ lower bound also survives subtraction of any real constant.

## The energy is required on high-order actual characters

Write $\widehat A(\chi)=\sum_g a_g\chi(g)$, without a $|G|^{-1}$ normalization. Suppose the length-$T$ step was horizontal. Its Fourier multiplier vanishes whenever $\chi(\sigma)$ has order at most $p^{b+w-C_p-1}$. Parseval on the difference array, (5) and the pointwise bound $2^r$ for its multiplier give
$$
 \sum_{\substack{\chi:\operatorname{ord}(\chi(\sigma))
                             \ge p^{b+w-C_p}}}
                |\widehat A(\chi)/n|^2
                     \ \gg_p\ |G|^2p^{2b}/(n')^2.                 \tag{6}
$$
The vertical analogue holds if that direction carried the long step. When both $i,j$ are positive one can also require nontriviality in both directions. More precisely, write $b+w-C_p-1=t_1+t_2$ with $t_1,t_2\ge0$. Give one horizontal step length $a p^{t_1}$ and one vertical step length $p^{t_2}$, leaving the other steps one. Each is at most $2q/3$ for large $p,b$, and their product has the same specified nonzero residue as $T$ in (5). A rectangle of positive relative size in each coordinate is still free of wrapping. The sum in (6) can then be restricted to characters with horizontal order $>p^{t_1}$ and vertical order $>p^{t_2}$. All these nontrivial characters are active on the actual point orbit by the full-spectrum choice. At least one of the indicated characters satisfies $|\widehat A(\chi)/n|\gg_p\sqrt{|G|}\,p^b/n'$.

If the positive finite mark is of full order $p^b$ but has a reduced component, let $p^a$ kill the finite reduced original primary. For $b>a$ coefficient reduction to precision $b-a$ is multiplication by $p^a$ on the embedded infinite Selmer torsion. It sends this class to a primitive divisible mark there. On the same field the top moments reduce to a basis at thickness $b-a$. Whenever a point representation of the original class exists, applying the preceding proof at the lower thickness costs only the fixed $a$ in the exponents, and full-sized support is still necessary.

## Matching coefficient bounds and the remaining height gap

For the natural point representation with denominator $p^w$, replace each coefficient of $D_y$ independently by its central representative modulo $p^{b+w}$. The resulting point after division by $p^w$ is still integral and has the same restricted Kummer class: the change is a $p^b$-multiple of an actual integral combination of conjugates of $P$. This gives the bounds
$$
    \|A/p^w\|_1\le |G|p^b/2,\qquad
    \|A/p^w\|_2\le\sqrt{|G|}\,p^b/2,                                \tag{7}
$$
of exactly the orders in (2). One can also round each coefficient residue $t\in[0,p^{b+w})$ to $t$ or $t-p^{b+w}$ with mean zero, independently at every group element. The variance is $t(p^{b+w}-t)\le p^{2(b+w)}/4$. In the real Néron–Tate vector space the independent cross terms have zero expectation, and the conjugates of $P$ have the same height. Consequently some genuine representative satisfies
$$
                        \widehat h(Q')\le
                          \tfrac14 |G|p^{2b}\widehat h(P).           \tag{8}
$$
For several prescribed marks the same estimate applies to the sum with the corresponding number of copies of the right side. No independence of the actual elliptic points or of their height pairings is assumed.

To compare (8) with the [conductor-height lower bound](../notes/2026-12-12-a-conductor-weighted-height-bound-for-actual-original-marks-at-every-tame-inertia-group.md), let $c_D$ be the conductor, $T_D$ the degree of the ring class field over $D$, and $c_0$ the product of the $m$ primitive conductor primes used there. The elementary height of the traced generator satisfies
$$
           \sqrt{\widehat h(P)}
                      \ \le\ C_F T_D\sqrt{1+\log c_D}
$$
by expanding the full trace of the CM point. This uses the fixed modular parametrization and the usual height bound for an isogenous CM source recalled in the [actual trace theorem](../notes/2026-12-12-one-actual-tame-heegner-orbit-for-all-original-marks-and-conductor-independent-complete-trace-operators.md). With the hypotheses of that conductor bound, $B=b+O_p(1)$ and the logarithms large in proportion to $p^B$, two independent marked representatives cannot both have root height smaller than a constant depending on $p$ times $p^{b/2}\sqrt{\log(c_0)/m}$. In a comparison with bounded $m$ and $1+\log c_D$ comparable to $\log c_0$, the coefficient cost permitted by a contradiction would therefore be below the scale $p^{b/2}$ when measured against raw CM points of root height $O_F(\sqrt{1+\log c_D})$. The best possible $\ell^1$ cost in (2) and (7), using only $p$-power denominators on this given actual orbit, is instead of order $|G|p^b=p^{3b+O_p(1)}$ before expanding its trace. Taking absolute values in that expansion contributes the additional factor $T_D$. This leaves $5b/2+O_p(1)+\log_p T_D$ in the exponent of that triangle-inequality upper estimate. The upper estimate (8) leaves $3b/2+O_p(1)+\log_p T_D$ on the root-height scale. If the conductor factors or count are not comparable as stipulated, keep their explicit ratio $\sqrt{m(1+\log c_D)/\log c_0}$ in these comparisons.

These comparisons distinguish bounds on coefficients from bounds on an actual elliptic point. For a real character decomposition the exact height of $AP/n$ is the sum of $|\widehat A(\chi)/n|^2$ times the nonnegative Néron–Tate weights of the individual components of $P$, using conjugate pairs in the real space. Formula (6) is unweighted. It does not lower-bound those individual elliptic weights, even when every component is active. Genuine improvement might use their distribution, a large prime-to-$p$ index for the integral point lattice, or different generating points. Replacing a representative by a short expression in conjugates of this same generator with only $p$-power denominators is ruled out by (2); this conclusion alone does not establish finiteness at the original study primes.
