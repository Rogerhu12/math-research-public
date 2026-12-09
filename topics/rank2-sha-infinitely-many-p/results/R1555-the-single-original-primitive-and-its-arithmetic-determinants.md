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


## 补证：An exact Bezout kernel for the original quotient determinants

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-bezout-kernel-and-an-explicit-denominator-budget-for-the-fixed-integer-weight-quotient.md)。以下保留全部证明正文。

# A Bezout kernel and an explicit denominator budget for the fixed integer-weight quotient

Keep the actual periods and marked old factor of [the single original primitive](../notes/2026-12-09-a-single-integral-weight-coefficient-of-the-original-six-term-primitive-for-the-complete-inert-theta-angle.md):
\[
 A={}_2F_1(1/12,7/12;2/3;v),\quad
 B={}_2F_1(5/12,11/12;4/3;v),\quad W=(1-v)^{-1}.
\]
The integer-weight quotient is
\[
        J=N/D,\qquad N=f_2WA^2,\quad D=B^3,\quad D(0)=1.             \tag{1}
\]
Its coefficient of degree \(2(p-2)/3\) is one of the exact resonant readings in the cited proof, but it is not the full primitive test. We give a denominator bound on its original rational Hankel minors, preserving their determinants rather than bounding separately the coefficients of \(1/B^3\).

There is a fixed finite set \(S\), containing \(2,3\) and the old bad coefficient primes, with the properties below. For \(X\ge1\) and \(p\notin S\), define
\[
 e_i(p,X)=\#\{j\ge1:p^j\le X,\ p^j\equiv i\pmod3\},\qquad i=1,2.
\]
Write \(H_J=(J_{i+j})_{i,j\ge0}\), with \(J_n=[v^n]J\). Then its leading square determinant \(\Delta_m\) satisfies
\[
 v_p(\Delta_m)\ge -m\big(2e_2(p,6m+1)+3e_1(p,6m+1)\big).
                                                                    \tag{2}
\]
Zero determinants are allowed. For every fixed excess \(d\ge0\), every \(m\)-row minor with rows in \(0,\ldots,m+d-1\) and columns \(0,\ldots,m-1\) satisfies the same bound with \(X=6m+3d+1\), up to an additional loss at most
\[
                            \frac{9dm}{p-1}.                       \tag{3}
\]
This additional loss vanishes for \(p>3(m+d)+1\). Its sum after multiplication by \(\log p\) is \(O_d(m\log(m+1))\).

In particular the part of the logarithmic denominator budget from \(p\notin S\) is at most \(15m^2+o_d(m^2)\). This is a deliberately conservative upper bound. It is larger than the \(\log4\) archimedean saving of the actual minors and is not an infinitude proof. It gives an explicit arithmetic starting budget with no \(m^2\log m\) loss from treating inverse-period coefficients as independent.

## Keeping exactly the same determinant

For any two rational power series \(N,D\) with \(D(0)=1\), put
\[
 Q(x,y)=\frac{xN(x)D(y)-yN(y)D(x)}{x-y}.                            \tag{4}
\]
It is a formal power series in two variables. If
\(K_J(x,y)=(xJ(x)-yJ(y))/(x-y)\), then \(Q=D(x)D(y)K_J\).
The coefficient tensor of \(Q\) is consequently
\[
                           Q_{\rm mat}=T_D H_J T_D^{\mathsf t},
\]
where \(T_D\) is the lower triangular Toeplitz matrix
\((T_D)_{ij}=D_{i-j}\) for \(i\ge j\), and has diagonal one. Thus
\[
             \Delta_m=\det(Q_{ij})_{0\le i,j<m}                   \tag{5}
\]
exactly, in the original rational lattice. No division by a determinant or a prime has occurred.

Moreover \(Q_{ij}\) is an integer linear combination of the products \(N_aD_b\) with \(a+b=i+j\). To check this directly expand the numerator as
\[
 \sum_{a,b\ge0}N_aD_b(x^{a+1}y^b-y^{a+1}x^b).
\]
Each divided difference by \(x-y\) is either zero or a polynomial with coefficients \(+1\) or \(-1\) and total degree \(a+b\). This description controls denominators using the period coefficients themselves, without expanding their reciprocal.

## Each prime-power contribution to the two periods

For \(p\ge5\) and \(q=p^j\), the valuation contribution of the products defining \(A_n,B_n\) can be counted modulo \(q\). After removing the factors \(12^{-2n}\) and \(3^{-n}\), which are units at \(p\), the relevant numerator progressions are \(1+12l,7+12l\) for \(A_n\), and \(5+12l,11+12l\) for \(B_n\), with \(0\le l<n\). The third progression in the denominator is \(2+3l\) or \(4+3l\), respectively; the other denominator is \(n!\).

For \(n=kq+r\), \(0\le r<q\), each of the three progressions has \(k\) or \(k+1\) multiples of \(q\), whereas \(n!\) has exactly \(k\). The contribution is therefore of the form
\(\epsilon_1+\epsilon_2-\epsilon_3\), with each \(\epsilon\) zero or one, and is at least \(-1\). If \(q>3n+1\), the denominator progressions and \(n!\) contain no multiple of \(q\), so that contribution is nonnegative.

