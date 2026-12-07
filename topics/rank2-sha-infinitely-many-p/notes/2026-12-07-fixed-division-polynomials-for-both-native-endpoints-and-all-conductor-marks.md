# Fixed torsion evaluations for both endpoint inputs and the complete linear truncated logarithm at 37

On the original model $E:y^2=x^3+1$ write $z=\int dx/(2y)$, $x(z)=\wp(z)$, $y(z)=\wp'(z)/2$ and let $\Lambda$ be its period lattice in this normalization. For $m>2$ and $P\ne O$ define
$$
 g_m(P)=\sum_{\lambda\in\Lambda}(z_P+\lambda)^{-m}.
$$
This value is independent of the lift of $P$. In particular $g_m(P)=(-1)^{m-2}D^{m-2}x(P)/(m-1)!$, with $D=d/dz$. Write $g_m(O)=\sum_{\lambda\ne0}\lambda^{-m}$ when using the punctured sum. Use the [original integral polynomial](2026-12-07-an-integral-half-length-polynomial-and-a-divided-frobenius-identity-at-thirty-seven.md) and the [actual two highest coefficients](2026-12-07-a-prime-field-torus-and-the-fixed-central-term-of-the-native-inert-quadratic-expression.md). Thus $p>5$ is inert, $N=(p-2)/3$, and $L_N=[\log H]_{\le N}$ is a Taylor **polynomial** in residue characteristic $p$. The statements hold at any chosen place of the fixed marking field above sufficiently large such $p$.

For every fixed algebraic $b\ne0$ that is a unit at this place, choose $P_b$ with $x(P_b)=-1/b$. The original linear logarithm has the single marked evaluation
$$
 \boxed{\quad 2L_N(-b^3)=\frac{1+b^p g_{2p}(P_b)}p\pmod p.\quad}       \tag{1}
$$
The numerator is divisible by $p$ as a polynomial in $b$ over $\mathbb Z_{(p)}$. In particular this determines the logarithm at **every native conductor mark** with $b=-1/x_T$, $P_b=T$. It accounts for the complete linear contribution $2a_Tx_T^2B(x_T^{-3})$ in the numerator readout (2) of the integral polynomial note after the known $B_0$ part and factor $c(x_T^{-3})^{(p+1)/6}$ are included. More precisely the coefficient with denominator $1-x_T^3u$ has the additional multiplier $(x_T^3)^{(p-1)/2}$.

For the fixed point $D_0=(-1,0)$, both endpoint inputs in (6) of the torus note now have the following fixed torsion evaluations:
$$
 2L_N(-1)=\frac{1+g_{2p}(D_0)}p,\qquad
 1-6L_N'(-1)=\frac{2p+1}{3}\,g_{2p+2}(D_0)
      =\frac{(2p+1)(2^{2p+2}-1)}9\,g_{2p+2}(O)\pmod p.              \tag{2}
$$
Only the combined divided expression in the first formula is reduced. The second needs no division by $p$ in the lattice normalization above.

## The entire coefficient polynomial before reduction

Let $s=x^{-1/2}$ have leading term $z$ at $O$. Then
$$
 z=s H_\infty(s^6),\qquad
 H_\infty(u)=\sum_{r\ge0}\binom{-1/2}{r}\frac{u^r}{6r+1}.
$$
Through degree $N$ this series is $p$-integral and reduces to $H$. Indeed $r<p$ and $6r+1\le2p-3$ cannot equal $p\equiv5\bmod6$. Let $T_0=(0,1)$. The rational function $1-x(P)/x$ has zeros $P,-P$ and poles $T_0,-T_0$, with multiplicities. Its logarithmic derivative differs from $\zeta(z-P)+\zeta(z+P)-\zeta(z-T_0)-\zeta(z+T_0)$ by a constant. This follows by comparing the poles and residues of the two elliptic functions. At degree $2p-1$ the coefficient of that derivative is $-2g_{2p}(P)$, since $T_0$ is fixed by $\mu_3$ and $3\nmid 2p$, so $g_{2p}(\pm T_0)=0$ exactly.

Expand $\log(1-x(P)/x(z))$ at $O$. For $1\le n\le p$, inverse-series Lagrange inversion gives
$$
 [z^{2p}]s(z)^{2n}
      =\frac np[s^{2p-2n}]H_\infty(s^6)^{-2p}.
