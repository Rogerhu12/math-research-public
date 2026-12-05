# Arbitrary fixed packets with a fifth-power tag

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

The fifth power in the [four-column construction](2026-12-05-a-common-nonzero-minor-with-four-original-columns-and-sixteen-local-factors.md) need not grow with the packet size. This note gives every fixed packet size and every ordinary splitting prime. It retains the original source, an actual common nonzero minor and all denominator costs.

Let $E:y^2=x^3+17$, $w=\int dx/(2y)$, $t=-x/y$, and let $g$ be the original rational elliptic primitive. Its unit Mellin branch has order at least two at zero. If the entire usual $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, its order is at least four. These are the original comparisons in the [four-sample note](2026-12-05-four-original-elliptic-samples-for-the-complete-test.md), using Coates--Liang--Sujatha, Theorem 2.5, Proposition 2.6 and (31)--(33), (37), and the rank and parity of this curve. [Primary source, Section 2](https://arxiv.org/pdf/0901.3832).

## One matrix for the whole ordinary prime window

Fix an integer $r\ge2$, set $\nu=\lceil r/6\rceil$ and $F=t^{6\nu}$, and define
$$
 f_j^v(n)=(6n)_{\underline{r-j}}[w^{6n}]v(w)\quad(n\ge0),
 \qquad f_j^v(n)=0\quad(n<0),\quad 0\le j\le r.
$$
Choose positive $M,\Delta$ with $M>2r\Delta+\nu$. Use the rows $(j,a)$ with
$$
 S_j=[-r\Delta+j(M+\Delta),\,r\Delta+jM]\cap\mathbf Z
$$
and delete $(0,0)$. The remaining second coordinates are pairwise distinct and their number is
$$
 R=\frac{3r(r+1)}2\Delta+r.
$$
Set $L(j,a)=6a+j$ and let $C$ be the least common multiple of all remaining $|L(j,a)|$. None of them is zero. Take $r$ prescribed main columns, indexed by $q=0,\ldots,r-1$, and $R$ available auxiliary columns, indexed by the remaining physical second coordinates $a'$:
$$
 U_{(j,a),q}=(C/L(j,a))^5 f_j^{g(2^q\,\cdot)}(a),
 \qquad V_{(j,a),a'}=f_j^F(a+\nu-a').
 \tag{1}
$$
All main functions are pullbacks of the same $g$ under fixed integer multiplication maps.

For all sufficiently large $\Delta$, there is a choice of $R-r$ auxiliary columns which, with all $r$ prescribed main columns, has nonzero rational determinant $D$. Every such choice, including the same single nonzero choice, satisfies for every sufficiently large prime $p=6h+1$ with $M\le h\le M+\Delta$:
$$
 v_p(D)\ge2r,\qquad
 \Sha(E/\mathbf Q)[p^\infty]\text{ infinite}\ \Longrightarrow\ v_p(D)\ge4r.
 \tag{2}
$$
The thresholds may depend on fixed $r$ and the fixed sources. These are lower bounds, not assertions that either is attained.

Indeed, order the second coordinates increasingly. The auxiliary matrix is lower triangular, since $F$ begins with $w^{6\nu}$. Its diagonal in type $j$ is $(6\nu)_{\underline{r-j}}\ne0$. Its columns span the full row space over $\mathbf Q$. By the [genuine pole calculation](2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md), $g$ has infinitely many nonzero coefficients, even on the fourth subsequence. Choose $r$ fixed distinct positive indices $n$ with $[w^{6n}]g\ne0$ and $6n\ge r$. They occur in $S_0$ for large $\Delta$. On these rows the main columns are a nonzero diagonal row scaling of $[2^{6nq}]_{n,q}$, a Vandermonde matrix. Their independence gives the required completion.

## Prefix integrality with no negative cutoff

Let $e=p-1$, $\pi\bar\pi=p$, and work in the unramified integral coefficient ring $I$ of the original ordinary formal group. Its formal period satisfies $\mathfrak b^e/\bar\pi\in1+pI$. Put
$$
 X_j^v(i,k)=\bar\pi^{-j}(jp)!\,f_j^v(i+jh+k),\qquad
 P_u^v(i,k)=p^{-u}\sum_{j=0}^u(-1)^{u-j}\binom uj X_j^v(i,k).
 \tag{3}
$$
All $P_u$, $u\le r$, are integral when $d=6(i+k)<p$, without a lower bound on $d$.

Here is a complete boundary check. Write $N=d+je$. When $N\ge r-j$, the factorial multiplier converting the derivative $D^Nv(O)$ to $X_j$ is
$$
 (jp)!/(jp+d-r)!.
 \tag{4}
$$
For $d\ge r$ this is the reciprocal of $\prod_{a=1}^{d-r}(jp+a)$; all its constant factors are units since $d<p$. For $d\le r$ it is the polynomial $(jp)_{\underline{r-d}}$. The latter is exactly zero when $N<r-j$, including the negative physical entries.

The integral Amice measure of each fixed source gives
$$
 D^Nv(O)=\mathfrak b^N\int_{\mathbf Z_p}x^N\,d\mu_v .
$$
On the unit domain, after extracting $\mathfrak b^d x^d$, the varying factor is $(\mathfrak b^e x^e/\bar\pi)^j$. Its binomial expansion for $0\le j\le r<p$ is filtered: modulo $p^r$, the degree-$a$ terms as a polynomial in $j$ have coefficients divisible by $p^a$. Formula (4) has the same property. Negative $d$ causes no problem in the unit integral.

Replacing the full measure by the unit restriction is legitimate to this precision at every boundary. If $N\ge r$, the omitted integral is in $p^rI$, and (4) is integral. If $0\le N<r$ and the term is eligible, then $N\ge r-j$. The denominator factorial in (4) has degree $N-r+j<r<p$, and its numerator has valuation $j$. The omitted integral has valuation at least $N$, so the error has valuation at least $N+j\ge r$. At $N=0$, eligibility forces $j=r$ and the factorial supplies all $r$ factors. No vanishing of the auxiliary unit mass is assumed. Thus the $X_j$ are filtered modulo $p^r$, and their $u$th differences are in $p^uI$. This proves (3), including when $r$ exceeds the first nonzero degree of a source. Compare the [common prefix note](2026-12-05-integral-full-minors-for-a-common-five-row-window.md).

For row $(u,a)$ let $i=a-uh$. All predecessors $(j,i+jh)$ lie in their $S_j$. Also $i\le r\Delta$, and each auxiliary shift is $k=\nu-a'\le\nu+r\Delta$, so $d\le6(2r\Delta+\nu)<p$. Main columns have shift zero.

Temporarily use bare main columns and auxiliary columns multiplied in each physical row by $L^5$. At a predecessor the tag is $(6i+jp)^5$, another filtered polynomial, so the same prefix operation is integral. The removed $(0,0)$ row is zero in both groups of columns. The row transformation is triangular by type, with unit diagonal $\bar\pi^{-u}(up)!/p^u$. Its determinant is a unit; its off-diagonal coefficients need not be integral.

For each study prime the divisible labels are exactly $L(j,jh)=jp$, $1\le j\le r$. Indeed $|a-jh|\le r\Delta$, so $|L-jp|<p$, and $j<p$. Each has valuation one. Hence $v_p(C)=1$ and $\sum v_p(L)=r$. The determinant in (1) differs from the temporarily tagged determinant by $C^{5r}/\prod L^5$, a local unit.

## The central wedge and the fixed fifth power

On the $r$ central prefix rows $(u,uh)$, multiply row $u$ by $p^{u-5}$, undo the signed binomial difference matrix on $j,u=1,\ldots,r$, and divide row $j$ by the unit $j^5$. The $j=0$ summands were zero. These are exact operations, also for $u>5$, where the first step multiplies by a power of $p$. The valuation of the old determinant is
$$
 5r-\frac{r(r+1)}2
 \tag{5}
$$
plus the new valuation. Other rows stay integral. On the selected rows the auxiliary columns become $X_j^F(0,k)$. The main columns become
$$
 Y_{j,q}=
 \prod_{a=1}^{r-1}(pj-a)
 (\mathfrak b^e/\bar\pi)^j 2^{qje}
 \frac{\mathcal M(je)}{(pj)^4}
 (1-\pi^{je+1}/p)^{-1}.
 \tag{6}
$$
This follows directly from the physical main summand
$\bar\pi^{-j}(jp)_{\underline r}2^{qje}D^{je}g(O)$. In particular the tag leaves the same fourth-order denominator for every $r$.

A vector on $j=1,\ldots,r$ is called filtered if modulo $p^{r-1}$ it is $\sum_{a=0}^{r-2}p^a Q_a(j)$ with integral $Q_a$ of degree at most $a$. Any $k$ such columns have every $k$-row minor in $p^{k(k-1)/2}I$. Expand in $1,j,\ldots,j^{r-2}$ and $p^{r-1}$ remainders; $k$ independent directions cost at least $0+1+\cdots+(k-1)$. The same statement applies when the other columns of a larger minor are merely integral.

If the Mellin order is at least $s$, for $s=2$ or $4$, then $\mathcal M(je)/(pj)^s$ is filtered. To justify the infinite Taylor tail, the coefficient of $z^n$ in
$$
 \mathcal M(z)=\int_{\mathbf Z_p^\times}\langle x\rangle^z\,d\mu_g
$$
has valuation at least $n-v_p(n!)$. After division by $p^s j^s$, the terms of degree below $r-1$ have the required factors. For all sufficiently large $p$ depending on $r$, every $n\ge s+r-1$ satisfies $n-v_p(n!)\ge s+r-1$; this follows at once from the factorial valuation formula, taking $p>s+r+1$. The tail is therefore in $p^{r-1}I$.

The other factors in (6) are filtered. The finite product has degree-$a$ coefficient divisible by $p^a$ and unit constant for $p>r$. Both exponential bases are in $1+pI$. The Euler factor is one to any required fixed precision for large $p$. The auxiliary columns are filtered by (3).

Under the infinite-primary hypothesis take $s=4$. All columns on the central rows are filtered. Laplace expansion on them gives $r(r-1)/2$ factors. With (5), this is
$$
 5r-\frac{r(r+1)}2+\frac{r(r-1)}2=4r.
$$

Unconditionally take $s=2$. Replace the main columns by successive differences in $q$, an integer unit-triangular change. Column $d$ acquires $(2^{je}-1)^d$, and $(2^{je}-1)/(pj)$ is filtered. Thus columns $d=0,1$ in (6) have valuations at least $-2,-1$, respectively. For $d\ge2$ the remaining extra factor is $p^{d-2}j^{d-2}$, so these columns are filtered. Noncentral rows remain integral.

A central minor containing both exceptional columns has valuation at least
$$
 -3+\frac{(r-2)(r-3)}2.
$$
With just one exceptional column, or neither, the lower bound is no smaller. For $r=2$ this is simply $-3$, with no filtered columns left. Adding (5) gives exactly
$$
 5r-\frac{r(r+1)}2-3+\frac{(r-2)(r-3)}2=2r.
$$
This proves both bounds in (2) for the same actual nonzero rational minor.

## Costs retained

For fixed $r$, the labels are $O_r(M)$ and the elementary Chebyshev estimate gives $\log C=O_r(M)$. The $r$ main multipliers in a determinant monomial cost at most $C^{5r}=\exp(O_r(M))$. The fixed dilations also cost $\exp(O_r(M))$. These constants are not asserted to be uniform as $r$ grows.

All source indices are $O_r(M)$. A fixed integral model and scaling of the derivation give a coefficient denominator bound of a fixed exponential times a factorial of degree $O_r(M)$. Separate entry clearing therefore yields only $O_r(RM\log(M+2))$ for the logarithmic determinant denominator. No net product-formula inequality follows from (2). An arbitrary nonzero completion can have further unconditional prime factors.

The result supplies arbitrary fixed packet sizes, the same fifth-power tag, and the complete ordinary residue class. A specified minor with a sufficiently small actual arithmetic and archimedean cost is still required for the main theorem. Increasing $r$ by itself does not supply that budget.
