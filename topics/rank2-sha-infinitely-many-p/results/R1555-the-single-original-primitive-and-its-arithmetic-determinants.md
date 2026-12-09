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


## 补证：Actual period zeros and the periodic copies of the native coefficient

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md)。以下保留全部证明正文。

# The arithmetic of the first period zeros and a periodic family of coefficients of the marked Euler primitive

Use the [single integral-weight primitive](../notes/2026-12-09-a-single-integral-weight-coefficient-of-the-original-six-term-primitive-for-the-complete-inert-theta-angle.md). Thus $x=-4/27$, $v=xt^3$, $\theta=v\,d/dv$, $W=(1-v)^{-1}$, $A,B$ are the two normalized Gauss periods with respective triples $(1/12,7/12;2/3)$ and $(5/12,11/12;4/3)$, and $f_2$ is the six-term algebraic old function with $f_2(0)=1$. Put
$$
 U=A/B,\quad H=W/B^2=(1-3\theta)U,\quad G=f_2W/B,\quad
 R=GU,\quad T=(3\theta+5)^{-1}R,\quad \mathfrak P=HT/U.
$$
A subscript on a series denotes its coefficient in $v$. All local assertions omit a fixed finite set of primes, including those of the algebraic old function. Write $v_p(p)=1$. We track the native coefficient in infinitely many positions, distinguish two types of period singularities of its primitive, and determine the full common coefficient denominators. The proofs below concern the complete marked functions.

## The first period zeros

At an inert prime $p=6k-1$ put $h=(p+1)/3$, $n=h-2$, $M=ph$. Then the first Newton edge of $A$ has horizontal length $h$ and height loss one. The first edge of $B$ has length $M$ and height loss one. At a split prime $p\equiv1\bmod 6$ put $m=(p-1)/3$. The first Newton edge of $B$ has length $m$ and height loss one, and $A$ has constant reduction on this scaled disk. Here the first edge is measured from the constant coefficient. The periods converge on the open $p$-adic unit disk.

Here are coefficient checks for all the edges. For a rising parameter $a/d$ the contribution of $p^e$ to its numerator product counts the $0\le j<i$ with $a+dj\equiv0\bmod p^e$. In a full block of $p^e$ successive indices the net contribution of the two upper and two lower parameters (including $i!$) is zero. In the remaining block $s=i\bmod p^e$ the contribution is the sum of the two upper-threshold indicators minus the single lower-threshold indicator. A threshold equals $1+j_0$, with $j_0$ the first nonnegative solution. In particular the contribution lies between $-1$ and $2$. Only $O(\log_p(12i+12))$ levels can contribute.

For $B$, at levels $P=p^e\equiv-1\bmod 6$, the two upper thresholds are within one of $P/12$ and $7P/12$, in either order. Both are before its lower threshold $(2P-1)/3$. At levels $P\equiv1\bmod 6$ the two upper thresholds are within one of $5P/12,11P/12$ and the lower threshold $(P-1)/3$ comes first. For $A$ the two types are interchanged: at $P\equiv-1$ its lower threshold $(P+1)/3$ precedes both upper thresholds near $5P/12,11P/12$, and at $P\equiv1$ both upper thresholds near $P/12,7P/12$ precede its lower threshold near $2P/3$. These statements follow by substituting the two possibilities modulo $12$ for each sign.

For inert $p$, no negative level for $B$ is possible until $i_0=(p^2-1)/3$. From $i_0$ through $M-1$, the residue of $i$ modulo $p$ starts at $(2p-1)/3$ and ends at $p-1$. Both upper thresholds and the lower one at level $p$ have been crossed, offsetting the negative contribution at level $p^2$. At $M$ that first-level contribution becomes zero. Therefore $v_p(B_M)=-1$ and the earlier coefficients are integral. At every $i$ the total loss is at most the number of positive $a$ with $p^{2a}\le3i+1$. Once this number is at least two one has $i>M\lfloor\log_{p^2}(3i+1)\rfloor$. Hence the only minimizing terms at valuation $v_p(v)=1/M$ are $1$ and $B_Mv^M$. For $A$ the first loss is at $h$; the next possible negative level after $p$ requires $i\ge(p^3+1)/3$. The same estimate proves its claimed edge. It also shows on the larger circle $v_p(v)=1/M$ that $A_hv^h$ is the unique dominant term of $A$: before the next negative level the loss is at most one, and beyond it the index term $i/M$ exceeds the total logarithmic loss. For split $p$, $B_m$ has valuation $-1$ and no earlier loss is possible. A second negative level requires $i\ge(p^2-1)/3$. The corresponding logarithmic bound proves the edge and its two extremal terms. All levels for $A$ are nonnegative in this split case.

Let $K=t B$, $Y=t^6 f_2 A$, $Z=K/A$. The Wronskian in the variable $t$ is $A K'-K A'=W$. The primitive whose differential is $Y\,dZ/Z^2$ equals $t^5 T$. At a zero $\tau\ne0$ of $K$ on the first $B$-circle, $K'(\tau)=W(\tau)/A(\tau)\ne0$. All the zeros counted by the edges are simple, including the $M$ roots in the inert case where $p\mid M$. Locally
$$
 \operatorname{Res}_{t=\tau}Y\,\frac{dZ}{Z^2}
       =\frac{A(\tau)^2}{W(\tau)}Y'(\tau).
 \tag{1}
$$
This follows by using $Z$ itself as the local parameter. At inert $p$ one has $\theta A/A=h\bmod\mathfrak m$ on this circle by the unique dominant term just proved. At split $p$ the same ratio is zero modulo $\mathfrak m$. At both kinds of prime $f_2=1\bmod\mathfrak m$ and $\theta f_2=0\bmod\mathfrak m$. Consequently the residue in (1), divided by $3\tau^5 A(\tau)^3$, reduces to $2+h$ at inert primes and to $2$ at split primes. The first value is $7/3$ in the residue field. Every one of these residues is nonzero. Multiplication by $t^5$ and the unramified change from $v$ to $t$ away from zero preserve local meromorphicity, so the primitive cannot extend meromorphically through any of the first $B$-zeros. Its Taylor radius is the first $B$-radius: on smaller disks the coefficients of $R$ converge, and division by $3i+5$ does not affect the open convergence radius.

## The complete first transverse band at an inert prime

Put $c=-H_h\in\mathbf Z_{(p)}^\times$ as in the [oriented coefficient identity](../notes/2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md). Work over the extension with $\varpi^h=p$ and write $v=\varpi w$. For $F=\mathfrak P$ and all $j\ge0,\ 0\le s\le n$, the normalized coefficient $p^j F_{jh+s}$ is integral. The contributions of these coefficients modulo $p$ can all be read by keeping powers of $\varpi$ through $n$ in $F(\varpi w)$. Equivalently use a variable $X$ for $w^h$ and the coefficients in an auxiliary variable $v$ of degree $\le n$ for the transverse powers $\varpi^s w^s$. The multiplication rule is the ordinary one modulo $v^{n+1}$, since a carry of $h$ transverse powers has positive $p$-valuation. For an integral low-degree factor its notation on the right below means take its original truncation through $n$, reduced modulo $p$. In this convention the complete band is
$$
 \mathfrak P\longmapsto
      \frac{H(v)\big(T(v)+cX S(v)\big)}{U(v)+cX},\qquad
      S=(3\theta+6)^{-1}G\pmod {v^{n+1}} .
 \tag{2}
$$
The right side is expanded in nonnegative powers of $X$. The coefficient of $X^jv^s$ is the reduction of $p^j\mathfrak P_{jh+s}$. All the displayed denominators $3s+6$ are $p$-units in this window.

We justify the uniformity in $j$. A term of $p$-valuation $a$ at degree $i$ has transverse order $i+ha$. The first $B$ edge gives $v_p(H_i),v_p(G_i)\ge-i/M$ by integral power series multiplication and inversion in the scaled disk. Thus these two series contribute only their degrees $\le n$: for $i=h-1$ they are integral and for $i\ge h$ the transverse order is at least $h-1$. In $U_i=H_i/(1-3i)$ the only further contribution is $U_h=c/p$. For $i< M$ any other $p$ in $1-3i$ costs at most one power, and the next such index is $h+p$. For $i\ge M$ the order is at least $i(1-1/p)-h\log_p(3i+1)>h$ for all sufficiently large $p$. The truncation of $U$ is therefore $U(v)+cX$.

For $R=GU$, all coefficients with $i<M$ have valuation at least $-1$. For $i\le2h-2$ the only exceptional input to $R$ is $U_h$. In dividing by $3i+5$, the first resonance is $i=n$, where $R_n/p$ is integral by the actual rank-two specialization. The next is $n+p=4h-3$, where a second loss still leaves transverse order at least $2h-3$. For $2h-1\le i<4h-3$ there is no additional denominator and the order is at least $h-1$. For $4h-3\le i<M$, $3i+5$ has at most one factor of $p$, since its first positive multiple of $p^2$ in this residue class is $2p^2$. Finally, for $i\ge M$ express $R=f_2WA/B^2$. Each coefficient of $A$ has loss at most $\log_p(12i+12)$ and those of $B^{-2}$ lose at most $i/M$. Thus the transverse order for $T_i$ is bounded below by
$$
 i(1-1/p)-h\big(\log_p(12i+12)+\log_p(3i+5)\big)>h .
$$
The inequality holds uniformly for large $p$ by monotonicity on $i\ge M$. At $i=h+s,\ 0\le s\le n$ one has $pR_i=cG_s\bmod p$ and $3i+5\equiv3s+6$. This proves the asserted expansion for $T$ and then (2). It also identifies the earlier, meromorphic singularities from $A$ itself. On the first $A$-circle the constant transverse part of $T$ is $1/5+cX/6$. Each of the $h$ zeros of $U$ there satisfies $1+cX=0$ in the residue field, so $T$ reduces to $1/30$ at every such point. The Wronskian makes each zero simple. Hence $\mathfrak P$ has a genuine simple pole at each of them.

For $j\ge1$ put $m_j=p^j\mathfrak P_{jh+n}$. Expanding (2) gives
$$
 \frac{m_j}{(-c)^j}=[v^n]\,U^{-j}(\mathfrak P-HS)\pmod p .
 \tag{3}
$$
In the residue field this is a polynomial in $j$ of degree at most $n$. A direct calculation by parts at the original index gives
$$
 [v^n]HS=[v^n](U-3\theta U)S=R_n-(3n+5)[v^n]US\equiv0\bmod p .