$$
Consequently the following is an exact characteristic-zero identity in $x(P)$:
$$
 g_{2p}(P)=
 \sum_{i=0}^{N}x(P)^{p-3i}[u^i]H_\infty(u)^{-2p}.                    \tag{3}
$$
Indeed differentiating the logarithm multiplies its $z^{2p}$ coefficient by $2p$, and its $n$th summand is $-x(P)^ns(z)^{2n}/n$. Since $p=3N+2$ there is no constant coefficient to add. At $x(P)=-1/b$ this gives $1+b^p g_{2p}(P)=1-[H_\infty^{-2p}]_{\le N}(-b^3)$. In the truncated power series algebra of degrees at most $N<p$, $H_\infty^{-2p}\equiv1-2p\log H_\infty\bmod p^2$ by the integral logarithm and exponential. This proves the claimed polynomial divisibility and (1), with the ordinary $p$th power of the chosen algebraic lift $b$.

## The differentiated polynomial and the ramified dyadic point

The divisibility in (1) holds coefficientwise, so the congruence may be differentiated in $b$. Set $u=-b^3$. Away from $y(P_b)=0$, one has $dz_{P_b}/db=1/(2b^2 y(P_b))$ and $Dg_{2p}=-2p\,g_{2p+1}$. Differentiating and multiplying by $b$ gives
$$
  6uL_N'(u)=b^p g_{2p}(P_b)
                -\frac{b^{p-1}g_{2p+1}(P_b)}{y(P_b)}
      =-1-\frac{b^{p-1}g_{2p+1}(P_b)}{y(P_b)}\pmod p.                \tag{4}
$$
The even quotient $g_{2p+1}/y$ extends at the dyadic points. Taking derivative in the local parameter $z-z_{D_0}$ identifies its value as $-(2p+1)g_{2p+2}(D_0)/(3x(D_0)^2)$, since $Dy=3x^2$. In particular (3) and its derivative give an integral polynomial after the divisions in (4) at every such point. At $b=1$ formula (4) yields the first equality for $1-6L_N'(-1)$ in (2). The three nonzero dyadic points give equal $g_{2p+2}$ since $6\mid2p+2$. All their lifted lattices together are $\tfrac12\Lambda\setminus\Lambda$, giving $3g_{2p+2}(D_0)=(2^{2p+2}-1)g_{2p+2}(O)$. This proves (2) and agrees with the actual divided invariant derivative $D^{2p}x(D_0)/p^2$: Wilson's factorial congruence gives $(2p)!/p^2\equiv2\bmod p$.

There is also a direct elliptic constant-term check on (1). For $1\le i\le N$ put $\operatorname{CT}=[z^0]$. The substitution $s=x^{-1/2}$ gives $6i[u^i]\log H_\infty=\operatorname{res}_s s^{-6i}d\log z(s)=\operatorname{CT}x(z)^{3i}$. Filtering the polynomial $\mathscr L_p(X)=\sum_{n=1}^{p-1}X^n/n$ by the three cube roots of unity and using $x(\omega z)=\omega x(z)$ gives $2L_N(-b^3)=\operatorname{CT}\mathscr L_p(-bx)$. Reflection and inversion of the finite logarithm give $\mathscr L_p(-bx)=-(1+bx)^p\mathscr L_p(1/(1+bx))$. For the constant term of this last product the only contributing term from $(1+bx)^p$ is $b^p z^{-2p}$: $x(z)=z^{-2}+O(z^4)$, and $1/(1+bx)$ vanishes at $O$. The first term omitted from $-\log(1-1/(1+bx))$ by the finite logarithm contributes $b^{-p}/p$ to the $z^{2p}$ coefficient, with higher omitted terms giving zero. The same fixed-divisor logarithmic derivative used for (3) recovers $(1+b^pg_{2p}(P_b))/p$. All Laurent coefficients used through degree $2p$ are $p$-integral before the explicit omitted logarithm term, by inverse-series integrality for $sH_\infty(s^6)$ at these degrees.

Formula (2) leaves the actual arithmetic of two varying weights on fixed torsion, and (1) removes the truncated logarithm from the complete *linear* summand of the full conductor formula. The quadratically truncated product in the other summand must still be included in either original $h_{3,j}$. None of these individual marked evaluations asserts nonvanishing of the full readout for infinitely many $p$.
