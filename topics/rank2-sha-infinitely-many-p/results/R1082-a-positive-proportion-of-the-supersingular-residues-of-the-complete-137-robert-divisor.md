# The complete 137 Robert divisor on the lemniscatic double cover has a positive proportion of nonzero supersingular residues

**2026-12-01 后续结论。** [原完整局部行](R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md) 已证明本篇 $t=0$ 处的指定留数对每个充分大的惰素数都为零。因此不同移动轨及固定标记极点的总抵消在这个指定读数上确实发生。本文至少 $(p-C)/4$ 个非零移动留数、以及至少 $(p-C)/16$ 个非零高斯轨的下界不变。

**已证明。** 对每个充分大的惰研究素数，原来全部 $2,137$ 标记所给的混合系数是 $t=0$ 处一个显式有理微分的留数。分母的另 $p-3$ 个根都是单根，至少 $(p-C)/4$ 个根的留数非零，其中 $C$ 与 $p$ 无关。证明使用同一全除子在真二挠平移下的反号、逐个原标记的截断二项式值，以及有理函数的次数。投到贡献原第 $p$ 项的高斯单一角后，下到 $s=t^4$ 仍有至少 $(p-C)/16$ 个非零留数。后续结论已证明 $t=0$ 处的指定值恒为零；下述非零留数之间确有总抵消。

Take $E:y^2=x^3-d^2x$ with $d=137$, $t=-x/y$, $\omega=dx/(2y)$ and $k_0=4d^2$. Let $g=G/(G\circ[-1])$ be the actual smoothed Robert function with full conductor $(1+i)^3(137)$ of the [mixed critical value](R1082-one-mixed-critical-hecke-value-and-its-exact-supersingular-polar-term.md). Write $\eta=d\log g$ and $\operatorname{div}g=\sum n_T[T]$. All points and functions with fixed algebraic coefficients may be placed in one fixed number field. Reduction always excludes its finitely many bad denominator, collision and zero primes. Put $e_T=E_1^*(T)$ in the original Gaussian period frame. In particular $\sum_{\{T,-T\}}n_Te_T=0$ and $\eta/\omega$ has a zero of order at least two at $O$.

### The actual dyadic involution

The set of numerator marks of $G$ is stable under $P\mapsto T_0-P$ with $T_0=(0,0)$. In fact in a generator of the conductor module their coordinates $u$ run through the units with $u\bmod(1+i)^3=(Nu/137)$, with uniform multiplicities. A primary Gaussian generator of an ideal has residue $1$ at $(1+i)^3$, and the quadratic twist multiplies it by $(Nu/137)$. Conversely take the primary representative of $(Nu/137)u$ to recover this parametrization, using the ray classes. The coordinate of $T_0$ is zero modulo $137$ and the unique nonzero $(1+i)$-torsion coordinate at the dyadic place. Adding it exchanges $1,-1$ modulo $(1+i)^3$. The map $u\mapsto -u+T_0$ thus preserves the full set since $N(-u)=Nu$ modulo $137$. Multiplication by the odd smoothing integer and the original division sum preserve this symmetry. The even theta function in each Robert factor now gives $g(P+T_0)=g(P)^{-1}$ and $g(T_0-P)=g(P)$, including the constants (one can first pair the factors of $G(P+T_0)$ with those of $G(-P)$).

Translation by $T_0$ sends $(x,y)$ to $(-d^2/x,d^2y/x^2)$. The degree-two map $t$ has deck involution $\sigma P=T_0-P$. Write
$$
       Y=dt/\omega,\qquad Y^2=1+k_0t^4,\qquad Y(O)=1 .
$$
The involution $\sigma$ changes $Y$ to $-Y$, fixing $t$. Thus $g=g_0(t)$ for a fixed rational function. Write $\rho(t)=g_0'(t)/g_0(t)$, a nonzero even rational function with $\rho(t)=O(t^2)$ at the origin.

Let $\mathcal F\,\omega=\sum_{\{T,-T\}}n_Te_T\,d\log(x-x(T))$. Then there is a fixed odd rational $R(t)$ such that the original expression satisfies
$$
 K(z)\,dz=R(t)\frac{dt}{Y}-S(t)\rho(t)dt,\qquad
 S(t)=\zeta(z)-\frac1{2t},\qquad dS=-\frac{dt}{2t^2Y}.
 \tag{1}
$$
To see this, the zeta addition formula gives $e_{T+T_0}=e_T-1/t(T)$. Pullback by $\sigma$ reindexes the terms in $\mathcal F\,\omega$, with the $d\log x$ contribution zero by the original central sum. The additional differential is $\sum_{\{T,-T\}}(n_T/t(T))\,d\log(x-x(T))=\eta/t$. Indeed their residues agree at the tame support. Also $\sum_{\{T,-T\}}n_T/t(T)=0$ by the addition formula and $\sum n_Te_T=0$, and $\eta$ vanishes at both $O$ and $T_0$. The difference is holomorphic and even under inversion, hence zero. Thus $\mathcal F\,\omega-\eta/(2t)$ is deck-anti-invariant and equals $R(t)\,dt/Y$. It has only the original marked poles. A mark over $u=t(T)$ contributes coefficient $n_TY(T)(e_T-1/(2u))$ to the pole of $R(t)$; the deck mate gives the same coefficient on the other sheet. Finally $x=(1+Y)/(2t^2)$ and $d\zeta=-x\omega$ give the derivative of $S$. These arguments also show the regularity of $R$ at $t=0$.

