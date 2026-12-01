# One fixed rational torsion divisor and one elliptic logarithm read the supersingular critical quotient

已证明。原曲线 $E_{137}$ 在每个充分大的超奇异素数处，规范临界值 $c_p^+(E_{137})/p^2$ 的首位等于一个固定有理系数幂级数的第 $p-1$ 项模 $p$。整个 137 标记给出单个有理函数的对数微分，通用项只用 $y^2=x^3-x$ 的椭圆对数。该系数在无穷多个惰素处的非零仍待证明。

Let $d=137$, $I=\mathbf Q(i)$, $\lambda=(1+i)^3$, and let $\beta>0$ generate the real part of the period lattice $\beta\mathbf Z[i]$ of $E_1:y^2=x^3-x$, with $x(z)=\wp(z)$, $y(z)=\wp'(z)/2$. Use the positive real period generator $\Omega_d^+=\beta/\sqrt d$ for the quadratic twist. This choice fixes the value, including its dyadic scalar, of
$$
 c_n^+(E_d)=(\Omega_d^+)^{-n}L(\bar\psi_d^{\,n},n).
$$
Only odd $n>2$ will be used in the absolute lattice sums.

### The complete rational divisor

For $b\in\mathbf Z[i]/d$ use
$$
 P_b=\frac{\beta(1+\bar\lambda b)}{d\bar\lambda}\pmod{\beta\mathbf Z[i]},\quad
 \gamma_b=\chi_d\!\left(N(1+\bar\lambda b)\right),\quad
 x_b=\frac{v(P_b)}{\bar\lambda\sqrt d},\qquad v=y/x .
