# R2272 — Saturation at low multiplier degree and one projective saving in the original integer window

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-saturation-at-low-multiplier-degree-and-one-projective-saving-in-the-original-integer-window.md)。以下保留全部证明正文。

# Saturation at low multiplier degree and one projective saving in the original integer window

Write $q_a$ in this note for the full original ratio $q_{aN}$ at the positive index $aN$. Use $1\le a\le m$, the set $\mathcal T_m$ of retained places including $19$, and a positive-proportion scale $N$ from the [prime-rescaled window](../notes/2026-12-12-prime-rescaling-of-the-actual-windows-and-a-critical-height-upper-bound-for-mass-one-tests.md). All $q_a$ are nonzero rationals. Write $k_p=1+v_p N$. The single integer
$$
 A=1+\prod_{p\in\mathcal T_m}p,\qquad U=A^N,\qquad U_a=U^a
$$
is the base for the mass-one polynomial multipliers considered below. A polynomial $P$ integral at the test primes with $P(1)=1$ gives the positive vector $(q_aP(U_a))_a$. Its original first derivative and the [signed logarithmic reading](../notes/2026-12-12-an-exterior-denominator-free-logarithmic-projector-and-the-projective-height-cost-of-multiple-native-zeros.md) retain their earlier normalizations. Projective heights of nonzero rational vectors are the logarithms of the largest absolute primitive integer coordinates.

There are three statements.

1. Degree $m-1$ suffices to realize a positive primitive window of projective height
$$
 (m-1)\sum_{p\in\mathcal T_m} k_p\log p+
             O\big(m^{3/2}\sqrt{\log(2m)}\big).                    \tag{1}
$$
One can prescribe any single integral mass-one residual polynomial of degree at most $m-1$ at $19$. Alternatively one can maintain the [simultaneous near-minimum readings](../notes/2026-12-12-simultaneous-near-minimum-valuations-at-every-taylor-order-in-a-small-primitive-window.md) at every original order $d_p\le t\le m$, at all test places, in the same bound.
2. For $1\le s\le m-3$, the rational space
$$
 V_s=\{(q_aP(U_a))_{a=1}^m:\deg P\le s\}
$$
has logarithmic Plücker height at least $\log(1+A^N)$, uniformly in every $q_a$. This is the height of the full saturated space, which can be enormous even when an individual vector has small height. The same calculation, with a nonzero rational mass coordinate at $a=0$, extends to $s=m-2$ in that augmented ambient space.
3. Let $2\le k\le s+1$, and suppose $k(m-s-1)\ge m$. If $k$ rational vectors in $V_s$ have all their $k$-row minors nonzero, then at least one of their projective heights is at least
$$
                \frac{N\log A-\lceil m/k\rceil\log(k!)}{m}.         \tag{2}
$$
In particular, for $s/m$ bounded strictly below one, a fixed number of mutually independent local changes of the multiplier can be incompatible with a system of small vectors. The row-minor condition is ensured by the explicit residual prescriptions $P_j(B)\equiv B^{j-1}\bmod19$ for $1\le j\le k$. Those prescriptions are all attainable in separate small original windows at degree $m-1$ by part 1. At $k=2$ the obstruction applies as soon as $m\ge2s+2$ and the projective ratios in different rows are distinct.

## Releasing the common scalar

Put $G_0=\prod_{p\in\mathcal T_m}p^{\nu_{p,k_p}}$ as in the prime-rescaled calculation and $z_a=q_a/G_0$. Then $v_p z_a=\Delta_{p,a}\ge0$ with
$$
   \max_a\sum_{p\in\mathcal T_m}\Delta_{p,a}\log p
                         \ll m^{3/2}\sqrt{\log(2m)}.
$$
Start with $P_0=1$. For the prescription at $19$, take an integral polynomial lift of the desired residue, of degree at most $m-1$, with mass one there. It can be arranged that $P_0(1)=1$ and $P_0$ is the constant one modulo all the other test primes by coefficientwise CRT. For simultaneous near-minimum readings, use the initial polynomial from the cited result, taking only the exponents $0,\ldots,m-1$. These suffice because each translation polynomial at order $t\le m$ has degree $t-d_p\le m-1$. The same affine counting proof applies to its at most $m$ orders.

Take $H_p=1$ for the elementary construction or $H_p=\lceil\log_p(2m)\rceil+1$ for simultaneous near-minimum readings. Choose positive integers $y_a$ in the simultaneous classes
$$
 y_a\equiv z_a P_0(U_a)\pmod{
       p^{\,H_p+(m-1)k_p+v_p((m-1)!)+\Delta_{p,a}}}.               \tag{3}
$$
Take each $y_a$ no larger than the product of its moduli. Interpolate the rational values $y_a/z_a-P_0(U_a)$ on just the $m$ positive nodes $U_a$ by a polynomial $J$ of degree at most $m-1$. Its coefficients lie in $p^{H_p}\mathbf Z_p$ at every test place. The denominator of the $a$th Lagrange polynomial has valuation
$$
        (m-1)k_p+v_p((a-1)!(m-a)!)\le(m-1)k_p+v_p((m-1)!),
