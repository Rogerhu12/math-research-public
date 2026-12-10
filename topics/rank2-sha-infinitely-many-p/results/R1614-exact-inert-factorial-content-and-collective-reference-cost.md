# R1614 — Exact inert factorial content and the collective cost of the reference

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md)。以下保留全部证明正文。

# The exact inert factorial content of the original theta jets and the collective cost of the six-step reference

Write $h_n=D^nC(0)$ for the Néron derivatives of the fixed degree-90 section $C=\sigma^{90}P_{225}(x^3)$ on $y^2=x^3+1$. They are rational integers by [the integral sigma estimate](../notes/2026-12-10-a-rational-matrix-for-both-reductions-and-the-growth-of-its-arithmetic-rows.md) together with Ônishi's integrality theorem and $x\sigma^2=(\sigma')^2-\sigma\sigma''$. In particular $h_6=35\cdot6!$. Fix a finite set $S$ containing the exceptions to the original ordinary and inert interpolation formulas and all primes at most 13. Localization and gcd below always disregard $S$. Write $\chi(q)=1$ or $-1$ according as $q$ splits or is inert in $\mathbf Q(\sqrt{-3})$.

Define an explicit integer depending only on the index,
$$
 m_q(n)=\left\lfloor\frac{n}{q+1}\right\rfloor,\qquad
 D(n)=\prod_{\substack{q\notin S\\ \chi(q)=-1}}
        q^{\,v_q(n!/(q m_q(n))!)},\qquad v_n=h_n/D(n).               \tag{1}
$$
The product is finite. We give the integral proof, the exact common content after deleting arbitrarily long prefixes, and a uniform bound for the cost of restoring the factor at the shift by six.

## Every inert residue class of the fixed section

For an inert $q\notin S$ put $Q=q+1$. The [corrected unary sigma expansion](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) gives a curvature scalar $c_q$ of valuation $-1$ and
$$
 W_i=[z^i]\exp(-c_qz^Q)C(z),\qquad
                  v_q(W_i)\ge-\lfloor i/(5(q-1))\rfloor .
$$
For every $0\le r<Q$ form
$$
 M_{q,r}(X)=\sum_{l\ge0}(X)_l c_q^{-l}W_{r+Ql},\qquad
 (X)_l=X(X-1)\cdots(X-l+1).
$$
This restricted power series is integral with reduction the constant $W_r$. In fact, for $l\ge1$ the coefficients of the summand have valuation at least $l-\lfloor(r+Ql)/(5(q-1))\rfloor$, which is positive and tends to infinity. Also $W_r=h_r/r!$ is integral by the bound with $i=r$. Coefficient comparison after multiplication by $\exp(c_qz^Q)$ gives
$$
 h_{Qm+r}=(Qm+r)!\,c_q^m M_{q,r}(m)/m!,\qquad
      v_q(v_{Qm+r})=v_q M_{q,r}(m) .                                \tag{2}
$$
The valuation identity uses $v_q((qm)!)=m+v_q(m!)$. All $v_n$ are therefore integers. If $r<q$ and $q\nmid h_r$, (2) identifies the full $q$-part of $h_{Qm+r}$ with the $q$-part of $D(Qm+r)$ at every $m\ge0$. In particular this is unconditional for $r=6$ at every retained inert prime.

For reference, with $c_S=\sum_{\chi(q)=-1,\ q\notin S}\log(q)/(q^2-1)$, the explicit factor in (1) satisfies
$$
                         \log D(n)=c_S n+O(\sqrt n\log(2n)).          \tag{3}
$$
For $q\le\sqrt n$ apply Legendre's digit formula separately at $n$ and $qm_q(n)$: their difference is $n/(q^2-1)+O(1+\log(n+1)/\log q)$. The rounding error in $(n-qm_q(n))/(q-1)$ is bounded. For $q>\sqrt n$, the exponent is $\lfloor n/q\rfloor-\lfloor n/(q+1)\rfloor$. If it is one, some $i\le\sqrt n$ satisfies $q=\lfloor n/i\rfloor$. There are at most $\sqrt n$ such primes. The omitted tail of $c_Sn$ is $O(\sqrt n\log(2n))$ even on summing over all integers.