### Both branches and the rational differential

Let $p=4m+3$ be sufficiently large, work over an algebraic closure of the residue field, and write
$$
 c_j=\binom{-1/2}j k_0^j,\quad
 H(s)=\sum_{j=0}^m c_js^j,\quad
 P(s)=\sum_{j=0}^m\frac{c_js^j}{4j+1},\quad
 J(s)=\sum_{j=0}^m\frac{c_js^j}{1-4j}.
$$
Set $V=H(t^4),\ Z_0=tP(t^4),\ S_0=J(t^4)/(2t)$. The original digit is
$$
 [z^p]K(z)=\operatorname{res}_{t=0}
      \frac{V R(t)-S_0\rho(t)}{t^{p+1}P(t^4)}\,dt\quad\bmod p .
 \tag{2}
$$
In fact $Y^{-1}$ agrees with $V$ through degree $p$, and $z(t)/t$ agrees with $P(t^4)$ through that range. The integral of (1) defining $S$ is $S_0$ up to terms starting at $t^p$; although the coefficient at degree $p$ may have denominator $p$, it cannot enter (2) since $\rho(t)=O(t^2)$. In the coefficient residue use $z^{-(p+1)}=t^{-(p+1)}(t/z)^p(t/z)$. The factor $(t/z)^p$ reduces to $1+O(t^{4p})$ to the needed precision, as $t/z=1+O(t^4)$ and the relevant coefficients are integral. This proves (2) from the original characteristic-zero series without discarding a marked term.

There is also an exact two-sheet interpretation. Use the supersingular rational primitive $Z$ with $dZ=\omega$, unique pole $O$ of order $p$, principal term $a t^{-p}$, and $Z(T)=a e_T^p$ at the tame marks as in [the Cartier comparison](R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md). Put $A(P_0)=Z(P_0+T_0)$. Its addition law gives $A=Z-a/t^p$. The function $t^p(A+Z)$ is deck-anti-invariant, regular at $t=0$. Its quotient by $Y$ has only a pole at infinity of order at most $p-2$ and no branch-point pole, since an anti-invariant regular function vanishes at every finite branch point. Under $[i]$, $t\mapsto it$, $Z\mapsto iZ$, and the quotient is fixed. Comparing at $O$ gives
$$
              A=\frac{a(YV-1)}{2t^p},\qquad
              Z=\frac{a(YV+1)}{2t^p}.
 \tag{3}
$$
Indeed $A$ is regular at $O$ and zero there. The sought polynomial has degree at most $m$ in $t^4$; its coefficients up to degree $4m$ are exactly those of $a/Y$. Since $dA=\omega$, the leading term of $A$ at $O$ is $t$, so $(1+k_0s)H(s)^2-1$ begins with $(4/a)s^{m+1}$. The binomial recurrence gives the full identity
$$
             (1+k_0s)H(s)^2-1=(4/a)s^{m+1}P(s).
 \tag{4}
$$
Indeed the derivative of the left side is $k_0(2m+1)c_m s^mH(s)$. Integration gives (4) using $m+1=1/4$ in the residue field and the stated leading term.

In particular, at every original mark with $u=t(T)$,
$$
 Y(T)H(u^4)=(2u e_T-1)^p,\qquad
 P(u^4)=a\,u^{p-1}(e_Te_{T+T_0})^p .
 \tag{5}
