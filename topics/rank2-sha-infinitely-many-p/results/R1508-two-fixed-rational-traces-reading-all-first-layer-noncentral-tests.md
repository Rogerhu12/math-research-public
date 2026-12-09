# R1508 — 两条固定有理迹完整读取首层非中心检验

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-two-rational-trace-formulas-for-the-first-noncentral-tests-of-the-curve-with-coefficient-225.md)。以下保留全部证明正文。

# Two rational trace formulas for the first noncentral tests of the curve with coefficient 225

Let $E:y^2=x^3+c$ with $c=225$, let $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and take the additive uniformization $x=\wp,\ y=\wp'/2$ for the Néron differential. Keep the purely imaginary period $\Omega$, the whole 648-element primitive orbit $\mathcal A$ of $\Omega/90$ under $\ker\eta$, the numbers $V_{p,j}$, and the sequence $J_m$ of [the noncentral critical-value bound](../notes/2026-12-09-a-fixed-derivative-sequence-and-a-noncentral-critical-value-bound-for-the-curve-with-coefficient-225.md). That source proves that, at every inert prime $p>11$ and every $a,j\ge1$ with $p^{a-1}\mid j$,
$$
 v_p(V_{p,j})\ \ge\ 2a+\log_p\#\Sha(E/\mathbf Q)[p^a].
$$
The orbit satisfies $\sum_A Z_A=0$, where $Z_A=\zeta(z_A)-\bar z_A/A_\Lambda$ and $A_\Lambda=\operatorname{area}(\Lambda)/\pi$. This is the primitive Eisenstein value at the given central zero. Put $k=(p+1)/6,\ u=-\binom{(p-1)/2}{k}c^k/(p+1)$.

## The entire first layer at precision four

There is a restricted power series $F_p(X)$ over the unramified coefficient field such that $F_p(j)=V_{p,j}$ for all positive integers $j$. It satisfies $F_p(0)=F_p'(0)=0$ and
$$
 F_p(X)\ \equiv\ X^2\bigl(V_{p,1}+(X-1)(V_{p,2}/4-V_{p,1})\bigr)
                                             \pmod {p^4}.             \tag{1}
$$
This is a coefficient congruence over the ring of integers. The second summand $V_{p,2}/4-V_{p,1}$ belongs to $p^3$ times that ring. In particular the existence of any $j\ge1$ with $v_p(V_{p,j})\le3$ is equivalent to the existence of one with $j=1$ or $j=2$. Such a value gives $\Sha(E/\mathbf Q)[p^\infty]=0$ by the stated bound and parity.

To prove (1), use the two-variable corrected kernel $K_A^\circ$ and the estimates in the noncentral source. After summing over the true orbit, its coefficient expansion is $\sum_{l\ge0}(j)_l C_l$, for $(j)_l=j(j-1)\cdots(j-l+1)$. In $C_l$ the summation variable $h\ge0$ has $pl\ge h$ and $l+1\ge ph$. Each term is
$$
 \frac{(p/u)^{l-h}}{h!}\sum_A
 [z_1^{pl-h}z_2^{l-ph+1}]K_A^\circ,
$$
of valuation at least
$$
 (l-h)\left(1-\frac{p+1}{4(p-1)}\right)
       -\frac1{4(p-1)}-v_p(h!).
$$
Uniformly over the stated range this tends linearly to infinity with $l$. Each falling factorial polynomial has integral coefficients. The resulting sum converges in the restricted power-series norm, so substituting $X$ for $j$ gives $F_p$. Its constant term is $\sum_A Z_A=0$. Taking $X=p^{a-1}$ in the Selmer bound shows $F_p(X)/X\longrightarrow0$, proving $F_p'(0)=0$ in characteristic zero.

