# R2307 — The common translation ideal of the genuine Bernoulli table and its exact local periods

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-common-translation-ideal-of-the-genuine-bernoulli-table-and-its-exact-local-periods.md)。以下保留全部证明正文。

# The common translation ideal of the genuine Bernoulli table and its exact local periods

For $6\mid k$, $k>0$, take the rational numbers
$$
   A_k=u_k\left(\frac{B_k-B_{k/3^{v_3 k}}}{k}\right)^2
$$
of the [Bernoulli difference for the ordinary centers](../notes/2026-12-12-a-bernoulli-difference-for-all-ordinary-centers-and-the-separated-dilations-of-the-original-theta-section.md). Fix its finite excluded set $S_0$ and put $R=\mathbf Z[1/S_0]$. For $d,n\ge1$ define a table in the additive group $\mathbf Q/R$ by
$$
                          b_d(n)=n A_{6dn}\bmod R .
$$
All orders and periods below refer to the usual *index* $n$; the positive integer $d$ selects a row. Let $S$ denote forward translation in $n$ and define the ideal
$$
 \mathcal I=\{P\in\mathbf Z[X]:P(S)b_d(n)=0
                                      \text{ for all }d,n\ge1\}.
$$
This ideal gives a criterion for ordinary prime infinitude without an archimedean height threshold.

At a retained split $p$ write $m_p=(p-1)/6$, $t_p$ for the valuation of the original first coefficient in the ordinary trivial-tame measure (infinite at zero), $a_p$ for the ordinary Hasse scalar of $E_1:y^2=x^3+1$ in the Néron coordinate, and $o_p$ for its multiplicative order in $\mathbf F_p^\times$. The primes in
$$
       \mathcal T=\{p\text{ retained split}:t_p<\infty\}
$$
are precisely the retained split primes of finite whole usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$.

**Theorem.** In $\mathbf Z[X]$ one has
$$
                  \mathcal I=\bigcap_{p\in\mathcal T}
                                      (X^{m_po_p}-1).                      \tag{1}
$$
In particular the table has a nonzero simultaneous translation relation exactly when $\mathcal T$ is finite. In that case the least common positive period of all the rows is $\operatorname{lcm}_{p\in\mathcal T}m_po_p$, with empty lcm one. A fixed row $d$ already has least period
$$
 \operatorname{lcm}_{\substack{p\in\mathcal T\\t_p\le v_p d}}
                    \frac{m_po_p}{\gcd(m_po_p,d)}                         \tag{2}
$$
when this lcm is finite, and otherwise has no period. Thus testing rows at arbitrary dilations includes every finite valuation of a first coefficient, even if individual rows have periods.

## The entire principal part at a split place

Use the actual unit-restricted Mellin measure $M_p(T)$ of $C$ before reference division and the unit formal-group period $\Omega$ of the [ordinary comparison](../notes/2026-12-12-the-complete-zero-divisor-and-unit-content-of-the-original-ordinary-unary-measure.md). For $e=p-1\mid k$, put $h=1+v_p k$. The true moment identity of the [Bernoulli ordinary calculation](../notes/2026-12-10-one-bernoulli-sum-detecting-the-ordinary-study-primes-in-the-split-class-seven-modulo-twelve.md) uses $\Omega^k u_k$ multiplied by an Euler unit $1+O(p^k)$. Here and below $O(p^a)$ means valuation at least $a$ in the unramified marking. The input of the Mellin measure is $(1+p)^k-1=k\log(1+p)+O(p^{2h})$, and $M_p(0)=0$. Writing $b=M_p'(0)$ gives
$$
                u_k=b\,k\log(1+p)\,\Omega^{-k}+O(p^{2h}).
