# A positive rational reference with any fixed initial Euler shells removed

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

Use the [four-curve Euler product](2026-12-05-two-rank-zero-twists-remove-two-complete-euler-progressions.md). Throughout this note $C_n=B_{4n}$, so
$$
 C_n=\sum_{a\in\mathcal T}w_ax_a^n,\qquad
 w_a=v(a)/\psi_{17,-}(a),\qquad x_a=\psi_{17,-}(a)^{-24},\qquad w_1=x_1=1 .
$$
The allowed primes are split over $r\equiv19,31\bmod60$. Every coefficient is rational after taking a full set of conjugate terms. The complex series is real and converges absolutely after one shift. Write $W=\sum_a|w_ax_a|<\infty$. Let
$$
 R_n=b_{17,-,4n}b_{2125,-,4n},\qquad
 P_n=12(-64)^{8n}b_{17,+,4n}b_{2125,+,4n}
$$
so that $C_n=P_n/R_n$. These are the two original Taylor-product rows; the common raw derivative normalization is $((24n)!)^2$.

## Reference and original valuation

For integral $Y\ge1$ put $S_Y(n)=\sum_{Na\le Y}w_ax_a^n$, including $S_Y(0)$. Choose a positive rational $r=A/D$ in lowest terms with $Y<r^2<Y+1$, and set $t=r^{-24}$. Such a choice can have $A=O(Y+1)$ and $D=O(\sqrt{Y+1})$: a grid of spacing $1/\lceil4\sqrt{Y+1}\rceil$ meets the open interval between $\sqrt Y$ and $\sqrt{Y+1}$. Set
$$
 L_Y=t^{-1}\sum_{Na>Y}|w_ax_a|,\quad
 c=\lfloor L_Y+|S_Y(0)|\rfloor+1,\quad
 H_n=S_Y(n)+ct^n-C_n .
$$
Then $H_n$ is rational, strictly positive at every $n\ge1$, and
$$
 (c-L_Y)t^n\le H_n\le(c+L_Y)t^n .
$$
Indeed $|x_a|<t$ on the entire tail, so the tail at $n$ is bounded by $L_Yt^n$. Moreover $ct\le2W+1$, uniformly in $Y$, since $t|S_Y(0)|\le\sum_{Na\le Y}|w_ax_a|$.

The new reference row is $R_{Y,n}=R_n H_n=R_n(S_Y(n)+ct^n)-P_n$. Fix $Y$. For every sufficiently large ordinary nonanomalous $p$ outside a fixed finite set depending on $Y$, on all original rows $p-1\mid24n$ one has
$$
 S_Y(n)+ct^n\equiv S_Y(0)+c\not\equiv0\pmod p,\qquad
 C_n\equiv0\pmod p.
$$
The first congruence is Fermat's theorem at the split prime, with the finitely many denominators and the nonzero rational $S_Y(0)+c$ excluded. The second follows already from the original rank-two central zero and the three unit factors in the four-curve comparison. In particular $H_n$ and $((24n)!)^2R_{Y,n}$ are $p$-units on these rows. The ratio $P_n/R_{Y,n}=C_n/H_n$ has the exact same valuation as $C_n$, including the sufficient fourth-digit test when $4n=(p-1)/6$ and the full original valuation when $4n$ is any positive multiple of $(p-1)/6$. The same reference construction at general index $m$ uses $B_m$, $x_a=\psi(a)^{-6}$ and $t=r^{-6}$ to include the index $m=(p-1)/6$ at every large eligible split prime. The fourth subsequence here is for the stated matrix estimates. The local denominator is paid at the actual row in both formulations.

## Archimedean estimate for the same matrix

Choose $d$ distinct labels $a$ in $\mathcal T$ and $s=2d$. With rows $n=u,\ldots,u+s-1$ take the square matrix with columns $R_{Y,n}x_a^n$ and $P_nx_a^n$. At the complex place divide its rows by $R_n$. The reference columns have spectral nodes of absolute value at most $t|x_a|$. The second block has nodes of absolute value at most $|x_a|$. All nodes of both blocks together belong to the old node monoid or to $t$ times that monoid; therefore the ordered union has the uniform estimate
$$
 |z_j|\le C j^{-12}(\log(2j))^{-9} .
$$
The constant is independent of $Y$, since $t<1$ and the counting function of the union is at most twice the old bound. The weighted column sums after one shift are at most $3W+1$, uniformly in $Y$.

In a nonzero permutation term of a spectral coefficient minor, each of the $2d$ chosen nodes is assigned to a different column. Order the selected nodes in decreasing modulus. For $j=d+i$, $1\le i\le d$, at least $i$ of the first $j$ nodes are assigned to reference columns with distinct labels. Hence
$$
 |z_{d+i}|\le t C i^{-12}(\log(2i))^{-9}.