For $h\ge1$ one has $l\ge ph-1$, and the displayed bound is greater than three. For $h=0,l\ge5$ it is again greater than three since the smallest inert prime greater than 11 is 17. To handle $l\le4$, all coefficients of $K_A^\circ$ in total degree below $6p$ are integral. Indeed the parameter and the translated unit-series factors in the proof of the noncentral bound are integral in this range since $6p<p^2-1$. In the exponent the only possible denominator in that range occurs in total degree $p+1$. Its two mixed nonintegral terms have been subtracted in the definition of $K_A^\circ$. All other mixed binomial coefficients in that degree are divisible by $p$. The remaining integral exponent starts in degree at least six, so no factorial divisible by $p$ contributes below total degree $6p$. It follows for $1\le l\le4$ that the $h=0$ term is divisible by $p^l$ since $l(p+1)+1<6p$. Therefore $F_p\bmod p^4$ is a cubic polynomial in $X$ with zero constant and linear coefficients, and its cubic coefficient belongs to $p^3$. Evaluating the two remaining coefficients at 1 and 2 proves (1).

## One field and three rational functions

Write $A_*=\Omega/90$, $S=x(A_*)^3$, $L=\mathbf Q(S)$. For any $A\in\mathcal A$ define $S_A=x(A)^3$ and $H_A=x(A)^2y(A)$. The elements $S_A$ are distinct: the fibers of $x^3$ away from the branch locus are precisely the six rotations by $\mu_6$, and the primitive orbit contains one point in each such fiber. The field $L$ has degree 648. In fact the Galois action over $K$ is transitive on the specified orbit via the arithmetic CM character. Its set of $x^3$ coordinates is also stable under complex conjugation, since the purely imaginary initial marking is sent to its negative. At the specified real embedding $S$ is real, $K(S)=K(A_*)$, and $[K(S):K]=648$. Then $\mathbf Q(S)$ lies in $\mathbf R$ and $K(S)=KL$. Complex conjugation takes $H_{A_*}$ to $-H_{A_*}$, hence $v=H_{A_*}/\delta$ lies in $L$ and
$$
                   v^6=-S^4(S+c)^3/27.                              \tag{2}
$$
In the field $L$ equation (2) determines $v$ up to sign, since $L$ admits a real embedding. The sign corresponds to the orientation of the initial marking. Its negation changes all the trace functions below together.

