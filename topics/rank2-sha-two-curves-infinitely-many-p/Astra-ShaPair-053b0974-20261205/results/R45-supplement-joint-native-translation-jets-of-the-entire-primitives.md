# R45 supplement. Joint native translation jets for the two fixed entire theta sections

Write $P_d$ for the fixed signed-square root in R43, $d=137,219$. Write $\omega\mathbf Z[i]$ for the complex period lattice, and set $p_d(w)=P_d(\omega w)$. These are the sections with their original integer Hurwitz coefficients, order four at the origin, and metric $|p_d(w)|e^{-\pi d|w|^2/2}$ periodic for $\mathbf Z[i]$. Gaussian translation gives
$$
 p_d(w+\lambda)=\epsilon_{d,\lambda}
       e^{\pi d\bar\lambda w+\pi d|\lambda|^2/2}p_d(w),
 \qquad \lambda\in\mathbf Z[i],\quad |\epsilon_{d,\lambda}|=1.
$$
Only these fixed facts and the [native annular theorem](R45-original-annular-measures-and-integral-entire-dilation-primitives.md) for $P_d$ enter below.

Let $A$ be a set of $m\ge1$ distinct prime integers $b\in[y/2,y]$, $y\ge 4$. Let $J=1$ or $2$. For $1\le j\le J$, define
$$
 H_{j,b,d}(z)=\sum_{k\ge j}\binom{k-1}{j-1}P_d(z/b^k),\qquad
 V_{a,j,b,d}(z)=[T^{2a}]H_{j,b,d}(z+z(T)),\qquad 0\le a\le L .
$$
Here $z(T)=\int_0^T(1+4t^4)^{-1/2}dt=T+O(T^5)$ is the algebraic-parameter formal logarithm. Set $\xi=z^2$. For each fixed $j$, sort the $r=2m$ real numbers
$$
 t_{d,b,j}=\frac{\pi d}{2}(y/b)^{2j},\qquad
 S_j=\sum_{i=1}^{r-1}(t_{i+1}-t_i)^{-1}.
$$
They are distinct. For different rows equality would make $219/137$ a rational square. Write $B=1+r+\max_{j\le J}S_j$, $N=2L+2$, and $K=NB\log(2NB)$.

**Joint estimate.** An arbitrary nonzero complex coefficient vector on the constant and all the $V_{a,j,b,d}$ gives a function of order at the origin at most
$$
 C K \begin{cases}1&J=1,\\\log(2y)&J=2.\end{cases}                         \tag{1}
$$
In particular the $1+2Jm(L+1)$ columns all have independent jets by this cutoff, also in the coordinate $t^2$. An unconditional pool-independent upper bound is $S_j\ll r y^{2j}$: subtraction and clearing $b^{2j}c^{2j}$ leaves a nonzero integer numerator times $\pi y^{2j}/2$. A simultaneous thinner choice is recorded below.

**Archimedean estimate.** For $n\ge1$,
$$
 |[\xi^n]V_{a,j,b,d}|
 \le e^{C(n+L+1)}(b^j)^{-2n}n^{-n}.                              \tag{2}
$$
For $n=0$ there is the bound $e^{C(L+1)}$. The constants depend only on the two original sections and the formal logarithm. At each allowed ordinary $p$ and each individually eligible $b$, genuine native integrality is furnished through $j=1$ unconditionally and through $j=2$ under usual-primary infinitude, by the annular result. In particular one may use an individually topological generator of $\mathbf Z_p^\times$; more generally the unit-group condition there is generation with the rotation $i$. The assertion at depth two applies to the corresponding bad row. Integral formal translation is by the formal group law in the algebraic parameter at that same $p$, with no bound on $L$. The proof of (1) itself needs no prime eligibility. The rotation condition follows from $P_d(iz)=P_d(z)$: its measure is fixed by $[i]_*$, so R45's tame decomposition and division can be taken on $\mathbb Z_p^\times/\langle i\rangle$. Division by the order-four averaging factor is integral. Thus generation of this quotient by $b$, including its principal part, is sufficient.

The exact characteristic-zero triangular change from each full translation block to $W_a=H^{(2a)}/(2a)!$ is $V_a=\sum_{h\le a}[T^{2a}]z(T)^{2h}W_h$, diagonal one. In particular each full-column minor on the same chosen rows is unchanged under this column operation. For $n+h>0$,
$$
 [\xi^n]W_h
 =\binom{2n+2h}{2h}
    \frac{[\xi^{n+h}]P_d(\sqrt{\xi})}{(b^{2n+2h}-1)^j}.
                                                                    \tag{3}
