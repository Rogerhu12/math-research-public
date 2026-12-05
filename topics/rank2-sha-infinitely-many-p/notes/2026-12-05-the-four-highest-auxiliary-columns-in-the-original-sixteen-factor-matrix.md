# The four highest auxiliary columns can be removed in the original sixteen-factor matrix

Use exactly the common matrix of [the four original columns and sixteen local factors](2026-12-05-a-common-nonzero-minor-with-four-original-columns-and-sixteen-local-factors.md). In particular the four main columns use $g(2^q w)$ with $q=0,1,2,3$, the auxiliary function is $F=t^{24}$, $t=-x/y$, and the integer weights on the main rows are $(C/L(j,a))^5$. Write $V$ for the square lower triangular matrix of all auxiliary columns, $U$ for the four specified main columns, and let $n=4M+4\Delta$. Remove the four auxiliary columns at positions $n-3,n-2,n-1,n$. Call the resulting determinant $D_{\rm top}$, with either choice of ordering.

For $8\Delta+2<M$ and $\Delta\to\infty$, this specified determinant is nonzero for every sufficiently large such pair $(M,\Delta)$. It has all the unconditional and infinite-primary local factors of the preceding note. Its archimedean and finite sizes satisfy
$$
 \log^+|D_{\rm top}|=O(M),\qquad
 \log\operatorname{den}(D_{\rm top})=O(M\log M).
 \tag{1}
$$
The estimates below give an asymptotic for the four by four minor that proves the first assertion and the archimedean bound.

## A bound for the inverse of the auxiliary matrix

Write $\Lambda=\Omega\mathcal O_K$ for the period lattice, $K=\mathbb Q(\sqrt{-3})$, and use $u=w/\Omega$. Then $t(w)=\Omega t_0(u)$ with $t_0=-2\wp/\wp'$ for the lattice $\mathcal O_K$. On $|u|=1/8$, one has
$$
 |t_0(u)/u|<2.
 \tag{2}
$$
Indeed the open discs of radius $1/2$ centred at lattice points have disjoint interiors. For $m\ge1$ the annulus $m\le|\lambda|<m+1$ therefore contains at most $16m+8$ points, by enclosing the discs in the annulus with radii $m-1/2,m+3/2$. Consequently $\sum_{\lambda\ne0}|\lambda|^{-3}<48$, by integral comparison for $\sum m^{-2}$ and $\sum m^{-3}$. The lattice series for $\wp,\wp'$ give
$$
 |u^2\wp(u)-1|\le 3\cdot48/512=9/32,\qquad
 |-u^3\wp'(u)/2-1|\le (8/7)^3\cdot48/512<3/16 .
$$
For the first inequality use $|(1-u/\lambda)^{-2}-1|\le3|u/\lambda|$. These bounds hold throughout the disc and give (2).

