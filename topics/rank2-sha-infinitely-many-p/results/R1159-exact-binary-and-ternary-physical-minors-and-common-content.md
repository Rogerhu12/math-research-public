# R1159 — Exact binary and ternary valuations of original Hankel minors and simultaneous Toda content

**已证明，中间结果。**

Use the three actual sections $U=S,H_3,H_5$ of $E:y^2=x^3+17$ in [R307, (3)](R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md). Put $\delta_U=1$ for $S$ and $\delta_U=0$ for $H_3,H_5$, and write $h_m=m![z^m]U$. For $e=0,1$, define
$$
 H_n^{(e)}=\det(h_{6(i+j+e)})_{0\le i,j<n}.
$$
Let $s_2(n)$ be the number of ones in the binary expansion of $n$. For every even $a\ge2$ let $s=(2^a-1)/3$. Then
$$
\begin{aligned}
 v_2(H_{s+1}^{(0)})={}&
 \sum_{j=0}^{s}\big(2v_2((6j)!)+s_2(6j)\big)-\delta_U(s+1),\\
 v_2(H_s^{(1)})={}&
 \sum_{j=0}^{s-1}\left(v_2((6j+2)!)+v_2((6j+4)!)
       +\frac{s_2(6j+2)+s_2(6j+4)}2\right)-\delta_U s. \tag{1}
\end{aligned}
$$
In particular both genuine scalar Hankel minors are nonzero for each source and each such $a$. For $M=6s+1=2^{a+1}-1$, R1149 factors the complete determinant at zero, up to sign and the unit $7^M$, as $H_{s+1}^{(0)}(H_s^{(1)})^5$. Therefore (1) gives the exact binary valuation of its physical leading coefficient. Together with R1152's binary content lower bound this implies
$$
 2\sum_{i<M}v_2(i!)\ \le\ v_2(\operatorname{cont} A_M)
 \ \le\ 2\sum_{i<M}v_2(i!)+O(M\log M),\qquad
 \boxed{\liminf_{N\to\infty}\frac{v_2(\operatorname{cont} A_N)}{N^2}=1.} \tag{2}
$$
The liminf in (2) concerns the same integral polynomial $A_N$, with scalar $7$ in all three sources.

## 1. An integral algebra indexed by binary digits

Work over $\mathcal O=\mathbf Z_2[\pi]$, $\pi^2=2$. Define $\mathcal B_u$ to consist of series $\sum_{n\ge0}c_n u^n$ with $v_2(c_n)\ge s_2(n)/2$. Its normalized monomials are $e_n=\pi^{s_2(n)}u^n$. If no carry occurs in $m+n$, one has $e_m e_n=e_{m+n}$; otherwise the coefficient multiplying $e_{m+n}$ is divisible by $\pi$. It follows that $\mathcal B_u$ is a ring, and its coefficientwise reduction in this basis is the degree-completed squarefree algebra on $X_i=\overline{\pi u^{2^i}}$, $i\ge0$, with $X_i^2=0$. The monomial $\overline{e_n}$ is the product of $X_i$ over the set bits of $n$. The same construction applies to the variable $z$ with generators $Z_i$. All formal infinite products below are finite in any prescribed degree.

Choose $r=\sqrt{17}\in\mathbf Z_2^\times$ and $u=-x/(y+r)$ on the branch through $O$. Direct substitution in the Weierstrass equation gives
$$
 X(u)=u^2 x=\frac{1+\sqrt{1+8r u^3}}2,\qquad
 z'(u)=\frac1{\sqrt{1+8r u^3}}.
$$
Set $b_j=(-2r)^j\binom{2j}{j}$, so $v_2(b_j)=j+s_2(j)$, and $z(u)=\sum_{j\ge0} b_j u^{3j+1}/(3j+1)$. We have
$$
 \overline X=1+X_0X_1,\qquad
 \overline{\pi z(u)}=X_0+X_2. \tag{3}
$$
For the first assertion, the $u^{3j}$ coefficient in $X$, $j\ge1$, has valuation $j+s_2(j)-1$. This equals $s_2(3)/2$ for $j=1$ and exceeds $s_2(3j)/2$ otherwise, since $s_2(3j)\le2s_2(j)$. For the second, $j=0,1$ give $u-ru^4$. For $2\le j\le5$, $j+s_2(j)-v_2(3j+1)$ equals respectively $3,4,5,3$, which is strictly more than $(s_2(3j+1)-1)/2$. For $j\ge6$ use $j+1-\log_2(3j+1)>\tfrac12\log_2(3j+1)$; this holds at $6$ and the difference increases thereafter.