$$
Here the numerator means the coefficient of the single-valued even germ $P_d(\sqrt\xi)$. At $n=h=0$ the entry vanishes by centering. Formula (3) retains the actual moving powers in the denominator.

## Complex growth and the original no-section coefficient bound

The Taylor estimate $p_d(u)=O(|u|^4)$ for $|u|\le1$ and the metric upper bound give normal convergence. Put $q=b^j$, $u=z/(\omega q)$. Split $s=k-j\ge0$ at $b^s\simeq 1+|u|$. Summing the terms with $s$ below this cutoff using $\binom{s+j-1}{j-1}=O((1+s)^{j-1})$, then the geometric tail of $(|u|/b^s)^4$, gives
$$
 |H_{j,b,d}(z)|\ll(1+\log(2+|u|))^j e^{\pi d|u|^2/2}.
$$
The sum restricted to $s\ge1$ has the same bound with exponential $e^{\pi d|u|^2/(2b^2)}$, up to an absolute constant in the polynomial factor. These statements also hold at $u=0$. On a fixed small circle in the formal variable $T$, the logarithm $z(T)$ is bounded. Apply Cauchy first in $T$ on this circle and then in $z$ at radius $|\omega|q\sqrt n$, absorbing the fixed period into $e^{Cn}$. This proves (2). In particular the Gaussian type of true translation columns requires no $L$-dependent section.

## One depth with all divided derivatives

Fix $j$, use $Z=z/(\omega y^j)$, and put $q_s=(b/y)^j\in[1/4,1]$ for $s=(d,b)$. The leading term of the $s$-function in this variable is $p_d(Z/q_s)$, of Gaussian type $t_s$. The remaining terms have type at most $t_s/4$ with the preceding uniform bound. Allow all derivatives of orders $0\le h\le n_0$, where $n_0\le N$, in the normalized variable $Z$. Write $c_{s,h}$ for their coefficients in divided-derivative normalization, $C_s=\max_h|c_{s,h}|$. Omit zero blocks. For $R^2\ge C N(1+r+S_j)\log(2N(1+r+S_j))$ we prove, writing $G$ for the whole combination,
$$
 \max_{R\le |Z|\le2R}|G(Z)|\ge e^{cR^2}\max_s C_s,\qquad
 \max_{|Z|\le4R}|G(Z)|\le e^{CR^2}\max_s C_s.                   \tag{4}
$$
An upper estimate for a single derivative block on $R\le |Z|\le4R$ is $C_s e^{t_s|Z|^2+C N\log(2R)}$, and for its tail $C_s e^{t_s|Z|^2/4+C N\log(2R)}$, by Cauchy using a disk of radius $(1+R)^{-1}$. On the full disk replace $|Z|$ on the right by the outer radius. The derivative normalization in $Z$ is an invertible scalar change in each column. For (1) all coefficients are arbitrary.


We give the lower estimate including possible cancellation of different derivatives in the same block. There is a constant $c>0$ such that, outside a subset of the unit square of area at most $C\delta^{2/219}$, $|p_d(w)|\ge\delta$. Indeed the torus metric has finitely many zeros, of multiplicity at most $d$; take local disks and the fixed compact complement. Set $\delta=(C_0r)^{-219}$ with a large fixed $C_0$. Write $Z/q_s=w+\lambda$, $w$ in the unit square and $\lambda\in\mathbf Z[i]$. After removing the quasi-periodic exponential, the leading block has value
$$
 B_w(\bar\lambda)=\sum_{h\le n_0}c_{s,h}q_s^{-h}
       \sum_{k\le h}\frac{(\pi d\bar\lambda)^k}{k!}
                      \frac{p_d^{(h-k)}(w)}{(h-k)!}.             \tag{5}
$$
For each good $w$, at most $c_0R^2/r$ of the annular lattice nodes can have $|B_w(\bar\lambda)|<\eta C_s$, where $c_0$ may be chosen an arbitrarily small fixed positive constant and
$\eta=\exp(-C_1N\log(2rN))$ with a correspondingly large fixed $C_1$.

Here are the interpolation details. If there were more such nodes, greedily choose $n_0+1$ at pairwise distances $\ge\rho=cR/\sqrt{r(n_0+1)}$. One disc removes at most $C(1+\rho)^2$ lattice points, and $R^2\ge C r(n_0+1)$ permits $\rho\ge1$ with adjusted constants. About any selected node the $l$-th nearest other selected node is at distance $\ge c\rho\sqrt l$ by area packing. Thus each Lagrange denominator has absolute value $\ge(cR/\sqrt r)^{n_0}$, using $\sqrt{n_0!}\ge(n_0/e)^{n_0/2}$. The numerator coefficient of degree $k$ has absolute value $\le C^{n_0}R^{n_0-k}$ since all selected nodes have size $O(R)$. Lagrange interpolation gives
$$
 |[X^k]B_w(X)|\le(n_0+1)(C\sqrt r)^{n_0}R^{-k}\eta C_s .
