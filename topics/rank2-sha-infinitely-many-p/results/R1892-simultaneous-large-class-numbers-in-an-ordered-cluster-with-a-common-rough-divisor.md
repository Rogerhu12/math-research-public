# R1892 — Simultaneous large class numbers in an ordered cluster with a common rough divisor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-simultaneous-large-class-numbers-in-an-ordered-cluster-with-a-common-rough-divisor.md)。以下保留全部证明正文。

# Simultaneous large class numbers in an ordered cluster with a common rough divisor

For any fixed $m\ge2$ and $\epsilon>0$ there are fixed positive slopes $d_1<\cdots<d_m<(1+\epsilon)d_1$, with $d_1$ arbitrarily large, and a constant $\delta>0$ such that the following holds for unbounded squarefree $n$:
$$
 \begin{gathered}
      p\mid n\Longrightarrow p\ge n^\delta,\qquad
      q_i=d_i n-1\ \text{are all prime},\qquad
      q_i\equiv -1\bmod120,\quad q_i\equiv1\bmod7,\\
           \left(\frac{-q_j}{q_i}\right)=-1\quad(i<j),\qquad
           \min_j\frac{h(-q_j)}{\sqrt{q_j}}\gg\log\log\log n.      \tag{1}
 \end{gathered}
$$
Here $h$ is the class number for the fundamental discriminant shown. Thus one can use **every smaller prime simultaneously** as an inert logarithm prime for the field ramified at a larger one, with its class number larger than any fixed multiple of the square root. This removes the square-root threshold in mixing between two sets of actual rational CM sources.

## 1. Slopes and a progression of polylogarithmic modulus

Take $k$ sufficiently large for $m+1$ primes in the [rough tuple argument](../notes/2026-12-11-bounded-orders-on-simultaneous-prime-tuples-and-exact-differences-in-ring-class-fields.md) using Maynard's theorem with density parameter $1/2$. We start with $k-1$ candidate slopes. Put $a_i=A+7^{2i}$ with $A\equiv1\bmod7$ a fixed integer so large that their ratio is below $1+\epsilon$. Take $d_i=L a_i$ with $L\equiv2\bmod7$ divisible by $120$, all primes up to $k$ other than $7$, and every prime other than $7$ dividing any $a_i$ or any nonzero difference $a_i-a_j$. Enlarge $L$ in the same progression at will.

For $n\equiv1\bmod7$ the congruences of (1) follow. If $i<j$ and both outputs are primes, then
$$
             -q_j\equiv (a_i-a_j)/a_i\bmod q_i .
$$
The absolute value of this ratio has symbol $+1$. Indeed the exponent of $7$ is even, and at every other prime in it $q_i$ is $-1$ modulo the conductor of the corresponding positive quadratic character (using $8$ at two). The remaining negative sign gives (1). This is also consistent with exactly one orientation for each pair by reciprocity.

Set $z=\log\log X$, $M=\prod_{l\le z}l$ over primes. Thus $M\le(\log X)^2$ for large $X$. Take $n=Mt+b$ with $1\le b\le M$, $b\equiv1\bmod7$, and require for all $l\le z$ other than $7$
$$
 b\not\equiv0\bmod l,\qquad
        1-d_i b\text{ a nonzero square modulo }l\quad\text{for all }i.
$$
At primes dividing $L$ this is automatic for units. At the remaining primes the nonzero linear factors have distinct roots. Expanding the product of the quadratic-residue indicators and using the Weil bound on each nonempty product gives $l/2^{k-1}+O_k(\sqrt l)$ choices, including an $O_k(1)$ correction for forbidden roots and zero. Include all small primes below this positivity threshold other than $7$ in $L$ from the start. The Chinese remainder theorem gives $b$, and the condition at two actually gives the character value $+1$ by the multiple of $120$.

