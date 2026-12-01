# The value of weight $p^2$ and the leading digit of the true arithmetic-point second derivative

**已证明。** 原 $\omega$ 分支在权 $p^2$ 的完整最高临界值 $h_{p^2}$ 总被 $p^2$ 整除。其除以 $p^2$ 的剩余正好是同一算术点二阶归一的首位。两项的比例已用原 LT 坐标定为 $1$。这也给出通常 $\Sha$ 有限的一项单临界值充分条件。

Let $q=p^2$, $N=q-1$ and use the fixed $E_{137}$ and complete elliptic unit of [the arithmetic-point Taylor formula](R1082-the-genuine-arithmetic-point-taylor-expansion-of-the-complete-supersingular-elliptic-unit-on-its-first-division-disk.md). Denote its exact quadratic coefficient, formula (3) of that proof, by $C_2$. For sufficiently large inert $p$ we have
$$
 \frac{C_2}{p^2}\equiv\frac{h_q}{p^2}
 \equiv \frac{a_{1+3N}}2
 \equiv-\frac{a_{1+2N}}{3p}\pmod p .                             \tag{1}
$$
In particular the displayed quotients are integral. By [the primitive Mellin identity](R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md), $C_2=pM_g''(0)/2$. Thus $v_p(h_q)=2$ implies $M_g''(0)\ne0$ and finiteness of the usual $p$-primary Tate–Shafarevich group. Vanishing of the digit in (1) would still allow a nonzero $C_2$ in characteristic zero.

Here $h_q=a_q$ exactly: the first difference between $w$ and $z$ occurs in degree $q$, and $a_1=h_1=0$. Set $b=a_{1+2N}$ and $c=a_{1+3N}$. The [two unconditional low congruences](R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md) give $p\mid b$. Therefore $F(1)=0$ in the full first-division formula gives
$$
 F(s)=p a_qs+p^2bs^2+p^3cs^3+\sum_{j\ge4}p^j a_{1+jN}s^j,
 \qquad p^2\mid a_q .
$$
Reduce $F(s)/p^3$ modulo $p$ and write its coefficient of $s$ as $\alpha$. Its constant term and its value at $1$ are zero. Its coefficient in degree three is $c$. Consequently its reduction is $s(1-s)(\alpha-cs)$. The function $D=F/(s(1-s)V)$ in the linked formula hence has $D/p^3\equiv\alpha-cs$. For the integrated congruences one must allow for the endpoint denominators. The following estimate justifies doing so for both logarithms as well.

After division by $s$ and $1-s$, the degree-$j$ coefficient of $F/p^3$ for $j\ge2$ is minus a tail sum of coefficients of $F/p^3$ beginning at degree $j+2$ and thus has valuation at least $j-1$. Multiplication by $V^{-1}$ preserves integrality and gives for degree $j\ge2$ the lower bound $(j-1)/2$. Indeed the nonconstant coefficients of $V$ have valuation at least $(j+1)/2$ in degree $j$, a bound preserved by inversion. The same type of bound, or the slightly weaker $j/4-O(1)$ with absolute constant, holds after multiplication by $\log V$; $\log V$ has all its coefficients in $p\mathcal O$ including its zero constant coefficient. The normalized integrals on $s^j$ in formula (3) lose at most $2\lfloor\log_p(j+1)\rfloor$ powers of $p$. For sufficiently large $p$ every coefficient of degree $\ge p-1$ retains at least one power of $p$ after this loss. Smaller degrees have unit denominators in the integration rules. These estimates prove that all four integrations may be reduced using the residue polynomial and $\log V\equiv0$.

The exact first-order identity $\int_0^1D(s)\,ds=0$ now gives $\alpha=c/2$. Coefficient comparison gives $a_q/p^2\equiv c/2$ and $b/p\equiv-3c/2$. Moreover
$$
 \int_0^1(1/2-s)\log s\,ds=-1/4,\qquad
 \int_0^1(1/2-s)\log(1-s)\,ds=1/4.
$$
The exact ratio $C_2/p^2$ is the integral with $D/p^3$ and logarithmic weight $N\log s+N^2\log(1-s)+N^2\log V$. Since $N\equiv-1\bmod p$, the value is $c/2\bmod p$. This proves (1) with the absolute scale of the full original unit. It provides a finite digit to test but supplies no lower bound on the frequency with which it is nonzero.
