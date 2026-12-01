# Integral Taylor blocks for a fixed primitive on each supersingular ray

**2026-12-01 后续结论。** [原完整局部行](R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md) 已无条件证明本篇原第 $p$ 项模 $p$ 为零。因此对每个固定 $L,c$，式 (8) 的全部 $2Lp$ 阶整性在该射线的每个充分大素数处都成立。原先的几乎处处消失前提无需再假设；这些随 $L$ 改变的固定原函数不能据此推出原读数非零。

**已证明。** 固定正整数 $L$ 及可逆剩余类 $c\bmod 4L$，其中 $c\equiv3\bmod4$。从同一条 $E_{137}$ 的完整 Robert 除子构造一个与研究素数无关的特征零原函数。在每个充分大的 $p\equiv c\bmod 4L$，原第 $p$ 项模 $p$ 为零，当且仅当此原函数到次数 $2Lp$ 为止的全部 Taylor 系数都在 $p$ 处整。因此，若该射线上几乎所有原读数都为零，每条相应的固定原函数都有上述整性。构造依靠对圆周角色分量逐对分部积分。

Use the actual full $(1+i)^3(137)$ Robert divisor and the sign and period in [the mixed critical value](R1082-one-mixed-critical-hecke-value-and-its-exact-supersingular-polar-term.md) and [the two-centre comparison](R1082-a-positive-proportion-of-the-supersingular-residues-of-the-complete-137-robert-divisor.md). Write $t=-x/y$, $k=4\cdot137^2$, $s=t^4$. Fix a number field containing all the tame data. Statements of $p$-integrality are at the chosen prime over $p$. We discard the fixed primes of denominators, bad reduction or vanishing leading coefficients. In this article $H,P,J$ denote characteristic-zero series:
$$
 c_j=\binom{-1/2}j k^j,\qquad H(s)=(1+ks)^{-1/2},\qquad
 P(s)=\sum_{j\ge0}\frac{c_js^j}{4j+1},\qquad
 J(s)=\sum_{j\ge0}\frac{c_js^j}{1-4j}.
$$
Thus $z(t)=tP(t^4)$ is the original elliptic logarithm and
$S(t)=J(t^4)/(2t)=\zeta(z)-1/(2t)$. We have $S'(t)=-H(t^4)/(2t^2)$.

Take $R_3=t^3r(t^4)$ and $\rho_0=t^4u(t^4)$, the actual angular components of the rational functions $R,\rho$ in the two-centre comparison. The fixed functions $r,u$ are rational, regular at zero, and $u$ is nonzero. Taking the residue at $t=0$ in equation (2) there gives, for $p=4m+3$,
$$
 [z^p]K(z)\equiv a_m\pmod p,\qquad
 F(s)=\frac{r(s)H(s)-u(s)J(s)/2}{P(s)}
     =\sum_{j\ge0}a_js^j.                                      \tag{1}
$$
Only coefficients through $s^m$ enter, so the characteristic-zero expressions agree with the three truncations in that equation. The original failure of finiteness of the usual $p$-primary Tate–Shafarevich group implies the vanishing in (1) by the [integral logarithmic comparison](R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md).

### The fixed primitives

The first primitive, with zero constant term, is
$$
 W(t)=\int_0^t v^2F(v^4)\,dv,\quad
 W'=C-SV',\quad
 C=R_3(t)H(t^4)/z(t),\quad
 V(t)=\int_0^t\rho_0(v)/z(v)\,dv .                             \tag{2}
$$
All powers of $C$ are $2\bmod4$, those of $S$ are $3\bmod4$ starting with $-1$, and those of $V$ are positive multiples of four. Although $p[t^p]W=a_m$, the unaltered primitive has an unavoidable later denominator. Put $l=\operatorname{ord}_0u$ and $u_l=[s^l]u$. Then
$$
 p a_{m+1+l}\equiv u_lc_{m+1}/2\ne0\pmod p.                    \tag{3}
$$
Through this bounded distance after $m$, the first exceptional term of $J$ occurs at $j=m+1$, with denominator $-p$. Neither $P$ nor $1/P$ has a nonintegral term there. The first nonzero coefficient of $u/P$ is $u_l$ and $2(m+1)<p$ for large $p$. This proves (3).