Normalize $V$ by $\widetilde V_{a,a'}=\Omega^{24(a-a')}V_{(j,a),a'}$ at row $a\in S_j$. For a displacement $d=a-a'\ge0$ the entry is
$$
 v_j(d)=(24(d+1))_{\underline{4-j}}[u^{24(d+1)}]t_0(u)^{24}.
$$
Its diagonal $d_j=v_j(0)=(24)_{\underline{4-j}}$ is a positive integer. For positive $d$, Cauchy's estimate in (2) and $(24(d+1))_{\underline{4-j}}/(24)_{\underline{4-j}}\le2(d+1)^4$ give
$$
 |v_j(d)|/d_j\le2^{25}(d+1)^4\,8^{24d}.
$$
The original conductor generator is $f=34\sqrt{-3}$. Put $\rho=(2/|f|)^{24}$. Since $|f|>48$, one has
$$
 \sum_{d\ge1}\max_j\bigl(|v_j(d)|/d_j\bigr)\rho^d
 \le 2^{25}\sum_{d\ge1}(d+1)^4\,3^{-24d}
 \le 2^{30}3^{-24}<1/2.
 \tag{3}
$$
In the maximum the fraction is taken separately for each $j$. For the series bound, each term after the first is at most half the previous one. Scale row $a$ and column $a'$ by $\rho^a,\rho^{-a'}$, respectively, and divide each row by $d_j$. The strictly lower triangular part then has absolute row sums $<1/2$, for arbitrary omissions of physical positions between bands. Its inverse geometric series proves
$$
 |(\widetilde V^{-1})_{a,a'}|\le2\rho^{-(a-a')}\quad(a'\le a).
 \tag{4}
$$
For the last contiguous band $[4M,n]$, the inverse entries between points of that band equal $[X^{a-a'}]A(X)^{-1}$, where $A(X)=\sum_{d\ge0}v_4(d)X^d$. The triangular recursion only uses intervening positions, all of type four. Formula (3) also gives $A(X)\ne0$ on $|X|\le\rho$.

## Evaluation at the top of the last band

The [pole expansion of the original fourth subsequence](2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md) in the $u$ coordinate has a unique nearest orbit, the six units of $\mathcal O_K$ divided by $f$. Its nonzero weight will be denoted by $c$. Thus with $x=f^{24}$ one has
$$
 \Omega^{24a}b_{4a}=c x^a+O((\theta |x|)^a)
 \quad(a\ge1),\qquad 0<\theta<1.
 \tag{5}
$$
Indeed all remaining nodes have absolute value at most $\theta |x|$, and their residue weights times one power of their nodes are absolutely summable. Set $x_q=2^{24q}x$. The four $x_q$ are pairwise distinct; $\rho|x_q|\ge2^{24}$.

Write $Y=V^{-1}U$ and $\widetilde Y_{a,q}=\Omega^{24a}C^{-5}Y_{a,q}$. This last matrix is obtained by applying $\widetilde V^{-1}$ to the normalized main values $\widetilde U_{a,q}=\Omega^{24a}C^{-5}U_{a,q}$. The latter vanish for nonpositive $a$. For positive $a$ they have absolute value $O(|x_q|^a)$ uniformly across row types, by (5) and
$$
 \widetilde U_{a,q}=\frac{(24a)_{\underline{4-j}}}{(24a+j)^5}
                 2^{24qa}\Omega^{24a} b_{4a}.
$$
All bands before the last have $a'\le n-M$. For $a=n-l$, $0\le l\le3$, their total contribution to $\widetilde Y_{a,q}$ is
$$
 O\bigl(|x_q|^a(\rho|x_q|)^{-(M-3)}\bigr)
$$
by summing (4) as a geometric series. On the last band, with $\alpha_d=[X^d]A(X)^{-1}$, the exact remaining contribution is
$$
 \sum_{d=0}^{a-4M}\alpha_d\,
 \frac{2^{24q(a-d)}\Omega^{24(a-d)}b_{4(a-d)}}{(24(a-d)+4)^5}.
$$
For each fixed $d$, dividing this summand by $c(24n)^{-5}x_q^a$ gives $\alpha_d x_q^{-d}(1+o(1))$ by (5). The tails are dominated by a constant times $(\rho|x_q|)^{-d}$ by (4), since $a-d\ge4M$ and $n/(4M)\le9/8$. As $\Delta\to\infty$, the upper summation index tends to infinity. It follows that
$$
 \widetilde Y_{n-l,q}
 =c(24n)^{-5}x_q^{n-l}
       \left(A(x_q^{-1})^{-1}+o(1)\right)\qquad(0\le l\le3).
 \tag{6}
$$
The four limits $A(x_q^{-1})^{-1}$ are nonzero. Factoring $c(24n)^{-5}x_q^n/A(x_q^{-1})$ from each column in the four by four determinant leaves a limiting Vandermonde at the four distinct $x_q^{-1}$. On the other hand, elementary column elimination gives the exact equality up to sign
$$
 D_{\rm top}=\pm \det(V)\det(Y_{n-l,q})_{0\le l,q\le3},
 \qquad \det(V)=\prod_{(j,a)} d_j .
$$
This proves the eventual nonvanishing of the specified minor. Each of the four factors due to undoing the normalization is at most $\exp(O(M))$ in absolute value, by $\log C=O(M)$ and $n=O(M)$. The same is true of $\det(V)$, as the $d_j$ are fixed and the number of rows is $O(M)$. Equation (6) gives the first estimate of (1).


## Column differences and the lower boundary

There is also a scalar form of the infinite-primary condition. Write $\Delta_q^dY_{a,0}=\sum_{l=0}^d(-1)^{d-l}\binom dlY_{a,l}$ for the differences of the four actual columns. Throughout the same window,
$
 \Sha(E/\mathbb Q)[p^\infty]\ \text{infinite}
 \quad\Longrightarrow\quad
 Y_{a,0}\in p\mathbb Z_p,\qquad
 \Delta_q^dY_{a,0}\in p^5\mathbb Z_p\quad(1\le d\le3)
 \tag{7}
$
at every physical position $a$. To see this, restore the auxiliary position and column $a=0$, assigning zero to all four main entries there. The full triangular solution for $Y$ vanishes at every nonpositive $a$, since the main entries do. The restored coordinate is consequently zero and the old positive coordinates are unchanged. The matrix $T$ of normalized prefixes from the preceding note now applies to the whole bare auxiliary matrix without a missing predecessor. The matrix $TV$ has integral entries and unit determinant, because both $\det T$ and the diagonal product of $V$ are units. Thus integrality and congruences of complete columns of $TU$ pass to $Y=(TV)^{-1}TU$.

At a prefix with fine position $i=a-mH\ne0$ one has $|24i|<p$. The multiplier $C^5/(24i+jp)^5$ is $p^5$ times a filtered function of $j$, meaning that modulo $p^4$ its coefficient of $j^k$ is divisible by $p^k$. The untwisted source summands have the same filtration established in the preceding note. The normalized prefix therefore belongs to $p^5$.

At $i=0$, after division by $C^5$ the physical main summand for $j>0$ is
$
 \prod_{u=1}^3(jp-u)(\mathfrak b^e/\bar\pi)^j2^{qje}
     \frac{\mathcal M(je)}{(pj)^4}(1-\pi^{je+1}/p)^{-1}.
$
If the whole primary group is infinite, omit the Euler factor at an error in $p^4$ and extend the remaining expression to $j=0$ by the actual zero of order at least four. The same Mellin coefficient proof as in the preceding note, retaining one more term, gives its filtered expansion through $p^4$. For $d\ge1$, taking the column difference replaces $2^{qje}$ by $(2^{je}-1)^d$, which vanishes at $j=0$. The restored zero entry is thus exactly the needed value. The $m$th finite difference has valuation at least $m$, so multiplication by $C^5p^{-m}$ leaves $p^5$. For $d=0$, the missing extended value costs at most $p^{-m}$, leaving $p^{5-m}$ and hence $p$ at all four centres. This proves (7). With only the unconditional double zero, $d=3$ already gives the same $p^5$ bound: the three powers of $2^{je}-1$ cancel the remaining pole of order two and preserve a zero at $j=0$. The other differences in (7) use the full infinite-primary implication.

For $d=1,2$ put $y_{b,d}=C^{-5}\Delta_q^dY_{b,0}$. Since $v_p(C)=1$, (7) gives $y_{b,d}\in\mathbb Z_p$ for a window prime satisfying that implication. The exact equation $VY=U$ on the last band gives the following two expressions, valid for every $4M\le a\le n$:
$
 \begin{split}
 z_{a,d}
  &=(24a+4)^5\sum_{4M\le b\le a} f_4^F(a-b+1)y_{b,d}\\
  &=(2^{24a}-1)^d b_{4a}
     -(24a+4)^5\sum_{b<4M} f_4^F(a-b+1)y_{b,d}.
 \end{split}
 \tag{8}
$
The second sum uses only the retained physical positions of types zero through three. This includes all the earlier positive bands, even when gaps separate them. In the first sum $24(a-b+1)\le24(4\Delta+1)<p$, so the auxiliary coefficients are integral at the window prime. It follows that $z_{a,d}$ is integral at every such infinite-primary prime.

The right side of (8) consists of the original dilated elliptic coefficients and finitely many shifts of coefficients of $F$, with an explicit polynomial in $a$. Thus the denominators of the five integrations suggested by $(24a+4)^{-5}$ have left the last band. Their effect on the earlier coefficients is retained in $y_{b,d}$. Since the positive earlier positions satisfy $b\le3M+4\Delta$, the denominator argument in the next section gives the single common bound $C^5 K_2^{3M+4\Delta}(48(3M+4\Delta))!$ for those coefficients. The absolute values of all earlier $y_{b,d}$ are at most $\exp(O(M))$ by (3)–(5) and the undoing of the $\Omega$ normalization. Formula (8) requires this entire boundary even after replacing each of its last-band entries by the right side. No denominator cancellation or rank reduction for that boundary is assumed.

## Only one factorial scale in each surviving column

Work in the original rational coordinate $w$. For $d=a-a'>0$ the auxiliary entry is an integral falling factorial times $[w^{24(d+1)}]F(w)$. As explained in the preceding note, the coefficient of order $N$ of any of the fixed source germs has denominator dividing $K^{N+1}N!$ for a fixed integer $K\ge1$. In particular the auxiliary entry at displacement $d$ has denominator dividing $K_1^{d}(48d)!$ for a fixed $K_1$. A nonzero main entry at $a'>0$ has denominator dividing $K_1^{a'}(24a')!$, since $(C/L)^5$ and the dilation multiplier are integers.

Expand a term of $V^{-1}U$ recursively along a strictly decreasing path from $a$ down to a nonzero main entry at $a'>0$. Each inverted diagonal divides a power of the fixed integer $\prod_j d_j$. The positive steps $d_i$ have sum $a-a'$. The multinomial divisibility gives
$$
 (24a')!\prod_i(48d_i)!\ \mid\ (24a'+48(a-a'))!\ \mid\ (48a)!.
$$
The number of diagonal factors is at most $a-a'+1$. Thus there is a fixed integer $K_2$ such that every path term, and hence their sum $Y_{a,q}$, has denominator dividing $K_2^a(48a)!$ for $a>0$. The four surviving rows have $a\le n$, and $\det(V)$ is integral. Therefore $\operatorname{den}(D_{\rm top})\mid [K_2^n(48n)!]^4$, proving the second estimate of (1).

For any fixed $\varepsilon>0$, the same argument permits $(48n)!$ to be replaced by $\lfloor(24+\varepsilon)n\rfloor!$ at the cost of changing $K_2$. Indeed $24(d+1)\le\lfloor(24+\varepsilon)d\rfloor$ for $d\ge24/\varepsilon$, and the finitely many smaller $d$ need only a fixed exponential factor. Superadditivity of the integer part combines all the step factorials. This refinement continues to have logarithm of order $M\log M$. The conditional local factors over one window contribute at most $O(M)$ to the logarithm, by the Chebyshev estimate. No bound here puts the actual unconditional valuations of this minor below twenty or eliminates the factorial cost.