Substitution is an isomorphism $\mathcal B_z\simeq\mathcal B_u$. In fact (3) and induction give
$$
 Z_i\longmapsto X_i+X_{i+2}.
$$
For the induction, pass from a representative $f=\pi z^{2^i}$ to $f^2/\pi$. If $f-g\in\pi\mathcal B_u$, then $(f^2-g^2)/\pi\in\pi\mathcal B_u$. On the indicated sum of the two lifted single-bit monomials, squaring and dividing by $\pi$ shifts both bits by one, and the mixed term vanishes after reduction. This proves integrality of all the generators, hence integrality of the substitution. In each ordinary degree the normalized substitution matrix is triangular with diagonal one, since $z=u+\cdots$; its inverse is integral degree by degree. On the completed squarefree algebras it sends $X_i$ back to $Z_i+Z_{i+2}+Z_{i+4}+\cdots$.

## 2. The exact leading part of the binary sigma factor

Write $H(u)=\sigma(z(u))^2/u^2$. For $\zeta=\sigma'/\sigma$ one has
$$
 \frac{d\,\zeta(z(u))}{du}
   =-\frac{1+(1+8ru^3)^{-1/2}}{2u^2},\qquad
 \zeta(z(u))=\frac1u-\frac12\sum_{i\ge1}\frac{b_i}{3i-1}u^{3i-1}.
$$
Its integration constant vanishes by the order-three symmetry or the expansion at $O$. Writing $\log H=\sum_{k\ge1}c_k u^{3k}$ and differentiating logarithmically gives
$$
 c_k=\frac2{3k}\left(b_k-\frac12\sum_{i=1}^k
                         \frac{b_i b_{k-i}}{3i-1}\right),\qquad c_1=-2r.
$$
For $k\ge2$,
$$
 v_2(c_k)>s_2(3k)/2. \tag{4}
$$
Indeed an explicit lower bound is
$$
 k-v_2(k)+\min\left(1+s_2(k),\
          \min_{1\le i\le k}\{s_2(i)+s_2(k-i)-v_2(3i-1)\}\right).
$$
For $k=2,3,4$ this gives at least $2,2,2$. For $5\le k\le11$ use $k-v_2(k)+1-\lfloor\log_2(3k-1)\rfloor$, giving lower bounds $3,2,4,2,6,6,7$ respectively. Each is strictly above $s_2(3k)/2$. For $k\ge12$ the bound $k-\log_2 k+1-\log_2(3k-1)$ exceeds $(1+\log_2(3k))/2$: comparison at $12$ and differentiation show the difference increases. This proves (4).

For $k\ge2$ put $v=v_2(c_k)\ge1$. A nonconstant coefficient of $\exp(c_k u^{3k})$ indexed by $j\ge1$ has valuation $(v-1)j+s_2(j)$, which is at least $v s_2(j)>s_2(3kj)/2$. Here $s_2(AB)\le s_2(A)s_2(B)$ by multiplication and carrying. Thus all these factors reduce to $1$ in $\mathcal B_u$. For $k=1$, the coefficient at $u^{3j}$ has valuation $s_2(j)$; equality with $s_2(3j)/2$ holds precisely when $j+2j$ has no carry, i.e. the set bits of $j$ have no neighboring pair. All surviving normalized scalar coefficients are units with residue one. Consequently
$$
 \overline H=\prod_{i\ge0}(1+X_iX_{i+1}). \tag{5}
$$

## 3. The actual sections and the top bit coefficient

For either reference, $U=H^{17}u^{34}P(x)$. The highest term of $u^{34}P(x)$ is $X(u)^{17}$. Each remaining term has the form $c\, u^{6h}X(u)^{17-3h}$, $1\le h\le5$, with $v_2(c)\ge4$ by the actual reference polynomial in R307. This is strictly greater than $s_2(6h)/2$. In the squarefree algebra the leading factor is therefore $1+X_0X_1$. As the $17$-th power of the product in (5) equals the product itself after reduction, the actual result is
$$
 \overline{H_3(z(u))}=\overline{H_5(z(u))}
       =\prod_{i\ge1}(1+X_iX_{i+1}). \tag{6}
