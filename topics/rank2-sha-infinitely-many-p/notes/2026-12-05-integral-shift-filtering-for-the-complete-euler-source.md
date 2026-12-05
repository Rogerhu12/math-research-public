# Integral shift filtering for the complete four-curve Euler source

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

Retain $C_n=B_{4n}=P_n/R_n$, the allowed monoid $\mathcal T$, the nodes $x_a=\psi_{17,-}(a)^{-24}$, the nonzero coefficients $w_a$, and the true derivative-product rows of the [positive rational reference construction](2026-12-05-a-positive-rational-reference-with-fixed-euler-shells-removed.md). Thus $C_n=\sum_a w_ax_a^n$ and $|x_a|=(Na)^{-12}$. The construction below removes finitely many full shells using an integer polynomial in the forward shift, without evaluating a negative power of a removed node at the moving index. We keep the resulting additional original derivative factors.

## Fixed positive-weight specialization

Fix an integer $i\ge1$. For every sufficiently large split $p$ outside a finite set depending on $i$, and every $n\ge1$ with $p-1\mid24n$, one has
$$
 C_{n+i}\equiv C_i\pmod p,\qquad C_i\in\mathbf Z_p^\times.
$$
More precisely each of the four individual derivatives at the moving and fixed indices, normalized by its own unit formal period and its unit Euler factor, gives the same nonzero residue.

To see this, put $J=24i$, $N=24n$ and consider the bounded local unit measure for any of the four curves. The moments at $N+J$ and $J$ are congruent modulo $p$ since $x^{N+J}\equiv x^J$ on $\mathbf Z_p^\times$. The fixed moment is $\Omega_p^J(1-\pi^{J+1}/p)J!b_{D,\pm,4i}$. The fixed rational derivative $J!b_{D,\pm,4i}$ is nonzero by its absolutely convergent complex Hecke Euler product; exclude its finitely many numerator and denominator primes. Its formal period is a unit and the Euler factor is one modulo $p$, since $J>0$. The same Euler observation holds at $N+J$. Comparing the two signs in each pair on their synchronized formal parameters gives the elementary factor $2^N$, as in the [four-curve comparison](2026-12-05-two-rank-zero-twists-remove-two-complete-euler-progressions.md); this is one modulo $p$. The product of the two comparisons proves the assertion. In particular $((24(n+i))!)^2R_{n+i}$ is a unit on the indicated moving rows. This uses only fixed noncentral positive moments, with no inference from an arbitrary tame character.

## A tail that is a unit on every original row

For a fixed $Y\ge1$ set
$$
 F_Y(X)=\prod_{\substack{a\in\mathcal T\\Na\le Y}}(1-x_a^{-1}X)
       =\sum_{j=0}^{m}c_jX^j\in\mathbf Z[X].
$$
The coefficients are rational algebraic integers by complex conjugation and integrality of all $x_a^{-1}$. Write $S$ for forward shift. Choose some fixed $k\ge1$ with $(F_Y(S)C)_k\ne0$. Such a $k$ exists, even arbitrarily large: the remaining series has weights $w_aF_Y(x_a)\ne0$ at infinitely many distinct tail nodes and is absolutely convergent after one shift. Its first nonzero shell cannot vanish in every sufficiently large block of consecutive evaluations, by the elementary Vandermonde argument in the [projective Euler note](2026-12-05-a-projective-euler-matrix-for-the-original-rank-two-curve.md).

Let $I=\{k+j:c_j\ne0\}$ and
$$
 H_n=\sum_{i\in I}c_{i-k} C_{n+i}
     =\sum_{Na>Y}w_a x_a^k F_Y(x_a)x_a^n.
$$
Here $H_0\in\mathbf Q^\times$. At every sufficiently large eligible split $p$ and all $p-1\mid24n$, the fixed-weight specialization gives $H_n\equiv H_0\pmod p$, hence $v_p(C_n/H_n)=v_p(C_n)$. The reference may vanish at other indices; its projective row uses no such division. For a formulation containing every original $B_h$ with $h=(p-1)/6$, the identical argument on $C_n=B_n$ uses exponent $6$ in place of $24$ and the central condition $p-1\mid6n$.