$$
The $k!\,(\pi d)^{-k}$ times these coefficients are the upper triangular convolution in (5) with sequence $p_d^{(a)}(w)/a!$. Its inverse is given by the Taylor coefficients of $1/p_d(w+v)$, bounded by $2\delta^{-1}(C/\delta)^a$ using a circle of radius $c\delta$; the first derivative of $p_d$ is uniformly bounded on a neighborhood of the square. Since $q_s\in[1/4,1]$, $R\ge1$, and $k!\le N^N$, inversion gives $C_s\le \eta e^{C_2N\log(2rN)} C_s$, a contradiction. This argument includes $n_0=0$ by reading the products as empty.

For a fixed $w$ there are $O(R^2)$ possible nodes, with constants uniform in $q_s$. Integrating over $w$ in the representation $Z=q_s(w+\lambda)$, the preceding result and the bad-phase bound imply, except in a subset of annular area $<c_3R^2/r$,
$$
 |\text{leading derivative block at }Z|
 \ge C_s\exp\big(t_s|Z|^2-C_4N\log(2rN)\big).
$$
The removed quasi-periodic exponential has modulus $e^{t_s|Z|^2-\pi d|w|^2/2}$. Constants allow $c_3$ to be smaller than any prescribed positive constant. The union over all blocks still has area below one quarter of the annulus.

