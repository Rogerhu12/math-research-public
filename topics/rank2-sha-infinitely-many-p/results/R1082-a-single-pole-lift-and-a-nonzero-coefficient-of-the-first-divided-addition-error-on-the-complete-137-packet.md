# A single-pole lift and a nonzero coefficient of the first divided addition error on the complete 137 packet

**已证明。** 对所有充分大的 $p\equiv3\bmod4$，原 137 属权全挠点包的单极函数平移和模 $p$ 在原点的零阶至多 $2p$。除一次 $p$ 的加法误差在 $t^{3-p}$ 处的系数是同一个非零代数数，对所有充分大的研究素数皆为单位。该系数是极部的系数，原通常 Selmer 判据读取在原点取值的另一坐标。本结论不将两者等同。

Work on $E_1:y^2=x^3-x$ with $\omega=dx/(2y)$ and $t=-x/y$. Write $O$ for the origin and $T=(0,0)$. Put $p=4m+3>3$, $h=2m+1$, and take the polynomial $A\in\mathbf Z_{(p)}[x]$ with $A(0)=0$ and $A'(x)=(x^3-x)^h$. Its nonzero monomials have even degrees from $h+1$ to $3h+1<2p$, hence integration has no $p$ denominator. Let
$$
 C=A(1)=-\frac{m!h!}{2(3m+2)!},\qquad
 F=\frac{A(x)-C}{2y^p},\qquad Z(P)=F(P+T),\qquad a=C/2 .
$$
The displayed beta integral for $C$ follows by putting $u=x^2$ in $\int_0^1(x^3-x)^h dx$. Thus $a$ is a $p$-unit. The even polynomial $A(x)-C$ has zeros of order $h+1$ at both $x=1$ and $x=-1$. As functions on $E_1$, these are zeros of order $2(h+1)=p+1$. At $O$ the degree of $A$ makes $F$ vanish to order one, and $T$ is its only pole, of order exactly $p$. All these assertions hold in both fibers over $\mathbf Z_{(p)}$. Differentiation in characteristic zero gives
$$
 dF=\omega-pF\,dy/y.
$$
The odd function $Z$ has a unique pole at $O$. Since $x(P+T)=-1/x(P)$ and $y(P+T)=y(P)/x(P)^2=-t+O(t^5)$ there, its leading term is $a t^{-p}$. Its mod-$p$ differential is $\omega$.

For variable points let $s(P,Q)=(y(P)-y(Q))/(x(P)-x(Q))$. Then in the function field of the good special fiber
$$
 Z(P+Q)-Z(P)-Z(Q)=a\,s(P,Q)^p.                                      \tag{1}