$$
Here only coefficients through $n$ are used, so the truncation has no effect. For $p\mid j$ one has $U^{-j}=1\bmod (p,v^{n+1})$. With $\tau_p=-1/(35^2\,6!(-540)^{r-6}x^n)$, $r=p+1$, this proves the native infinite family
$$
 p^{pL}\mathfrak P_{n+phL}\equiv(-c)^{pL}\tau_p N_p(0)^2
                       \pmod p,\qquad L\ge0 .
 \tag{4}
$$
For $L=0$ this uses the original single-coefficient identity. Formula (4) retains the one extra power of $p$ at every indicated index when the endpoint reduces to zero. At $s=0$ the constant transverse row in (2) gives independently
$$
 p^j\mathfrak P_{jh}\equiv(-c)^j/30\pmod p,\qquad j\ge1 .
 \tag{5}
$$
Thus an entire family of pole coefficients stays present regardless of (4).

## Common denominators at all primes

For a fixed rational series $F$ let $d_N(F)$ be the least common positive denominator of $F_0,\ldots,F_N$. Then
$$
 \log d_N(T)=\tfrac32 N\log N+O(N),\qquad
 \log d_N(\mathfrak P)=3N\log N+O(N).
 \tag{6}
$$
At split $p$ take $\varpi^m=p$ and $b=p B_m\bmod p\ne0$. The initial face gives $B(\varpi w)=1+bw^m\bmod\varpi$, whereas $A,W,f_2$ all reduce to one. Consequently
$$
 p^j R_{jm}\equiv(j+1)(-b)^j\bmod p .
$$
Of the two largest nonnegative $j$ with $jm\le N$, one satisfies $p\nmid j+1$ whenever both exist. Division by $3jm+5$ cannot lower the required denominator. This gives the lower bound $N/m-O(1)$ for the exponent of $p$ in $d_N(T)$ when $m\le N$. Since $T=(1-v)AB\mathfrak P$ and the loss of each raw period coefficient is $O(\log_p(12N+12))$, the same lower bound for $\mathfrak P$ has an additional error of that order. For upper bounds, multiplication and unit inversion on the first $B$-circle give the loss $N/m$ for $B^{-1}$. The same bound holds for $A^{-1}$ since $A$ reduces to one there. Thus $N/m+O(\log_p(12N+12))$ bounds both losses, including the single Euler denominator.

At inert $p$ the loss for $T$ is at most $N/M+O(\log_p(12N+12))$ by the first $B$-edge and the raw bound for $A$. Its $N/M$ part sums to $O(N)$ after weighting by $\log p$. For $\mathfrak P$, the corresponding upper bound is $N/h+O(\log_p(12N+12))$ using the first $A$-edge, and (5) gives a lower bound $N/h-O(1)$ for $h\le N$. In all bounds primes over $12N+12$ have no loss, apart from the fixed exceptions. Each fixed exceptional prime costs $O(N)$: the algebraic old function has exponentially bounded local denominators by Eisenstein's theorem, and the hypergeometric parameters, unit series inversions and the Euler denominator also give at most a linear loss at any fixed prime. The sum of the logarithmic errors for the other primes is $O(N)$ by the elementary prime counting upper bound. Finally partial summation in the prime number theorem for the two fixed reduced classes modulo $3$ gives $\sum_{p\le X,\,p\equiv a\ (3)}\log(p)/p=(\log X)/2+O(1)$ for $a=1,2$ (equivalently use the first Mertens estimate for progressions). This proves (6).

The primitive kernel is transcendental in $v$. Indeed the joint monodromy on the two periods $(A,K)$ and their derivatives is Zariski dense in $\mathrm{SL}_2$, also after a finite algebraic covering; see [the monodromy calculation for the two marked kernels](../notes/2026-12-09-the-infinite-monodromy-span-of-the-fixed-inert-coefficient-kernels.md). If $\mathfrak P$ were algebraic, pass to a finite cover fixing it, $t$ and $f_2$. In the identity
$$
 B^2(3\theta+5)\big(\mathfrak P AB/W\big)= f_2 WA
$$
the left transforms as a homogeneous expression of degree four in the period entries and their derivatives, and the right as one of degree one. The equality after continuation would hold on the Zariski closure. Its central element $-I$ fixes the left and negates the nonzero right, a contradiction. Transcendence gives unbounded Hankel rank. The prefix denominator estimates in (6) concern individual entries collectively; determinants allow additional cancellation. Formula (4) specifies exactly which periodic copies of the original residue have been obtained and leaves its nonvanishing for infinitely many inert primes open.


## 补证：Near-principal nonzero minors of the complete native primitive

完整补证原稿见 [来源笔记](../notes/2026-12-09-nonzero-near-principal-minors-of-the-complete-original-euler-primitive.md)。以下保留全部证明正文。

# Nonzero near-principal minors of the complete original Euler primitive

Use the complete marked primitive
\[
 \mathfrak P(v)=\frac{W}{AB}(3\theta+5)^{-1}
                       \left(\frac{f_2WA}{B^2}\right),
 \qquad \theta=v\,d/dv,\quad W=(1-v)^{-1}.                           \tag{1}
\]
The periods and the six original Eisenstein terms in \(f_2\) are those in
[the single-coefficient theorem](../notes/2026-12-09-a-single-integral-weight-coefficient-of-the-original-six-term-primitive-for-the-complete-inert-theta-angle.md).
No quotient term replaces the Euler primitive. Write \(a_j=[v^j]\mathfrak P\).

There is a fixed integer \(d\) such that for every \(m\ge1\) some \(m\)-row minor of \((a_{i+j})\), with columns \(0,\ldots,m-1\) and rows in \(0,\ldots,m+d-1\), is nonzero. Every such minor obeys
\[
             \log|\det|\le-(\log R)m(m-1)+O_R(m\log(m+1))
                       \quad(1<R<4).                             \tag{2}
\]
These bounds concern the original rational entries. The same assertion holds, with \(4\) replaced by \(8\), for the actual rational coefficients of
\[
 \mathfrak P_1(w)=(1-w/4)(1+w/4)^{-13/3}
               \mathfrak P\!\left(\frac{w}{(1+w/4)^2}\right).      \tag{3}
\]
For every sufficiently large good inert prime \(p\) and \(n=(p-5)/3\),
\[
                    [w^n]\mathfrak P_1
                       \equiv [v^n]\mathfrak P\pmod p.             \tag{4}
\]
Thus both the nonzero minors and the coefficient tested at \(p\) now belong to the complete original primitive. The arithmetic costs of its poles and logarithmic singularities have not been removed by (2).

## The complete primitive has a real nonzero jump

Put \(R=f_2WA/B^2\) and \(T=(3\theta+5)^{-1}R\). On
\(D=\mathbf C\setminus[1,\infty)\) the [marked period and theta continuation](2026-12-09-the-slit-continuation-of-the-marked-theta-kernels-and-a-radius-four-transform-preserving-the-inert-test.md) gives holomorphic \(R\), with \(A,B\) nonzero. The integral
\[
                         T(v)=\int_0^1 s^4R(s^3v)\,ds
\]
is locally uniformly convergent there and gives the specified Taylor solution at zero. The multiplier \(W/(AB)\) is holomorphic there. Hence (1) is single valued and holomorphic on \(D\), with real rational Taylor coefficients.

It is not algebraic. Here is a direct check which does not require a statement about the monodromy of an unspecified primitive. If \(\mathfrak P\) were algebraic, pass to a finite cover on which it, \(f_2\), and \(t\) with \(v=-4t^3/27\) are single valued. In
\[
 B^2(3\theta+5)(\mathfrak P AB/W)=f_2WA                         \tag{5}
\]
the left is homogeneous of degree four in the periods \(A,K=tB\) and their derivatives; the right is homogeneous of degree one. The [period monodromy](../notes/2026-12-09-the-infinite-monodromy-span-of-the-fixed-inert-coefficient-kernels.md) remains Zariski dense in \(\mathrm{SL}_2\) on this cover. Continuing (5) therefore makes it a polynomial identity on this group, at each ordinary base point. Its central element \(-I\) fixes the left and negates the nonzero right, which is impossible.

The boundary values of \(\mathfrak P\) on the two banks of the open cut are real analytic. The continued periods do not vanish over a smooth \(v\ne0,1\): their real-linear period map has positive area determinant, while a zero of the second period would give the original equianharmonic ratio and hence \(v=0\). This is the [period-area calculation](../notes/2026-12-09-the-real-jump-and-the-fixed-row-excess-for-the-original-inert-kernels-with-an-unscaled-hankel-bound.md). The analytic first-order equation for \(T\) gives its continuation through any open subinterval of either bank.

We prove that the real jump has finitely many zeros, taking account of the Euler integral. The following elementary observation is convenient.

### Two real primitives with nonoscillating coefficients

Let \(\mathcal E\) be a differential field of real germs on \(0<x<\epsilon\) in which each nonzero germ has no zeros after decreasing \(\epsilon\). Suppose \(U'=r_1\) and \(V'=r_2\), where \(r_1,r_2\in\mathcal E\). For \(c,d\in\mathcal E\), the function
\[
                              cU+dV                              \tag{6}
\]
either is identically zero near the endpoint or has only finitely many zeros there.