$$

For $S$ use the integral multiple $2S$. Its first two terms apart from $H^{17}$ are $2u^6 X(u)^{14}$ and $-2(53\cdot17/7)u^{12}X(u)^{11}$. They have reductions $X_1X_2$ and $X_2X_3(1+X_0X_1)$. The other three terms, at $u^{18},u^{24},u^{30}$ times integral powers of $X(u)$, have scalar valuations $3,5,8$ respectively, strictly above half their digit sums. Multiplying by the factor $1+X_0X_1$ from (5) cancels the extra $X_0X_1X_2X_3$. Hence the original section gives
$$
 \overline{2S(z(u))}
    =X_2(X_1+X_3)\prod_{i\ge1}(1+X_iX_{i+1}). \tag{7}
$$

In the algebra on just $X_1,\ldots,X_a$, with all other generators set to zero, the coefficient of $X_1\cdots X_a$ in (6) is $1$ for even $a$. It counts the unique perfect matching of a path of even length in vertices. For (7), $X_1X_2$ leaves the uniquely matched interval of vertices $3,\ldots,a$, whereas $X_2X_3$ leaves vertex $1$ isolated (or vanishes if $a=2$). Thus the top coefficient is again $1$. Both (6) and (7) are independent of $X_0$. After converting to $z$, only $Z_i$ with $i\ge1$ occur. Truncation at $a$ commutes with the triangular change on these generators. This change preserves the number of factors in each exterior monomial and has diagonal one, hence preserves the top coefficient. For all three sources $U^\ast=2^{\delta_U}U$ lies in $\mathcal B_z$ and its normalized coefficient at $z^{2^{a+1}-2}$ is nonzero modulo $\pi$.

## 4. True paired minors and the physical Toda coefficient

Consider the full Gram of the actual $U^\ast(s+t)$ on the **even** indices $0\le i,j<2^{a+1}$, dividing the $i$-th row by $i!\pi^{s_2(i)}$ and the $j$-th column by $j!\pi^{s_2(j)}$ in the derivative presentation. Its entries are integral. Indeed for $n=i+j$ the ordinary Taylor coefficient is multiplied by $\binom ni$, of valuation $s_2(i)+s_2(j)-s_2(n)$. After dividing by the two $\pi$-weights, any entry with a binary carry vanishes modulo $\pi$. Without a carry the entry is the normalized coefficient of $U^\ast$ at the union of the two bit sets.

The row and column bit sets run over all subsets of $\{1,\ldots,a\}$. By Section 3 the complement pairs have residual entry one. Ordering by integer index, the antidiagonal consists of these pairs. Entries beyond the antidiagonal must have a carry (two disjoint subsets cannot sum past the sum of all the bits), so their residues are zero. The full square is invertible modulo $\pi$. As $U^\ast$ has only degrees divisible by six, the even residues $0,2,4$ modulo six pair only with $0,4,2$ respectively. Each resulting square must be invertible by the full invertibility. The $0$ square consists of $6j$, $0\le j\le s$. The $2$ and $4$ squares pair rows $6j+2$ and columns $6j+4$, $0\le j<s$, or the transpose. Restoring the factorials, the two $\pi$-powers and the row multiplier $2^{\delta_U}$ proves (1).

For (2) the physical factorization follows by reordering derivative indices modulo six. The scalar $7$ for the integral polynomial is a binary unit. Nonzero evaluation at the origin is precisely the coefficient $[x^{17M}]A_M$, since $\sigma(z)\sim z$ and $x(z)\sim z^{-2}$. Legendre's identity $v_2(k!)=k-s_2(k)$ and $s_2(k)=O(\log(M+1))$ give the asserted $O(M\log M)$ difference; the linear $k$ terms in the two factorial sums agree up to $O(M)$ since $M=6s+1$. R1152 provides the lower bound for every $M$, and the infinite family gives the matching liminf.

## 5. The ternary digit boundary on the same three sources

Let $\varpi^4=3$ and $\delta_U$ retain its meaning. For $a\ge1$ put $b=(3^a-1)/2$. Then
$$
\begin{aligned}
 v_3(H_{b+1}^{(0)})&=\delta_U(b+1)+2\sum_{j=0}^{b}
 \left(v_3((6j)!)+\frac{s_3(6j)-6j}{4}\right),\\
 v_3(H_b^{(1)})&=\delta_U b+2\sum_{j=0}^{b-1}
 \left(v_3((6j+3)!)+\frac{s_3(6j+3)-(6j+3)}{4}\right), \tag{8}
