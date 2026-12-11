# Divided powers beyond the coefficient prime and the endpoint dispersion of true poles

Work on the double-zero branch of [the true pole calculation](R2119-beyond-linear-dispersion-of-true-poles-from-the-two-small-levels-alone.md). Thus the original non-CM exceptional pair $(E,p)$ has all the indicated binary and ternary Kummer classes zero. Put $J=A/B$, $H=h(J)$, $n_q=-v_qJ$ at true poles. Retain the projective vectors $[\theta_1:\theta_2:\theta_3]$ of that calculation with $\theta_3\ne0$ and $(\theta_1,\theta_2)\ne(0,0)$, in its fixed charts. Put
$$
                    M=\min\{p^2,(pH/\log p)^{2/5}\}.
$$

**Theorem.** For sufficiently large $p$, in any one chart and at any one retained projective vector, the sum over its rational poles satisfies
$$
                   \sum_q n_q\log q\ll H/M.                          \tag{1}
$$
Consequently there are $\gg M$ different vectors and different rational primes, even requiring the full splitting, $q\equiv1\bmod6p$ and $6p\mid n_q$ of [the split pole theorem](R2119-split-poles-and-the-absence-of-short-joint-binary-ternary-phase-relations.md). In particular
$$
                            H\gg p^{7/3}\log p.                       \tag{2}
$$
For $H\ge p^4\log p$ a positive proportion of the entire projective plane is needed. No restriction on $p\bmod3$ occurs.

The previous [multiscale argument](R2119-a-multiscale-taylor-argument-for-all-three-fibers-on-the-double-zero-branch.md) used Taylor orders below $p$. Here the two rows at the cusp give rank through a constant times the size of the residue box, up to order comparable to $p^2$. We only use the large-order rank over characteristic zero for the height argument.

## 1. The local coefficients

Use the parameter $T$ and columns of §2 of the true pole calculation:
$$
 \mathcal F_a(T)=\prod_{i=1}^3 f_i(T)^{a_i/p},\qquad
 \sum a_i\log f_i(T)=\ell(a)T^2+b(a)T^3+\cdots ,
$$
where $\ell=(1-\omega,1-\omega^2,0)$ and $b=(0,0,-b_0)$ with $b_0\ne0$. The three units have constant term one and no linear term. Take a prime above $p$ where $(\ell,b)$ has rank two on the residue plane $\theta^\perp$ as there. Work in a finite local extension containing $p^{1/6}$, with valuation $v(p)=1$, and write bars for residue classes. The field of the unscaled log coefficients is unramified at $p$. If $l_j(a)$ denotes the coefficient in degree $j$, then
$$
                                v(l_j(a))\ge-v_p(j)
$$
by integrality of the logarithmic derivatives.

For a series $P(x)$ now record coefficient $j$ as $\lfloor j/2\rfloor![x^j]P$. Say it is integral in these coordinates if all these entries are integral. This convention is multiplicative in the following sense: the product of two integral series is integral and its reduction in these coordinates depends only on their reductions. Indeed the ratios of the output factorial to the two input factorials are integers by the floor inequality. For ordinary integral coefficients the same holds, and conversion to the factorial coordinates is integral.

At $T=p^{1/2}x$ the columns are integral in factorial coordinates, with reduced entries
$$
       [2k]\longmapsto\bar\ell(a)^k,\qquad [2k+1]\longmapsto0
                              \qquad(k\ge0).                         \tag{3}
$$
In fact the quadratic exponential has exactly this formula before reduction with $\ell(a)$ for its parameter. Every log term of degree $j\ge3$ after substitution and division by $p$ has valuation at least $j/2-1-v_p(j)\ge j/6$ for large $p$. Its whole positive-degree exponential tail therefore has ordinary coefficient valuations at least $j(1/6-1/(p-1))$ in degree $j$, using the factorial bound in the exponential series. The same **ordinary** estimate holds for the whole exponential if $\bar\ell(a)=0$, since then $v(\ell(a))\ge1$.

## 2. A polynomial space inside each color

Take a set of exponents distinct modulo $p$ in the plane, all of one color $c=\bar\ell(a)$. There are at most $p$ of them and the values of $\bar b$ are distinct. Select any $m\le\lfloor p/100\rfloor$ among them, with representative $a_0$ one of the selected elements. Consider the relative columns $\mathcal F_{a-a_0}$. Put $D=3(m-1)$. At $T=p^{1/3}x$, through degree $D$, they are integral with reductions
$$
                           \exp(\bar b(a-a_0)x^3).
$$
Here $D<p$ and the quadratic log coefficient is divisible by $p$ before the scaling. Rows $0,3,\ldots,D$ give an invertible matrix by Vandermonde. In particular for a combination with minimum coefficient valuation zero the prefix through $D$ has a unit entry.

Change the scale to $T=p^{1/2}x$. Such a combination now has a prefix entry of valuation at most $D/6$. By the ordinary estimate after (3), every degree $j>D$ has valuation at least
$$
                    j(1/6-1/(p-1))>D/6 ,
$$
since $6(D+1)<p-1$. Thus over the local field any nonzero combination has strictly smaller minimum valuation on the prefix than on the tail. The intersection of the prefix span with the integral lattice is saturated of rank $m$, so it has $m$ independent reductions, by elementary divisors over the valuation ring. The tail disappears on reducing those integral combinations. We obtain $m$ independent ordinary reduced polynomials of degrees at most $D$. The argument applies also when $m=1$.

