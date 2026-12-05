# Prime integrality of full minors for a common window of five Hankel rows

Keep $E:y^2=x^3+17$, the actual $g$ and $G_N=D_\varpi^N g(O)$, with $b_n=[w^{6n}]g(w)$ and $b_0=G_0=0$. For $p\equiv1\bmod24$ sufficiently large put $e=p-1$, $H=e/24$, and use the valuation $v_\mathfrak p(p)=1$. We start with [the five fixed rows](2026-12-05-five-fixed-hankel-rows-and-a-two-sided-fourth-difference.md):
$$
 f_j(n)=(24n)_{\underline{4-j}} b_{4n}\ (n\ge0),\qquad f_j(n)=0\ (n<0),\quad j=0,\ldots,4 .
$$
For $0\le u\le4$ and any integer $r$ define the prefix
$$
 E_u(r)=\sum_{j=0}^{u}(-1)^{u-j}\binom uj
     \bar\pi^{-j}(jp)!\, f_j(r+jH).
$$
The original row type $f_j$ is used at each prefix. Then
$$
 24r<p\qquad\Longrightarrow\qquad E_u(r)\in p^u\mathbb Z_p
 \quad(0\le u\le4),
 \tag{1}
$$
with no lower bound on $r$.

Indeed, for $d=24r$ the previous proof expresses the five individual weighted summands, modulo $p^4$, by one polynomial in $j$ whose degree-$a$ coefficient is divisible by $p^a$. This implies (1) for every prefix by the vanishing of the $u$th difference on degrees $<u$. To extend the proof to all $d\le0$, its factorial multiplier at $j$ is the integral polynomial $(jp)_{\underline{4-d}}$. If $N=d+je<0$, the physical entry is zero and the polynomial also vanishes, since $jp<4-d$ for $j\le4$. If $N=0$ and $j<4$, both terms vanish by the same falling factorial. For $N=0$, $j=4$ the physical coefficient is $G_0=0$ and the unit integral is also zero by $\mathcal M(0)=0$ for the original branch. Every other nonnegative $N$ is a positive multiple of 24, so the difference between all-elements and unit moments is divisible by $p^4$. The long falling factorial is an integer polynomial in $jp$, and its terms of degree $\ge4$ vanish modulo $p^4$ independently of its length. This proves the asserted extension.

## A fixed matrix for a whole prime interval

Fix integers $A\le B$ and $0<H_{\min}\le H_{\max}$, and take the row sets
$$
 S_j=[A+jH_{\max},B+jH_{\min}]\cap\mathbb Z,\qquad j=0,\ldots,4.
$$
Empty row intervals can be omitted. Choose any finite set $\mathcal K$ of integer columns with $24(B+\max\mathcal K)<p$ for every prime in the window; it suffices to have $24(B+\max\mathcal K)<24H_{\min}+1$. Consider the single rational matrix
$$
 M_{(j,a),k}=f_j(a+k),\qquad a\in S_j,\quad k\in\mathcal K .
$$
For every sufficiently large eligible prime with $H_{\min}\le(p-1)/24\le H_{\max}$, **every square minor using all the rows of $M$ is $p$-integral**. More generally the same holds after a row selection which contains all the lower predecessors used below, for that prime.

For a row $(u,a)$ put $i=a-uH$. Replacing that row by the row with entries $p^{-u}E_u(i+k)$ uses $(j,i+jH)=(j,a-(u-j)H)$ for $0\le j\le u$. For $j<u$ these belong to $S_j$: the lower bound follows from $H\le H_{\max}$, and the upper bound from $H\ge H_{\min}$. Also $i\le B$ and hence $24(i+k)<p$, so every new entry is integral by (1). Order the rows by type. The simultaneous left transformation is lower triangular with diagonal $\bar\pi^{-u}(up)!/p^u$ at type $u$, a $p$-adic unit for $p>4$. Its entries below the diagonal need not be integral, but its determinant is a unit. Restricting to any square set of columns now proves the assertion on the determinant of the original rational minor. All prime-window row and column sets were fixed before this local triangular transformation. This result supplies simultaneous integrality, while a determinant's nonzero value and any further divisor forced by an infinite usual primary group require their own arguments. For the nonzero row question compare [the linear column window for the original rows](2026-12-05-a-linear-column-window-for-the-five-original-hankel-rows.md).

## A wider positive range and the negative coarse centres

Fix $L\ge0$ and put $m=L+4$, with $p$ sufficiently large relative to $L$. For $0\le j\le m$ take $f_j^{(m)}(n)=(24n)_{\underline{m-j}}b_{4n}$ for $n\ge0$, zero otherwise. Define
$$
 E_{m,L}(r)=
 \sum_{j=0}^m(-1)^{m-j}\binom mj\bar\pi^{-j}((j+L)p)!\,
 f_j^{(m)}(r+jH).
$$
Then for $d=24r$
$$
 d<(L+1)p+m\quad\Longrightarrow\quad E_{m,L}(r)\in p^m\mathbb Z_p.
 \tag{2}
$$
When $N=d+je\ge m-j$, elementary cancellation gives the physical summand before the sign and two unit factors as
$$
 \frac{((j+L)p)!}{(jp+d-m)!}\,G_N,
$$
where the factorial ratio is evaluated in characteristic zero. If $d\le Lp+m$, the ratio is the falling factorial $((j+L)p)_{\underline{Lp+m-d}}$. Its coefficient of $j^a$ is divisible by $p^a$. If $N<m-j$, the actual entry is zero and this polynomial vanishes at $j$. For $0\le N<m$ with $N\ge m-j$, the denominator $(N+j-m)!$ is a unit; the numerator has valuation $j+L$ since $p>m+L$. The all-elements moment error after this multiplier has valuation at least $N+j+L\ge m$. For $N=0$, equality of the zero masses also suffices. In all remaining cases the same error costs at least $p^m$. If $Lp+m<d<(L+1)p+m$, the reciprocal product has length $d-m-Lp<p$, with factors $(j+L)p+a$ for $1\le a\le d-m-Lp$. Its power series in $(j+L)p$ again has the same coefficient filtration. The original unit moment has this filtration through degree $m-1$ using $p>m$, and the $m$th difference proves (2).

For $0\le l\le m-1$ set $r=-lH$. The terms with $j<l$ vanish, and the $j=l$ term vanishes since $G_0=0$. For $j>l$ one has $N=(j-l)e$, and the valuation of $(N+j-m)!=((j-l)p+l-m)!$ is $j-l-1$. The numerator has valuation $j+L$, so the multiplier has valuation $L+l+1$. Under the hypothesis that the whole usual primary group is infinite, the Selmer comparison gives $v(G_{(j-l)e})\ge4$ at every one of these integral weights, by the same argument as for [the four simultaneous samples](2026-12-05-four-original-elliptic-samples-for-the-complete-test.md). Thus
$$
 \Sha(E/\mathbb Q)[p^\infty]\ \mathrm{infinite}
 \quad\Longrightarrow\quad E_{m,L}(-lH)\in p^{m+l+1}\mathbb Z_p .
$$
For $L=0$ the four coarse centres of the same five-row operation have the respective lower bounds $5,6,7,8$. These conditional entries alone do not establish a determinant rank drop. In the wide construction the row scalars also contain the additional factorial multiples of $p$ from $L$; (2) does not discard this cost in a horizontal determinant.