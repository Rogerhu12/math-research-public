# A fourth difference of five fixed Hankel rows on both sides of the centre

For the original $E:y^2=x^3+17$, $g$, $w$ and $b_n=[w^{6n}]g(w)$ use the [four original samples](2026-12-05-four-original-elliptic-samples-for-the-complete-test.md). Write $G_N=D_\varpi^Ng(O)$ for $N\ge0$, and $(x)_{\underline{k}}=x(x-1)\cdots(x-k+1)$ with empty product one. For $j=0,\ldots,4$ define five rational sequences, independent of every study prime, by
$$
 f_j(n)=(24n)_{\underline{4-j}} b_{4n}\quad(n\ge0),\qquad f_j(n)=0\quad(n<0).
$$
At $p\equiv1\bmod24$ sufficiently large, choose the original split place with Frobenius generator $\pi$ and $\pi\bar\pi=p$. Set $e=p-1$, $h=e/6$, $H=e/24$, and $A_{j,p}=(jp)!/p^j$, a $p$-adic unit. For $r\in\mathbb Z$ put $d=24r$ and
$$
 \mathscr D_p(r)=\sum_{j=0}^4(-1)^{4-j}\binom4j
       \bar\pi^{-j} A_{j,p}\,p^j f_j(r+jH).
$$
Then throughout the two-sided window
$$
 -e+4\le d<p\qquad\Longrightarrow\qquad
 \mathscr D_p(r)\in p^4\mathbb Z_p .
 \tag{1}
$$
If the whole usual $\Sha(E/\mathbb Q)[p^\infty]$ is infinite, the central value satisfies
$$
 \mathscr D_p(0)\in p^5\mathbb Z_p .
 \tag{2}
$$
The row interpretation is literal. For any finite sets of row positions and columns, form the common matrix with entries $M_{(j,a),k}=f_j(a+k)$. Whenever the five indicated rows are present, combining rows $(j,i+jH)$ using the displayed five scalars gives $\mathscr D_p(i+k)$ simultaneously in all columns. None of the row scalars depends on the column. The powers $(24n)_{\underline{4-j}}$ belong to the fixed row sequences and have bounded degree. Formula (2) is an extra digit at the central column; a rank drop for an entire common minor needs a further argument.

## The finite difference of the original measure

Let $\mu$ be the actual integral measure obtained by taking $g$ in the original formal multiplicative coordinate, and $\mathfrak b$ the unit formal period. Then for $N\ge0$ one has $G_N=\mathfrak b^N\int_{\mathbb Z_p}x^N\,d\mu(x)$; this is the Amice derivative identity before restricting to units. The [Weil-period normalization](2026-12-05-the-finite-weil-pairing-and-the-original-log-lattice.md) gives $\mathfrak b^e/\bar\pi\equiv1\bmod p$. See also [R1140](../results/R1140-the-entire-original-fourth-digit-on-prime-order-torsion.md) and [R1142](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md).

For every integer $d$ and a unit $x$, including negative $d$, put $q(x)=\mathfrak b^e x^e/\bar\pi\in1+p\widehat{\mathcal O}^{\,\mathrm{nr}}$. The five values
$$
 B_j(d)=\mathfrak b^d\int_{\mathbb Z_p^\times}x^d q(x)^j\,d\mu(x)
$$
have a common expression modulo $p^4$ as a polynomial in $j$ of degree at most three, with its contribution of degree $k$ divisible by $p^k$. Indeed expand $q^j=\sum_{k=0}^j\binom jk(q-1)^k$ for $0\le j\le4$; through $k=3$ the factorial denominators are units, and $k=4$ already vanishes modulo $p^4$. If $d+je\ge4$, restriction from all elements to units costs a multiple of $p^4$, so that $\bar\pi^{-j}G_{d+je}\equiv B_j(d)\bmod p^4$.

For $N=d+je=24(r+jH)\ge4-j$, direct cancellation gives
$$
 p^j A_{j,p} f_j(r+jH)=
 \frac{(jp)!}{(jp+d-4)!}\,G_{d+je}.
 \tag{3}
$$
This identity uses $N_{\underline{4-j}}/N!=1/(jp+d-4)!$ and leaves precisely the same fourth-order shift for every row.

If $4\le d<p$, the factorial ratio in (3) is
$$
 \frac1{(d-4)!}\prod_{a=1}^{d-4}(1+jp/a)^{-1}.
$$
The factorial and all $a$ here are units. Modulo $p^4$, each inverse factor is the geometric polynomial in $jp/a$ through degree three, so the product has degree at most three in $j$ once terms divisible by $p^4$ are discarded, with degree-$k$ contribution divisible by $p^k$. The product with $B_j(d)$ retains this property. Its fourth difference in $j=0,\ldots,4$ vanishes modulo $p^4$. This proves (1) for all positive $d$ in the window without inserting harmonic or gamma-function coefficients in the rows.

If $-e+4\le d\le0$, put $s=4-d$. For $j\ge1$ the exponent $d+je$ is at least four, the ratio in (3) is the integral polynomial $(jp)_{\underline{s}}$, and its constant term as a polynomial in $jp$ is zero. For $j=0$ the physical entry is zero: negative indices were set to zero, and $f_0(0)=0$. We can therefore insert the same polynomial factor times $B_0(d)$ at $j=0$, as this product is zero. Modulo $p^4$ the terms of degree at least four in $(jp)_{\underline{s}}$ vanish regardless of $s$; the remaining degree-$k$ terms are divisible by $p^k$. Multiplying the polynomial by $B_j(d)$ and taking the fourth difference as above proves (1) on the other side, including zero.

At $d=0$ the exact expression for the centre is
$$
 \mathscr D_p(0)=\sum_{j=1}^4(-1)^{4-j}\binom4j
                    \bar\pi^{-j}(jp)_{\underline4}G_{je}.
$$
If the whole usual primary group is infinite, [the simultaneous four conditions](2026-12-05-four-original-elliptic-samples-for-the-complete-test.md) imply that each $G_{je}\in p^4$. The first factor $jp$ of the falling factorial gives (2). This uses the usual Selmer comparison of Coates–Liang–Sujatha, *The Tate–Shafarevich group for elliptic curves with complex multiplication* (2009), Theorem 2.5, Proposition 2.6 and equations (31)–(33), (37), as explained there. All four terms keep the same original $g$.