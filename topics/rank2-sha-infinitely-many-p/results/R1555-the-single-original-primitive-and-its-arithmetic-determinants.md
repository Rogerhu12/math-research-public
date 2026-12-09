# R1555 — One fixed integer-weight primitive for the complete inert endpoint

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-single-integral-weight-coefficient-of-the-original-six-term-primitive-for-the-complete-inert-theta-angle.md)。以下保留全部证明正文。

# A single integral-weight coefficient of the original six-term primitive for the complete inert theta angle

Let $p$ be a sufficiently large good inert prime for $E:y^2=x^3+225$. Write $p=6k-1$, $r=p+1$, $h=2k$, $n=h-2$. In the parameter $v=xt^3$, $x=-4/27$, put $\theta=v\,d/dv$, $W=(1-v)^{-1}$ and use the two periods with value one at zero
$$
 A={}_2F_1(1/12,7/12;2/3;v),\qquad B={}_2F_1(5/12,11/12;4/3;v).
$$
Keep $F_2(t)=t^6 f_2(v)$ with the six oriented conductor-90 terms of [the calibrated Eisenstein square](../notes/2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md). All power series below are on this fixed marked branch and have rational coefficients. Define
$$
 U=A/B,\qquad H=W/B^2,\qquad G=f_2W/B,\qquad R=GU .
$$
The operator $(3\theta+5)^{-1}$ on rational power series divides the coefficient of degree $i$ by $3i+5$. Put
$$
 T=(3\theta+5)^{-1}R,\qquad
 \mathfrak P=\frac{W}{AB}\,T
 =\frac{W}{AB}\,(3\theta+5)^{-1}\!\left(\frac{f_2WA}{B^2}\right).
 \tag{1}
$$
For the full signed endpoint $N_p(0)$ and $C_*=35^2\,6!(-540)^{-6}$ one has
$$
 [v^n]\mathfrak P\in\mathbf Z_{(p)},\qquad
 [v^n]\mathfrak P\equiv -\frac{N_p(0)^2}{C_*(-540)^{p+1}x^n}\pmod p .
 \tag{2}
$$
In particular the nonzero reduction of this coefficient proves finiteness of the entire usual $p$-primary group. A vanishing reduction records one digit of the endpoint. Formula (2) uses one fixed Euler integral, integer powers of the two periods, and a single coefficient at every sufficiently large inert prime.

## Transfer of the logarithm at the exact resonant index

Write $R_i=[v^i]R$ and $T_{(i)}=[v^i]T$. Through degree $n$ the two periods are $p$-integral with unit constant terms. The first possible denominator for $A$ occurs in degree $h$ and the first for $B$ occurs in degree $(2p-1)/3$. The algebraic old factor is integral throughout this window away from a fixed finite set of primes. In the notation
$$
 \ell_n=[v^n]R\log U,\qquad \tau_p=-1/(C_*(-540)^r x^n)
$$
the original positive-integer specialization and the joint Hermite identity give
$$
 R_n\in p\mathbf Z_{(p)},\qquad R_n/p+\ell_n\equiv \tau_p N_p(0)^2\pmod p .
 \tag{3}
$$
For completeness the joint formula reads
$$
 u_r^2=C_*(-540)^r r!\,x^n[v^n]G U^r,\qquad
 u_r/r!=N_p(1)\equiv N_p(0)\pmod p.
$$
Here $r!/p\equiv-1\bmod p$. Since $n<p$ and $U(0)=1$, the coefficients through degree $n$ satisfy $U^{p+1}=U(1+p\log U)\bmod p^2$. Substitution gives both statements of (3). This calculation fixes the sign and uses the physical oriented square. See [the marked specialization and the full two-index calculation, (1), (3), (4)](../notes/2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md).

Since $3n+5=p$, $T_{(n)}=R_n/p$ is integral by (3). All the preceding $T_{(i)}$ are integral because $0<3i+5<p$. Let $D=\theta\log U$. Its constant coefficient is zero. For $1\le j\le n$ the index at the complementary end of the convolution satisfies
$$
 \frac1j\equiv-\frac3{3(n-j)+5}\pmod p.
$$
Both denominators are units at every term of this sum. Consequently
$$
 \ell_n=\sum_{j=1}^{n}R_{n-j}\frac{D_j}{j}
             \equiv -3[v^n]T D\pmod p .
 \tag{4}
$$
The Wronskian of the periods gives $(1-3\theta)U=H$. Therefore $1-3D=H/U=W/(AB)$. Adding (4) to $T_{(n)}$ proves (2). In particular the piece of the short logarithm coming from all $j>0$ is retained by the same fixed multiplier. The sole division by $p$ in (1) at this index is justified by the first assertion of (3), before reduction.

The second physical index provides a separate check. Let $\mathcal J=GU^2$, $c_p=-H_h$, and let $V$ be $U$ with its degree-$h$ term $c_p/p$ removed through degree $2h-2$. The oriented two-index formula of the linked source gives
$$
 [v^{2h-2}]GV^2+2c_p\ell_n\equiv 2c_p\tau_p N_p(0)^2\pmod p .
$$
At that degree the use of the complete $U$ in $GU^2$ adds exactly $2c_p R_n/p$. Using (3) now gives an integral identity at the second index,
$$
 [v^{2h-2}]\mathcal J\in\mathbf Z_{(p)},\qquad
 [v^{2h-2}]\mathcal J\equiv 4c_p T_{(n)}\pmod p.
 \tag{5}
$$
Thus the high coefficient of the fixed quotient $f_2 WA^2/B^3$ detects the resonant term of the primitive. The full test (2) also includes the other terms of the convolution with $W/(AB)$.

## A primitive of the actual joint Hermite series

In characteristic zero put $Z=t/U$ and $Y(Z)=A F_2(t)$ with the same marking. Then
$$
 \frac{dZ}{Z^2}=\frac{H}{t^2}\,dt,\qquad
 Y(Z)\frac{dZ}{Z^2}=t^4 R(v)\,dt,\qquad
 \mathfrak P(v)=\frac{W}{AB\,t^5}\int_0^{Z}Y(z)\frac{dz}{z^2}.
 \tag{6}
$$
Indeed $d(t^5T)/dt=t^4(3\theta+5)T$ and the primitive vanishes at $t=0$. The first nonzero coefficient of $Y$ is $[Z^6]Y=1$, so the apparent order five at the lower limit cancels the displayed $t^5$. In the fixed additive Hodge variable the coefficients of the primitive are explicitly
$$
 [Z^{i-1}]\int_0^Z Y(z)\frac{dz}{z^2}
 =\frac{C_*^{-1}(-540)^{-i}u_i^2}{(i-1)i!}\quad(6\mid i,\ i\ge6).
$$
Here $u_i$ is the actual $i$th derivative of the degree-90 section for $E_{225}$. This verifies directly which one-input primitive contributes in (1). Formula (5) concerns a quotient of fixed $G$-functions. Formula (1) places an Euler integration between two such quotients. A determinant estimate for the quotient in (5) alone does not supply a determinant estimate for the full primitive or infinitely many nonvanishing reductions in (2).
