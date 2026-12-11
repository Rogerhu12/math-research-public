# R2062 — Positive rational traces for every digit of the original wild derivative norm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-positive-rational-traces-for-every-digit-of-the-original-wild-derivative-norm.md)。以下保留全部证明正文。

# Positive rational traces for every digit of the original wild derivative norm

Write $K=\mathbf Q(\sqrt{-3})$, take a sufficiently large good inert study prime $p$, and put $\mathcal O=\mathcal O_{K_p}$. Use the fixed arithmetic generator $\gamma$ of the original anticyclotomic group, $X=\gamma$, $T=X-1$. Write $\Theta(T)$ for [the integral companion quotient](../notes/2026-12-11-the-integral-wild-companion-quotient-and-its-exact-norm-at-every-odd-layer.md) for $A=E_{225}$ and $C=E_{25}$, and put $a=[T]\Theta$. At every odd level $n$ the conductor is $p^{n+1}$. For $\zeta$ of order $p^n$, $\chi(\gamma)=\zeta$, the genuine point scalar $\Theta(\zeta-1)$ lies in $K(\zeta)$, equivariantly for $\operatorname{Gal}(K(\zeta)/K)$. Its complex squared modulus is the central-value quotient with the same fixed positive scale $D_0$ at all these layers. Use [the full norm comparison](../notes/2026-12-11-the-fixed-square-of-the-two-directed-selmer-coefficients-and-the-full-wild-companion-norm.md) for the identification with the native scalar. Its coordinate $Z=\sqrt{-3}\,T/(2+T)$ contributes the unit $\sqrt{-3}/2$ when passing from $[Z]\Theta$ to $a$. In particular $a\ne0$ is the previously established finiteness test, with all the original exclusions on $p$.

For every $m\ge1$ and every $m$ distinct positive odd levels $n_1<\dots<n_m$, we construct strictly positive real weights at every primitive node. The rational number formed with the original point scalars is
$$
 \mathcal E_{p,S}=\sum_{i=1}^m\sum_{\operatorname{ord}(\zeta)=p^{n_i}}
          w_i(\zeta)\frac{|\Theta(\zeta-1)|^2}{|1-\zeta|^2}
       \quad\in\quad a\bar a+p^m\mathcal O.                         \tag{1}
$$
Bar on $K_p$ means its nontrivial automorphism. The weights and summands are algebraic under any one choice of the compatible embeddings in the companion comparison. If at least one actual point scalar is nonzero, then $\mathcal E_{p,S}>0$. Every node contributes strictly positively when the levels satisfy the logarithmic threshold of [primitive wild central values](../notes/2026-12-11-primitive-wild-central-values-at-logarithmic-depth-and-separation-at-every-positive-power-of-the-study-prime.md).

**Interpolation at whole primitive orbits.** Set
$$
 G(T)=\frac{\Theta(T)\bar\Theta(X^{-1}-1)}{2-X-X^{-1}}.
$$
The denominator equals $-T^2/X$. Since $\Theta(0)=0$, the series is in $\mathcal O[[T]]$ and $G(0)=a\bar a$. At each node $G(\zeta-1)$ is exactly the nonnegative real number in (1). Indeed complex conjugation acts on the local compositum as the nontrivial unramified automorphism on $K_p$ and inversion on the $p$-power roots. These actions commute. The point-scalar comparison gives the global algebraic values before taking complex absolute values. No equality between $G(\zeta-1)$ and $G(\zeta^{-1}-1)$ is required.