Set $M=4L$. For Laurent series write $[f]_b=M^{-1}\sum_{\xi^M=1}\xi^{-b}f(\xi t)$, the projection onto powers $b\bmod M$. It preserves coefficient fields. Put $S_a=[S]_a$ for $a\equiv3\bmod4$, $V_b=[V]_b$ for $b\equiv0\bmod4$. Use the pairs $a+b=c\bmod M$. Let $j_a$ and $j_b$ be the least positive integers at most $M$ with $j_a c=a$ and $j_b c=b\bmod M$. Then $j_a\equiv1\bmod4$, $j_b\equiv0\bmod4$, and
$$
 j_a+j_b=M+1,\qquad \max(j_a,j_b)\ge 2L+1.                     \tag{4}
$$
Their sum is positive, exceeds one, and is $1\bmod M$. Define $W^{[L,c]}$ by selecting $[\int_0^t C]_c$ and adding one of the following primitives for each such pair:
$$
 \begin{cases}
 -\int_0^t S_a V_b'\,dt, & j_a>j_b,\\[2mm]
 \phantom{-}\int_0^t S_a' V_b\,dt, & j_b>j_a .
 \end{cases}                                                     \tag{5}
$$
Every displayed integrand is regular, and each primitive has zero constant term. The product $S_aV_b$ has positive order. By integration by parts,
$$
 W^{[L,c]}=[W]_c+\sum_{j_b>j_a}S_aV_b .                         \tag{6}
$$
This is a single, explicitly specified characteristic-zero germ for the whole residue class.

### Integrality and the original coefficient

Fix the ray and let $p$ be sufficiently large in it. The coefficients of $P(t^4)$ through any prescribed constant multiple of $p$ are $p$-integral. Indeed if $4j+1=hp$ in that range, $h$ is bounded, positive and $3\bmod4$. Then $j\bmod p=(3p-1)/4>(p-1)/2$. Doubling that base-$p$ digit makes a carry, so $p$ divides $\binom{2j}{j}$. The denominator $4j+1$ has valuation one, proving the assertion. $P(0)=1$ gives the same bound for its inverse. It follows that the coefficients of $C$, $V'$, and the Laurent series $S'$ are integral throughout every such range. The rational series regular at zero used here have integral Taylor expansions away from a fixed finite set.

In a coefficient of $S_aV_b$ of degree $p$, an exponent of $S_a$ is at most $p-4$, since $V_b$ has order at least four. The largest possible exponent of $V_b$ is $p+1$ since $S_a$ has pole order at most one. The coefficients of $V_b$ up to that point are integral: only integration at exponent $p$ could cause a denominator, and all its exponents are multiples of four. The same argument from $S_a'$ shows that $S_a$ is integral through $p-4$, including its fixed principal part. Equation (6) proves
$$
 p[t^p]W^{[L,c]}\equiv a_m\pmod p.                              \tag{7}
$$

For either primitive in (5) only its undifferentiated factor can introduce a new denominator before the outer integration. If $j_a>j_b$, the first positive exponent of $S_a$ divisible by $p$ is $j_a p$. It is at least $(2L+1)p$ by (4). If $j_b>j_a$, the corresponding first exponent of $V_b$ is $j_b p\ge(2L+1)p$. The pole of order at most two of the other factor $S_a'$ requires at most the coefficient of $V_b$ at $n+1$ to compute the integrand at $n-1$. Thus the integrands have integral coefficients through degree $2Lp-1$. Every possible exponent $n$ of the resulting primitive satisfies $n\equiv c\bmod M$. If $p\mid n$ then $n/p\equiv1\bmod M$, so the only such positive exponent through $2Lp$ is $p$. With (7) this gives the claimed equivalence:
$$
  a_{(p-3)/4}\in p\mathcal O_{\mathfrak p}
  \quad\Longleftrightarrow\quad
  [t^n]W^{[L,c]}\in\mathcal O_{\mathfrak p}
       \quad(0\le n\le2Lp).                                     \tag{8}
$$
In particular a cofinite vanishing hypothesis for the original supersingular coefficient implies (8) on every one of these progressions. The length can be prescribed before fixing the germ. Passing to larger $L$ changes the allowed angular sums and hence the germ. The later full-local-row theorem proves that the original coefficients here vanish for every sufficiently large inert prime, so the integrality in (8) is unconditional on each stated ray.