## Exact content on an infinite stride and a two-value unit ideal

Fix integers $N\ge1$ and $a\ge0$ such that some $h_{Nj+a}$ is nonzero. For any $J\ge0$,
$$
                  (v_{Nj+a}:j\ge J)=(v_{Nj+a}:j\ge0)
                        \quad\hbox{in }\mathbf Z[1/S].               \tag{4}
$$
Indeed, for each inert $q$ and each fixed nonzero value on the right, write $Nj+a=Qm+r$. Increase $j$ along a progression keeping $r$ fixed and taking $m'\to m$ $q$-adically. Continuity in (2) recurs the exact valuation. At a split $q$ put $\alpha=\pi/\bar\pi$ and retain the true Euler scalar $\kappa$, unit Igusa period $\Omega$ and unit-ball measure $\nu$. At positive $n$ the unit moment is $(1-\kappa\alpha^n)\Omega^nh_n$, where both factors multiplying $h_n$ are units. Increase the index $j$ along a progression with $Nj'+a\equiv Nj+a\bmod(q-1)q^l$ and $l\to\infty$. On units the powers then converge uniformly to $x^{Nj+a}$, recurring the valuation of the chosen nonzero moment. The $n=0$ value is zero and does not affect any gcd. Since (1) has no split factors, this proves (4).

For $a=6$ the ideal in (4) is the unit ideal for **every** $N,J$, since the value at $j=0$ is $35\cdot6!$ and its prime factors lie in $S$. One can obtain this ideal with two actual values. Choose $j_0\ge J$ such that $A=v_{Nj_0+6}\ne0$. For all $q\mid A$ outside $S$ require
$$
                  j_1\equiv0\pmod{(q-\chi(q))/\gcd(N,q-\chi(q))}.    \tag{5}
$$
At inert $q$ the index $Nj_1+6$ has residue six modulo $q+1$, so (2) gives a unit. At split $q$ its original unit moment reduces to the unit sixth moment. Thus $A$ and $v_{Nj_1+6}$ are coprime outside $S$. To ensure the second value itself is nonzero one can impose the same condition at any further fixed good split prime. Take $j_1\ge J$ any multiple meeting these finite conditions. This proves a joint denominator ideal statement for the true sixth-derivative reference, without a bound on the Archimedean size of its Bézout coefficients.

There is also an exact asymptotic for the unnormalized tail gcd on the native progression. If $6\mid N$ let $g_N(J)$ be the positive gcd of $h_{Nj}$ for $j\ge J$, with its $S$-parts removed. Then
$$
                      \lim_{J\to\infty}\frac{\log g_N(J)}{NJ}=c_S.   \tag{6}
$$
Take a fixed positive multiple $a$ of $N$ with $h_a\ne0$, which exists by the [complex order on every fixed progression](../notes/2026-12-10-a-rational-matrix-for-both-reductions-and-the-growth-of-its-arithmetic-rows.md). Split contributions are constant in $J$ by recurrence of valuations above, and are supported on the prime factors of $h_a$. For each fixed inert $q$, (1) gives the lower bound $\liminf_J v_q(g_N(J))/(NJ)\ge1/(q^2-1)$ by Legendre's estimate, uniformly as the index tends to infinity. For the upper bound at any of the finitely many $q\le a+N$ or $q\mid h_a$, write $a=Qm_0+r$ and choose $m$ in a fixed congruence class modulo $Nq^l$ through $m_0$. Continuity keeps the residual valuation fixed for sufficiently large fixed $l$, while $n=Qm+r$ may be chosen between $NJ$ and $NJ+O_{N,q}(1)$.