Let $S=\{n_1,\ldots,n_m\}$, $P_i=p^{n_i}$, $q_i=P_i/p$, $M_i=p^{n_i-i}$, and $D_S(X)=\prod_{n\in S}\Phi_{p^n}(X)$. Integral Weierstrass division gives a remainder polynomial for $G(T)$ modulo $D_S(1+T)$ with coefficients in $\mathcal O$. Its value at $T=0$ agrees with $G(0)$ modulo $p^m$, since $D_S(1)=p^m$. Interpolate this polynomial at the simple roots of $D_S$. The Lagrange weight at a primitive $P_i$-th root is
$$
 W_i(\zeta)=\frac{p^m}{(1-\zeta)D_S'(\zeta)}
    =-\frac{\zeta}{M_i}\prod_{\substack{1\le j<n_i\\j\notin S}}
                          \Phi_{p^j}(\zeta).                         \tag{2}
$$
Indeed higher factors specialize to $p$, and $\Phi_{P_i}'(\zeta)=P_i\zeta^{-1}/(\zeta^{q_i}-1)$. These facts and the geometric series give (2). In particular $\sum W_i=1$, summed over all nodes. Replacing $W_i$ by $\operatorname{Re}W_i=(W_i(\zeta)+W_i(\zeta^{-1}))/2$ retains the congruence. The original sum lies in $K$, as the nodes of each level are conjugate over $K$. Conjugating the full sum keeps each real value of $G$ fixed and preserves the congruence at the unique prime above $p$, with fixed target $G(0)$. The sum with the real weights is consequently rational.

For a primitive $P=p^n$-th root write $\pi=\zeta-1$, $q=p^{n-1}$, $e=(p-1)q$. The relative different of $K_p(\zeta)/K_p$ has exponent $ne-q$ in $\pi$, by the same derivative formula. For any integer $b$,
$$
       \operatorname{Tr}(\pi^b\mathcal O_{K_p(\zeta)})
                  =p^{\lfloor(b+ne-q)/e\rfloor}\mathcal O.          \tag{3}
$$
Indeed containment in $p^t\mathcal O$ is equivalent by trace duality to $\pi^b\mathcal O_{K_p(\zeta)}\subset p^t\mathfrak D^{-1}$. The complete primitive orbit with the indicated equivariance gives precisely this relative trace on its integrand. If all $n_i\ge m+1$, one can take $w_i=1+\operatorname{Re}W_i$. Formula (2) expresses $W_i$ as the negative average of $M_i$ roots, one of which is $\zeta\ne1$, giving strict positivity. The added traces belong to $p^m\mathcal O$ by (3).

**Positive weights of controlled mass at arbitrary distinct levels.** For $A\ge1$, $D_A(Y)=\sum_{t=0}^{A-1}Y^t$, set
$$
 V_A(Y)=32\sum_{j=0}^{\lfloor\log_2 A\rfloor}
                     2^{-j}D_{2^j}(Y)D_{2^j}(Y^{-1}).
$$
On the unit circle $V_A(Y)>|D_A(Y)|$. To see this write $Y=e^{i\theta}$, $|\theta|\le\pi$. For $|\theta|\ge1$ the constant summand exceeds $1/|\sin(\theta/2)|$. For $0<|\theta|<1$ take the largest dyadic integer $N\le\min(A,1/|\theta|)$. Then $|D_N(Y)|\ge2N/\pi$ and $|D_A(Y)|\le\min(A,\pi/|\theta|)$. These inequalities prove the bound. The value at $1$ follows directly. Partition the missing indices $\{j:1\le j<n_i,\ j\notin S\}$ into maximal intervals $[c,d]$. For a run use $A=p^{d-c+1}$ and $Y=\zeta^{p^{c-1}}$. Its contribution to the product in (2) equals $D_A(Y)$.

Define
$$
 H_i(\zeta)=\sum_{j=0}^{\lceil\log_2 p\rceil}
                    (1-\zeta^{q_i2^j})(1-\zeta^{-q_i2^j}),\qquad
 w_i(\zeta)=\operatorname{Re}W_i(\zeta)
       +\frac{p^{m-i}}{M_i}H_i(\zeta)
                         \prod_{[c,d]}V_{p^{d-c+1}}(\zeta^{p^{c-1}}).
                                                                    \tag{4}
$$
Every real conjugate of $H_i$ is between $2$ and $4(1+\lceil\log_2 p\rceil)$. Indeed the distance of the argument of $\zeta^{q_i}$, measured in turns modulo $1$, to the nearest integer lies in $[1/p,1/2]$. Doubling takes the distance into $[1/4,1/2]$ at some displayed step, where the summand is at least $2$. Every summand of $H_i$ belongs to $\pi^{2q_i}\mathcal O_{K_p(\zeta)}$. Thus (2) and the pointwise majorization give $w_i>0$, including when there are no missing indices. The factor outside $H_i\prod V_A$ equals $p^{m-n_i}$. The $V_A$ are integral at the odd prime $p$. Formula (3) with $b=2q_i$ shows that the trace added in (4), after multiplication by $G(\zeta-1)$, belongs to $p^m\mathcal O$. This proves (1).

For an absolute constant $C$ the archimedean mass satisfies
$$
 \sum_{i,\zeta}w_i(\zeta)\ \le\
  1+C(1+\log p)p^m\sum_{i=1}^m
        \prod_{[c,d]} C\bigl(1+(d-c+1)\log p\bigr).                 \tag{5}
$$
For each $i$ expand the product of the dyadic kernels in (4). The average on all $P_i$-th roots of each product of the normalized kernels $N^{-1}D_N(Y)D_N(Y^{-1})$ is $1$. In fact exponents from the run $[c,d]$ have the form $h p^{c-1}$ with $|h|<N\le p^{d-c+1}$. In a sum congruent to zero modulo $P_i$, reduction modulo $p^d$ for the earliest nonzero run forces $p^{d-c+1}\mid h$. Therefore only the product of constant terms survives. The kernels are nonnegative, so the sum over primitive roots is bounded by the sum over all $P_i$ roots. With $P_i p^{m-n_i}=p^m$, summation and (2) give (5).

**The integrality needed for a global inference.** For any choice of odd levels at each precision $m$, the rational trace (1) has valuation $2v_p(a)$ once $m>2v_p(a)$ if $a\ne0$. If $a=0$ every trace lies in $p^m\mathbf Z_{(p)}$. Strict positivity at sufficiently high levels is compatible with these congruences at every precision. Estimate (5) controls the weights. The native point quotients can have additional denominators away from $p$.

Any positive quadrature on nontrivial roots that produces ordinary integers for both test functions $1$ and $2-X-X^{-1}$ and represents their values at $1$ modulo $p^m$ has the following mass constraint. Its mass $M$ is a positive integer congruent to $1$ modulo $p^m$. If $M=1$, its value on the second function is in $(0,4]$, yet is an integer divisible by $p^m$. Thus for $p^m>4$ its mass is at least $1+p^m$. This proves a precision cost even before the heights and denominators of the native quotient enter. An upper estimate for the reduced numerator of (1), or independent information on the native values beyond positivity, is still required to exclude vanishing of the original derivative.

**An ordinary positive integer for the same usual Selmer group.** We can remove the prime-to-$p$ denominators of the *values* by returning to the original definite row. Let $P_A(T)$ and $P_R(T)$ be the centered signed rows of $E_{225}$ and $E_{5625}$ in [the integral even-sphere calculation](../notes/2026-12-10-an-integral-quadratic-moment-on-every-even-sphere-of-the-original-definite-table.md), in the normalization of the final section of [the companion norm](../notes/2026-12-11-the-fixed-square-of-the-two-directed-selmer-coefficients-and-the-full-wild-companion-norm.md). The [corrected full-series comparison](../notes/2026-12-10-a-fixed-rational-scalar-in-the-complete-convolution-of-the-original-quaternionic-and-theta-rows.md) uses the arithmetic reference for both rows. It gives
$$
 P_A(T)=\kappa_p P_R(T)\,F_0(T) F_0(X^{-1}-1),\qquad
 P_R(0)=-(p+1)f_R(1)/6\ne0 .
$$
The comparison is an identity in characteristic zero and $\kappa_p\in\mathbf Q^\times$. Here $F_0(0)=0$ and its linear coefficient differs from the native scalar by the nonzero regulator and the fixed coordinate change just described. In particular
$$
 [T^2]P_A=-\kappa_p P_R(0)([T]F_0)^2 .                            \tag{6}
$$
This preserves the zero test for the whole usual primary group and keeps the potentially nontrivial local scale.

Fix one positive integer $M$ clearing the finite rational values of the definite vector and the old stabilizer normalization in the raw $A$-sphere table, at all good $p$. The table is independent of $p$ and its orbit sums use this same stabilizer. In particular $M$ has no dependence on the chosen primitive level. At $\zeta$ of odd exact order $p^{2h-1}$ the value $M P_A(\zeta-1)$ is obtained from an integral Laurent sphere sum by dividing by the signed cyclotomic product $\prod_{j=1}^{h-1}\Phi_{p^{2j}}(\zeta)$, with reciprocal centering by monomials in $\zeta$ and an overall sign. Each displayed divisor is nonzero and is a unit at every prime away from $p$, by $\Phi_{p^k}(\zeta)=(\zeta^{p^k}-1)/(\zeta^{p^{k-1}}-1)$. The same holds for $2-\zeta-\zeta^{-1}$. At $p$ the original integral signed interpolation and (6) give
$$
 C_p(T)=\frac{M P_A(T)}{2-X-X^{-1}}\in\mathbf Z_p[[T]],
 \qquad C_p(0)=-M[T^2]P_A.                                       \tag{7}
$$
Thus at *every* displayed primitive node $C_p(\zeta-1)$ is an algebraic integer in $\mathbf Q(\zeta)^+$. This uses both the global denominator calculation and the integral double zero at the unique cyclotomic place over $p$. Reciprocity gives the same value at $\zeta$ and $\zeta^{-1}$. For each fixed retained $p$ the nonzero signed series has only finitely many zeros in the open disk by Weierstrass preparation, so its evaluations on every sufficiently high primitive orbit are nonzero.

Replace $G$ in the interpolation by $B_p=C_p^2$. Its specialized values are everywhere integral and totally nonnegative. To obtain a positive ordinary integer with controlled mass for *arbitrary* levels, in (4) replace $V_A$ by the integral Laurent polynomial
$$
 V_A^{\rm int}(Y)=32\sum_{0\le j\le\lfloor(\log_2 A)/2\rfloor}
                            D_{2^j}(Y)D_{2^j}(Y^{-1}).
$$
It still strictly majorizes $|D_A(Y)|$. For $|\theta|<1$ take the largest dyadic $N\le\sqrt{\min(A,1/|\theta|)}$. Then $N|\theta|\le1$, and $32|D_N|^2\ge(128/\pi^2)N^2>\pi\min(A,1/|\theta|)$; interpret the estimate at $\theta=0$ by a limit. For $|\theta|\ge1$ the constant summand suffices. Its mean over the circle is at most $64\sqrt A$. As in (5) the shifted runs have no overlapping exponents summing to zero, so one obtains strictly positive weights of total mass at most
$$
 1+4(1+\lceil\log_2p\rceil)\,p^m
                  \sum_{i=1}^m64^{r_i}p^{(n_i-i)/2},              \tag{8}
$$
where $r_i$ is the number of runs. The trace of the added term has no denominator away from $p$, and (3) gives the same precision at $p$. For the initial term the sum with $\operatorname{Re}W_i$ equals the one with $W_i$ itself by the reciprocity of $B_p$. Equation (2) then has denominators only at $p$. Consequently
$$
 \mathcal I_{p,S}=\sum_{i,\zeta} w_i^{\rm int}(\zeta)
                  \left(\frac{M P_A(\zeta-1)}
                                    {2-\zeta-\zeta^{-1}}\right)^2
      \in\mathbf Z_{\ge0},\qquad
 \mathcal I_{p,S}\equiv M^2([T^2]P_A)^2\pmod{p^m}.                \tag{9}
$$
This ordinary integer is positive as soon as a chosen primitive value of $P_A$ is nonzero. Thus at any bad study prime it is a positive multiple of $p^m$ for every collection reaching sufficiently high levels. There is no horizontal denominator to clear in (9). The remaining size problem concerns the actual integer and its dependence on the study prime. Formula (8) bounds its weights and does not give a bound below $p^m$ for that integer.