$$
For these equalities use (3), the true two evaluations $Z(T),A(T)$ and the addition formula. These fixed algebraic $e$-values are nonzero. The square torus has exactly the three nonzero half-periods as zeros of $E_1^*$: they are the critical points of the flat Green function, and any further point would give a four-element $i$-orbit, contradicting the five-critical-point bound of [Lin and Wang, equation (1.1) and Theorem 1.3](https://arxiv.org/pdf/math/0608358). None of the marked points or their $T_0$-translates has order two, since the primitive $137$ component survives the fixed prime-to-$137$ smoothing. Thus (5) separates every fixed marked pole from $P(t^4)=0$ for all sufficiently large $p$.

In (2) the same rational differential on the line is the trace of
$$
          \frac{R(t)/Y-S_0\rho(t)}{t^p A}\,dt
$$
from the two sheets. This follows directly from (3) and (4). At $t=0$ the other sheet is $T_0$, where $A$ has a pole of order $p$ and the traced expression is regular. The $4m=p-3$ additional roots of $P(t^4)$ are all simple. They have $t\ne0$ and $V\ne0$ by (4), and the displayed derivative of its left side does not vanish there. Each root is the image of exactly one zero of $A$, on the sheet $YV=1$. The only remaining zeros of $A$ are the three half-period translates, at $O$ and the two points above $t=\infty$.

### At least a quarter of the variable roots survive

Let $h$ be the number of roots of $P(t^4)$ at which the differential (2) actually has a pole. There is a fixed constant $C$ such that
$$
                              4h\ge p-C .                 \tag{6}
$$
Every counted pole is simple and therefore has nonzero residue. Write $D=1+k_0t^4$, $v=Y'/Y=D'/(2D)$ and $B=R/\rho$. The following three identities are exact rational-function identities over the residue field:
$$
 Z_0'=V,\qquad S_0'=-V/(2t^2),\qquad
 V'=-vV+b t^p/D,\quad b=2k_0(2m+1)c_m\ne0.
$$
Set $F=(BV-S_0)/Z_0$. This rational function has degree at most $h+C_1$ for a constant independent of $p$. At the moving roots where $\rho$ is regular and nonzero, its poles are precisely the $h$ counted poles of (2). Zeros and poles of the fixed rational functions give only bounded additional pole order, since $P(t^4)$ has simple roots, $P(0)=1$ and the degrees of $V,S_0,Z_0$ differ by bounded constants. This argument also bounds the pole order at infinity.

Let $M_0=B'-vB+1/(2t^2)$. Differentiating $FZ_0=BV-S_0$ gives
$$
                 F'Z_0=(M_0-F)V+bB t^p/D .
$$
If $F'=0$ and $\deg F<p$, it is constant. For $B\ne0$ the identity would express $t^p/V$ by a rational function of bounded degree, whereas $\deg(t^p/V)=p$ since $V(0)=1$ and $\deg V=p-3$. For $B=0$ it would give $F=1/(2t^2)$, again impossible. Thus this case already implies (6) for large $p$.

Otherwise put $L=(M_0-F)/F'$ and $M=bB/(DF')$. One has
$$
 Z_0=LV+Mt^p,\qquad
 (1-L'+vL)V=(bL/D+M')t^p .                              \tag{7}
$$
If the left coefficient in the second identity is nonzero, (7) gives $t^p/V$ as the quotient of polynomials of degrees at most $4h+C_2$. For the uniform bound write $F=A_1/B_1$ in lowest terms with both degrees at most $h+C_1$. Then $L,M$ have a common denominator consisting of $A_1'B_1-A_1B_1'$ times fixed factors and both numerators have degrees at most $2h+O(1)$. The two coefficients in (7) have a common denominator after squaring this moving denominator and clearing only fixed factors; their numerators have degrees at most $4h+O(1)$. This proves (6) in this case.

If $1-L'+vL=0$, then $d(L/Y)=dt/Y=\omega$ on the elliptic curve. The polar degree of $L/Y$ is at most $2\deg L+4\le4h+O(1)$. A rational primitive of this nonzero holomorphic differential is nonconstant and has a pole. Every such pole has order at least $p$, since a pole of order between $1$ and $p-1$ would differentiate to a pole. This proves (6) also in the remaining case.

The new residues are those of the rational trace of the complete original divisor and its two fixed elliptic integrals. The global residue theorem keeps their entire sum together with the fixed marked residues. Estimate (6) does not determine that sum or the distinguished residue at $t=0$.

### The component contributing to the specified index

The same bound holds after taking just the Gaussian character entering (2). Replace $R$ by
$$
 R_3(t)=\frac14\sum_{j=0}^3 i^{-3j}R(i^jt),
 \qquad \rho\ \text{by}\quad \rho_0(t)=\frac14\sum_{j=0}^3\rho(i^jt).
$$
Both are fixed rational functions in a fixed coefficient field. Since $\rho$ is even, $\rho_0=(\rho(t)+\rho(it))/2$ is nonzero: if it vanished identically in characteristic zero, $d\log(g_0(it))=-i\,d\log(g_0(t))$. A nonzero integral residue on the right before multiplication by $-i$ would then become a noninteger residue of a logarithmic differential of a rational function. Thus $\rho_0$ stays nonzero at every sufficiently large prime. The argument proving (6) works with $R_3,\rho_0$ and allows $R_3=0$. The distinguished coefficient is unchanged because $p\equiv3\bmod4$, $V,P(t^4)$ are invariant, and $S_0(it)=-i S_0(t)$.

In this component the differential in (2) is invariant under $t\mapsto it$. Put $R_3(t)=t^3 r(t^4)$ and $\rho_0(t)=t^4 u(t^4)$, the latter because $\rho(0)=0$. Both $r,u$ are regular at $0$. Its descent to the $s$-line is
$$
    \frac14\frac{H(s)r(s)-J(s)u(s)/2}{s^{m+1}P(s)}\,ds .
$$
The distinguished residue at $t=0$ is four times the residue at $s=0$, as the quotient ramifies there with degree four. At each nonzero moving root downstairs the four residues upstairs are equal, since the quotient is étale there. Thus at least $(p-C)/16$ of the $m$ complete quartic orbits give nonzero residues already in the specified Gaussian component. The estimate does not control cancellation between different orbits and the fixed marked poles.