## The exact original rows and their archimedean estimate

The integral-filter model is the following pair, before clearing any Taylor denominators:
$$
 P_n^*=P_n\prod_{i\in I}R_{n+i},\qquad
 R_n^*=R_n\sum_{i\in I}c_{i-k}P_{n+i}
                 \prod_{\substack{j\in I\\j\ne i}}R_{n+j}.
$$
Over the reals divide by the nonzero factor $D_n=R_n\prod_{i\in I}R_{n+i}$ to recover exactly $C_n$ and $H_n$. At finite places all entries can be formed without inverting any moving rank-zero critical numerator. Both rows have the same original derivative clearing
$$
 ((24n)!)^2\prod_{i\in I}((24(n+i))!)^2 .
$$
Each individual term has precisely $2(1+|I|)$ actual elliptic derivative factors. At the original eligible $p$ on a central row this clearing times $D_n$ is a unit, by the central rank-zero comparison and the fixed positive-weight specializations. The integer filter coefficients satisfy
$$
 \log\sum_j|c_j|\le\sum_{Na\le Y}\log(1+(Na)^{12})
       \ll m\log(2Y).
$$
They do not introduce a finite-place factor of the form $J_Y^{24n}$ for the removed primes.

With $d$ distinct old ideal labels and $s=2d$, use the two blocks $R_n^*x_a^n$ and $P_n^*x_a^n$ with consecutive $n=u,\ldots,u+s-1$. All normalized spectral nodes belong to $\mathcal T$. Put $t_Y=(\min_{Na>Y}Na)^{-12}$. Each reference node has radius at most $t_Y|x_a|$ in its assigned column. On the tail $|F_Y(x_b)|\le2^m$ since every factor has $|x_a^{-1}x_b|<1$. We may take $k$ sufficiently large that $2^m t_Y^k\le1$ and $H_0\ne0$, so the absolute column masses after one shift are bounded by the fixed $\sum_b|w_bx_b|$. The proof using the $d$ reference columns in the positive-reference note now applies with $t=t_Y$. Restoring the actual row factors $D_n$ gives the explicit estimate
$$
\begin{split}
 \log|\det|
 &\le -6s^2\log s-\tfrac92s^2\log\log s
     +\bigl(d(d-1)/2+d(u-1)\bigr)\log t_Y\\
 &\quad +O\bigl((1+|I|)(s^2+su)+s\sum_{i\in I}i\bigr).
\end{split}
$$
The constants can be chosen independently of $Y,k,I$ once $2^mt_Y^k\le1$. In particular the actual archimedean row factor, as well as the number of factorials at finite places, varies with the filter.

The two normalized column families are independent for every finite set of distinct labels. If $D V+E W=0$ is a formal relation, take $b$ minimal in the union of the finite supports of $D,E$. Here $V=\sum w_a[a]$ and $W=\sum w_a x_a^kF_Y(x_a)[a]$. For infinitely many allowed prime ideals $q$ outside the supports of these finite multipliers, the coefficient at $bq$ equals
$$
 w_q\bigl(D_b+E_b x_q^k F_Y(x_q)\bigr).
$$
Since $X^kF_Y(X)$ is nonconstant and the $x_q$ are distinct, both $D_b$ and $E_b$ would be zero, a contradiction. The difference-determinant and first-shell proof in the projective Euler note gives nonzero consecutive determinants with bounded gaps for each fixed parameter set.

For fixed $I$, relative to a single four-curve row the factorial ledger contains $|I|$ additional *pairs* of factorials, even at the leading $n\log n$ scale of an archimedean factorial. A finite sum of shifts of the raw numerator $P_n$ by itself would have a common factorial clearing at the maximum order, but would filter the raw spectrum of $P_n$ rather than the quotient spectrum proved above. Matching the original filtered rows to a lower-cost common integral model remains open.
