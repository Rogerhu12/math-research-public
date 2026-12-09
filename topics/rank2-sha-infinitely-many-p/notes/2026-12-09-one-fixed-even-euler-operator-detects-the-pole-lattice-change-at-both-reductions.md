# One fixed even Euler operator detects the pole-lattice change at both reductions

Use the complete degree-90 section $S$ for $E_{225}$, its derivatives $u_k=S^{(k)}(0)$ and the six-term marked weight-one formula in [the two Euler ladders](2026-12-09-the-two-fixed-euler-ladders-their-ordinary-parent-trace-and-nonzero-block-hankel-minors-of-linear-size.md). We keep the variable $v=-4t^3/27=x_0t^3$, $Z=tB/A$, $F_2=t^6 f_2(v)$, $Y=AF_2$ and $D_Z=Z\,d/dZ$. In particular only $6\mid k$, $k\ge6$, occur in $Y$, and
$$
 y_k=[Z^k]Y=\frac{(-540)^{-k}}{35^2\,6!(-540)^{-6}}\frac{u_k^2}{k!}.
$$
Consider the **single rational-coefficient germ**
$$
 \mathcal B(v)=v^{-2}(D_Z^2-1)^{-6}Y
       =v^{-2}\sum_{6\mid k,\ k\ge6}\frac{y_k Z^k}{(k^2-1)^6},
 \qquad c_i=[v^i]\mathcal B(v).                                   \tag{1}
$$
The inverse takes the displayed Taylor solution. Both signs in the Euler operator are fixed in characteristic zero. In particular the sequence $c_i$ and the minor selected below are the same at all primes.

There is a fixed integer $d$ such that, for every $m$, one can select $m$ increasing rows $I\subset[0,m+d-1]$ giving
$$
                      \det(c_{i+j})_{i\in I,\ 0\le j<m}\ne0.         \tag{2}
$$
Indeed the partial fraction decomposition of $(X^2-1)^{-6}$ gives a fixed rational combination of the two Euler chains of depths $1,\ldots,6$. Both highest partial-fraction coefficients are nonzero. At a first $B$-zero at an auxiliary inert prime, the positive sixth chain has a nonzero $Z(\log Z)^6$ term and all other terms have logarithmic degree $\le5$, as proved in the two-ladder source. Thus (1) is not rational. It is regular at zero since $Y$ starts in degree six in $Z$ and $Z^6$ starts in degree two in $v$. The holomorphic slit continuation, endpoint moderate growth and finite sign-change argument for an iterated chain apply to this finite sum as well. For the last point take a common nonoscillating differential field for all finitely many real and imaginary primitives, successively adjoining them in their integration order. A real primitive of an element of such a differential field can be adjoined by the leading-coefficient and Rolle induction given in [the ordinary pole-lattice proof](2026-12-09-a-quadratic-saving-in-the-denominator-lattice-of-fixed-near-principal-hankel-minors-of-the-ordinary-marked-primitive.md). Zero jump identically would make the function rational. A fixed polynomial on $[0,1]$ cancelling endpoint terms and changing sign at the interior sign changes then makes the jump a positive measure. Testing a column relation against the product of that polynomial and the relation proves (2), exactly as there. This also gives the same unscaled $\log R$ upper bound on these determinants for $R<4$.

## The simultaneous local calculation

At every sufficiently large prime $p$ set
$$
 \epsilon=\begin{cases}1&p\equiv2\bmod3,\\-1&p\equiv1\bmod3,\end{cases}
 \qquad r=p+\epsilon,\quad h=r/3,\quad n=h-2 .
$$
In the inert case put $e_p=v_p(N_p(1))$ with the original signed endpoint normalization, so $u_r=r!N_p(1)$. In the split case put $e_p=v_p(u_{p-1})-1$. Both are nonnegative, with infinity allowed. In both cases
$$
     \#\Sha(E_{225}/\mathbf Q)[p^\infty]=\infty\quad\Longrightarrow\quad e_p\ge1 .
 \tag{3}
$$
For the inert case this is $N_p(1)\equiv N_p(0)\bmod p$ and the signed Bockstein comparison. For the split case it is the ordinary mass and logarithm of the genuine first slot with the unit seven multiplier. All normalizations are given before (5) in the two-ladder source. Consequently
$$
 v_p(y_r)=
   \begin{cases}
      1+2e_p &p\equiv2\bmod3,\\
      2+2e_p &p\equiv1\bmod3 .
   \end{cases}                                                      \tag{4}
$$

Use the band $m+d\le n\le2m-2$ and put $K=2m+d-2$, so $K+2<2h$. In the truncation of (1) through $v^K$ the $k=r$ term is
$$
    \eta_p v^n V_p(v),\qquad
    \eta_p=x_0^{-h}y_r/(r^2-1)^6,\qquad
    V_p=(B/A)^r\equiv1\pmod v .
$$
Here $v_p(r^2-1)=1$, and all coefficients of $V_p$ needed in the displayed window are integral. Every term in the remainder has coefficients in $p^{-1}\mathbf Z_p$ up to $K$ and integral coefficients below $n$.