$$
Apply this bound on the second half and the uniform union bound on the first half to the single Vandermonde in the [projective determinant argument](2026-12-05-a-projective-euler-matrix-for-the-original-rank-two-curve.md). Replacing the index $d+i$ by $i$ costs $O(d^2)$ in the logarithm. Indeed $\sum_{i=1}^d(d-i)\log((d+i)/i)=O(d^2)$ by the factorial estimate, and the analogous log-log difference is bounded by a constant times this sum. The factors $t^{d-i}$ in the Vandermonde contribute $t^{d(d-1)/2}$. In the remaining shift weight, use one shift for absolute summability and the assigned reference nodes for a further $t^{d(u-1)}$. Restoring the factors $R_n$, whose archimedean growth is at most exponential in $n$ with an original fixed constant, proves
$$
 \log|\det|\le-6s^2\log s-\tfrac92s^2\log\log s+
 \bigl(d(d-1)/2+d(u-1)\bigr)\log t+O(s^2+su).
$$
The implied constant is independent of $Y$ and the chosen labels. This is an estimate for the unnormalized actual Taylor-product matrix.

For each fixed $Y$ and label set the complementary columns are independent. In the formal node ring set $V=\sum w_a[a]$ and $Q=\sum_{Na\le Y}w_a[a]+c[(r)]$, where the added label has node $t$. Fractional principal ideals are allowed for this label; taking the generator to the power $-24$ is independent of the choice of generator and injective on ideal labels. The monoid generated by $\mathcal T$ and $(r)$ has finitely many labels below each norm bound since $r^2>1$. A column relation is $D Q+(E-D)V=0$ for finite sums $D,E$ supported on the chosen labels. If $E-D\ne0$, let $b$ be a minimal label in its support. For an allowed prime ideal $q$ away from the supports of $D,E,Q$, the coefficient at $bq$ of $(E-D)V$ equals $(E-D)_b w_q\ne0$, whereas the finite $DQ$ has no such term. This is impossible. Then $E=D$, and $DQ=0$ in a domain forces $D=0$. The difference-determinant and first-shell Vandermonde proofs of the projective note now give nonzero consecutive determinants with bounded gaps in the starting index for each fixed choice. The gap bound need not be uniform in $Y$ or $d$.

## Source denominators

Write $J_Y=\mathrm{lcm}\{Na:a\in\mathcal T,Na\le Y\}$ and $J'_Y=\mathrm{lcm}(J_Y,A)$. Each $w_a x_a^n=v(a)\psi(a)^{-(24n+1)}$ has denominator dividing $(Na)^{24n+1}$ in $\mathcal O_K$. Thus the rational factor $S_Y(n)+ct^n$ has denominator dividing $(J'_Y)^{24n+1}$. This gives a fully explicit additional row clearing on top of the original two factorials. The projective label factors and both alternating-polynomial divisions still have their [original costs](2026-12-05-a-projective-euler-matrix-for-the-original-rank-two-curve.md). The prime-power factorization of $J_Y$ contains precisely the powers $r^j\le Y$ from the two allowed rational progressions. The prime number theorem in these fixed progressions gives $\log J_Y\sim Y/8$.

There is actual denominator growth in the finite reference. At each allowed rational prime $q\in(Y/2,Y]$, the only two nonintegral candidates in $S_Y(n)$ at the two places over $q$ are the two individual prime ideal terms. At either selected place just its own term has negative valuation, exactly $-(24n+1)$ since its coefficient is $-4/\psi(q_0)$ at the prime ideal $q_0\mid q$. All other terms at that place are integral. Therefore $v_q(S_Y(n))=-(24n+1)$ for every $n$. For $q\nmid A$ the added term $ct^n$ is integral there. If in addition this $q$ is sufficiently large and nonanomalous for the original comparison and $q-1\mid24n$, the original normalized $R_n$ is a $q$-unit and normalized $P_n$ is integral. It follows that
$$
 v_q\bigl(((24n)!)^2 R_{Y,n}\bigr)=-(24n+1).
$$
For any fixed $Y$ all these central conditions can be imposed simultaneously on infinitely many $n$ by taking multiples of the relevant $q-1$. As $Y$ grows the anomalous primes contribute $O(\sqrt Y\log Y)$ to the sum of prime logarithms and $A=O(Y+1)$ costs $O(\log Y)$; the remaining primes in this band have total logarithmic weight asymptotic to $Y/16$. Thus the large-prime cost of the individual reference is genuine on such rows. The extra archimedean term involves $\log(1/t)$ of size $\log Y$; the displayed direct row clearing involves $Y$. These statements do not preclude cancellations in a complete alternating determinant, and do not establish a positive global budget.