Choose a basis of these polynomials with distinct highest degrees. Square their lifted series and multiply each by $\mathcal F_{a_0}$ at the same scale. Before reduction these are linear combinations of columns with exponents $a+a'-a_0$. For a reduced polynomial $P$ of highest degree $r$, write $Q(u)$ for the even part of $P(x)^2$ in $u=x^2$. It has degree exactly $r$, and $2r\le2D<p$. By (3) the even factorial entries of the resulting column, at all $k\ge0$, are
$$
             \sum_{j=0}^{\min(k,r)} Q_j\, k(k-1)\cdots(k-j+1)c^{k-j},
                        \qquad Q(u)=\sum Q_j u^j .                  \tag{4}
$$
The empty product is one. This equality holds in the residue field even at $k\ge p$ by the integer convolution rule. In particular it does not require division by $k!$ in that field.

## 3. Full rank by orders in characteristic zero

Let $\mathcal A$ be a box of these lattice exponents,
$$
     \{a\in[-L,L]^3\cap\mathbf Z^3:\theta\cdot a=0\bmod p\},
              \qquad L<p/2,\qquad L^2/p\longrightarrow\infty .
$$
Write $N=|\mathcal A|\gg L^3/p$ by pigeonholing differences. For each $1\le s\le N$ start with any $s$ of the columns and in each occurring color retain $m_c$ up to the cap $\lfloor p/100\rfloor$, taking the smaller of that cap and the available number. Thus $\sum m_c\gg s$. Put $D_c=3(m_c-1)$ and $R=\sum_c(D_c+1)\le3s$.

On $k=0,\ldots,R-1$ all the ordinary derivative evaluations at $c$ of orders $0,\ldots,D_c$ are independent as rows on the monomials $1,X,\ldots,X^{R-1}$. Indeed all the derivative orders are less than $p$ even if $R$ is larger. A polynomial in the kernel is divisible by $\prod_c(X-c)^{D_c+1}$ and must vanish. Formula (4) gives independent combinations inside each block by their distinct highest derivative orders. Hence the original characteristic-zero column space with exponents in $\mathcal A+\mathcal A-\mathcal A$ has rank $\gg s$ through degree $6s$. This follows by the integral scaled minor, since over characteristic zero the row factorials and rescalings are invertible. No independence of factorial reductions under arbitrary changes of scale is claimed.

Take the ordinary vanishing orders in characteristic zero of this space through degree $N$. Their number in each prefix through $n\le N$ is $\gg n$ for $n\ge6$ by the preceding argument with $s=\lfloor n/6\rfloor$ and echelon reduction. Orders zero, two and three are present: $\mathcal A$ spans the residue plane because a line contains at most $2L+1$ box elements, and the quadratic and cubic rows are independent on that span. Take linear combinations after subtracting the constant column.

As in §2 of the multiscale argument, add the formal order one to this set. It now has positive density in every positive prefix, so a bounded number of sums covers $[0,N]$. Indeed the prefix lower densities $a,b$ for sets containing zero give at least $a+(1-a)b$ in their sum by filling each gap of the first set from its left endpoint using the second, including the final gap. Once the density is greater than one half, two more copies by reflection cover every prefix endpoint. Doubling each order of a summand is achieved by squaring, and the doubled formal order one is achieved by order two. This gives all even orders through $N$, and multiplication by order three gives the odd ones starting at three. Consequently lattice exponents of norm $O(L)$ give full Taylor rank on $0,2,3,\ldots,N$ over characteristic zero.

## 4. Height balance

Choose $L=\lfloor c\sqrt M\rfloor$ with $c>0$ a sufficiently small absolute constant, and use only the orders through $n=\lfloor c' L^3/p\rfloor\le N$ for a small fixed $c'>0$. The earlier height lower bound $H\gg p^2\log p$ ensures $L^2/p\to\infty$. The choice gives
$$
                  n^2\log p\ll c^5 LH/p.
$$
Translate the exponent set from §3 by a sufficiently large fixed multiple of a lattice vector of length between $L$ and $2L$, available by taking multiples of a nonzero box vector. Full rank is unchanged. The valuation rows (4) of the true pole calculation ensure that for each pole $l$ there is a place above it at which all translated values have valuation at least $Ln_l/p$.

Solve on a full minor for a combination of these translated series equal to $-1$ through order $n$. Its simultaneous coefficient height with one is $O(n^2\log p)$ as in §5 there. This estimate still holds since $n\ll p^2$, so the common row clearing $C^{O(j)}p^j j!$ and the archimedean coefficient bounds have logarithms $O(j\log p)$ for $1\le j\le n$. These are the ordinary unscaled columns over the fixed coefficient field.

Adding one to the combination evaluated at the actual roots gives a nonzero algebraic number: otherwise the valuation lower bounds for translated values require coefficient height $\gg L\log B/p\gg LH/p$, impossible on choosing $c$ small. Its height is $O(LH/p)$ by the tuple estimate in §6 there. At every pole of the given class all the translated monomials agree with the centered analytic branches, by their residues and the lattice condition. Hence the valuation is at least $(n+1)n_q/6$ less the local coefficient loss. These losses sum with normalized logarithmic weights to $O(n^2\log p)$, and the fields have bounded degree. The product formula gives (1) since $n\asymp L^3/p$.

The retained split mass is $(1-o(1))H$ by the cited results. Choose one chart and vector at each such pole, using the bounded list of charts. Thus (1) forces $\gg M$ distinct primes and chart-vector pairs. Each costs at least $p\log(p-1)$, giving $H\gg pM\log p$. Substitution of either alternative for $M$ gives (2). This still allows the mass to be distributed over the full set of projective vectors.
