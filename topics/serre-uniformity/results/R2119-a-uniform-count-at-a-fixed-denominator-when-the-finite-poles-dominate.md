# A uniform count at a fixed denominator when the finite poles dominate

Let $p\equiv1\bmod3$ be a sufficiently large prime. Fix **any** integer $N>1$. Consider the distinct rational invariants $J$ of non-CM elliptic curves over $\mathbf Q$ with nonsplit-normalizer image at $p$ and $\operatorname{den} J=N$. Write $\omega(N)$ for the number of distinct prime divisors.

**Theorem.** There is an absolute effective constant $C$ such that at most
$$
                              3^{\omega(N)}
$$
of these invariants satisfy
$$
               \log N\ge C p^5\big(\log^+|J|+p\log p\big).           \tag{1}
$$
In particular for a single pole there are at most three in this range, with no lower bound on the real size of $J$. The estimate is independent of the pole primes and their multiplicities. It complements [the large real height count](R2119-at-most-three-high-rational-invariants-per-oriented-denominator-and-an-exponential-separation-otherwise.md).

The proof uses two labels of order three at every finite pole. Agreement of the first labels makes ratios ordinary units. Sufficiently frequent agreement of the second labels forces equality of those units. A second use of the same finite places then separates the Tate parameters by the first coefficients of the expansions.

## 1. Two labels at each pole

Use $U_i,E_i=U_i/U_{i+1}$ of [R2069, §1](R2069-determinant-cubic-and-quartic-units-near-quadratic-integral-height-and-depth-exclusions.md), with indices modulo three, and the same fixed cubic character $\chi$, root $\zeta$ generating its values and real cyclic cubic field $F$ of conductor $p$. Thus $\sigma E_i=E_{i+1}$ for the chosen generator $\sigma$ of $\operatorname{Gal}(F/\mathbf Q)$. These definitions and the transformation law apply without integrality. By [the cubic fractional ideal calculation, §1](R2119-a-linear-bound-in-the-primitive-logarithmic-denominator-from-one-cubic-fractional-ideal.md) all poles $q\mid N$ satisfy $q\equiv\pm1\bmod p$ and
$$
                 m_q=v_q(N)/p\in\mathbf Z_{>0}.
$$
The $E_i$ are units away from the poles. Fix once and for all an embedding of $\mathbf Q(\zeta_p)$ into $\overline{\mathbf Q}_q$ for each such $q$, and extend it as needed. The compatible Tate frame uses that primitive root of unity and a $p$-th root of the Tate parameter. In the frame the norm form is
$$
                        C_q((y+u x)^2-\lambda x^2),
$$
where $\lambda$ is a nonsquare. We fix one reference row of cusp orders $(v_i)$ from the form $y^2-\lambda_0 x^2$ with any one nonsquare $\lambda_0$, and put $r_i=v_i-v_{i+1}$. The first label $j_q$ is the unique cyclic shift for which
$$
                         v_q(E_i)=p m_q r_{i+j_q}.                    \tag{2}
$$
The second label is $\chi(C_q)$. Indeed each row of the norm form is reduced to the reference one by translating $y$ and scaling it by a square root of $\lambda/\lambda_0$. The resulting multiplier is $C_q\lambda/\lambda_0$. Thus the two labels together determine $\chi(\lambda)$, and fixing $\chi(C_q)$ determines the leading factors in the expansions. The nontrivial Fourier coefficient of the cusp orders has size $\asymp p^2$ by R2069 (4), so the shifts of $r$ are distinct and $\max|r_i|\asymp p^2$.

In fact all $v_i$ are integers. The only possibly nonintegral part of $6p B_2(x/p)$ is $6x^2/p$, and the sum of $x^2$ in each orbit is zero modulo $p$ by scaling with an element of $\ker\chi$ whose square is not one. The same argument for $xy$ cancels the phase prefactors. Translating $y$ to remove $u x$ replaces the $p$-th root by its product with $\zeta_p^{-u}$, without changing the leading monomial since $p v_i$ is divisible by $p$. Call the resulting root $T$, so $v_q(T)=m_q$. The expansions take the form
$$
 E_i=G_i\,T^{p r_{i+j_q}} F_i(T),\qquad
       F_i\in 1+T\mathbf Z[\zeta_p][[T]],                              \tag{3}
$$
where $G_i$ are the leading ratios for the actual $\chi(C_q)$ and are units at $q$. Here the $F_i$ are determined by $\lambda$ and $\chi(C_q)$. Formula (3) follows from the Siegel product just as in the cited calculation: at positive exponents all factors are integral powers of $1-\zeta_p^y T^a$ with $a>0$. The series converge at the stated arguments.

## 2. Frequent agreement forces equality of all three products

Cyclically relabel the three orbits on each curve so that its first label is zero at the smallest pole prime. Partition the invariants by their resulting tuple of first labels. There are at most $3^{\omega(N)-1}$ parts. In a part consider distinct invariants $J,J'$ with second labels agreeing on a subset $S$ of weight
$$
           \sum_{q\in S}m_q\log q\ \ge\ \tfrac16\sum_{q\mid N}m_q\log q
                                      =\frac{\log N}{6p}.              \tag{4}
$$
Write $E_i'$ for the products on the second curve. All $U_i'=E_i/E_i'$ in this paragraph are ordinary units by (2). For each shift $j$ put
$$
                  V_j=(U_0')^{r_{1+j}}(U_1')^{-r_j}.