$$
Indeed the differential of each side vanishes in both variables. On fixing generic $Q$, the only possible poles as functions of $P$ are $O$ and $-Q$, each of order at most $p$. At $O$ the two leading terms are $-a t^{-p}$. At $-Q$ replace the argument by $R=-P-Q$. The slope of the line through $P,Q,R$ is the same, and the left side is $-Z(P)-Z(Q)-Z(R)$. This verifies the second leading term too. The remaining possible polar terms have orders strictly between $0$ and $p$, which the vanishing differential excludes. Symmetry now gives a constant, and simultaneous negation makes it zero. The characteristic-$p$ zeta addition law in Verschiebung coordinates is also given by J. F. Voloch, *An analogue of the Weierstrass ζ-function in characteristic p*, Proposition 2, [author PDF](https://www.math.canterbury.ac.nz/~f.voloch/Pdfs/zeta3.pdf). Here the characteristic-zero function and its scale $a$ have been specified.

Use the exact packet of the fixed Gaussian torsion calculation. For $\lambda=(1+i)^3$, $d=137$, and the real period $\beta$ of $E_1$, take $P_b$ represented by $\beta(1+\bar\lambda b)/(d\bar\lambda)$, for $b\bmod d$ prime to the indicated ray numerator. Put $\gamma_b=\chi_d(N(1+\bar\lambda b))$, and write $X_b=x(P_b)$ and $Y_b=y(P_b)$. The $\gamma_b$ sum to zero since this is the complete nontrivial genus character on $(\mathbf Z[i]/d)^\times$. The points are distinct. Outside a fixed finite set all their coordinates are integral, the reductions are distinct and nonzero, and the signs and dyadic condition remain the original ones. Define
$$
 H(U)=\sum_b\gamma_b s(U,P_b),\qquad
 T_p(U)=\sum_b\gamma_b Z(U+P_b).
$$
At each $-P_b$ exactly one summand of $H$ has a simple pole. Thus $H$ is a fixed nonzero rational function. In fact
$$
 H(U)=-\Big(\sum_b\gamma_b X_b\Big)t-\Big(\sum_b\gamma_b Y_b\Big)t^2+O(t^3).
$$
The second coefficient is nonzero in characteristic zero. In the period lattice of $E_1$, $E_3(z)=\sum_{\omega\in\mathcal L}(z+\omega)^{-3}=-y(z)$. Grouping the absolutely convergent lattice sum by the same residue classes gives $\sum_b\gamma_bE_3(P_b)$ as a nonzero fixed multiple of $L_{\mathfrak f}(\bar\psi_1^3\chi_d,3)$, where $\chi_d$ is composed with norm. Each ideal prime to $2d$ has one Gaussian generator in the primary dyadic class. Conjugating the choice $\lambda$ takes the same computation to the conjugate multiple. The unitary Euler product is evaluated at $3/2>1$ and none of the removed factors vanishes. This proves the assertion without assuming anything about a moving derivative.

On fixed prime-to-$p$ torsion, the algebraic completed Weierstrass zeta values $E_1^*(P)$ satisfy the same addition law with correction $s(P,Q)$. They are integral outside fixed denominators on this packet and its complete torsion group away from $O$. For example the multiplication formula obtained by logarithmically differentiating a division function at $P$, with a fixed integer $r\equiv1$ modulo the torsion exponent, has denominator $r-r^2\ne0$ and expresses these values algebraically. Equation (1) and oddness show that $Z(P)-a E_1^*(P)^p$ modulo $p$ is an additive function on this finite group, extended by zero at $O$. Doubling is obtained by tangent limit, and opposite pairs by oddness. As its order is prime to $p$, the function vanishes. The exact original weight-one sum $\sum_b\gamma_b E_1^*(P_b)=0$ is the central zero of $E_{137}$. Summing (1) now gives
$$
 T_p(U)=a\,H(U)^p\bmod p .
$$
Consequently $\operatorname{ord}_O(\overline T_p)=p\operatorname{ord}_O H\le 2p$ for all sufficiently large primes under consideration.

Finally the following **divided** rational function is integral at the generic point of the special fiber by (1):
$$
 D_p(U)=\sum_b\gamma_b
  \frac{Z(U+P_b)/a-Z(U)/a-Z(P_b)/a-s(U,P_b)^p}{p}.
$$
The original points $P_b$ avoid $O$, and the $Z(U)$ terms cancel exactly. The regular terms in the remaining numerator do not affect negative Laurent coefficients at $O$. As $x=t^{-2}+O(t^2)$, one has $s(U,P_b)=-t^{-1}(1+X_b t^2+Y_b t^3+O(t^4))$. It follows over the characteristic-zero coefficient field that
$$
 [t^{2-p}]D_p=\sum_b\gamma_b X_b,\qquad
 [t^{3-p}]D_p=\sum_b\gamma_b Y_b .
$$
In particular the latter coefficient is a unit outside a fixed finite set. The surviving coefficient has displacement three from the leading pole of order $p$. The supersingular usual-Selmer determinant reads the $\omega_2^p$ specialization of the elliptic unit at the origin, divided by $p^2$. A map taking this polar coefficient to that specialization with unit scale would be an additional assertion.
