# A Bezout kernel and an explicit denominator budget for the fixed integer-weight quotient

Keep the actual periods and marked old factor of [the single original primitive](2026-12-09-a-single-integral-weight-coefficient-of-the-original-six-term-primitive-for-the-complete-inert-theta-angle.md):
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

The [real-jump argument](2026-12-09-the-real-jump-and-the-fixed-row-excess-for-the-original-inert-kernels-with-an-unscaled-hankel-bound.md) supplies a nonzero minor of (1) at every size with fixed row excess, and an upper bound \(-(\log4)m^2+o(m^2)\) for its complex logarithmic size. The quotient budget above is not yet small enough, and the complete native criterion is the intervening Euler primitive \(\mathfrak P\), not this quotient alone. Both a sharper prime-rank calculation and control of that actual primitive remain necessary.