For a proof one can discard a coefficient identically zero; a nonzero coefficient has no zeros sufficiently near the endpoint. If \(c\ne0\), divide (6) by \(c\) and put \(a=d/c\). The derivative is
\(r_1+a r_2+a'V\). If \(a'=0\), this belongs to \(\mathcal E\), so is either identically zero or has a fixed nonzero sign; Rolle's theorem proves the assertion. Otherwise divide this derivative by \(a'\). The result is \(V+b\), with
\(b=(r_1+a r_2)/a'\in\mathcal E\), whose derivative
\(r_2+b'\) belongs to \(\mathcal E\). Again it is either identically zero or has a fixed nonzero sign. Applying Rolle's theorem twice, and treating the intervening constants directly if a derivative is identically zero, proves the assertion. The case \(c=0\) is the same one-primitive argument.

For the endpoint fields used here, take rational functions in \(\log x\) with coefficients that are convergent real Laurent series in one fixed root \(x^{1/e}\). This is a differential field with the stated nonzero property. Clear the denominator of any expression. In a nonzero finite polynomial in \(\log x\) with Laurent coefficients, first take the smallest power of \(x^{1/e}\) with a nonzero coefficient, then the highest logarithmic degree at that power. The resulting leading term dominates, so has no zeros near the endpoint. The same applies to the denominator. Enlarging the root \(e\) finitely many times does not affect this argument.

At \(v=1\), the two Gauss periods are convergent analytic functions plus convergent analytic functions times a single logarithm. At infinity their Frobenius expansions have real rational exponents with no resonance, hence are convergent Puiseux series; allowing finite logarithms would also suffice. The marked \(f_2\) is algebraic. It follows that the real and imaginary parts of \(R\), \(W/(AB)\), and their fixed rational powers of \(v\), on either boundary bank, belong to a field \(\mathcal E\) of the preceding kind near each endpoint.

More explicitly, along the upper bank put
\[
 I(v)=v^{5/3}T_+(v),\qquad
 I'(v)=\tfrac13v^{2/3}R_+(v).
\]
Near either endpoint take a positive small real coordinate, \(x=v-1\) or \(x=1/v\). The real and imaginary parts \(U,V\) of \(I\) have derivatives in \(\mathcal E\), including the real coordinate change. The jump
\(\operatorname{Im}\mathfrak P_+(v)\) is \(cU+dV\) with \(c,d\in\mathcal E\), since its multiplier is \(W/(ABv^{5/3})\). Observation (6) proves that it has finitely many zeros near each endpoint unless it vanishes identically. On compact subintervals the zeros of a nonzero real analytic function are finite.

The primitive has moderate growth in endpoint sectors. The preceding rational functions of convergent Puiseux and logarithmic series have a power growth bound, and an antiderivative of such a function still has a power growth bound (increase the exponent to cover a logarithm). The remaining multipliers have the same property. If the jump vanished identically, gluing the banks would yield a single-valued holomorphic function off \(1\), and moderate growth at \(1\) and infinity would make it meromorphic on the sphere, hence rational. This contradicts (5). We have proved a nonzero real jump with finitely many sign changes.

## Rank with a fixed row excess and the same determinant

Let \(\Lambda(x^j)=a_j\), and put
\(\rho(x)=\pi_{\mathbf R}^{-1}\operatorname{Im}\mathfrak P_+(1/x)\) for \(0<x<1\). Choose fixed powers \(x^\alpha(1-x)^\beta\) killing the endpoint boundaries in the coefficient contour integral. For every real polynomial \(Q\), contour deformation gives
\[
 \Lambda(x^\alpha(1-x)^\beta Q)
  =\int_0^1x^\alpha(1-x)^\beta Q(x)\rho(x)\,\frac{dx}{x}.           \tag{7}
\]
The powers are independent of \(Q\). A fixed real polynomial with simple roots at the sign-changing zeros of \(\rho\), and a choice of its sign, changes the density to a nonnegative, nonzero one. Multiply this polynomial by the endpoint factors and call the result \(g\). If \(d=\deg g\), then \(\Lambda(gP^2)>0\) for every nonzero real polynomial \(P\). A column dependence in the first \(m+d\) rows of the first \(m\) Hankel columns would make \(P\) orthogonal to every polynomial of degree less than \(m+d\). Taking that polynomial to be \(gP\) gives a contradiction. This proves the asserted nonzero minors; the real polynomial only proves rank, while the matrix entries remain rational.

For clarity the analytic estimate uses the same rational determinant. The generating kernel of the Hankel matrix is
\[
 \frac{x\mathfrak P(x)-y\mathfrak P(y)}{x-y}.
\]
Compose each variable with \(q(w)=w/(1+w/4)^2\). This is an injective holomorphic map from the disk of radius four to \(D\), so the composed divided difference is holomorphic on the whole bidisk. The coefficient matrix has the form \(L H L^{\mathsf t}\), with \(L_{ij}=[w^i]q(w)^j\) lower triangular and diagonal one. For leading square minors the determinant is unchanged exactly. For rows in the first \(m+d\), inversion of \(L\) and Cauchy–Binet use only \(\binom{m+d}{d}\) row sets and total index excess at most \(dm\). Coefficients of the fixed analytic inverse chart bound each resulting change-of-basis minor by \(\exp(O_d(m\log(m+1)))\). Cauchy and Hadamard on any bidisk of radius \(R<4\) therefore prove (2), as in the real-jump proof. No new dyadic denominator has been charged to the original determinant.

## The original residue in the double-cut chart

For \(v=q(w)\), the coefficient-residue substitution at \(n=(p-5)/3\) reads
\[
 [v^n]\mathfrak P
  =[w^n]\frac{wq'(w)}{q(w)}
             \left(\frac{q(w)}w\right)^{5/3}
             \mathfrak P(q(w))
             \left(\frac{q(w)}w\right)^{-p/3}.
\]
The first three factors give (3). The last one is a \(p\)th power of an integral unit series, and is congruent to one through degree \(p-1\) modulo \(p\). The original coefficient window through \(n\) is integral, including its last coefficient: the single-coefficient theorem pays the sole Euler denominator \(3n+5=p\) before reduction. This proves (4).

The function in (3) is holomorphic on the plane with the two cuts \((-\infty,-4]\) and \([4,\infty)\). Away from zero its chart avoids \(0,1,\infty\); its chosen germ at zero is holomorphic. The periods and original algebraic factor continue as above, and the first-order primitive continues along this simply connected domain. Near each end of either cut, including infinity, the pullback of \(R\) has convergent Puiseux-logarithmic expressions and the primitive is still an antiderivative of such a function, multiplied by a fixed power. The two-real-primitives argument again gives finite sign variation. It is not algebraic, since the chart has a local algebraic inverse and the multiplier is nonzero algebraic. The signed moment proof works on the compact interval \([-1/4,1/4]\), adding endpoint factors at its two ends and at zero, and a sign polynomial on both parts. It again gives a fixed row excess.

Finally \(w=u/(1+u^2/64)\) maps the radius-eight disk conformally to this double-cut domain and has derivative one at zero. Applying the same bivariate unit-triangular determinant argument proves the radius-eight version of (2) for the original rational coefficient matrix of \(\mathfrak P_1\). Only the already present coefficient costs of the first chart remain; they can be bounded directly from its \(4^{j-n}\) coefficient formula. These results establish nonidentity, near-principal nonzero minors, and complex upper bounds for the full native primitive. They do not assert its bad-prime matrix rank or an arithmetic budget small enough to conclude infinitely many nonzero native reductions.


## 补证：The complete wild trace reads the original inert coefficient

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-complete-trace-at-the-first-wild-period-zeros-reads-the-physical-inert-coefficient.md)。以下保留全部证明正文。

# The complete trace at the first wild period zeros reads the physical inert coefficient

For the curve with coefficient $225$, retain $v=xt^3$, $x=-4/27$, $\theta=v\,d/dv$, $W=(1-v)^{-1}$, the periods $A,K=tB$, and the six-term weight-one form $F_2=t^6 f_2(v)$ with $f_2(0)=1$. Put
$$
 R=\frac{f_2 W A}{B^2},\qquad C=\frac{W}{AB},\qquad
 \mathfrak P=C(3\theta+5)^{-1}R .
$$
At each sufficiently large inert prime $p$, set $h=(p+1)/3$, $n=h-2$, $M=ph$. Let $b$ be any of the $M$ zeros of $B$ with $v_p(b)=1/M$, and let $L=\mathbf Q_p(b)$. In an expression evaluated at $b$, $\theta$ acts on the indicated function before evaluation. Write
$$
 C_{\le n}(v)=\sum_{j=0}^n C_jv^j,\qquad
 D_p(v)=\sum_{j=0}^n \frac{C_jv^j}{p-3j}.
$$
Thus $D_p(0)=1/p$, and all its nonconstant coefficients are $p$-integral. For $\tau_p=-1/(35^2\,6!(-540)^{p-5} x^n)$ we prove the following complete field trace:
$$
 \tau_p N_p(0)^2\equiv
 -\operatorname{Tr}_{L/\mathbf Q_p}
 \left[\frac{3b^{-n} A^2}{W}
   \left(3D_p(2+\theta)(f_2A)-C_{\le n} f_2 A\right)(b)\right]
 \pmod p .
 \tag{1}
$$
The trace belongs to $\mathbf Z_p$, although the individual local terms can have denominators. The cancellation needed at its unique divided coefficient follows from the global Cartier image of the complete binary theta section.

## The field of the first zeros and its trace

By [the Newton edges and transverse calculations](../notes/2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md), the first face of $B$ joins $(0,0)$ to $(M,-1)$ and there are exactly $M$ simple zeros on this circle. A zero of valuation $1/M$ has ramification index divisible by $M$, and all its conjugates belong to this set. Consequently $L$ is totally ramified of degree $M$, the zeros form its full conjugacy class, and $b$ is a uniformizer. Let $D$ be its Eisenstein minimal polynomial. On the first closed disk $pB=uD$ with a nonvanishing analytic unit factor $u$ whose values on the first circle are units and satisfy $u\equiv p B_M\bmod\mathfrak m$. Indeed after scaling $v=\varpi w$, $\varpi^M=p$, the reduced series $B(\varpi w)$ has just the terms $1+(pB_M)w^M$. Weierstrass preparation gives the degree-$M$ monic factor in $w$ and a unit with constant nonzero reduction, and the monic factor is $\varpi^{-M}D(\varpi w)$. This argument does not assume separability of the initial polynomial in $w$.

The Wronskian gives $3b B'(b)=W(b)/A(b)$, and $A_h b^h$ is the unique dominant term of $A(b)$, with $v_p(A_h)=-1$. Hence for $v_L(b)=1$,
$$
             d_{L/\mathbf Q_p}=v_L(D'(b))=2M-h-1 .
 \tag{2}
$$
Here the ring of integers is $\mathbf Z_p[b]$ since the extension is totally ramified and $b$ is a uniformizer. For comparison, let
$$
 L_0(b)= \left[\frac{A^2}{W}(2+\theta)(f_2A)\right](b).
$$
This is the local residue of $Y\,dZ/Z^2$ divided by $3t^5$ on any of the three branches, for $Y=AF_2$, $Z=K/A$. It satisfies $v_L(p^3 L_0(b))=3h$. The trace ideal for a power of the maximal ideal, obtained by dualizing with the inverse different, gives
$$
 v_p\operatorname{Tr}(p^3b^s L_0(b))
       \ge\left\lfloor\frac{2M+2h-1+s}{M}\right\rfloor .
$$
There is equality for $s\equiv-2h\bmod M$: at this grade the induced map on successive quotients is surjective and each side has dimension one over $\mathbf F_p$. For example at $s=-2h$ the trace has valuation exactly one. This oriented weighted trace concerns $L_0$. The derivative of the weight in (1) is also needed for the physical coefficient.

## Cartier for the binary theta form

Write $\mathcal H_p(t)=d_p t J(v)$ for the Hasse invariant of $E_t:y^2=x^3+tx+1$ modulo $p$, normalized by $J(0)=1$. Thus $J$ is the Jacobi polynomial of degree $\lfloor p/12\rfloor$ for the lower period. Take $\kappa=\operatorname{KS}(\omega^2)$ for $\omega=dx/(2y)$, a fixed nonzero constant times $W\,dt$. On the marked cover one has
$$
 \operatorname{Cartier}\left(F_2\,\kappa/\mathcal H_p\right)
            =\epsilon\, F_2^p\,\kappa/\mathcal H_p
 \tag{3}
$$
for some unit $\epsilon$ in the residue field with the indicated semilinear transport.

Here the cusp calculation uses both indices. The [joint Mehler section, (3a) and (4)](../notes/2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) has initial coefficients
$$
  b_0(k,l)=\mathbf 1_{k=l\bmod 2}\ c_{(k+l)/2}c_{(k-l)/2}.
$$
The terms outside the indicated parity are assigned zero. On the second variable the determinant-three transform first applies the integral transform with matrix $\left(\begin{smallmatrix}-1&0\\2&-1\end{smallmatrix}\right)$ and then evaluates the resulting unary series at $(\tau+2)/3$. Hence the cusp expansion is $\sum b(k,l)q_N^{e(3k^2+l^2)}$ with periodic coefficients, after enlarging the fixed level to make $e$ integral and incorporating the translation phases. This is the same $F_2$ as in [the oriented six-term identification](../notes/2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md). For inert $p$ prime to the fixed level and $e$, $p\mid3k^2+l^2$ implies $p\mid k,l$.

We check the transported vector. For arithmetic Frobenius $\sigma$ on the coefficient ring, the [symmetric theta generators of the full section](../notes/2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md) give $\sigma^2(c_i)=\lambda c_{pi}$ for a common unit. This gives the same projective identity for $b_0$. It is preserved by the integral change of theta basis: the finite matrices for the generators of the metaplectic action are Fourier matrices with bilinear exponents and diagonal matrices with quadratic exponents. On their prime-to-$p$ roots of unity $\sigma^2$ raises to the $p^2$th power. This is simultaneous multiplication of both matrix indices by $p$, up to the common normalization of a Fourier matrix. Products preserve this identity by permuting the intermediate indices modulo the finite level. The remaining shift in $(\tau+2)/3$ gives another quadratic phase and the dilated exponent is already included in $3k^2+l^2$. Half-characteristics may equivalently be represented as residue classes at a doubled level in this argument. Thus $\sigma^{-2}b(pk,pl)$ is proportional to $b(k,l)$, with a unit common to the entire vector.

For clarity, if the algebraic differential in the Tate frame is $g\,du/u$, then the marked weight-one coefficient is $g^{-1}$ times this binary series and $\kappa=g^2 dq/q$. The canonical isogeny multiplier $\mu=\Phi^*g/g$ reduces to $\mathcal H_p^{-1}$. Taking the full trace of $\mu F_2\kappa$ extracts the exponents divisible by $p$ and divides those exponents by $p$, with inverse Frobenius on coefficients. The surviving two indices are both divisible by $p$, and the result is $\mu\,\Phi^*F'_2\,\kappa$, with $F'_2$ the transformed section. This is the weight-one instance of the [Tate and Igusa differential calculation](../notes/2026-12-09-the-full-cartier-image-of-the-marked-unary-theta-form-and-its-canonical-isogeny-through-the-first-divided-coefficient.md). The cusp equality gives the equality on the marked ordinary component by the expansion principle, hence on its meromorphic function field after reduction. The transformed section is projectively the original by the preceding calculation. This proves (3). Passing to $v=xt^3$, the input and output of (3) are proportional to
$$
         v\, f_2 W\,dv/J,\qquad v^{2p-1} f_2^p W\,dv/J ,
$$
respectively. The nonzero constants have no effect on the following complete initial string:
$$
       [v^{lp-2}](f_2 W/J)=0\pmod p\qquad(1\le l<2p).
 \tag{4}
$$
The next coefficient, with $l=2p$, is a unit. These are statements for the full marked form, including the regular part of its Cartier image.

## The exterior Laurent coefficient through its first carry

Let $r_i^{\mathrm{out}}$ be the coefficient of $v^i$ in the Laurent expansion of $R$ on a circle with $v_p(v)=1/(8M)$. For large $p$, the $M$-term of $B$ dominates there and there is no intervening zero between this circle and the first zeros. Indeed all coefficients of $B$ with index below its next negative level $p^4$ lose at most one, and the logarithmic coefficient bound in the Newton-edge proof deals with all subsequent indices (the minimum possible index at that next level is $(p^4-1)/3$). On the same circle the $h$-term of $A$ is dominant. The Laurent Gauss valuation of $R$ is therefore $1+(h-2M)/(8M)$. It follows by the coefficient inequality and rationality that
$$
 r_i^{\mathrm{out}}\in p\mathbf Z_p\qquad(0\le i\le n).
 \tag{5}
$$

At $i=n$ there is one more factor:
$$
                       r_n^{\mathrm{out}}\in p^2\mathbf Z_p .
 \tag{6}
$$
To prove this, truncate $pA,pB$ at $8M$ and reduce their coefficients modulo $p$. Call lifts of the resulting polynomials $v^h A_*,v^M B_*$, where $A_*(0),B_*(0)$ are units. On the stated circle the difference from each original series has Gauss valuation at least $3/4$: the coefficients through $8M$ differ by multiples of $p$, and the subsequent terms have Gauss valuation at least $3/4$ by the raw prime-power bounds. Explicitly a second negative level for $A$ or $B$ can first occur at index at least $(p^3-1)/3$, while beyond this point the entire loss is at most $\log_p(12i+12)$. Replacing $(pA)/(pB)^2$ by $v^{h-2M} A_*/B_*^2$ therefore makes an error of Gauss valuation at least $3/8$; the denominator $pB$ and its approximation both have Gauss valuation $1/8$. Since $n/(8M)<3/8$, the coefficient of this error at $n$ vanishes modulo $p$, including the integral factor $f_2 W$.

In the relevant window the reduced polynomials have the forms
$$
             A_*(v)=J(v)a(v^p),\qquad B_*(v)=J(v)d(v^p)
 \quad\bmod (p,v^{2M+n+1})
 \tag{7}
$$
with $d(0)\ne0$. Here is a coefficient proof of the asserted precision. Both shifted reduced series satisfy the $B$ hypergeometric recurrence modulo $p$, since shifting the $A$ equation by $h\equiv1/3\bmod p$ gives the $B$ equation, and shifting the $B$ equation by $M\equiv0\bmod p$ preserves it. The earlier coefficients of $pA$ below $h$ and $pB$ below $M$ are zero modulo $p$. In each block of $p$ indices, starting with its coefficient of residue zero, the recurrence gives the Jacobi coefficients and then zero after the first vanishing numerator, up to the second denominator resonance at index congruent to $(2p-1)/3$. After that resonance no numerator vanishes before the next block. At the next index of residue zero the denominator vanishes while the numerator is a unit. Since the actual coefficients of both shifted series are integral through that next index, their preceding terminal coefficient must be zero. Running the invertible tail backwards kills the entire second segment. This proves (7), including the last block needed, because $8M$ exceeds $M+2M+n+p$. The normalized Jacobi coefficients here are exactly those of the Hasse polynomial $J$ by the lower-period formula.

Consequently (5), after division by $p$ at $i=n$, reads
$$
 r_n^{\mathrm{out}}/p
    \equiv [v^{2M-2}]\frac{f_2 W}{J(v)}
                    \frac{a(v^p)}{d(v^p)^2}\pmod p .
$$
Every contributing index of the first factor is $lp-2$ with $1\le l\le2h$. Since $2h<2p$, (4) proves (6). This is the cancellation on the entire first exterior annulus.

## Assembly of the original coefficient

For a polynomial $Q$ define $\rho(Q)$ to be the residue at $b$ of $Q(v)v^{-n-1}R(v)\,dv$. The residue on the outside circle minus the one at the center is the sum of the residues of the poles in between. In this situation it follows directly by subtracting the finite principal parts at the $M$ simple zeros of $B$ (the poles of $R$ have order at most two) and comparing Laurent expansions of each principal part inside and outside its circle. In particular
$$
 \operatorname{Tr}\rho(v^j)=r_{n-j}^{\mathrm{out}}-R_{n-j},
                 \qquad 0\le j\le n .
$$
The only nonintegral coefficient of $D_p$ is its constant. Equation (5) kills the exterior contributions from $j>0$ modulo $p$ and (6) kills the one divided by $p$. It follows that
$$
 \operatorname{Tr}\rho(D_p)\equiv
 -\sum_{j=0}^n C_j\,\frac{R_{n-j}}{3(n-j)+5}
 =-\mathfrak P_n \equiv-\tau_p N_p(0)^2\pmod p .
$$
This also proves integrality of the trace. Finally $t^4 R\,dt=Y\,dZ/Z^2$ and $dv/dt=3v/t$. Differentiating the full weight in the parameter $Z$ at its simple zero gives
$$
 \rho(Q)=\frac{3 b^{-n}A(b)^2}{W(b)}
          \left[(1-3n+3\theta)(Qf_2A)\right](b).
$$
Use $3n+5=p$ and $(p-3\theta)D_p=C_{\le n}$ to obtain (1). This step retains the derivative of the weight as well as the original double pole. The trace in (1) can still vanish. The computation identifies the first carry on the exterior annulus and the weighted trace on the full wild root field; it does not decide nonvanishing for infinitely many $p$.


## 补证：The full rational column beyond the first exterior return

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-full-rational-column-beyond-the-first-nonzero-exterior-trace-and-its-first-return-to-a-native-heat-index.md)。以下保留全部证明正文。

# A full rational column beyond the first nonzero exterior trace and its first return to a native heat index

Use the marked functions and the exterior Laurent expansion of [the complete first wild trace](../notes/2026-12-09-the-complete-trace-at-the-first-wild-period-zeros-reads-the-physical-inert-coefficient.md). Thus $p$ is sufficiently large and inert, $h=(p+1)/3$, $n=h-2$, $M=ph$, $R=f_2 W A/B^2$, $W=(1-v)^{-1}$, and $J$ is the normalized Hasse–Jacobi polynomial of degree $m=\lfloor p/12\rfloor$. Let $r_i$ denote the exterior Laurent coefficient of $R$ beyond the entire first set of $M$ roots of $B$. There is a unit $\lambda_p$, independent of $j$, with
$$
   r_{n+p(4h-2+j)}\in p\mathbf Z_p,\qquad
   \frac{r_{n+p(4h-2+j)}}p\equiv
           \lambda_p[v^j]\frac{W}{J^2}\pmod p,\qquad 0\le j<p.
 \tag{1}
$$
Consequently this complete range of exterior coefficients is represented by the one cusp and the $m$ supersingular roots with their first derivatives. In particular the index $j=2$ gives a unit after division by $p$. Its heat index is $(1+4p)(p+1)$ and thus is a multiple of the original native order. Formula (1) concerns the exterior coefficient of $R$ at this index. The actual heat coefficient at order $a(p+1)$ uses $GU^{a(p+1)}$, where $G=f_2W/B$, $U=A/B$.

## The two initial digit sequences

The coefficient reduction on the exterior annulus in the cited source gives, for $s=4h-2+j$,
$$
  r_{n+ps}/p\equiv
    [v^{p(2h+s)-2}]\frac{f_2W}{J(v)}
                 \frac{a(v^p)}{d(v^p)^2}\pmod p .
 \tag{2}
$$
Here $a(0)d(0)\ne0$. To justify the enlarged range using the same norm argument, take the Gauss valuation $v_p(v)=1/(32M)$ and truncate $pA,pB$ after $32M$. Their first terms surviving reduction are respectively at $h,M$. Each truncation and reduction changes the series by a term of Gauss valuation at least $3/4$: the next possible second loss lies beyond $(p^3-1)/3$ and the entire loss thereafter is logarithmic. Division by $(pB)^2$ in $(pA)/(pB)^2$ costs at most $3/32$ in the error, including perturbation of the denominator. Now $n+ps<8M$ throughout the displayed range, so the coefficient error after division by $p$ is zero in the residue field. There are no additional period zeros before this enlarged circle. The block recurrence of the cited source gives $pA=v^h J(v)a(v^p)$ and $pB=v^M J(v)d(v^p)$ after coefficient reduction through all degrees used in (2), with at least one further complete length-$p$ block within the truncation. The same calculation gives (2) also for $0\le s<4h-2$.

For $0\le j<p$ there are explicit identities
$$
             a_j/a_0=B_j,\qquad d_j/d_0=B_j
                      \quad\bmod p .
 \tag{3}
$$
In fact $a_j/a_0$ and $d_j/d_0$ are the reductions of $A_{h+pj}/A_h$ and $B_{M+pj}/B_M$. In the first series start a length-$p$ block after index $h$. Each of the two upper and two lower rising products has one factor divisible by $p$ per block. The product of the other $p-1$ factors is $-1\bmod p$ in each case since their residues exhaust $\mathbf F_p^\times$. The parameters of the remaining divided factors are $5/12,11/12$ in some order, and $4/3,1$: both upper first hits are still ahead at index $h$, and the $2/3$ first hit was at $h-1$. The exact quotient of nonunit factors is therefore $B_j$ after $j$ blocks, multiplied by a unit congruent to one. These factors can be separated even when $B_j=0\bmod p$.

For the second series $M=ph$, and in the block beginning at $M$ the corresponding divided parameters are
$$
              h+1/12,\quad h+7/12;\qquad h+2/3,\quad h+1 .
$$
Modulo $p$ these are $5/12,11/12;1,4/3$. Up to the first vanishing numerator this gives $B_j$ directly by successive ratios. In the remainder of the block of $j<p$, the only possible lower denominator is encountered at index $(2p-1)/3$ in $j$. Its exact value before division is $h+1+((2p-1)/3)-1=p$, of valuation one. Both upper factors have already had a hit by then. Hence the terms from the first upper hit through $p-1$ all vanish modulo $p$, just as those of $B$. This proves (3), including the part after that denominator. It also proves $B\equiv J\bmod(p,v^p)$.

## Extraction by the complete original Cartier identity

By the original binary Cartier formula (3) in the cited source,
$$
 \big([v^{lp-2}](f_2 W/J)\big)^{1/p}
       = \epsilon_p [v^{l-2p}] f_2^p W/J\qquad(l\ge1).
$$
The left side denotes the inverse Frobenius on the residue field. The right side is zero for $l<2p$. For $l=2p+j$ with $0\le j<p$, the right side equals $\epsilon_p[v^j]W/J$. The coefficients of the normalized $J,W$ are in $\mathbf F_p$, so restoring Frobenius only changes the common unit. In (2), $2h+s=2p+j$. Thus the reduced convolution, as $j$ runs from zero through $p-1$, is the corresponding part of a common unit times
$$
               \frac WJ\,\frac{a(v)}{d(v)^2}
        \equiv\frac{a_0}{d_0^2}\frac{W}{J^2}\pmod{(p,v^p)} .
$$
This proves (1); (2) gives a zero column at every $0\le s<4h-2$.

The polynomial $J$ has simple nonzero roots and $J(1)\ne0$ by the [Jacobi differential calculation](../notes/2026-12-09-a-jacobi-polynomial-and-fixed-cauchy-moments-for-both-periods-of-the-joint-hermite-test-through-two-digits.md). Partial fractions express the right side of (1), after removal of its common unit, as a constant plus $\sum_{\alpha:J(\alpha)=0}(d_\alpha+e_\alpha j)\alpha^{-j}$. Each $e_\alpha\ne0$, and the cusp constant is nonzero. Hence the infinite rational sequence extending this length-$p$ row has minimal recurrence denominator $(1-v)J(v)^2$ and Hankel rank exactly $2m+1$. This uses the actual double poles; retaining only evaluations at the roots would miss their linear factors in $j$.

Among the indices in (1), the first multiple of $p+1$ in heat degree $3(n+p(4h-2+j))+6$ has $j=2$. Here the complete coefficient is the reduction of the fixed rational
$$
         [v^2]W/B^2=1-2B_1+3B_1^2-2B_2>0 .
$$
Indeed $B_1=55/192$, $B_2/B_1=1173/2016<3/5$, and $1-(16/5)B_1>0$. The next multiples in the range have $j=h+2,2h+2$. These retain their full marked exterior values from (1). At the center, comparison of an exterior coefficient with its Taylor coefficient still includes the sum of residues at all $M$ first zeros. In particular the nonzero exterior return at $j=2$ alone does not settle the native endpoint or give a bad-prime rank inequality for the Hankel matrix of its primitive.


## 补证：The actual degree-p trace and the native parent-lattice pairing

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-degree-p-trace-at-each-parent-of-the-original-period-zeros-and-its-integral-native-moment-pairing.md)。以下保留全部证明正文。

# The degree-p trace at each parent of the original period zeros and its integral native moment pairing

Let $p$ be a sufficiently large inert prime for $K=\mathbf Q(\sqrt{-3})$, and put $r=p+1$, $h=r/3$ and $M=ph$. Use $E_t:y^2=x^3+tx+1$, $\omega=dx/(2y)$, $v=-4t^3/27$, the periods $A,K_0=tB$ with $A(0)=B(0)=1$, and $Z=K_0/A$. Write $Y=A F_2$ for the actual weight-one joint Hermite germ of the degree-90 section of $E_{225}$. Both uses of the symbol $K$ are separated here by the subscript on the period. For $6\mid a$, $a\ge6$, write $y_a=[Z^a]Y$ in the branch based at the canonical center. We identify the field tower on the first period zeros and compute the trace in its wild degree-$p$ step at every physical heat order. In particular the matrix (6) below has size $h$ with no change of the old character.

## The two levels of the axis fibers

On a fixed prime-to-$p$ full marking, the supersingular deformation disk of $E_0$ is the deformation disk of its connected height-two $p$-divisible group. The crystalline period map sends its Hodge line, in the horizontal basis transported from the center, to $[A:K_0]$ up to a fixed diagonal change of basis. Indeed the coefficient of the flat conjugate differential in the de Rham expansion of $\omega_t$ is a fixed nonzero multiple of $K_0$, and the coefficient of $\omega_0$ is $A$. These assertions follow from the two horizontal period equations and initial conditions in [the joint Hermite calculation, (5) and its following differential comparison](../notes/2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md). The horizontal CM basis identifies with the crystalline basis reducing to the two CM eigenspaces; equivalently use the comparison of the elliptic universal vector extension with the height-two deformation in [the Gross–Hopkins calculation](../notes/2026-12-09-two-characteristic-zero-horizontal-coefficients-for-the-first-quadratic-robert-residue.md). Both period maps are sections of the same de Rham isocrystal with Gauss–Manin connection and the specified initial basis. Their convergent power series on the disk are identified by uniqueness of the horizontal comparison. The $t$-coordinate is a versal integral deformation parameter, since the Kodaira–Spencer multiplier at zero is a unit outside the fixed exceptions.

For a cyclic subgroup $C\subset E_0[p^2]$ of order $p^2$, put $D=pC$. The level-two deformation has target $E_0/C$, and its special-fiber quotient is relative $p^2$-Frobenius, namely $[-p]$ after identifying the target on the given model. The first-level target $E_0/D$ has relative $p$-Frobenius, interchanging the CM eigenspaces. By the isogeny characterization of the crystalline period map, all the level-two targets have $K_0=0$ in the indicated framing, and the level-one targets have $A=0$. Concretely a lift of a quasi-isogeny whose map of the framed special isocrystal is scalar preserves the projective Hodge coordinate, and relative $p$-Frobenius exchanges the two coordinates at this CM center. For the precise fiber statement and the elementary divisor parity see [Yu, Sections 4, 6 and 11, pp. 296–297, 301–302 and 312–313](https://www.numdam.org/article/CM_1995__96_3_293_0.pdf). In the unramified quadratic case the deformation modulus of a cyclic level $s$ quotient has valuation $1/(p^{s-1}(p+1))$ (Gross, Proposition 5.3, or Yu's Theorem 2'). The same holds in $t$ since this is an integral parameter through the same center. Thus the $p(p+1)$ cyclic level-two points and the $p+1$ cyclic level-one points, with the framing, are exactly the first zeros in the $t$ disk on their respective axes. The counts and their simplicity agree with [the two first period edges](../notes/2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md).

In the coarse coordinate $v$, the three rotations of $t$ are combined. Equivalently $j(E_t)=1728v/(v-1)$ and the quotient of the cyclic subgroups is by $\mu_6/\{\pm1\}$. This group acts freely at either level since $p$ is inert. Distinct orbits give distinct coarse targets. For example, in the complex CM lattice description the target lattices $L_C$ between $\mathcal O_K$ and $p^{-s}\mathcal O_K$ for a cyclic group of order $p^s$ satisfy $\mathcal O_K L_C=p^{-s}\mathcal O_K$. Two homothetic target lattices of this kind must differ by a unit of $\mathcal O_K$. The map $C\mapsto pC$ descends to these orbits over $\mathbf Q$, and each coarse parent has $p$ children. In particular, writing $b=v(E_0/C)$, $b_1=v(E_0/D)$, one has
$$
 L_1=\mathbf Q_p(b_1)\subset L_2=\mathbf Q_p(b),\qquad
 [L_1:\mathbf Q_p]=h,\qquad [L_2:L_1]=p.                   \tag{1}
$$
The field inclusion follows directly by equivariance: a Galois element fixing the coarse child fixes its unique parent. The valuations $1/h,1/M$ and the conjugate counts prove the local degrees and total ramification; both displayed elements are uniformizers. One may recover the same parent algebraically as the unique ascending neighbor of the child among the degree-$p$ isogenous curves of the center, using their coarse $j$-coordinates.

## The original marked trace on a whole isogeny branch

Continue each cyclic subgroup and quotient in a sufficiently small characteristic-zero analytic neighborhood of the source center. Prime-to-$p$ level structures extend uniquely from the marked special fiber. Write $t_C(t)$ for the deformed target in the level-two framing, and $\lambda_C(t)$ for the differential multiplier of the quotient $\phi_C$. The relative comparison of the two horizontal bases is scalar $-p$: the induced isocrystal map at the common framed special fiber is $[-p]$, and the comparison commutes with the connection. Thus as actual local analytic germs,
$$
 Z(t_C(t))=Z(t),\qquad
 A(t_C(t))=-\lambda_C(t)A(t)/p.                              \tag{2}
$$
One can first verify the horizontal comparison at $t=0$ by crystalline functoriality for the lift of relative $p^2$-Frobenius and then use horizontality on the characteristic-zero branch. Evaluation of the Hodge vector, not just its projective line, fixes the second scalar. The Wronskian gives $dZ/dt=W/A^2$, $W=(1-v)^{-1}$, so $Z$ is a local parameter at every indicated point. Let $Y_C(Z)$ denote the $Y$ germ there, using this local parameter. Its coefficients need not equal the Taylor coefficients at the center.

The required finite trace can be proved directly from the actual marked functions. In each of the six terms of [the oriented joint section, (2)–(5)](../notes/2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md), the original weight-one coefficient is the sum of $J=(d\log\Psi_{91})/\omega$ at the transported 648 prime-to-$p$ points in $\mathcal A$. The function $\Psi_{91}$ has divisor $[91]^*[O]-91^2[O]$. Pushing that divisor forward along any of the good cyclic quotients gives the same division divisor on the target. The scalar ambiguity in the norm disappears from the relative logarithmic differential. Thus for a subgroup $D$ of order $p$ the value at the image of $P\in\mathcal A$, multiplied by the differential multiplier of the quotient, is $\sum_{U\in D}J(P+U)$. The same norm for the full multiplication map gives $\sum_{U\in E[p]}J(P+U)=pJ([p]P)$. Summing over all lines counts each nonzero point of $E[p]$ once and counts zero $p+1$ times. The degree-$p$ trace, including all lines, is therefore zero. Indeed $[p]\mathcal A=-\mathcal A$ at a good inert prime, by the original finite character on rational integers (the arithmetic Hecke character on $(p)$ is $-p$), and $J$ is odd. These are permutation relations on the actual transported labels, so the identity holds on the deforming curve, including after taking any first quotient.

Now fix the line $D$ and apply this zero trace to $E/D$ with its image marking. One of its $p+1$ lines gives the dual back edge, and the other $p$ are the quotients $C/D$. The back edge has composite multiplier $p$ and sends $\mathcal A$ to $[p]\mathcal A=-\mathcal A$; hence it contributes $-p$ times the starting weight-one function. The other $p$ terms contribute $+p$ times that function. The same identity holds for $F_2$: the rotations, the cyclic three-isogeny, and the fixed rescaling of differentials in its six terms commute with each good isogeny. In the three-isogeny square this follows by quotienting by the two coprime kernels in either order; the composite differential multipliers agree and the old $270$-lifts give the same target $90$-labels. For the level-two targets the native center marking is the quotient marking transported by $[-p]^{-1}$; this permutes $\mathcal A$ since $[-p]\mathcal A=\mathcal A$. It also preserves the order-three kernel and the specified image labels in the six-term construction. Consequently
$$
 \sum_{C:\,pC=D}\lambda_C(t)F_2(t_C(t))=p F_2(t),
 \qquad
 \sum_{C:\,pC=D}Y_C(Z)=-Y(Z).                                \tag{3}
$$
The second equality uses (2) and is an identity of whole germs at $Z=0$, including derivatives of the multipliers.

Let $s_a(b)$ be the residue of $Y\,dZ/Z^{a+1}$ at the indicated child, for $6\mid a$. It belongs to $L_2$: the coefficients of $A,B,f_2$ are rational and the three choices of $t_C$ have the same residue since $Z(\zeta t)=\zeta Z(t)$ and $Y(\zeta t)=Y(t)$ for $\zeta^3=1$. The $p$ children of a fixed line give exactly the relative embeddings after the coarse quotient; no two children of that line become identified since the rotations move the line itself. Taking coefficients in (3) proves
$$
                   \operatorname{Tr}_{L_2/L_1}s_a=-y_a .
 \tag{4}
$$
On summing over all $p+1$ framed lines and adjoining the residue at the center, the exterior residue in the $t$-disk is $-p\,y_a$. Equivalently, for $i=a/3-2$, the exterior Laurent coefficient at $i$ of $G U^a$, $G=f_2W/B,\ U=A/B$, is $-p$ times its center Taylor coefficient there. Indeed the change of residue from $Z$ to $t$ gives the common factor $x^i$ ($x=-4/27$) at both circles. The degree-three quotient counts each nonzero coarse root three times in $t$; the center is also ramified of degree three under $t\mapsto v$, giving the same coefficient ratio. This calculation uses the full heat weight $Z^{-a-1}$. An arbitrary polynomial in the child coordinate cannot be pulled outside the relative trace in (4).

## The integral pairing and the first correction to the Frobenius coordinate

Let $D_1$ be the monic minimal polynomial of $b_1$. At $a=r$ the joint formula gives the exact relation
$$
 \frac{y_r}{p}=C_*^{-1}(-540)^{-r}\,\frac{r!}{p}\,N_p(1)^2,
 \qquad C_*=35^2\,6!(-540)^{-6}.
 \tag{5}
$$
In this normalization $N_p(1)=[z^r]S$ for the true spherical degree-90 section. The endpoint series gives $N_p(1)\equiv N_p(0)\bmod p$, so the scalar in (5) is a unit times a square, and $N_p(0)=0$ implies $y_r/p\in p^2\mathbf Z_p$. This uses a congruence between the two specializations and claims no equality of them in characteristic zero.

In the power basis $1,b_1,\ldots,b_1^{h-1}$ form the $h$ by $h$ matrix
$$
 \mathcal M_{ij}=\operatorname{Tr}_{L_2/\mathbf Q_p}
       \left(\frac{b_1^{i+j}s_r(b)}{pD_1'(b_1)}\right)
 =-\frac{y_r}{p}\operatorname{Tr}_{L_1/\mathbf Q_p}
       \left(\frac{b_1^{i+j}}{D_1'(b_1)}\right),
       \qquad 0\le i,j<h .                                     \tag{6}
$$
The second trace extracts the $b_1^{h-1}$ coefficient of the remainder modulo $D_1$ by Lagrange interpolation. Since $D_1$ is Eisenstein, its matrix is the reverse identity modulo $p$. It is a unimodular integral trace pairing; the normalization pays exactly the tame different $v_{L_1}(D_1')=h-1$. Therefore (6) has residual rank $h$ when $N_p(0)$ is a unit, and rank zero when $N_p(0)$ reduces to zero. In the latter case the integral matrix is divisible by $p^2$. This pairing is obtained on actual marked isogenies before applying the trace to $\mathbf Q_p$.

The parent coordinate in the child field has a precise first departure from Frobenius. Let $P_p(V)\in\mathbf Z_p[V]$ of degree $<M$ be its unique power-basis representative, $P_p(b)=b_1$. Such a representative is integral because $b$ is a uniformizer in the totally ramified field. With $D_2$ the monic polynomial of $b$, [the actual period-zero different, (2)](../notes/2026-12-09-the-complete-trace-at-the-first-wild-period-zeros-reads-the-physical-inert-coefficient.md) gives $v_{L_2}(D_2')=2M-h-1$. Transitivity gives
$$
 d_{L_2/L_1}=2M-h-1-p(h-1)=M+2h-2 .
$$
The exact sequence of integral Kähler differentials identifies the relative different exponent with $\min(v_{L_2}(P_p'(b)),v_{L_2}(D_2'(b)))$: in $\Omega_{\mathcal O_{L_2}/\mathbf Z_p}$ the generator $db$ has relation $D_2'(b)\,db=0$, and one further kills $db_1=P_p'(b)\,db$. Since the relative exponent is strictly smaller than the absolute one, $v_{L_2}(P_p'(b))=M+2h-2$. Distinct monomials of degree $<M$ have distinct valuations modulo $M$ after multiplication by nonzero $\mathbf Z_p$ coefficients. It follows that
$$
 P_p(V)=F_p(V^p)+p V^{2h-1}E_p(V)\pmod {p^2},\qquad
 F'_p(0),E_p(0)\in\mathbf Z_p^\times .                          \tag{7}
$$
To see this, include all powers divisible by $p$ in $F_p(V^p)$. Reduction of $P'_p$ modulo $p$ vanishes, so all other coefficients are divisible by $p$. The terms of $P'_p$ from positive powers divisible by $p$ have valuation at least $M+p-1$. Since $2h-1<p$, the first non-Frobenius coefficient of valuation one is at degree $2h-1$; all lower ones are divisible by $p^2$. Finally $v_{L_2}(b_1)=p$ forces the coefficient at $V^p$ to be a unit. In particular the image of $\mathcal O_{L_1}/p$ in $\mathbf F_p[V]/V^M$ is precisely $\mathbf F_p[V^p]$ in this quotient. Formula (7) gives the cost of keeping the next digit. The rank in (6) is on the varying parent lattice; replacing its weights with fixed-index Taylor moments of $\mathfrak P$ would require a further comparison. It does not follow from the equality of the two residual subalgebras alone.


## 补证：The actual Frobenius correction and the fixed complete primitive moments

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-first-correction-to-the-parent-isogeny-and-the-fixed-moments-of-the-complete-marked-primitive.md)。以下保留全部证明正文。

# The first correction to the parent isogeny and the fixed moments of the complete marked primitive

Fix a sufficiently large inert prime $p$ and write $h=(p+1)/3$, $M=ph$, $n=h-2$. Use $v=-4t^3/27$ on $E_t:y^2=x^3+tx+1$. For a cyclic subgroup $C$ of $E_0[p^2]$ of order $p^2$, write $b=v(E_0/C)$ and $b_1=v(E_0/pC)$. The period-zero identification gives $L_1=\mathbf Q_p(b_1)\subset L_2=\mathbf Q_p(b)$, with degrees $h,M$ over $\mathbf Q_p$. The two elements are uniformizers. The child and parent are related by an actual cyclic $p$-isogeny. They are zeros of the first two period factors $B,A$ respectively. We use the fixed periods $A(0)=B(0)=1$ and the fixed functions
$$
 W=(1-v)^{-1},\quad U=A/B,\quad H=W/B^2=(1-3\theta)U,\quad
 C_0=H/U,\qquad \theta=v\,d/dv .
$$
Let $c$ denote the residual unit $p[v^h]A\bmod p$. The identity for $H$ gives $H_h=-c\bmod p$ since $1-3h=-p$ and $pU_h\equiv c\bmod p$. Here and below subscripts on fixed functions denote Taylor coefficients. The original marked source has $F_2=t^6f_2(v)$ with all six terms and the full conductor-90 orbit. Put $R=f_2WA/B^2$, $T=(3\theta+5)^{-1}R$, $\mathfrak P=C_0T$. The prior identification gives $\mathfrak P_n=\tau_p N_p(0)^2\bmod p$ with its specified unit $\tau_p$. The construction and both normalizations are in [the exact period-zero tower](../notes/2026-12-09-the-degree-p-trace-at-each-parent-of-the-original-period-zeros-and-its-integral-native-moment-pairing.md) and [the single coefficient of the complete marked primitive](../notes/2026-12-09-a-single-integral-weight-coefficient-of-the-original-six-term-primitive-for-the-complete-inert-theta-angle.md).

We compute the first correction to $b^p$ in $b_1$ and use it to express an entire reverse Hankel matrix of $\mathfrak P$ by the same degree-$p$ trace on each parent. Its original entry has Taylor index $(p-5)/3$.

## The parent coordinate from the integral isogeny correspondence

Let $P(V)\in\mathbf Z_p[V]$ of degree $<M$ satisfy $P(b)=b_1$. The prior calculation of the two differents shows that its reduction belongs to $\mathbf F_p[V^p]$ and starts in degree $p$. Write $d=1728$, $j(V)=-dV/(1-V)$, and form the symmetric polynomial
$$
 \Psi(V,Y)=d^{-(p+1)}(1-V)^{p+1}(1-Y)^{p+1}
               \Phi_p(j(V),j(Y)).
$$
Its coefficients lie in $\mathbf Z_p$. Kronecker's congruence gives
$$
                \Psi(V,Y)\equiv(Y-V^p)(Y^p-V)\pmod p .
 \tag{1}
$$
One can see the two factors by reducing the $p+1$ Tate parameters $q^p,\zeta_p^i q^{1/p}$ in the product defining the modular polynomial. The resulting two factors in the $j$-coordinates are $(X^p-Y)(X-Y^p)$. Substitution gives (1), using $d^{p-1}=1\bmod p$. See [Kaneko and Zagier, p. 124](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/17Atkin.pdf#page=28).

The equations $\Psi(b,b_1)=0$ and $P(V)^p=0$ in $\mathbf F_p[V]/V^M$ give $V(P(V)-V^p)=0$ there. The only possible error is supported in degree $M-1$, which is prime to $p$ and absent from $P\bmod p$. Thus $P(V)=V^p+pL(V)$ with $L\in\mathbf Z_p[V]$, $\deg L<M$. Substituting in $\Psi$ once more and dividing by $p$ gives
$$
                 V L(V)=\Psi(V,V^p)/p\pmod{p,V^M}.
 \tag{2}
$$
The numerator on the right is divisible coefficientwise by $p$ over $\mathbf Z_p$, by (1). Indeed the partial derivative in $Y$ on the indicated graph reduces to $V^{p^2}-V=-V$ in this quotient. In particular (2) determines all coefficients of $L\bmod p$ through degree $M-2$.

Let $D_1(V)=V^h+p e(V)$ be the monic polynomial of $b_1$, with $\deg e<h$. We have the exact identity $\Psi(V,0)=c_0D_1(V)^3$, $c_0\in\mathbf Z_p^\times$, $c_0\equiv1\bmod p$. In fact the $p+1$ lines on the central curve give the $h$ distinct parents, each with multiplicity three by the rotations; the leading coefficient and the assertion about $c_0$ follow from (1). Symmetry now gives $\partial_Y\Psi(0,0)\in p^3\mathbf Z_p$. Through degree $p$ the difference $\Psi(V,V^p)-\Psi(V,0)$ has just the possible term $V^p\partial_Y\Psi(0,0)$. Also $3h=p+1$. Hence (2) yields
$$
           L(V)=3V^{2h-1}e(V)\pmod{p,V^p}.
 \tag{3}
$$

It remains to determine $e$ in this whole window. On a closed disk with $v_p(v)\ge1/(8h)$ the quotient $A_*(v)=pA(v)/D_1(v)$ is analytic. The only roots removed are the entire first set of roots of $A$. The Newton edge of $pA$ on the outside circle is the $h$-term with unit coefficient; the Gauss valuation of $D_1$ there is also $1/8$. Thus the Gauss valuation of $A_*$ is zero. Its coefficients through degree $2h$ are integral, since their valuations are integers and are at least $-2h/(8h)$. At degrees $h+j$, $0\le j<h$, the equation $D_1A_*=pA$ then gives $(A_*)_j=c B_j\bmod p$. Indeed in the recurrence for $A_{h+j}/A_h$ the two numerator parameters become $5/12,11/12$ modulo $p$ and the denominator parameters become $1,4/3$. All the latter factors are units through this window. At degrees $j<h$ the very same factorization gives $A_j=(eA_*)_j$ exactly. We obtain
$$
 \boxed{\displaystyle
     \frac{P(V)-V^p}{p}=\frac3c\,V^{2h-1}U(V)\pmod{p,V^p}.}
 \tag{4}
$$
All the needed $U$-coefficients have index $<h$. The precision of (4) includes the coefficients of $V^{2h},\ldots,V^{p-1}$ in the actual wild correction.

## Normalized relative traces of low powers

Decompose $L(V)=\sum_{s=0}^{p-1}V^sL_s(V^p)$. Since $b^p\equiv b_1\bmod p$, the monic minimal polynomial of $b$ over $L_1$ is congruent modulo $p^2$ to
$$
            X^p-b_1+p\sum_{s=0}^{p-1}X^s L_s(b_1).
$$
This congruence holds coefficientwise. Evaluating this monic approximate polynomial at $b$ gives a multiple of $p^2$, and $1,b,\ldots,b^{p-1}$ is an integral basis over $\mathcal O_{L_1}$. The latter follows from $\mathbf Z_p[b]=\mathcal O_{L_2}$ and monic division over $\mathcal O_{L_1}$. Newton's identities, applied successively for $1\le j<p$, therefore give
$$
   \operatorname{Tr}_{2/1}(b^j)/p=-j L_{p-j}(b_1)\pmod {p\mathcal O_{L_1}}.
 \tag{5}
$$
In these identities the intermediate products of a nonleading coefficient and a smaller positive trace are divisible by $p^2$.

For $Q\in\mathbf Z_p[V]$ with $\deg Q<p$ put $\Lambda_p(Q)=\operatorname{Tr}_{2/1}Q(b)/p\bmod b_1$. Formula (5) proves the required integrality before reduction. By (4) it gives
$$
 \Lambda_p(Q)=Q(0)-\frac3c\sum_{j=1}^{h} j Q_j U_{h-j}
              =-\frac1c [v^h]Q(v)H(v).
 \tag{6}
$$
For $j>0$ and $k=h-j\ge0$ we have $3j U_k=H_k+pU_k$ and $U_k$ is integral. The contribution with $j=0$ uses $H_h=-c\bmod p$ separately. In particular the nonintegral $U_h$ is never reduced. Formula (6) also applies to the previous exterior trace's weight after subtracting its constant $1/p$. For $D_p(V)=\sum_{j=0}^n(C_0)_j V^j/(p-3j)$ it gives
$$
          \Lambda_p(D_p-1/p)=c^{-1}\sum_{j=1}^n (C_0)_j U_{h-j}.
$$
The full weighted residue of $R$ involves a further factor depending on the child.

## A fixed moment for the original endpoint

Use the one fixed rational-coefficient germ
$$
       Q_\infty(v)=v^2\,\mathfrak P(v)/H(v)=v^2\,T(v)/U(v)
$$
and let $Q_p$ be its truncation through degree $h$. Its coefficients are integral: $U$ is an integral unit through $n$, and $T$ is integral through $n$, including $T_n=R_n/p$. For $0\le i,j\le n$ we have $\deg V^{i+j}Q_p\le3h-4=p-3$. Applying (6) gives the simultaneous formula
$$
 \boxed{\displaystyle
   \frac1p\,\operatorname{Tr}_{2/1}\!\bigl(b^{i+j}Q_p(b)\bigr)
       \equiv -c^{-1}\mathfrak P_{n-i-j}\pmod {b_1},\qquad
        0\le i,j\le n.}
 \tag{7}
$$
Negative subscripts are read as zero. In particular the $(0,0)$ entry is $-\tau_p N_p(0)^2/c$. The actual full marked source thus gives an integral child weight of degree $h$ reading the native endpoint at index $n=O(p)$. All the shifts use that same weight on the same $p$ children. The reverse diagonal of (7) is the nonzero constant $-c^{-1}\mathfrak P_0=-c^{-1}f_2(0)/5$. Consequently this reverse Hankel matrix retains full residual rank even when the corner vanishes. A rank constraint on fixed near-principal minors would need additional identities involving the higher parent digits or further coefficients of the marked source.


## 补证：Exact Smith factors of the full relative trace and the original primitive weight

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-exact-smith-factors-of-the-normalized-wild-trace-and-the-complete-primitive-weight.md)。以下保留全部证明正文。

# The exact Smith factors of the normalized wild trace and the complete primitive weight

Use the actual period-zero tower of [the degree-p parent trace](../notes/2026-12-09-the-degree-p-trace-at-each-parent-of-the-original-period-zeros-and-its-integral-native-moment-pairing.md). Thus
\[
 p=3h-1,\quad M=ph,\quad
 L_1=\mathbf Q_p(b_1)\subset L_2=\mathbf Q_p(b),\qquad
 [L_1:\mathbf Q_p]=h,\quad[L_2:L_1]=p,
\]
and \(b_1,b\) are uniformizers. Both residue fields are \(\mathbf F_p\). Put \(O_i=\mathcal O_{L_i}\), and normalize \(v_1(b_1)=v_2(b)=1\). Then \(v_1(p)=h\), \(v_2(p)=M\). The relative different exponent already computed on this actual tower is
\[
                 d_{2/1}=M+2h-2.
\]
All statements omit the fixed finite exceptions of the cited construction.

The normalized trace has a particularly simple full integral structure. On the basis \(1,b,\ldots,b^{p-1}\) of \(O_2/O_1\), let
\[
 G_{ij}=\frac1p\operatorname{Tr}_{L_2/L_1}(b^{i+j})
                      \qquad(0\le i,j<p).
\]
Then \(G\) is an integral matrix over the discrete valuation ring \(O_1\), with Smith factors
\[
             \underbrace{1,\ldots,1}_{h+1},
             \quad
             \underbrace{b_1,\ldots,b_1}_{2h-2},                 \tag{1}
\]
where each displayed factor is understood up to a unit.

There is an equally exact statement with the complete original marked primitive. Keep
\[
 H=\frac{1}{(1-v)B^2},\quad U=A/B,\quad
 T=(3v\partial_v+5)^{-1}\!\left(\frac{f_2A}{(1-v)B^2}\right),
 \qquad \mathfrak P=HT/U .
\]
Set \(n=h-2\) and
\[
           Q_p(v)=v^2[T/U]_{\le n}.
\]
For the same full basis put
\[
 G^Q_{ij}=\frac1p\operatorname{Tr}_{L_2/L_1}
                        (b^{i+j}Q_p(b)).
\]
Its exact Smith factors are
\[
             \underbrace{1,\ldots,1}_{h-1},
             \quad
             \underbrace{b_1,\ldots,b_1}_{2h}.                   \tag{2}
\]
In particular the one entry reading the native endpoint can vanish without adding any elementary divisor to this complete integral trace lattice. These formulas give the cost of this particular trace operation, rather than a bound on a different Hankel determinant.

## The normalized trace on the whole residue algebra

Write \(c=pA_h\bmod p=-H_h\bmod p\), a unit. The actual modular-polynomial calculation in [the first correction and its fixed moments](../notes/2026-12-09-the-first-correction-to-the-parent-isogeny-and-the-fixed-moments-of-the-complete-marked-primitive.md) gives
\[
 b_1=b^p+pL(b),\qquad
 L(V)=\sum_{s=0}^{p-1}V^sL_s(V^p),
\]
with coefficients integral and with the equality interpreted in the integral power basis of \(L_2/\mathbf Q_p\). The monic relative polynomial of \(b\) is, coefficient by coefficient, congruent modulo \(p^2O_1\) to
\[
       X^p-b_1+p\sum_{s=0}^{p-1}X^sL_s(b_1).
\]
Newton's identities already give
\[
 \frac1p\operatorname{Tr}_{2/1}(b^s)
       \equiv-sL_{p-s}(b_1)\pmod {pO_1}\qquad(1\le s<p).       \tag{3}
\]
Together with \(\operatorname{Tr}(1)=p\), this proves \(\operatorname{Tr}(O_2)\subset pO_1\), because the displayed powers are an integral basis over \(O_1\). Thus
\[
                  \lambda=\frac1p\operatorname{Tr}_{2/1}
                          :O_2\longrightarrow O_1
\]
is integral on the whole lattice. It is \(O_1\)-linear and sends \(pO_2\) into \(pO_1\).

For every \(a\ge0\), \(0\le s<p\), the exact relation \(b^p-b_1\in pO_2\) now implies
\[
         \lambda(b^{ap+s})
                \equiv b_1^a\lambda(b^s)\pmod {pO_1}.          \tag{4}
\]
There is no division of a congruence by \(p\) without a trace estimate here: the error in the argument is in \(pO_2\), and \(\lambda\) sends that error into \(pO_1\) by its just-proved integrality.

Consequently the reduction of \(\lambda\) is a linear functional over
\[
 \bar O_1=\mathbf F_p[b_1]/(b_1^h)
 \quad\hbox{on}\quad
 \bar O_2=\mathbf F_p[b]/(b^M),\qquad b_1=b^p.
\]
Its full column over \(\bar O_1\) is (3) and its value at 1 is 1. On reducing further modulo \(b_1\), the fixed-moment calculation gives
\[
 \lambda(b^s)\equiv
 \begin{cases}
       -c^{-1}H_{h-s},&0\le s\le h,\\
       0,&h<s<p .
 \end{cases}                                                   \tag{5}
\]
The case \(s=0\) uses \(H_h=-c\); the last nonzero value is
\(\lambda(b^h)=-c^{-1}\). Formula (4) makes all moments with exponent at least \(p\) zero modulo \(b_1\). Thus, for an arbitrary polynomial representative in \(O_2\), not merely a polynomial of degree less than \(p\),
\[
        \lambda(F(b))\equiv
                 -c^{-1}[v^h]F(v)H(v)\pmod {b_1}.             \tag{6}
\]
Only its coefficients through degree \(h\) occur on the right. This is compatible with replacing \(F\) by its remainder modulo the minimal polynomial, since modulo \(b_1\) the relation is \(b^p=0\).

## Discriminant and exact elementary divisors

By (5) and (4), \(G\bmod b_1\) is supported on entries \(i+j\le h\). Its leading block of size \(h+1\) is reverse triangular with reverse diagonal \(-c^{-1}\). All other rows and columns vanish. Its residual rank is therefore exactly \(h+1\), and the dimension of its radical is \(p-h-1=2h-2\).

The power basis is integral and hence its usual trace discriminant has \(b_1\)-valuation \(d_{2/1}\). For completeness, in a monogenic separable extension the different is generated by the derivative of the minimal polynomial. Its norm is, up to a sign, the discriminant of the power basis. The norm of the prime ideal of \(L_2\) is the prime ideal of \(L_1\), because their residue degree is one. This gives the asserted exponent without a further ramification multiplier. Dividing each of the \(p\) rows of the trace matrix by \(p\) yields
\[
                 v_1(\det G)=d_{2/1}-p\,v_1(p)=2h-2.
\]
There are exactly \(2h-2\) nonunit Smith factors, by the residual rank, and their valuation sum is \(2h-2\). Each consequently has valuation one. This proves (1).

The complete primitive truncation \(Q_p\) is integral, as proved in the fixed-moment source. It starts with \(v^2\mathfrak P_0\), where \(\mathfrak P_0=f_2(0)/5\) is a unit at the retained primes. Since all later coefficients are integral, their terms at \(b\) have strictly greater \(v_2\)-valuation. Hence
\[
                         v_2(Q_p(b))=2.                       \tag{7}
\]
In particular \(Q_p(b)\ne0\). Let \(M_Q\) be its integral multiplication matrix on \(O_2\) in the same basis. We have \(G^Q=GM_Q\); the entries follow from the associativity of multiplication inside the trace. Its determinant is the relative norm of \(Q_p(b)\). Because the residue degree is one, (7) gives \(v_1(\det M_Q)=2\). Thus
\[
                         v_1(\det G^Q)=2h.                    \tag{8}
\]

Apply (6) to \(F(v)=v^{i+j}Q_p(v)\) for all \(0\le i,j<p\). The truncation of \(Q_p\) agrees with the fixed germ \(v^2T/U\) through degree \(h\), so
\[
             G^Q_{ij}\equiv
                -c^{-1}\mathfrak P_{h-2-i-j}\pmod {b_1},       \tag{9}
\]
with negative indices zero. Its leading block of size \(h-1\) is reverse triangular, with reverse diagonal
\(-c^{-1}\mathfrak P_0\); all other rows and columns vanish. The exact residual rank is \(h-1\). There are \(p-(h-1)=2h\) nonunit Smith factors. Equation (8) makes each of their valuations exactly one, proving (2).

## The native corner and the separate physical trace

The corner of (9) is
\[
                 G^Q_{00}\equiv
                   -c^{-1}\mathfrak P_n
                   =-c^{-1}\tau_pN_p(0)^2\pmod {b_1}.
\]
This is the original marked coefficient, with all six old terms. Its vanishing affects this entry but neither reverse diagonal in the two Smith calculations. No assumption on \(N_p(0)\) was used in (1) or (2).

The physical heat residue \(s_{p+1}\) in the parent-trace source has the different exact relative trace
\(\operatorname{Tr}_{2/1}s_{p+1}=-y_{p+1}\). Its codifferent pairing on the parent lattice is a scalar multiple of a unimodular matrix, and the scalar is a unit times \(N_p(1)^2\). This is additional physical information. Multiplication by \(Q_p(b)\) has the exact norm in (7); it cannot be replaced with that physical residue in arbitrary weighted traces on the strength of their one common endpoint alone. Equations (1)–(9) establish the full integral cost of the fixed-primitive trace construction and leave the further physical comparison as the required step.