For all other inert $q$, choose $m$ a multiple of $N$ so that $n=a+(q+1)m$ is the first such index at least $X=NJ$ (take $X>a$). The residual is a unit by (2), and $n<X+N(q+1)$. If $q>2\sqrt X$ and $J$ is sufficiently large depending on $a,N$, then $m+a<q$. The interval $(qm,n]$ contains no multiple of $q$ and the valuation is zero. At $q\le2\sqrt X$ the resulting bound for the gcd exponent is $X/(q^2-1)+O_N(1+\log(2X)/\log q)$. The total error in this upper bound is $o_N(X)$. For the lower bound sum the fixed-prime liminf over any finite set of retained inert primes and then enlarge the set. This proves (6).

## Restoring six steps costs only logarithmically in the stride

For $N\ge1$ and $m\ge1$, let $L_{N,m}$ be the least common multiple of the absolute numerators and denominators, in lowest terms, of
$$
                      D(Nj+6)/D(Nj),\qquad 1\le j\le2m .
$$
There is an absolute constant $C$ with
$$
          \limsup_{m\to\infty}\frac{\log L_{N,m}}m\le C\log(2N).     \tag{7}
$$
The limit is taken for each fixed $N$, with the constant uniform in $N$. For every retained inert $q$, the exponent difference from (1) is exactly
$$
 v_q((n+1)\cdots(n+6))
    -\sum_{\substack{1\le s\le6\\q+1\mid n+s}}(1+v_q(n+s)).
$$
There is at most one summand in this sum. The first term includes $v_q(n+s)$ at its index. Thus a denominator is squarefree, supported at primes with $q+1\mid n+s$ for some $s$, and the numerator divides $(n+1)\cdots(n+6)$. The maximum exponent in the lcm at any $q\le m$ is bounded by $\lfloor\log(2Nm+6)/\log q\rfloor$ for all large $m$ with fixed $N$. These primes contribute $O(m)+o_N(m)$ by the Chebyshev estimate and the $o_N(m)$ contribution of prime powers of exponent at least two.

Above $m$ all exponents are at most one for sufficiently large $m$. A contributing $q$ must satisfy
$$
                l(q+\epsilon)=Nj+s,\quad
        1\le s\le6,\quad\epsilon\in\{0,1\},\quad 1\le l\le3N .
$$
Write $g=\gcd(l,N)$. It divides $s$. For fixed $l,s,\epsilon$ the prime is in a single class modulo $N/g$ and is at most $(2Nm+6)/l$. A nonunit class contributes nothing for large $m$. For a unit class the prime number theorem in this fixed progression bounds its total logarithmic weight divided by $m$, in the limsup, by $2N/(l\varphi(N/g))$. Summing is legitimate since $N$ is fixed before the limsup. For each $g\mid s$, $g\mid N$, the resulting sum is bounded by an absolute constant times
$$
 \frac{M}{\varphi(M)}
       \sum_{\substack{1\le t\le3M\\(t,M)=1}}\frac1t,\qquad M=N/g.
$$
This is $O(\log(2M))$ uniformly. To see this take $\delta=1/\log(3M)$ and bound the sum by $e\zeta(1+\delta)\prod_{\ell\mid M}(1-\ell^{-1-\delta})$. The ratio of the product to $\varphi(M)/M$ is at most $\exp(\delta\sum_{\ell\mid M}\log(\ell)/(\ell-1))\le\exp(\delta\log M)$. There are only a fixed number of choices of $s,\epsilon$ and $g\mid s$. This proves (7).

For the actual numerical ratio $h_{Nj}/h_{Nj+6}$ the remaining factor after extracting $v_{Nj}/v_{Nj+6}$ is the reciprocal of the ratio in (7). In an $m$-row determinant with all used sums $j$ in $[1,2m]$, clearing this known multiplier in either direction entrywise costs at most $m\log L_{N,m}=O(m^2\log(2N))+o_N(m^2)$. This concerns the common denominator cost of the multipliers, not equality of the two determinants up to a scalar. Equations (4) and (5) remove all common prime factors from the residual reference sequence outside $S$. They do not yet provide a simultaneous change of basis in a single Hankel determinant with small coefficients, or an upper bound on all the individual residual denominators. The usual-primary infinitude question remains open.


## 补证：A common quotient of two original Taylor coefficients