Apply [Maynard, Theorem 3.1 and Section 6](https://arxiv.org/pdf/1405.2593) on $X\le t<2X$ to $Mt+b$ and $d_i(Mt+b)-1$. At $l\mid M$ no form vanishes, including at seven. At larger primes use the number of roots. All forms are primitive since prime factors of the fixed slopes are also absent from the corresponding constants. The slopes and intercepts are polylogarithmic. For the distribution hypothesis use $\theta=1/3$ and $B=1$ as in the rough tuple argument. Multiplying running moduli by one slope preserves the Bombieri–Vinogradov range with any fixed logarithmic savings. For the main-term correction use Siegel–Walfisz at the polylogarithmic slope, summing the reciprocal totient ratios with logarithmic loss. This gives the same density lower bound and uniform hypotheses with $\alpha=1$.

Consequently $\gg_k X/(\log X)^k$ inputs give at least $m$ prime outputs among the $d_i n-1$, with every form free of prime factors below $X^\rho$ for a fixed $\rho>0$. A repeated prime in $n$ on these inputs costs $O(MX^{1-\rho}+\sqrt{MX})$ even counting all integers up to $3MX$. We can use $\delta=\rho/2$.

## 2. Controlling the middle primes on these same inputs

Take $B_0>k+10$ fixed and $Z=(\log X)^{B_0}$. For each of the original slopes write
$$
           S_i(t)=\sum_{z<l\le Z}\frac1l
                     \left(\frac{1-d_i(Mt+b)}{l}\right) .
$$
The sum is over primes. For large $X$ all these linear functions are nonconstant at the respective primes. For $r=\lceil\log\log X\rceil$ the average of $S_i^{2r}$ over the input interval is bounded by
$$
                 \left(2r\sum_{l>z}l^{-2}\right)^r
                  + O\left(X^{-1} Z^{2r}(1+\log Z)^{2r}\right).
$$
Indeed replace each term of the expansion by its complete average over the product of its distinct primes. A prime of odd multiplicity gives zero. For even multiplicities count by pairings, and use the displayed period bound for the incomplete remainder. Since the prime sum is $O(1/(z\log z))$, this is $o((\log X)^{-C})$ for **every fixed** $C$. Thus outside a negligible set of inputs all the $S_i$ have absolute value at most one. At prime outputs $w$ we obtain
$$
       \prod_{l\le Z}(1-\chi_{-w}(l)/l)^{-1}\gg\log z              \tag{2}
$$
by Mertens' theorem, the small-prime prescriptions and the absolutely summable higher powers. The single exceptional Euler factor at $7$ is harmless.

## 3. A short Euler product suffices outside a small exceptional set

Here is an elementary mean-square justification for replacing (2) by $L(1,\chi_{-w})$, detailed because the surviving set is thin. Use $Y=C_0 X(\log X)^2$ large enough to cover all outputs and $T=Y^{3/5}$. For prime $w\equiv-1\bmod120$ in range, both expansions can be restricted to odd integers with the same factor $2$ taken out. Truncate the odd Dirichlet series at $T$ with error $O(\sqrt Y\log Y/T)$ by Pólya–Vinogradov and partial summation, subtracting the even terms. In the finite product the tail past $T$ is $o(1)$ absolutely by Rankin's bound
$$
             T^{-\alpha}\prod_{l\le Z}(1-l^{-1+\alpha})^{-1},
                     \qquad \alpha=1/(2B_0).
$$
The product has logarithm $O_{B_0}(Z^\alpha)=O_{B_0}(\sqrt{\log X})$.

The remaining difference divided by two is the sum over odd $u\le T$ having a prime factor above $Z$ of $(-w/u)/u$, with the Jacobi symbol. Bound its second moment over **all integers** $1\le w\le Y$. For nonsquare $uv$, the character sum is $O(\sqrt{uv}\log(2uv))$ by the same inequality, valid also for the imprimitive character (or by removing the extra prime factors by inclusion-exclusion). These terms total $O(T\log(2T))$ after weighting. For square $uv$, write $u=h a^2$, $v=h b^2$ with $h$ squarefree. If $h$ has a prime factor exceeding $Z$, summing $h^{-2}$ gives $O(1/Z)$. Otherwise both $a,b$ exceed $Z$ and their two inverse-square tails cost $O(1/Z^2)$. Thus the moment is
$$
                         O(Y/Z+T\log(2T)).
$$
It follows that absolute error exceeding one costs $o(X/(\log X)^k)$ inputs for each slope by injectivity. The class number formula $h(-w)=\sqrt w L(1,\chi_{-w})/\pi$ now proves the final bound of (1). Pigeonhole the finite set of successful slope subsets to keep the same $m$ slopes on an unbounded sequence.

## 4. Mixing on the rational marked set

Take $w=q_j$, $q=q_i$, $i<j$. Use the marked supersingular graph of level $N=24300$ at $w$. Let $\mathcal R_w$ be the entire reduction orbit for the maximal order of discriminant $-w$ with one fixed marking root. It has $h(-w)$ distinct rational marked sources. Indeed the ramified lifting bijection labels sources by the endomorphism of square $-w$ with the indicated marking. Such a degree-$w$ endomorphism is Frobenius followed by a marked isomorphism, giving rationality. There are only two possible isomorphisms since the marked automorphisms are scalar signs, and only one sign has the specified unit root.

For any fixed number of subsets of $\mathcal R_w$, each of size at least a fixed positive proportion, all but $o(|\mathcal R_w|)$ sources **in $\mathcal R_w$** have a $q$-neighbor in each subset. Indeed the adjacency has constant degree $q+1$ and nonconstant norm at most $2\sqrt q$ by Jacquet–Langlands and Deligne. The marked automorphism counts are constant. With $V\asymp_N w$ vertices and a target set of size $H$, the number of vertices missing it is at most
$$
                          \frac{4q V^2}{(q+1)^2 H}
                              \ll_N \frac{w}{H}.
$$
For the stated sets the missed proportion among the specified sources is $O_N((\log\log\log n)^{-2})$, with constants also depending on the fixed proportions and slopes. In fact the same estimate holds for seeing less than half the expected edge count, with four times the bound.

On rational targets $f(y)=2[d_w]Y(y)$ in the [rational projection](../notes/2026-12-11-the-common-squarefree-modulus-on-a-fixed-genus-and-the-rational-frobenius-projection.md) has fibers bounded by $4d_w^2\deg Y$. Partition the attained values into any fixed number of groups of comparable total multiplicity. Almost every source of this specific orbit then sees at least that many distinct values, and the number required may tend slowly to infinity by a diagonal choice. This controls actual summands on the same source and target orbit. A nonzero first logarithmic moment of their full neighbor and source sum is still required.