$$
The Euler error is absorbed since $k\ge h$. The Bernoulli factor in $A_k$ equals $(p-1)/(pk)+O(1)$, by the polar-term congruence in the Bernoulli difference theorem. The cross term on squaring gives an integral contribution after multiplication by $u_k$, whose valuation is at least $h$. Therefore
$$
         A_k\equiv \frac{c_p\,\xi_p^{k/e}}{pk}\pmod{\mathcal O_p},
       \qquad c_p=\frac{(p-1)^2\log(1+p)}p\,b .                           \tag{3}
$$
Here $\xi_p$ is the Teichmüller lift of the residue of $\Omega^{-e}$. Indeed $(\Omega^{-e}/\xi_p)^{k/e}=1+O(p^h)$. The invariant $t_p$ is $v_p(c_p)$ because the other factors defining $c_p$ are units.

The residue of $\Omega^{-e}$ can be read from the true rank-zero reference. At $k=e,2e$ its unit moments reduce to the same nonzero mass after multiplication of its full derivatives by $\Omega^k$ and the Euler factor. Consequently the quotient of its full derivative at $2e$ by that at $e$ reduces to $\overline{\Omega^{-e}}$. The [ordinary Hasse recurrence](../notes/2026-12-12-the-irreducible-projective-jet-locus-its-affine-cone-and-algebraic-independence-at-polynomial-weights.md) identifies this quotient with $a_p\bmod p$. Thus $\xi_p\in\mathbf Z_p^\times$ has order $o_p$. The constant $c_p$ also lies in $\mathbf Q_p$: in (3) take $k=e p^j$, multiply by $pk$, and let $j$ tend to infinity. Since $o_p\mid p-1$, $\xi_p^{p^j}=\xi_p$, and the rational approximants converge to $c_p\xi_p$. This includes the zero case. We may consequently read (3) in $\mathbf Q_p/\mathbf Z_p$. At every unmarked index $e\nmid k$ the rational $A_k$ is $p$-integral, as it is at every retained inert prime.

For the row $d$ at a retained split $p$ this gives, now in $\mathbf Q_p/\mathbf Z_p$,
$$
 b_d(n)=\frac{c_p}{6dp}\, f_{p,d}(n),\qquad
 f_{p,d}(n)=
 \begin{cases}\xi_p^{dn/m_p},&m_p\mid dn,\\0,&m_p\nmid dn.\end{cases}    \tag{4}
$$
When $t_p>v_p d$ this component is identically zero. Otherwise the scalar in (4) has negative valuation. Distinct values of $f_{p,d}$, including zero and any of its distinct Teichmüller values, differ by units. The exact local period can therefore be computed in characteristic zero. Put $g=\gcd(m_p,d)$. The nonzero positions are the multiples of $m_p/g$ and the values there advance by $\xi_p^{d/g}$. Their period is $(m_p/g)o_p/\gcd(o_p,d/g)=m_po_p/\gcd(m_po_p,d)$. A rational class vanishes modulo $R$ exactly when it vanishes in $\mathbf Q_p/\mathbf Z_p$ at every retained prime. This proves (2).

## Arbitrarily deep rows recover all roots of unity in the translation ideal

Fix $p\in\mathcal T$, write $m=m_p$, $o=o_p$, $\xi=\xi_p$ and let $\Lambda$ be the set of $m$ roots of $Y^m=\xi$ in an algebraic closure of $\mathbf Q_p$. For any $d_0\ge1$ take $d=d_0 p^j$ with $p^j\equiv1\bmod mo$, for arbitrarily large $j$. These exponents exist since $p\nmid mo$. Then $f_{p,d}=f_{p,d_0}$ identically. If $P\in\mathcal I$, (4) forces $P(S)f_{p,d_0}(n)$ to have arbitrarily high valuation at every $n$, so it vanishes exactly. We have the finite expansion
$$
                       f_{p,d_0}(n)=\frac1m\sum_{\lambda\in\Lambda}
                                                       \lambda^{d_0n}.