$$
If $q\in S$ has shift $j$, (3) gives $v_q(V_j-1)\ge m_q$. The monomials cancel in this combination and the leading ratios on the two curves agree.

To bound the archimedean sizes, use any reduced complex period frame. For the orbit products of either curve the absolute logarithms in every embedding are
$$
                   \ll p^2(\log^+|J|+p\log p),                       \tag{5}
$$
with $J'$ used on the second curve. Indeed the cusp orders are $O(p^2)$, the negative logarithm of the absolute parameter is $\ll1+\log^+|J|$ by the expansion of $j$ and compactness off the cusp, and the leading constants have absolute logarithms $O(p^2\log p)$. The absolute parameter is at most $e^{-\pi\sqrt3}$. For each Siegel function the remaining factors in the first two progressions contribute $O(\log p)$ to the absolute log by $1-e^{-\pi\sqrt3/p}\gg1/p$ and geometric convergence beyond the first terms. Sum over the vectors with the $12p$ power to get (5).

Some shift carries at least one third of the weight of (4). For this $j$, if $V_j\ne1$, the nonzero integer norm of $V_j-1$ has absolute log at least $(\log N)/(18p)$ by the local congruences. But its log is at most
$$
                 O\big(p^4(\log^+|J|+\log^+|J'|+p\log p)\big)
$$
by (5), contradicting (1) for large $C$. Hence $V_j=1$. Applying the two conjugations in $F$ and taking real absolute logarithms shows every $U_i'$ has absolute value one. Indeed their log vector has sum zero by telescoping and the circulant relation has nonzero Fourier multipliers $r_{1+j}-r_j\zeta^{\pm1}$, since consecutive $r$ cannot both vanish. Thus $U_i'=\pm1$. For the next step the signs can be removed by squaring.

## 3. Separation at the same finite places

For fixed labels $j,\chi(C_q)$ define
$$
         P_\lambda(T)=F_0(T)^{2r_{1+j}} F_1(T)^{-2r_j}
                      =1+D_\lambda T+O(T^2).
$$
In this section all series remainders have integral coefficients over $\mathbf Z[\zeta_p]$. The equality of squares above, (3) and cancellation of the monomial show at each $q\in S$ that
$$
                        P_\lambda(T)=P_{\lambda'}(T').
$$
There are only nine label pairs. For each pair the derivative is of the form
$$
       D_\lambda=-24p\sum_{y\in\mathbf F_p}w_{i(y,\lambda)}\zeta_p^y,
 \qquad
    (w_0,w_1,w_2)=2(r_{1+j},-r_{1+j}-r_j,r_j),
 \quad
     \zeta^{i(y,\lambda)}=\chi(C_q)\chi(y^2-\lambda).
$$
This is the contribution of the two rows $x=1,p-1$. As in [the derivative separation, §1](R2119-at-most-three-high-rational-invariants-per-oriented-denominator-and-an-exponential-separation-otherwise.md), every $D_\lambda$ is a nonzero real algebraic integer and $D_\lambda\ne\pm D_{\lambda'}$ for distinct parameters with these labels. The same proof works with these weights because they sum to zero and are not constant. All conjugates have size $p^{O(1)}$.

Choose an $i$ for which $r_{i+j}\ne0$ and put $k=2p|r_{i+j}|\ll p^3$, choosing it once per label pair. At $q\in S$ use valuations normalized by $v_q(q)=1$, and write $\equiv$ for equality modulo valuation at least $m_q$. Since $v_q(T)=v_q(T')=m_q$, the equalities of the series and of $E_i^2$ give
$$
             D_\lambda(T/T')\equiv D_{\lambda'},\qquad
                                (T/T')^k\equiv1 .
$$
If $\lambda\ne\lambda'$ this forces
$$
                     v_q(D_\lambda^k-D_{\lambda'}^k)\ge m_q.          \tag{6}
$$
The integer inside this valuation is nonzero by the real separation up to sign. If $\lambda=\lambda'$, we have $T\ne T'$ since equal Tate parameters would imply $J=J'$. Factoring $T-T'$ from the series difference gives $v_q(D_\lambda)\ge m_q$ instead.

The total possible weight in these alternatives is $O(p^5\log p)$. To check this without a factor for every ordered pair, a simultaneous change $(\lambda,\lambda')\mapsto(h^2\lambda,h^2\lambda')$ with $\chi(h)=1$ conjugates both derivatives by $\zeta_p\mapsto\zeta_p^h$. For each fixed pair of labels, $\chi(\lambda)=\chi(\lambda')$ is fixed, and the subgroup of such squares acts transitively on the nonsquares in that class. Thus the conjugacy lists for (6) need at most $p$ representatives, indexed by $\lambda'/\lambda$. Each nonzero integer of (6) has log absolute norm $O(p k\log p)=O(p^4\log p)$. The bound for equal parameters needs only one derivative norm per label pair. Any $q$ in a given list contributes at least $m_q\log q$ to the log absolute norm of its representative, irrespective of which embedding gives (6). Summation proves the bound. This contradicts (4) and (1) with $C$ sufficiently large.

## 4. Counting the label tuples

There cannot be four distinct invariants with the same first-label tuple. At every pole at least two among four have the same second label, since it has only three possibilities. Summing the weights over the six unordered pairs gives at least the total weight of the poles, forcing (4) for one pair. This has just been excluded. Thus each of the $3^{\omega(N)-1}$ first-label tuples contributes at most three invariants.