$$
Terms with $\gamma_b=0$ are omitted. None of the retained marks is a pole of $v$. The functions
$$
 R(X)=\prod_b\left(\frac{1+x_bX}{1-x_bX}\right)^{\gamma_b},\qquad
 H(X)=\sum_b\frac{\gamma_b x_b}{1-x_b^2 X^2}
      =\frac{R'(X)}{2R(X)}
 \tag{1}
$$
belong to $\mathbf Q(X)$ and $R(0)=1$.

Indeed the dyadic marks are the fixed primary congruence modulo $\bar\lambda$. The CM action on $E_1[d\bar\lambda]$ over $I$ is multiplication by Gaussian units modulo $d\bar\lambda$ congruent to $1$ modulo $\bar\lambda$, by the primary formula for $\psi_1$. Here “units modulo” means invertible residues. For any such Galois action with multiplier $\alpha$, the new numerator is the original one times $\alpha$. The sign $\gamma$ changes by $\chi_d(N\alpha)$. By the Weil pairing, $\sqrt d$ changes by exactly the same sign. Reindexing (1) fixes the function: a negative sign on $x_b$ inverts its factor and the exponent changes sign as well. Complex conjugation sends $P_b$ to $iP_{-i\bar b}$, since $\bar\lambda/\lambda=i$. Since $v(iz)=-i\,v(z)$, conjugation on the denominator $\bar\lambda\sqrt d$ cancels this phase. The exponent $\gamma$ is unchanged. This proves the assertion over $\mathbf Q$ and leaves every retained residue in the product. In particular $H$ is regular at the origin with $p$-integral Taylor coefficients outside a fixed finite set. The power sums of the $x_b$ with these signs satisfy a constant-coefficient rational linear recurrence.

### The elliptic logarithm and the exact characteristic-zero coefficient

Write $E_n(z)=\sum_{\omega\in\beta\mathbf Z[i]}(z+\omega)^{-n}$ for $n>2$. Decomposing Gaussian primary elements by their residues modulo $d$ gives
$$
 c_n^+(E_d)=(\bar\lambda\sqrt d)^{-n}\sum_b\gamma_b E_n(P_b)
 \quad(n>2\text{ odd}).
 \tag{2}
$$
Indeed conjugating the absolute ideal series replaces $\bar\psi_1(\mathfrak a)^n/N(\mathfrak a)^n$ by the inverse $n$th power of its primary generator (the complex-conjugate sum has the same value). The quadratic twist contributes $\chi_d(N\mathfrak a)$. Each prime-to-2 ideal has exactly one primary generator. Expressing the sum over each residue lattice using $\beta$ produces the factor in (2). This is the same complete dyadic ray and 137 packet used in the Tate-normalized highest-power critical value.

Let $T_0=2\beta/\bar\lambda$, represented also by $(1+i)\beta/2$ modulo the period lattice. This is the nonzero point of order two fixed by $i$, with coordinates $(0,0)$. The involution $P\mapsto T_0-P$ permutes our retained marks and preserves $\gamma$. In fact the numerator over $d\bar\lambda$ goes to $2d-(1+\bar\lambda b)$, which is again $1$ modulo $\bar\lambda$ and reduces to the negative of the old numerator modulo $d$. For the completed Weierstrass zeta function $E_1^*$ the addition formula gives
$$
 E_1^*(P)+E_1^*(T_0-P)=-v(P).
$$
Here $E_1^*(T_0)=0$ by oddness and periodicity; substitution of $\wp(T_0)=\wp'(T_0)=0$ gives the sign. On differentiating an even $n-1\ge2$ times, the antiholomorphic linear correction disappears, and we obtain
$$
 c_n^+(E_d)=-\tfrac12(\bar\lambda\sqrt d)^{-n}
       \sum_b\gamma_b [z^{n-1}]v(P_b+z).
 \tag{3}
$$

Put $t(z)=-1/v(z)$ at the origin. Then $t=z+O(z^5)$, and direct differentiation gives $v'=x+1/x$, $(v')^2=v^4+4$, hence $(t')^2=1+4t^4$ with constant term $t'(0)=1$. The lemniscatic addition formula gives, for $V=v(P)$,
$$
 v(P+z)=\frac{Vt'(z)+v'(P)t(z)}{1-V^2t(z)^2}.
 \tag{4}
$$
For a direct verification, substitute $(t')^2=1+4t^4$, $t''=8t^3$ and $(v'(P))^2=V^4+4$ into the right side: its derivative squared is its fourth power plus 4. Its value and derivative at zero are $V,v'(P)$. Equivalently both series solve $v''=2v^3$ with those two initial values. Identity (4) extends across $v'(P)=0$ by regularity. The second numerator term in (4) is odd. Write
$$
 C(S)=\left(\sum_{j\ge0}\binom{-1/2}{j}\frac{4^j S^j}{4j+1}\right)^{-1}.
$$
The formal inverse $z=z(t)=\int_0^t(1+4u^4)^{-1/2}\,du$ satisfies $t/z(t)=C(t^4)$. Formal change of variable in the residue at zero, with the factor $t'(z)\,dz=dt$, gives
$$
 [z^{n-1}]\frac{Vt'(z)}{1-V^2t(z)^2}
 =[t^{n-1}]\frac{V}{1-V^2t^2}\,C(t^4)^n .
$$
Replacing $t$ by $X/(\bar\lambda\sqrt d)$ in (3) and using $\bar\lambda^4=-64$ gives the exact identity
$$
 c_n^+(E_d)=-\tfrac12[X^{n-1}]\,H(X)C\!\left(-X^4/(64d^2)\right)^n .
 \tag{5}
$$

### A fixed coefficient with no varying exponent

Define $B(X)=\log C(-X^4/(64d^2))$ and the rational coefficient operator $\mathcal D=1+X\,d/dX$. Its inverse is $\mathcal D^{-1}A=X^{-1}\int_0^X A(t)\,dt$, also at the constant coefficient. Define once and for all
$$
 \mathcal F(X)=-\frac12\left(
 \mathcal D^{-2}H+
 \mathcal D^{-1}(HB)+\frac12 HB^2
 \right).
 \tag{6}
$$
For every sufficiently large $p\equiv3\bmod4$ one has
$$
 [X^{p-1}]\mathcal F(X)\in\mathbf Z_{(p)},\qquad
 [X^{p-1}]\mathcal F(X)\equiv c_p^+(E_{137})/p^2\pmod p .
 \tag{7}
$$
In degrees up to $p-1$, the indices $4j+1$ above never exceed $p-2$, while $\binom{-1/2}{j}4^j=(-1)^j\binom{2j}j$. Formal inversion introduces no new $p$-denominator. The formal logarithm is likewise integral up to this order because the positive powers begin at degree four, so their indices in the logarithm are strictly less than $p$. In the coefficient at issue, $\exp(pB)=1+pB+p^2B^2/2\bmod p^3$; every contributing factorial has index less than $p$. Now $\mathcal D$ multiplies the coefficient of $X^{p-1}$ by $p$. Thus (5) divided by $p^2$ gives (7) with an error in $p\mathbf Z_{(p)}$. The integrality of the left side follows from the whole residual Selmer bound and the rank two of $E_{137}$. Taking the separate primitive terms of (6) modulo $p$ would lose the two denominators; the congruence is for their sum.

By [the single highest critical value bound](R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md), a nonzero residue in (7) implies $\Sha(E_{137}/\mathbf Q)[p^\infty]=0$. Formula (7) expresses the remaining infinitude question using the coefficients of the single explicitly specified series (6).