$$
by $v_p(U_a-U_b)=k_p+v_p(a-b)$. The Lagrange numerators are integral. Therefore $B=(P_0+J)(1)$ is a rational unit at the test places and is congruent to one modulo all $p^{H_p}$. The polynomial $P=(P_0+J)/B$ has mass exactly one and is congruent to $P_0$ coefficientwise modulo $p^{H_p}$. On every row it gives $q_aP(U_a)=G_0y_a/B$, so its primitive height is at most $\log\max y_a$.

Summing the moduli in (3) gives (1) since the factorial cost is at most $\log((m-1)!)$ and the full protection cost is $O(m)$. The extra common factor $1/B$ permits the gain of one copy of $\sum k_p\log p$ in the interpolation modulus. It does not change the leading factorial-window constant.

## Cross ratios of the saturated space

Use the natural $m$ by $s+1$ evaluation matrix. For an index set $I$ of size $s+1$, the nonzero Plücker coordinate is
$$
        D_I=\left(\prod_{a\in I}q_a\right)
                    \prod_{\substack{a,b\in I\\a<b}}(U_b-U_a).
$$
Choose four consecutive indices $i,j,k,l$ and an auxiliary set $S$ of $s-1$ distinct indices outside these four. The bound $s\le m-3$ ensures such an $S$ exists. In the cross ratio of $D_{Sij}D_{Skl}$ to $D_{Sik}D_{Sjl}$ the factors involving $S$ and all the original ratios cancel. Up to order signs it is
$$
       \frac{(U_j-U_i)(U_l-U_k)}{(U_k-U_i)(U_l-U_j)}
                             =\frac{U}{(1+U)^2}.
$$
Its reduced absolute logarithmic height is $2\log(1+U)$. Any quotient of these twofold products has height at most twice the projective height of the nonzero rational Plücker vector. This proves part 2. The same argument on $0,\ldots,m$ uses a nonzero entry in the mass coordinate, for example the diagonal weight one at $a=0$. It concerns the height of the augmented space itself.

## The determinant obstruction for several small vectors

Write the primitive integer columns as $y^{(1)},\ldots,y^{(k)}$. Columnwise scaling permits representations $y_a^{(j)}=q_aP_j(U_a)$ by rational polynomials of degree at most $s$, even if the initial objects were normalized by mass one. Put
$$
            v_a=\left(q_a\prod_{b\ne a}(U_a-U_b)\right)^{-1}.
$$
For every $0\le e<m-s-1$ and every $j$ one has
$$
                     \sum_{a=1}^m v_a y_a^{(j)}U_a^e=0 .            \tag{4}
$$
Indeed the polynomial $P_j(B)B^e$ has degree at most $m-2$. Its Lagrange interpolant at the $m$ nodes has zero coefficient in degree $m-1$, which gives (4). This is a common rational vector in the kernel for all the displayed rows.

Write $r=\lceil m/k\rceil$, and take blocks of $k$ such rows for $e=0,\ldots,r-2$, followed by $k'=m-k(r-1)$ rows for $e=r-1$. All these rows are permitted by the numerical hypothesis. View the determinant of these $m$ rows as an integer polynomial in an indeterminate $X$, with entries $y_a^{(j)}X^{ae}$. Its value at $U$ is zero by (4). At its least possible exponent of $X$, the $k'$ rows in the last block must be assigned to the first $k'$ columns $a$, and then successive complete blocks to successive groups of $k$ columns, in decreasing order of $e$. This follows by swapping any pair out of order, which strictly decreases its exponent. At equal exponents $e$ all internal permutations remain. Their sum gives, up to sign, the product $C$ of the corresponding minors of the integer array.

Every full block determinant is nonzero by hypothesis. In the partial block the $k'$ indicated rows of the original array are linearly independent, since they extend to a set of $k$ rows with nonzero determinant. Choose $k'$ of the coordinate indices $j$ so that this partial minor also is nonzero. Thus the integer polynomial has, after removing a monomial factor, nonzero constant term $C$. Its integral root $U$ divides $C$. If $H$ is the largest of the $k$ column heights, the determinant expansion gives
$$
                    A^N\le |C|\le (k!)^r\exp(mH),
$$
as asserted. The bound depends only on the magnitudes of the primitive columns. The diagonal weights need not have small height at any individual place.

Finally, suppose the calibrated columns have $P_j(B)\equiv B^{j-1}\bmod19$, with coefficients integral there. On any $k$ distinct rows, the determinant of their evaluations at the $U_a$ is the Vandermonde times a $19$-integral unit. Indeed the alternating polynomial in the $k$ nodes is divisible by their Vandermonde over $\mathbf Z_{19}$, and its quotient reduces identically to one modulo $19$. The original $q_a$ and the column scalars are nonzero, proving the row-minor assertion also when the $U_a$ coalesce modulo $19$. Part 3 controls a specified family of independent readings. A single exceptional small mass-one vector in a strictly lower-degree space is compatible with this determinant argument, and obtaining a strict saving in the height of one such vector remains the arithmetic issue.