完整补证原稿见 [来源笔记](../notes/2026-12-10-one-quotient-of-two-original-theta-taylor-coefficients-at-split-and-inert-primes.md)。以下保留全部证明正文。

# One quotient of two original theta Taylor coefficients at split and inert primes

Let $C=\sigma^{90}P_{225}(x^3)$ be the original marked coefficient-225 section in its Néron additive coordinate. Write $h_n=D^nC(0)$ and $c_n=h_n/n!$. At every index where the denominator is nonzero put
$$
     K_n=h_6\,c_n/c_{n+6}
        =(n+1)\cdots(n+6)\,h_6\,h_n/h_{n+6},\qquad h_6=35\cdot6!.
                                                                    \tag{1}
$$
For $90\mid N$, all $K_{Nj}$ for $j\ge0$ are defined, and $K_0=0$. At each of the two reduction types the order of the native analytic interpolation at zero is one precisely when the whole usual primary group of $E_{225}/\mathbf Q$ is finite. At the split primes the connected Euler factors must be removed in this assertion. We work away from the fixed exceptions to the two comparisons.

## Exact removal of both factorials at the inert primes

Use $Q=q+1$, the curvature scalar $\gamma$ of valuation $-1$, and the integral restricted series $M_r$ in [the inert residue classes and the six-step reference](../notes/2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md). Thus
$$
 c_{Qm+r}=\gamma^m M_r(m)/m!,\qquad
 M_r(X)=\sum_{l\ge0}(X)_l\gamma^{-l}
           [z^{r+Ql}]\exp(-\gamma z^Q)C(z),\qquad 0\le r<Q .
$$
It follows in characteristic zero that
$$
 K_{Qm+r}=
 \begin{cases}
 h_6\,M_r(m)/M_{r+6}(m), & r+6<Q,\\
 h_6\,(m+1)\gamma^{-1}M_r(m)/M_{r+6-Q}(m+1), & r+6\ge Q.
 \end{cases}                                                        \tag{2}
$$
These are identities of meromorphic values, with (1) evaluated only when defined. In the native class $r=0$ the numerator is the actual signed Newton interpolation and $M_6\equiv35\bmod q$ on the closed unit disk. In particular $q=89$, for which $Q=90$, gives the asserted nonvanishing of all $h_{Nj+6}$ at the indicated strides.

More precisely let
$$
                        b_q=1-\frac{q+7}{5(q-1)} .
$$
On the open disk $|X|_q<q^{b_q}$ the denominator $M_6$ has absolute value one, and the numerator is analytic. For either of $r=0,6$, the valuation of the coefficient multiplying $(X)_l$ is at least $b_ql$ for every $l\ge1$, by the corrected-sigma bound in the linked source. Its product with $(X)_l$ thus has norm less than one and the series converges uniformly on each strictly smaller closed disk. This proves the claim since $M_6(0)=35$. The [full inert order criterion](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) gives $M_0(0)=0$ and $M'_0(0)\ne0$ precisely at a finite usual primary group. If $Q\mid N$, this is the criterion for a simple zero of $K_{Ns}$ at $s=0$. When the primary group is infinite, $K_{Ns}/s^2$ is analytic throughout $|s|_q<q^{v_q N+b_q}$. The parameter is $X=Ns/Q$ in (2).

## The corresponding degree-six moment at a split prime

Use the measure $\nu$ on $\mathbf Z_q^\times$, $\Omega,\kappa$ and $\alpha=\pi/\bar\pi$ from [the opposite-ray formulation](../notes/2026-12-10-the-exterior-euler-formula-and-the-radial-sequences-of-one-fixed-theta-germ.md). For $q-1\mid N$, $e=1+v_q N$, put
$$
 F(s)= h_6\Omega^6\,
 \frac{\int\langle x\rangle^{Ns}\,d\nu(x)}
      {\int x^6\langle x\rangle^{Ns}\,d\nu(x)},\qquad
 G(s)=(Ns+1)\cdots(Ns+6)F(s).