$$
After equal characters are collected, their coefficients are positive rational multiples of $1/m$. The Vandermonde determinant on consecutive positive integers proves independence of the distinct characters. Hence $P(\lambda^{d_0})=0$ for every $\lambda\in\Lambda$, for every positive $d_0$.

At least one $\lambda\in\Lambda$ is primitive of order $mo$. To see this, fix a primitive $mo$th root $\eta$ and write $\xi=\eta^{mk}$ with $\gcd(k,o)=1$; this convention also allows $o=1$. Among $k+oh$ one can avoid every prime divisor of $m$ prime to $o$ by CRT. The resulting $\eta^{k+oh}$ is primitive and has the required $m$th power. Its positive powers include all $mo$th roots of unity. Thus the monic polynomial $X^{mo}-1$ divides $P$ in $\mathbf Z[X]$. Conversely any such multiple annihilates all the local characteristic-zero sequences in (4), so works to every precision. Intersect over all primes to obtain (1). An infinite $\mathcal T$ gives unbounded $m_p$ and forces a polynomial in the intersection to vanish identically. For finite $\mathcal T$ its ideal contains a period polynomial, and (1) gives the least possible common period.

## Size of the individual local periods

In the dyadic range $X\le p\le 2X$ all but $o(X/\log X)$ split primes have
$$
                            o_p> X^{1/4}/\log X.                            \tag{5}
$$
Use the integer Frobenius trace of $E_1$ for $a_p$; it reduces to the Hasse invariant. It has $|a_p|\le2\sqrt{2X}$. The rational two-torsion point $(-1,0)$ makes the trace even at these odd primes and excludes $a_p=\pm1$. The trace zero does not occur at a good split prime. For every other integer $a$ in this trace interval and $1\le l\le Y$, the integer $a^l-1$ is nonzero and has $O(l+1)$ distinct prime factors at least $X$, by its absolute size. Thus at most $O(\sqrt X(Y+1)^2)$ primes in the interval with these traces have order at most $Y$. Taking $Y=X^{1/4}/\log X$ proves (5). At the remaining primes the intrinsic candidate period $m_po_p$ exceeds a constant times $X^{5/4}/\log X$. Equation (5) concerns the order of the genuine reference mark, irrespective of whether the target's first coefficient vanishes there.

## A common translation test for both reduction types

The double Bernoulli trace in the preceding Bernoulli difference theorem also has a higher-digit formula. For $6\mid k$, take its $L$, $r=L+k$, $s=L-k$, and write $\beta_k=\beta_{r,s}$. Put $t=v_pk$. At a good $p\ge5$ with $e_p=p-\chi_{-3}(p)\mid k$ one has
$
       \beta_k=\frac{\gamma_p}{p^2}+O(p^{t-1}),\qquad
       \gamma_p=\begin{cases}(p-1)^2,&p\text{ split},\\p^2-1,&p\text{ inert}.
                        \end{cases}                                      \tag{6}
$
In particular the error estimate includes $p\mid k$. To prove it, expand the defining double Volkenborn average on $x=c+pX,y=b+pY$ for $0\le b,c<p$, using the Bernoulli polynomial power-sum evaluation in each variable. Before the common factor $p^{-2}$, the constant term is $(c+\delta b)^r(c-\delta b)^s$. Both exponents are positive multiples of $p^t$ and at least $k$. A nonunit among the base factors gives zero modulo $p^{t+1}$. At units replace each by its Teichmüller representative modulo $p^{t+1}$ after powering. At a split prime the two residue coordinates are independent, and $p-1\mid r,s$. All $(p-1)^2$ unit pairs therefore contribute one. At an inert prime these Teichmüller units are conjugates, and $p^2-1\mid r+ps$, as in the proof of the double trace. Each of the $p^2-1$ nonzero field elements contributes one.

