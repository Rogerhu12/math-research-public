# The full elementary cokernel of the bilateral ordinary array and a nested squarefree divisibility sequence for the actual central orders two and three

Start from the [bilateral quadratic array of the original derivatives](2026-12-13-a-bilateral-quadratic-array-of-the-original-derivatives-distinguishes-all-supersingular-primes-and-captures-every-ordinary-central-order-at-most-three.md) for $A:y^2=x^3+225$. Keep the initial five-row CM array at $N\in6\mathbf Z_{>0}$ and its ideal $\mathfrak d$ of maximal minors over $\mathcal O=\mathbf Z[\omega]$. Write $K=(12N)^2$, and let $r_{ij}$ be the eight primitive integer rows in the second array, obtained from $J_{KY}$ with $Y=1+(i-j)^2$, $0\le i<8$ and all $-W\le j\le W$ in the finite window of that note.

The following enlargement of the second matrix has an explicit **entire local cokernel** at every sufficiently large split $p\le4N+1$ with $p-1\mid12N$. At either prime of $\mathcal O$ over $p$ the cokernel is
$$
           (\mathbf F_p)^{\max(7-2D_{p,v_pK},0)},                       \tag{1}
$$
including its exponent. It has dimensions three, one and zero according as the original closed-disk count $D_{p,v_pK}$ is two, three or greater than three. No localization at a prime dividing the starting array is required for (1). At all sufficiently large inert primes in this range the enlarged matrix has zero cokernel.

## Genuine dilations generating every direction modulo the square of the prime

For every rational prime $a\le C(\log(4N+2))^2$ and every $j$ append the integer column
$$
        Z_{a,j}(i)=\frac{a^{K Y^2}-1}{g_K(a)}\,r_{ij},
            \qquad Y=1+(i-j)^2,\qquad g_K(a)=\gcd(K,a^K-1).
$$
The scalar is integral since $a^K-1\mid a^{K Y^2}-1$. Each numerator uses the actual derivative of $G_0\circ[a^Y]-G_0$ of order $KY$ at the old origin, with the same primitive row normalization as the unmodified column. Both the point and the source are fixed; the integer dilation in this additional array depends on the sampling label $Y$.

Suppose $p$ is one of the indicated split primes. If $p\mid a$, then $g_K(a)$ is a unit and this column reduces modulo $p$ to $-g_K(a)^{-1}$ times the original column $j$. If $p\nmid a$, then $v_p(a^K-1)\ge1+v_pK$, and $v_p g_K(a)=v_pK$, so the added column reduces to zero. Thus the residue rank is unchanged. The preceding bilateral theorem gives this rank as $\min(8,2D+1)$, with $D=D_{p,v_pK}$.

By the [short dilation lemma](2026-12-13-logarithmically-short-cm-pullback-differences-make-the-integer-detecting-ordinary-finiteness-squarefree-at-every-large-prime.md), at least one prime $a$ in this range has $v_p(a^{p-1}-1)=1$. Fix it. Then $v_p((a^K-1)/g_K(a))=1$. Reducing the geometric sum $(a^{K Y^2}-1)/(a^K-1)$ gives $Y^2$ in the residue field. The original primitive rows after reduction, up to their individual row units, are evaluations of one polynomial $P(Y)$ of exact degree $D$: the integral marking disappears since $(p-1)^2\mid K$. Therefore all $Z_{a,j}/p$, after the very same row units, reduce to the translates of
$$
                       c(1+T^2)^2 P(1+T^2)
$$
for a nonzero scalar $c$. Its degree is $2D+4$. The [first closed-disk estimate](2026-12-13-the-entire-first-closed-disk-of-the-original-ordinary-series-has-a-totient-bound-and-at-most-one-quarter-of-the-first-digits-can-underread-the-central-order.md) gives $2D+4<p$ for every sufficiently large $p$, uniformly in the depth; also $D\ge2$, so this degree is at least eight. All residue translations are available. They span the polynomial space through this degree, whose evaluations at the eight distinct row labels have rank eight. We may check this rank after the unramified residue extension used for the marking. Consequently the actual local column lattice contains $p$ times the entire eight-dimensional local lattice. Its quotient is killed by $p$, and its already computed residual dimension gives (1). At an inert prime the original columns alone have full residual rank by the finite-support argument of the bilateral theorem.

## A squarefree integral divisibility sequence

Let $s_8(N)$ be the positive largest Smith invariant of the enlarged integer matrix. The matrix has full rational rank. The ideal $(s_8(N))$ can be computed by dividing its ideal of eight-rowed minors by that of its seven-rowed minors. Put
$$
                 \mathfrak a_N=\mathfrak d+(s_8(N))\mathcal O .
$$
Let $H^*(N)$ be the positive generator of $\mathfrak a_N\cap\mathbf Z$ after stripping the part at the fixed finite exceptional set. Both summands are stable under conjugation. By the five-row separation criterion, every remaining prime over a factor of this integer has rational prime $p\le4N+1$, and if split has $p-1\mid12N$. The inert primes are excluded by full rank. At the split candidates (1) gives $v_p s_8(N)$ equal to zero or one, hence $H^*(N)$ is squarefree. Every prime dividing it has $D_{p,v_pK}\le3$, hence has finite whole usual $\Sha(A/\mathbf Q)[p^\infty]$ by the rank-two bound and parity. For every sufficiently large ordinary $p$ with $p-1\mid N$,
$$
                         p\mid H^*(N)\iff D_{p,v_pN}\le3.               \tag{2}
$$
Indeed the first ideal drops rank exactly at the displayed inequality, which guarantees the second one since $v_pK\ge v_pN$.

Choose $N_1$ sufficiently large and divisible by six, and take $N_{m+1}$ to be a common multiple of $(12N_m)^2$ and $(m+1)!$. Then
$$
                 H^*(N_m)\mid H^*(N_{m+1})\qquad(m\ge1).
$$
If $p$ occurs at stage $m$, even on a nonnative part of the first array, then $p-1\mid12N_m$ and $D_{p,v_p((12N_m)^2)}\le3$. At the next stage $p$ is native and the depth is at least as great, so (2) ensures its persistence. Squarefreeness gives integral divisibility. Conversely each fixed sufficiently large ordinary $p$ with $d_p\le3$ has $p-1\mid N_m$ eventually and $v_pN_m\longrightarrow\infty$; the native count eventually equals $d_p$. Therefore the prime support of the union is exactly the ordinary set $d_p\le3$ outside the fixed exceptions. Each strict increase in the chain introduces a new successful prime. The existence of infinitely many strict increases is still open.