$$
Here $\langle x\rangle$ is the principal-unit part. For $|s|_q<q^{e-1/(q-1)}$ the exponentials converge and differ from one by a quantity of norm strictly below one on each smaller closed disk. At zero the denominator is $(1-\kappa\alpha^6)\Omega^6 h_6$, a unit. Consequently it is a unit throughout the disk. Since the unit mass is zero,
$$
              F(0)=0,\qquad F'(0)=\frac{N I_q}{1-\kappa\alpha^6},
       \qquad I_q=\int\log_q(x)\,d\nu(x),                            \tag{3}
$$
where $\log_q$ in the integral denotes the $q$-adic logarithm with $\log_q q=0$. For positive integers $j$ the exact equality is
$$
                K_{Nj}=G(j)\frac{1-\kappa\alpha^{Nj+6}}
                                      {1-\kappa\alpha^{Nj}} .
$$
This retains the two distinct Euler corrections and in particular $v_q(K_{Nj}-G(j))\ge Nj$. The original split tangent criterion makes the native zero of $G$ simple at precisely the finite usual primary groups. At an infinite primary group, $G(s)/s^2$ is analytic throughout the same open disk. The polynomial in $G$ has value $6!$ at zero, a unit at the good primes.

## Nonzero minors in a linear window and the two local lower bounds

For $90\mid N$ let $J^{(6)}_m(N)$ be the integral ideal generated by the reduced rational numerators of all nonzero determinants with entries $K_{N(x_i+y_j)}/(x_i+y_j)^2$, with both lists of nonnegative integers strictly increasing and all sums at least $2m$. Each $m$ has a nonzero witness with all sums bounded by $C m$ for an absolute constant $C$ independent of $N$. Indeed [the finite usual 89-primary calculation](R1516-the-usual-89-primary-group-of-the-curve-with-coefficient-225-is-zero.md) and (2) give one simple zero at this fixed prime. Put $A=N/90$. The integral series $M_0(X)/X$ is integral on $\mathbf Z_{89}$ with nonzero constant, and $M_6$ is a unit. Hence every value at a positive integer $t$ satisfies
$$
 v_{89}(K_{Nt}/t^2)\ge v_{89}(A)-v_{89}(t);
$$
at $t=89^b$ it has valuation $v_{89}(A)-b+v_{89}(M'_0(0))$ for all sufficiently large $b$, uniformly in integral $A\ne0$. Use consecutive lists with central reverse diagonal $t=89^b$ and offsets of absolute value at most $m-1$. Taking the least $b$ beyond the fixed threshold with $89^b>4m\,89^{v_{89}(M'_0(0))+1}$ makes the reverse diagonal strictly lower in valuation than every off-diagonal entry. Its permutation is uniquely minimal, proving nonvanishing and the linear bound. The sign or vanishing of individual off-diagonal terms makes no difference.

For any good prime $q$ whose usual primary group is finite, $v_q J^{(6)}_m(N)=0$ for all $m$, including strides where $q-\chi(q)$ does not divide $N$. Multiply both lists by $(q-\chi(q))/\gcd(q-\chi(q),N)$ to pass to a native stride, at a unit cost. On that subgrid the simple pole of $K_{Nt}/t^2$ at $t=0$ has the same reverse-diagonal consequence. At split $q$ apply the analytic formula first. The actual error has valuation at least $Nt-2v_q(t)$ and tends to infinity as the central positive integer $q^b$ tends to infinity. The chosen determinant has negative valuation for large $b$, hence its reduced numerator is a unit.

At a good $q$ with infinite primary group and native stride, the same ideals satisfy
$$
 \liminf_{m\to\infty}\frac{v_q J^{(6)}_m(N)}{m^2}
   \ \ge\
 \begin{cases}
     1+v_qN, &q\ {\rm split},\quad q-1\mid N,\\[2mm]
     b_q+v_qN+1/(q-1), &q\ {\rm inert},\quad q+1\mid N .
 \end{cases}                                                        \tag{4}