A term of total positive degree $l$ in $X,Y$ before averaging contains $p^l\binom rj\binom s{l-j}$ with at least one positive lower index. Its valuation is at least $t+l-\lfloor\log_p l\rfloor$. Taking the double moment can lose at most two digits by von Staudt–Clausen. For $l\ge3$, $l-\lfloor\log_p l\rfloor-2\ge1$ at $p\ge5$. For $l=1,2$ the Bernoulli factors involved are integral and there is no loss. Thus all positive-degree contributions are zero modulo $p^{t+1}$ before division by $p^2$. This proves (6).

Now fix the step $H$ on which the genuine ratios $q_k=c_k/v_k$ are defined and nonzero, as in the [adjacent denominator theorem](../notes/2026-12-12-genuine-adjacent-denominators-their-exact-primewise-slopes-and-a-common-two-window-test.md), and exclude the fixed primes dividing $H$. For multiples $k$ of $H$, let $W_k$ be the retained squarefree product given by the denominator of $\beta_k$ divided by its radical. For a rational class modulo $R$ write $\operatorname{pr}_{W_k}$ for its primary projection onto the primes dividing $W_k$. This is a finite operation on rational numbers: if the reduced denominator away from the exclusions is $uv$ with $u$ supported on $W_k$ and $(u,v)=1$, Bezout's identity splits the class into its $u$- and $v$-parts. Form the second table
$
            b^*_d(n)=n\operatorname{pr}_{W_k}
                         \left(q_k\,\beta_k/k^2\bmod R\right),
                                \qquad k=Hdn.
$
For each retained $p$ set $m^*_p=e_p/\gcd(e_p,H)$ and $t^*_p=v_p(F'_p(0))$ for the corresponding integral unit-reference ratio. Then the ideal of all integer polynomials annihilating every row of this table is
$
           \bigcap_{\substack{p\ {\rm retained,\ either\ type}\\
                                         t^*_p<\infty}}(X^{m^*_p}-1).      \tag{7}
$
In particular failure of every nonzero integer translation relation on this one rational table is equivalent to the actual infinitude of finite usual primary groups among the retained primes of either type.

Indeed the support projection is the identity on the $p$ component precisely when $e_p\mid k$, and it is zero elsewhere. On that principal branch the actual interpolation gives
$
                 q_k=F'_p(0)\,k\log u_p+O(p^{2+2t}),
$
where $v_p(\log u_p)=1$. The split Euler correction again lies in $1+O(p^k)$ and the inert interpolation is exact. Using (6), $v_p(q_k)\ge1+t$, and dividing by $k^2$ gives the entire local polar part
$
 \frac{q_k\beta_k}{k^2}\equiv \frac{c^*_p}{pk}\pmod{\mathcal O_p},
           \qquad c^*_p=\gamma_p F'_p(0)\log(u_p)/p .
$
The coefficient has valuation $t^*_p$ and lies in $\mathbf Q_p$ by taking $k=H e_p p^j$ and the limit of the rational numbers $pk\,q_k\beta_k/k^2$. Thus the local row is exactly $(c^*_p/(Hdp))\,1_{m^*_p\mid dn}$ modulo $\mathbf Z_p$. For $d=p^j$ the indicator is unchanged, and arbitrary $j$ detects every precision when $c^*_p\ne0$. Its characteristic-zero translation annihilator is the ideal $(X^{m^*_p}-1)$ by the Fourier expansion over *all* $m^*_p$th roots of unity. That ideal also annihilates every other row at $p$, whose local period divides $m^*_p$. Intersecting proves (7). The $m^*_p$ are unbounded on every infinite set of retained primes because $H$ is fixed.

The arithmetic question is now whether this particular rational table admits any nonzero integral translation relation modulo $R$ simultaneously at all row dilations. Its exact analytic dilation formula and separated positive types are available from the Bernoulli difference theorem. Those complex asymptotics concern the full rational values, while (1) allows an arbitrary integral value in each translated entry. Excluding that integral possibility remains necessary for an infinitude result.