We give the checks at the inert primes in particular. Up to degree $2h-1$, $A$ is integral below $h$ and has coefficients in $p^{-1}\mathbf Z_p$ throughout; $B$ is integral there. At split $p$ the same bounds hold after interchanging $A$ and $B$. These statements are the explicit Gauss parameter thresholds of [the first period calculation](2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md). They persist for an arbitrary positive or negative integral power of $B/A$: a coefficient of degree $<2h$ can contain at most one input of index $\ge h$, and its remaining factors are integral. The leading constant is one. For $k=6j<r$, both $k!$ and $k^2-1$ are units, since $k< p-1$. For $6\mid k>r$ which can contribute, $p<k\le3(K+2)\le 2p-1$. The congruence $k=\pm1\bmod p$ in this interval has no further multiple of six (in particular $2p-1$ is odd). Thus $k!$ costs one power, and its preceding $v^{k/3}$ leaves fewer than $h$ degrees for $B/A$. The claimed bounds follow. No changes of basis depending on a choice of ordinary or supersingular projection enter this calculation.

Write $L_I=\#\{i\in I:i\ge n-m+1\}$ and $\delta_p=6-v_p(y_r)$. When $\delta_p\ge2$, the negative Smith elementary divisors of the actual matrix (2) are exactly $p^{\delta_p}$ with multiplicity $L_I$. When $\delta_p\le1$, there are at most $L_I$ negative elementary divisors and each has denominator at most $p$. To see this, when $\delta_p\ge2$ the reduction of $p^{\delta_p}(c_{i+j})$ starts in row $i$ with a unit in column $n-i$ precisely for the $L_I$ large rows. Those columns are distinct and nonnegative. The remaining rows were integral before the scaling. Invert the resulting $L_I$-square unit pivot after scaling and use integral column operations followed by integral row operations to clear it. This pays for all off-diagonal entries and leaves an integral block. When $\delta_p\le1$, only the same $L_I$ rows can have any denominator at all.

At split primes the unconditional denominator-length allowance is $4L_I$, falling to $2L_I$ under (3). At inert primes it is $5L_I$, falling to $3L_I$. Thus if the usual primary group is infinite at all but finitely many primes, the sum of the reductions in these two permissible denominator lengths on the **same** nonzero matrix is
$$
       \sum_{\substack{p\\m+d\le(p+\epsilon)/3-2\le2m-2}}
                         2L_I\log p=(3+o(1))m^2 .                   \tag{5}
$$
Here $L_I=2m-1-n+O(d)$, and partial summation of the prime number theorem gives weighted density $3/2$ in the $h$-variable for each residue class. The integral of $2m-h$ over $[m,2m]$ is $m^2/2$. As in the single-sign calculation, (5) is a difference of unconditional and conditional upper budgets for actual pole lattices. In particular it does not assert that $e_p=0$ at a positive density of primes.

## A full lower-index return for the ordinary Hurwitz pole blocks

The ordinary source in the preceding link also considered the unaltered Hurwitz sequence $b_j=u_{6j}^2/(6j+1)^s$, for a fixed positive integer $s$. There is an additional exact reduction useful when the first resonance is followed by others. With $q=(p-1)/6$, for any $l\ge0$ such that $p\nmid6l+1$,
$$
               p^s b_{q+pl}\equiv a_p^{\,2(6l+1)} b_l\pmod p .      \tag{6}
$$
Here $a_p$ is the Hasse scalar in the original differential. The identity $6(q+pl)+1=p(6l+1)$ pays the complete denominator; the ordinary curvature recurrence gives $u_{(6l+1)p-1}\equiv a_p^{6l+1}u_{6l}\bmod p$ for $l>0$. At $l=0$ one instead uses $u_0=0$ and the original vanishing of the unit mass modulo $p$. These give (6) on all the stated indices. In particular its first nonnative value $l=1$ is a unit for sufficiently large ordinary primes.

For clarity, if the full index window is below $q+pq$, sorting the rows and columns of a Hurwitz Hankel matrix by their residues modulo $p$ exhibits the whole reduction after multiplication by $p^s$. A residue block is zero unless its two residues add to $q$ modulo $p$. On a surviving block write its row and column as $i=i_0+pi'$, $j=j_0+pj'$ for least residues $i_0,j_0$. Then $l=i'+j'+(i_0+j_0-q)/p$ in (6); the shift is zero or one. Thus each such block is the corresponding lower-index Hankel matrix of the fixed $b_l$, multiplied by row and column units. This retains all later nonnative masses in that window. Formula (6) concerns the fixed Hurwitz coefficients; the full nonlinear period substitution and both factorials in (1) were treated separately in (4)–(5).

The local bound (5) supplies a quadratic gain at good ordinary and inert primes simultaneously. An upper bound for the full denominator of (2) sufficiently small to yield a contradiction to cofinite infinitude of the usual primary groups remains to be proved.