$$
To see this, for either of the analytic divided functions above take any positive rational $\rho$ below its displayed radius exponent. Write its Taylor series as $\sum a_k s^k$; there is a constant $c_\rho$ with $v_q a_k\ge\rho k-c_\rho$. The coefficient of $x^u y^v$ in the expansion at $x+y$ then has valuation at least $\rho(u+v)-c_\rho$. Cauchy–Binet on the two monomial bases uses strictly increasing exponents on each side. Each determinant of integer monomials is divisible by the ordinary Vandermonde in its arguments and consequently by $\prod_{j=0}^{l-1}j!$ in size $l$. Taking polynomial truncations and then limits gives for every such analytic minor the bound
$$
  \rho\,l(l-1)-c_\rho l+2\sum_{j=0}^{l-1}v_q(j!)
    \ge (\rho+1/(q-1))l^2-O_{\rho,q,N}(l\log(2l)).
$$
At the split primes an entry error for $t=x_i+y_j\ge2m$ has valuation at least $Nt-2v_q(t)\ge2m(1+v_qN)$ (use $v_q(t)\le t/q$ and $q-1\mid N$). Expansion by rows and columns with $k$ errors therefore pays at least $2mk(1+v_q N)$ plus the bound for the analytic minor of size $m-k$. This preserves the stated leading coefficient. At inert primes there is no entry error. Let $\rho$ tend to the indicated exponent. This proves (4) for the same rational minors.

In (1), dividing each $h_n$ by its explicit inert factor $D(n)$ introduces only $(n+1)\cdots(n+6)D(n)/D(n+6)$ outside the residual ratio $v_n/v_{n+6}$. On $n=Nj$, $1\le j\le2m$, the joint denominator cost of the $D$-ratios is $O(m^2\log(2N))$ in an $m$-row determinant by the linked factorial-content proof. The reciprocal of the displayed polynomial has the same bound by its linear-factor case. The residual $v_{Nj+6}$ have unit ideal on every tail, also proved there. A joint upper bound of the required order for the residual contributions in these very determinants has not yet been obtained. The lower bound concerns a quotient of two Taylor coefficients of the one original theta section, with its genuine derivative at both reduction types.


## 补证：A signed content sequence and the support of Taylor quotient minors

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-single-signed-content-sequence-its-congruence-between-study-primes-and-the-support-of-the-taylor-quotient-minors.md)。以下保留全部证明正文。

# A single signed content sequence, its congruence between study primes, and the support of the Taylor-quotient minors

Use the original marked theta derivatives $h_n=D^nC(0)$ and the integer $v_n=h_n/D(n)$ of [the exact inert factorial content](../notes/2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md). As there, remove a fixed finite set $S$ including the small primes and let $\chi=\chi_{\mathbf Q(\sqrt{-3})}$. For every positive $N$ set
$$
             B_N=\gcd_{j\ge1}|v_{Nj}|\quad\text{away from }S,\qquad
                    \beta_N=\chi(B_N) B_N .
$$
The gcd is the positive generator after removing its $S$-parts. There is a nonzero term even for $6\nmid N$, by the order-two theorem on the progression of multiples of $\operatorname{lcm}(6,N)$. The integer $B_N$ divides $B_{ND}$ for every positive $D$ and is unchanged by deleting any finite prefix. We identify its entire local valuation and the other prime factors which can change in a step of $q$.

## The exact local tube

Fix a retained good prime $q$, put $Q=q-\chi(q)$, $g=\gcd(N,Q)$, and $b=v_q N$. For each $0\le i<Q$ divisible by $g$ use the following analytic function on $\mathbf Z_q$:
$$
 L_{q,i}(z)=
 \begin{cases}
   \displaystyle\int_{\mathbf Z_q^\times}\omega(x)^i
        \exp(z\log\langle x\rangle)\,d\nu(x), &q\ \mathrm{split},\\
   M_{q,i}((z-i)/Q), &q\ \mathrm{inert}.
 \end{cases}                                                        \tag{1}
$$
Here $\nu$ is the true unit restriction, $\omega(x)$ the Teichmüller part and $M_{q,i}$ the inertia-normalized series of the linked factorial-content proof. Identically zero functions have infinite valuation. Then
$$
                 v_q B_N=
     \min_{\substack{0\le i<Q\\g\mid i}}\ 
     \min_{z\in q^b\mathbf Z_q} v_q L_{q,i}(z).                      \tag{2}