Let $\psi_{90}$ denote the usual division function with divisor $E[90]-90^2[O]$, normalized by its leading coefficient in the additive parameter. It has the form $\mathrm{constant}\cdot yx\,P(x^3)$, where $P\in\mathbf Q[X]$. Indeed the even division polynomial has the factor $y$; the remaining polynomial in $x$ has all degrees congruent to one modulo three by $\mu_6$-equivariance. Each $S_A$ is a simple root of $P$, because $A$ is away from $E[2]\cup E[\delta]$, the multiplication map is separable, and $D(x^3)(A)=6H_A\ne0$. Put
$$
 \lambda(S)=-\frac1{2\cdot90^2}\left(
     \frac{17S+8c}{S(S+c)}+6\,\frac{P''(S)}{P'(S)}\right).
$$
At every actual marked point $Z_A=\lambda(S_A)H_A$. For the sign and factor, expand $\psi_m(z)=\sigma(mz)/\sigma(z)^{m^2}$ at a simple root of $\psi_m$. The normalized second coefficient is
$\psi_m''(z_A)/(2\psi_m'(z_A))=-m^2 Z_A$, since the quasi-period of $mz_A$ is $m\bar z_A/A_\Lambda$. For $\psi_{90}=yxP(x^3)$ up to scalar, the logarithmic derivative of the nonvanishing first factor together with the first two derivatives of $x^3$ gives
$$
 \frac{D^2\psi_{90}(A)}{H_A D\psi_{90}(A)}
   =\frac{2(5S_A+2c)+(7S_A+4c)}{S_A(S_A+c)}
       +6P''(S_A)/P'(S_A).
$$

Define rational functions by the single field trace
$$
 (H,G,C)(t)=\delta\,\operatorname{Tr}_{L/\mathbf Q}
  \left[\frac{v}{1-St}
       (1,\lambda(S),S(S+c)\lambda(S)^2)\right].                     \tag{3}
$$
Thus $H=\sum_A H_A/(1-S_A t)$, $G=\sum_A Z_A/(1-S_A t)$ and $G(0)=0$. The entries in (3) use the actual eigencharacter of the full conductor, up to the one common sign just described. The denominator of $H$ has exactly 648 distinct roots. All marks in (3) have good, disjoint reduction away from $2,3,5$.

## The two coefficient formulas

In the formal parameter $w=x^{-1/2}=z+O(z^2)$ put $t=w^6$ and
$$
 D(t)=(1+ct)^{-1/2}=\sum_{i\ge0}d_i t^i,\quad
 V(t)=\sum_{i\ge0}\frac{d_i}{6i+1}t^i,\quad
 U(t)=-\sum_{i\ge0}\frac{d_i}{6i-1}t^i.
$$
The choices of the signs give $z=wV(t)$, $\zeta(z)=w^{-1}U(t)$, and $y=-w^{-3}\sqrt{1+ct}$. In these fixed rational and hypergeometric functions the first two actual noncentral reads are
$$
  V_{p,1}=-\frac p u[t^k](G+tDUH)V^{-(p+1)},                       \tag{4}
$$
$$
  V_{p,2}=-\frac{p^2}{u^2}[t^{2k}]
               (tD U^2H+2UG+tDC)V^{-(2p+1)}.                         \tag{5}
$$
More generally the first coefficient identity gives
$$
 \frac{\delta J_{6a-1}}{(6a-1)!}
       =-2[t^a](G+tDUH)V^{-6a}\qquad (a\ge1).                      \tag{6}
$$

To verify the formulas, abbreviate $X=x(z),Y=y(z)$, $x_A=x(A),y_A=y(A)$, and set $L_A(z)=(Y-y_A)/(X-x_A)$, $T_A=\zeta(z)+Z_A$. The zeta and elliptic addition formulas give
$$
 \zeta(z_A+z)-\bar z_A/A_\Lambda=T_A+L_A,\quad
 x(z_A+z)=L_A^2-X-x_A,\quad
 y(z_A+z)=-Y+L_A(2X+x_A-L_A^2).
$$
The coefficients of the second and third powers of the second variable in the normalized Kronecker kernel are the translated values of $(Z^2-x)/2$ and $(Z^3-3Zx-2y)/6$. Substitution cancels the quadratic and cubic pole terms. Project onto the powers of $z$ congruent to $-1$ modulo six in the first expression, and to $-2$ in the second. For $e_b f=\frac16\sum_{v\in\mu_6}v^{-b} f(vz)$ one has
$$
 e_0L_A=\frac{-H_A}{X^3-S_A},\qquad
 e_{-1}L_A=\frac{YX^2}{X^3-S_A},\qquad
 e_{-2}L_A=\frac{-y_A Xx_A}{X^3-S_A}.
$$
After using $\sum Z_A=0$, the first projected sum of $Z^2-x$ is $2\sum_A(\zeta e_0L_A+Z_A e_{-1}L_A)$. For the second use the exact expression $T_A^3+3T_A^2 L_A+3(X+x_A)T_A+Y+y_A$. Its projected sum is $3\sum_A(\zeta^2 e_0L_A+2\zeta Z_A e_{-1}L_A+Z_A^2e_{-2}L_A)$; the terms $\zeta^2 \sum Z_A$ and $X\sum Z_A$ vanish. Since $Z_A^2 y_Ax_A=H_A S_A(S_A+c)\lambda(S_A)^2$, these are precisely the three traces (3). Finally changing the coefficient residue from $z$ to $w$ multiplies its integrand by $D(t)V(t)^{-n-1}$ in degree $n$. The factors $p/u$ and $2!(p/u)^2$ from the original $V_{p,j}$ give (4) and (5). The same calculation in every degree $6a-1$ gives (6).

In (4) all series may be truncated at $k$. The only possible denominator $p$ in $U$ first occurs in degree $k$, and the factor $t$ removes it from this coefficient. In (5), $k<2k<p$ and the only such term is $-d_k t^k/p$. Its square does not contribute because of the outer $t$. The possible single occurrence is retained exactly in (5). Thus no horizontal or vertical choice of a new marked point, a new vector, or a division by an unknown period enters these two coefficient tests. Proving that at least one of the two values has valuation at most three for infinitely many inert primes remains open.