\end{aligned}
$$
where $s_3$ is the base-three digit sum.

Indeed, let $V(t)=3^{-\delta_U}U(\varpi t)$. By R1152's exact single-coefficient formula and Legendre's identity,
$$
 v_3([t^{6j}]V)=
 \begin{cases}
 s_3(j)/2 & U=H_3,H_5,\\
 (1+s_3(j-1))/2& U=S,\ j\ge1.
 \end{cases} \tag{9}
$$
For $S$ the constant vanishes. Each right-hand side in (9) is at least $s_3(6j)/4$: use $s_3(2j)\le 2s_3(j)$ for the references and $s_3(2j)\le2+2s_3(j-1)$ for $S$. At $j=b$, its first $a$ ternary digits are all $1$. The digits of $b-1$ have a single low $0$ followed by $a-1$ digits $1$. Thus both inequalities are equalities and the coefficient of $V$ at $t^{3^{a+1}-3}$ is a unit after division by $\varpi^{2a}$.

Take the Gram of derivatives of $V$ at zero with indices $i,j=0,3,\ldots,3^{a+1}-3$. Normalize each row by $i!\varpi^{s_3(i)}$ and each column analogously. The binomial factor has valuation $(s_3(i)+s_3(j)-s_3(i+j))/2$. The normalized matrix is integral, and any addition with a carry gives strictly positive valuation. On its antidiagonal the digits in positions $1,\ldots,a$ add without carries to $2$, giving a unit at every entry. Beyond the antidiagonal a carry is necessary, so the whole square is a unit determinant. The even-index and odd-index subsequences give two separate blocks because $V$ has only degrees divisible by six. Restoring the row and column factors, including $\varpi^{i+j}$ from the variable change and $3^{-\delta_U}$ from $V$, proves (8). The full factorization at $M=6b+1=3^{a+1}-2$ now gives its physical leading coefficient exactly.

For this family, $v_3(n!)=(n-s_3(n))/2$ shows that the complete physical valuation is $M^2/4+O(M\log M)$. R1152 gives the corresponding full coefficient-content lower bound $M^2/4-O(M\log M)$ at every $M$ by taking the minimum over its polynomial coefficients. It follows that
$$
 \liminf_{N\to\infty}\frac{v_3(\operatorname{cont}A_N)}{N^2}=\frac14. \tag{10}
$$

## 6. The common subsequence for the polynomial content at $2$ and $3$

For any prime $p$ the sequence $C_p(N)=v_p(\operatorname{cont}A_N)$ is convex in the integer variable $N$. The integral Toda right-hand side is a sum of multiples of two copies of $A_N$ or its integral derivatives, so
$$
 C_p(N+1)+C_p(N-1)\ge2C_p(N).
$$
Here the Gauss valuation is multiplicative and every $A_N$ is nonzero. Along the ternary sequence $T_j=3^j-2$, $j\ge2$, (8) and R1152 give $C_3(T_j)=T_j^2/4+O(T_j\log T_j)$. By convexity, if $N/T_j\to1$ along growing $j$, then $C_3(N)\le T_j^2/4+o(T_j^2)$. In fact, when $N\ge T_j$, bound the graph by the chord from $T_j$ to $T_{j+1}$; for $N\le T_j$ use $T_{j-1}$ and $T_j$. The absolute chord slopes are $O(T_j)$ and $|N-T_j|=o(T_j)$. The uniform lower bound from R1152 gives equality up to $o(N^2)$.

As $\log 4/\log3$ is irrational, there exist unbounded pairs $k,j$ with $|\log2+k\log4-j\log 3|\to0$ by density of irrational rotations. Thus $N=2\cdot4^k-1$ satisfies $N/(3^j-2)\to1$. These $N$ are binary sizes from (2), so for all three actual sources simultaneously
$$
 \frac{C_2(N)}{N^2}\longrightarrow1,\qquad
 \frac{C_3(N)}{N^2}\longrightarrow\frac14.
$$
This joint statement is about the full coefficient gcd on the same sizes. The two formulas for exact physical coefficients retain their separately specified size families.