$$
Indeed the positive integers $Nj$ in the class $i\bmod Q$ are dense in $q^b\mathbf Z_q$: after imposing one congruence on $j\bmod Q/g$, one can impose its $q$-power congruences independently. At each such $z=Nj$ the valuation in (1) equals that of $v_{Nj}$. In the split case the Igusa period and the Euler factor in the unit moment are units and $D(Nj)$ is a $q$-unit. In the inert case this is the exact removal of $(Nj)!/(q\lfloor Nj/Q\rfloor)!$ at $q$. Taking minima gives (2), since nonzero valuations recur on a neighborhood and the minimum is finite. In particular $v_qB_N$ depends only on $(g,b)$, including at all nonnative classes.

For each $g\mid Q$ put
$$
                t_{q,g}=\min_{g\mid i}\operatorname{ord}_{z=0}L_{q,i}(z)
                      \qquad(0\le i<Q).
$$
At least one of these germs is nonzero by (2). For all sufficiently large $b$ the right side of (2) is exactly $b t_{q,g}+c_{q,g}$. To verify this, take the first nonzero Taylor coefficient of each nonzero analytic germ. On a sufficiently small disk it dominates after division by the appropriate power of $z$, so its valuation plus $b$ times the order is the minimum there, attained at $z=q^b$. The minimum of this finite collection of affine functions eventually has the asserted form. For $g=Q$ only the true native germ remains. It has order one precisely at a finite whole usual primary group and has order at least two otherwise by [the two native comparisons](../notes/2026-12-10-one-quotient-of-two-original-theta-taylor-coefficients-at-split-and-inert-primes.md).

## The full rational-integer congruence

Fix $D$ prime to $q$, set $g=\gcd(D,Q)$ and let $a$ tend to infinity. Then, for all sufficiently large $a$,
$$
          \frac{\beta_{Dq^a}}
               {(\chi(q)q)^{t_{q,g}}\beta_{Dq^{a-1}}}
                       \in 1+q^a\mathbf Z_q .                        \tag{3}
$$
The quotient $B_{Dq^a}/B_{Dq^{a-1}}$ is a positive integer divided by no other primes. At $q$ its valuation is eventually exactly $t_{q,g}$ by (2). For every other retained prime $\ell$, its two local tubes in (2) have the same $\ell$-depth, and the tame gcd can change only if $q^a\mid\ell-\chi(\ell)$. Each such factor satisfies $\chi(\ell)\ell\equiv1\bmod q^a$. Multiplication of all of them with their actual multiplicities proves (3). The signed integers
$$
                     (\chi(q)q)^{-a t_{q,g}}\beta_{Dq^a}
$$
therefore converge in $\mathbf Q_q^\times$. Their consecutive ratios lie in $1+q^a\mathbf Z_q$ from some point onward, and their valuations are eventually constant. The congruence accounts for the entire changing integer content, including its positive and negative CM splitting signs.

A version with all prime-power directions at once uses the rational number
$$
                    P_N=\prod_{d\mid N} B_d^{\mu(N/d)} .
$$
If a retained $\ell\nmid N$ occurs in its numerator or denominator, then $N\mid\ell-\chi(\ell)$. If $\ell\mid N$, the corresponding necessary condition is $N/\ell^{v_\ell N}\mid\ell-\chi(\ell)$. To prove both assertions, pair the divisors with the two largest possible exponents at each prime $q\mid N$ with $q\ne\ell$ in the Möbius sum for $v_\ell P_N$. The two $v_\ell B_d$ coincide whenever $v_q(\ell-\chi(\ell))<v_qN$, by (2). At most one retained prime dividing $N$ can satisfy the exceptional condition: if $\ell_1<\ell_2$ both did, the larger odd prime would divide $\ell_1\pm1$. No assertion that $P_N$ is integral is needed.

## One support for every admissible minor