It remains to separate different types at the same point, for possibly very different $C_s$. Let $x=|Z|^2$ and form the upper envelope of the lines $\log C_s+t_s x$ on $\mathbf R$; a line is active on an interval. When it is maximal and a competitor is within $\Lambda_0=C_5 N\log(2rNR)$, the two lines meet within $\Lambda_0/|t_s-t_{s'}|$. An endpoint of the active interval lies in this direction no farther than their meeting point. The removed length over all active intervals is $O(S_j\Lambda_0)$, since each inverse nearest slope gap contributes to at most two consecutive slopes. The budget uses the full slope list of all nonzero blocks, including competitors which never attain the envelope. Removing zero-coefficient blocks only decreases the adjacent-gap sum. Area on the annulus is $\pi\,dx$, so the discarded set takes less than one quarter of it when the constant in the lower bound on $R^2$ is large. With one active line and no competitor there is no discarded interval.

At a point left over, the top leading derivative block controls the other full blocks, by their upper bounds and the chosen $\Lambda_0$. Its own tail also has real exponent $t_s|Z|^2/4$, and hence is overwhelmed since $t_s$ has a fixed positive lower bound. This yields a lower bound by half the winning weighted exponential with the error $C_4N\log(2rN)$. The maximum line at $x\ge R^2$ is at least $\log\max C_s+(\min t_s)R^2$. This proves (4), including its uniformity if the radius is increased.

## Two depths and the constant

Write $G_1,G_2$ for the two blocks, with coefficient norms $C_1,C_2$ in their respective scaled divided-derivative coordinates $Z_j=z/(\omega y^j)$. For either depth, on its scaled disk of radius $4\sqrt{A_0}$ the upper bound is $e^{CA_0}C_j$, and on its disk of radius $2\sqrt{A_0}$ the maximum is at least $e^{cA_0}C_j$, where $A_0=C'K$. In physical units put $\rho_j=|\omega|y^j\sqrt{A_0}$. If both blocks occur, the three-circles inequality for $G_2$, at radii $\rho_1,2\rho_2,4\rho_2$, gives
$$
 \|G_2\|_{\rho_1}\ge e^{-C_6 A_0\log(2y)}C_2.
$$
Indeed the interpolation weight of the first log norm is $\log 2/\log(4y)$. Sup norms are on centered closed disks.

If $C_1\le e^{-C_7 A_0\log(2y)}C_2$ for a sufficiently large fixed $C_7$, the estimate at $\rho_1$ survives for $G_1+G_2$, with a factor $1/2$. At $2\rho_1$ its norm is $\le e^{CA_0} C_2$. Comparison of concentric disk maxima for a zero of order $h$, $\|G\|_r\le (r/R)^h\|G\|_R$, gives $h\ll A_0\log(2y)$. Otherwise use (4) for the fast block at scaled radius $R'=\sqrt{C_8 A_0\log(2y)}$, giving a value on $R'\le |Z_1|\le 2R'$ of size $\ge e^{cC_8 A_0\log(2y)}C_1$. The slow block in the same physical disk satisfies
$$
 \|G_2\|_{2|\omega|yR'}\le
 C_2\exp\{C N\log(2+R')+C(R')^2/y^2\}.
$$
For $y$ larger than a fixed constant, choose $C_8$ large compared to $C_7/c$ so the fast lower bound dominates. The upper bound on the fourfold fast disk is $\max(C_1,C_2)e^{C_9A_0\log(2y)}$. The same order-of-zero inequality proves the result. With only one depth (4) alone applies. For the finitely many bounded $y$ below the fixed threshold, the possible primes lie in a fixed finite set. Slopes $\pi d/(2 b^{2j})$ are pairwise distinct across all depths since the $b$ are distinct primes, and the same one-depth argument applies in a single scaling: its $q_s$ then lie in a fixed compact subset of the positive reals and all gaps are bounded below. This gives the same bound after increasing the absolute constant.

Finally, when a constant column occurs, differentiate the combination once. A nonzero nonconstant coefficient still yields a nonzero array of derivative coefficients (with order increased by one and the respective divided-derivative factors). By (4) and the two-depth argument this derivative is nonzero and has the preceding bounded order. A nonzero constant alone has order zero. The native columns are even; coordinate changes $t=z+O(z^5)$ preserve orders. This completes (1).


## Compatible sparse pools and determinant budget

In the sparse ray of d6a18f42 R1 (commit 5fdaf3ff3465d2296e2ec99d3dbff3d24a197ea3), $y=(\log X)^{C_*}$, $C_*>18$, $m\asymp\log X/\log\log X$. Its two conclusions, simultaneous generator coverage and the scalar gcd/lcm estimate, hold with probability $1-o(1)$ under $m$ uniform draws from the fixed prime ray in $[y/2,y]$. The same pool can be required to satisfy
$$
 \max_{j=1,2} S_j\ll m^2\log(2m)\log y.                          \tag{6}
$$
For fixed $b,d,d',j$, the condition $|t_{d,b,j}-t_{d',c,j}|\le u$ cuts out in $c$ an interval of length $O(yu)$, by the lower bound on the absolute derivative of $t$ with respect to $c/y$. Its probability among the $\gg y/\log y$ possible primes is $O((u+y^{-1})\log y)$ by counting all integers in this interval. At $u=m^{-3}$, the probability of any close pair among distinct draws and the fixed choices of rows/depths is $o(1)$ by the union bound. Within one draw the two row types are already a fixed distance apart. Each truncated inverse distance $\min(m^3,|t-t'|^{-1})$ has expectation $O(1+(\log m)\log y+m^3\log y/y)$, by integrating the probability estimate at $u=1/v$ up to $v=m^3$. Markov bounds the sum over all draw pairs and choices by the right side of (6) with probability at least $3/4$, using a sufficiently large absolute implied constant. On the event of no close pair the truncation is exact. Since all the R1 conclusions have simultaneous probability $1-o(1)$, their intersection with this positive-probability event is nonempty.

For a full-column minor with $h$ columns and distinct invariant row indices $n_i$, the triangle inequality in the determinant expansion and (2) give
$$
 \log|\Delta|\le\log h!+C\sum_i(n_i+L+1)
       -\sum_i n_i\log\max(1,n_i)
       -2\min_{\sigma}\sum_i n_i\log q_{\sigma(i)},               \tag{7}
$$
with $q=b^j$ for a translation column, $q=1$ for the constant. The minimization may be restricted to nonvanishing products. The same bound holds for any column subset. Compared on the same invariant rows, (7) removes the positive term $\sum_i n_i\log(L+1)$ from the pole-cleared Robert estimate, and keeps the exact negative dilation scale. Formula (1) on a sparse pool instead costs $O(Nm^2\log(2m)\log y\,\log(2Nm\log y))$ at one depth and one further $\log(2y)$ at two. The earlier meromorphic result 5c9af817 R1 has the smaller jet cutoff $O(m(L+1)(1+\log y)^r)$ with distinct native depth budget $r=2$ or $4$. The comparison is between invariant-coordinate upper bounds at equal rows. The choice of the nonzero minor, the change of row coordinates to native $t^2$, and the denominators in (3) still enter its arithmetic height. The sparse ray scalar gcd estimate alone does not bound these determinants' native Smith index. In particular the positive and negative archimedean terms in (7) do not establish a cross-prime excess at the eligible columns.