The locations of the first multiples give a stronger distinction:
\[
 \begin{array}{c|cc}
 q\bmod 3 & A_n\text{ contribution} & B_n\text{ contribution}\\ \hline
 1 & \ge0 & \ge-1\\
 2 & \ge-1 & \ge0 .
 \end{array}                                                       \tag{6}
\]
Here is a way to verify every case, including the endpoints. The first included index of the progression \(a+12l\) divisible by \(q\) is
\((s q-a)/12+1\), with \(1\le s\le12\) determined by \(s q\equiv a\bmod12\).
For the denominator \(c+3l\) it is \((tq-c)/3+1\), with \(1\le t\le3\) and \(tq\equiv c\bmod3\). For \(q\equiv1,7\bmod12\) both first numerator indices of \(A_n\) are no later than its denominator index; for \(q\equiv5,11\bmod12\) both first numerator indices of \(B_n\) are no later than its denominator index. Thus whenever \(\epsilon_3=1\) in these cases, at least one numerator epsilon is already one. The complementary cases still have the preceding lower bound \(-1\). These checks use only \(q\ge5\).

For every coefficient through degree \(L\), (6) proves
\[
 v_p(A_n)\ge-e_2(p,3L+1),\qquad
 v_p(B_n)\ge-e_1(p,3L+1),\quad 0\le n\le L.                       \tag{7}
\]
The use of the larger bound \(3L+1\) covers both progressions.

The fixed algebraic series \(f_2\) has coefficients integral outside a fixed finite set of primes. One can obtain such a set by clearing its fixed defining equation and applying the power-series implicit-function equation on its normalized branch; equivalently this is the usual denominator theorem for an algebraic power series. At each of the finitely many remaining primes its coefficient valuations have a fixed linear lower bound. The same statements for \(A,B\) at \(2,3\) follow directly from the two Pochhammer formulas. Therefore enlarging \(S\) once gives, for \(p\notin S\), integrality of \(f_2,W\) and
\[
 v_p(N_n)\ge-2e_2(p,3L+1),\qquad
 v_p(D_n)\ge-3e_1(p,3L+1)\quad(n\le L).                            \tag{8}
\]
Combining (4), (5), (8) and \(i+j\le2m-2\) proves (2).

## Fixed excess of rows

Let \(I\) consist of \(m\) rows in \(0,\ldots,m+d-1\), and put
\(J_0=\{0,\ldots,m-1\}\). Write \(T_{1/D}=T_D^{-1}\). Cauchy–Binet in
\[
 H_J=T_{1/D}Q_{\rm mat}T_{1/D}^{\mathsf t}
\]
has only one term on the column side, namely \(J_0\), because the transpose is upper triangular and that square minor has determinant one. The row side ranges over \(m\)-element subsets of the first \(m+d\) rows. Every nonzero term of any such row-change minor has a total index difference at most \(dm\).

For \(l\ge0\), (7) gives the coarse but useful bound
\[
              v_p(D_l)\ge-\frac{9l}{p-1}.
\]
Indeed \(\lfloor\log_p(3l+1)\rfloor\le3l/(p-1)\): if the left side is \(j\), then \(j\le(p^j-1)/(p-1)\le3l/(p-1)\). Expanding the formal reciprocal by compositions of \(l\) gives exactly the same bound for \([v^l](1/D)\), since the degrees in each product add to \(l\). The index-difference bound therefore proves (3) for the entire row minor. The entries in the inverse Toeplitz minor have indices at most \(m+d-1\); if \(p>3(m+d)+1\), all the period coefficients used in those entries are integral, as are their formal reciprocal coefficients. There is then no extra loss.

For primes in \(S\), choose a fixed \(\lambda_p\) and \(c_p\) with
\(v_p(N_l),v_p(D_l)\ge-\lambda_p l-c_p\). If necessary increase the slope to absorb the constant for positive indices; the constant coefficients are fixed units for \(D\). The reciprocal has a fixed linear bound of the same type. Applying the degree sums in (4) and in the row change bounds the contribution of \(S\) by a fixed multiple of \(m^2+dm+m\). These are the actual finite bad-prime costs, not a new set that varies with the matrix size.

Finally put
\[
 \Psi_i(X)=\sum_{\substack{p^j\le X,\ p\notin S\\p^j\equiv i\bmod3}}\log p .
\]
The outside-\(S\) logarithmic denominator in (2)--(3) is at most
\[
 m(2\Psi_2(X)+3\Psi_1(X))
       +9dm\sum_{p\le3(m+d)+1}\frac{\log p}{p-1},\quad X=6m+3d+1.
\]
This exact finite bound is usable without an asymptotic theorem. The prime number theorem in the two reduced residue classes gives \(\Psi_i(X)=X/2+o(X)\); the prime powers of exponent at least two contribute only \(O(\sqrt X\log^2X)\). The second sum is \(O(\log(m+1))\). This gives the stated \(15m^2+o_d(m^2)\) conservative budget.

The [real-jump argument](../notes/2026-12-09-the-real-jump-and-the-fixed-row-excess-for-the-original-inert-kernels-with-an-unscaled-hankel-bound.md) supplies a nonzero minor of (1) at every size with fixed row excess, and an upper bound \(-(\log4)m^2+o(m^2)\) for its complex logarithmic size. The quotient budget above is not yet small enough, and the complete native criterion is the intervening Euler primitive \(\mathfrak P\), not this quotient alone. Both a sharper prime-rank calculation and control of that actual primitive remain necessary.