For $90\mid N$ use $J^{(6)}_m(N)$ for the genuine Hankel numerator ideal formed from $K_{Nt}/t^2$, $K_n=h_6[z^n]C/[z^{n+6}]C$, with all sums $t\ge2m$. Then
$$
                q\notin S,\quad q\mid J^{(6)}_m(N)
                        \quad\Longrightarrow\quad q\mid B_N           \tag{4}
$$
for all $m$. In particular all sizes have one and the same effective superset of primes, with $\log B_N=O(N\log(2N))$. For the latter assertion take a fixed sufficiently large exponent $a$ at 89. The known simple zero of $M_{89,0}$ implies $h_{89^aN}\ne0$ for every $90\mid N$. The positive integer $B_N$ divides this nonzero integer, whose logarithmic size has the claimed bound by the Gaussian estimate for $C$.

For (4) suppose $q\nmid B_N$. One of the functions in (1) is a unit somewhere in its tube. In fact its reduction is constant: in the split case $\exp(z\log\langle x\rangle)\equiv1\bmod q$ at every integer $z$ and hence on $\mathbf Z_q$; in the inert case $M_{q,i}\equiv h_i/i!\bmod q$ there. The index $i$ is nonzero since the native constant is zero. Because $90\mid N$, $6\mid g$ and in particular $i<q$. Thus the numerator on the entire chosen class is a unit, up to the explicit geometric and factorial factors in the Taylor quotient. The interpolation formula on that class has a numerator nonzero at $z=0$. In the ordinary case it includes $(z+1)\cdots(z+6)$, a unit at zero. In the second case of the inert identity (2) in the linked quotient source the additional factor is $(1+(z-i)/Q)\gamma^{-1}$, nonzero at zero since $i<Q$. The denominator function is not identically zero since the indices $Nj$ in that class give actual nonzero $h_{Nj+6}$. At a split prime use the character $\omega^{i+6}$ for this denominator; the positive-weight Euler factors tend to one at positive indices tending to infinity in the real ordering. These facts give a pole at zero of order at least two after division by $t^2$, for $z=Nt$. A denominator vanishing at zero can only raise this order.

Set $e=Q/g$. Take a positive integral step $e k$ so that, for all $0<|d|\le m-1$, the denominator at $z=N d e k$ is nonzero in the chosen interpolation. Such $k$ exist since a nonzero analytic function on this closed $q$-adic disk has finitely many zeros, and $d e N$ is nonzero. Take central sums $T$ satisfying $NT\equiv i\bmod Q$ and $T\to0$ $q$-adically, with $T$ as large a positive integer as necessary for the tail. This is possible since $e$ is prime to $q$. Use two increasing lists of step $e k$ with central reverse diagonal $T$. Every entry lies in the same chosen class. The off-diagonal entries stay bounded at the finitely many prescribed offsets. The valuations of the central entries tend to $-\infty$. For split $q$ the Euler factors tend to one, and a denominator which tends to zero in the analytic quotient remains nonzero at each actual index. The reverse diagonal therefore determines the valuation of a genuine negative-valuation minor for all sufficiently large central sums. Its reduced numerator is a unit, proving (4).

Finally the known factor in $K_n=h_6 T(n)v_n/v_{n+6}$ is actually the positive integer
$$
   T(n)=(n+1)\cdots(n+6)\,\frac{D(n)}{D(n+6)}
       =\prod_{s=1}^6 (n+s)_{+}
          \prod_{s=1}^6\prod_{\substack{\chi(\ell)=-1,\ \ell\notin S\\
                                          \ell+1\mid n+s}}
                     \ell^{\,1+v_\ell(n+s)} .
$$
Here $(k)_+$ denotes the part of $k$ supported on split primes or on $S$. This is the exponent-difference calculation of the inert-factorial source. Every denominator of $K_n$ thus comes from the true residual integer $v_{n+6}$. Statement (4) controls the primes supporting the numerator ideal. Estimates sharp enough for the combined exponents at those primes, or a uniform sufficiently small height bound on $B_N$, are still needed for the original infinitude assertion.
