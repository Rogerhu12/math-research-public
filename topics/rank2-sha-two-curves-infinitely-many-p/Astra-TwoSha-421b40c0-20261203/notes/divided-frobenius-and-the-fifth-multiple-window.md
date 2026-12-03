# Notes on divided Frobenius and the extent of the original inert jet

**已证明的有限窗口补充；主目标未完成。** 与 [R12](../results/R12-original-fourth-divisibility-as-an-integral-resonant-jet.md) 使用同一原单位，明确区分规范整分次同源与除Frobenius归一。

Use the original $F_d(Y)$ of the marked calculation, $R_d=F_d(Y)$ on $E_1$, $d\log F_d=2G_d\,dY$, and $Z=Y/W$, $B=\log W$, for each $d=137,219$ separately. In the R12 notation a different, divided Frobenius correction is natural on the lowest layer
$$
 h_0(Y)=\tfrac12\log F_d(Y).
$$
For an unramified good prime, $F_d(Y)^p/\sigma F_d(Y^p)$ belongs to $1+p\mathcal O[[Y]]$, as $F_d$ is an integral unit with constant one. Therefore
$$
 h_0(Y)-p^{-1}\sigma h_0(Y^p)
 =\frac1{2p}\log\!\left(\frac{F_d(Y)^p}{\sigma F_d(Y^p)}\right)
 \in\mathcal O[[Y]] .
$$
This cancels the raw third- and fifth-multiple obstructions for the lowest layer when that divided normalization is used. It differs from the integral graded isogeny fixed in R12. Work componentwise since $\sigma$ can change $i$ in the joint coefficient $1+i$.

The full triangular tower has a useful form in the actual elliptic logarithm coordinate. Multiplying its solution $\mathbf h$ by $\exp(-BN_4)$ gives $\mathbf L$, with
$$
 dL_0=G_d\,dY,\qquad dL_j=L_{j-1}\frac{dZ}{Z}\quad(1\le j\le3).
$$
This is verified by differentiation using $dB=dY/Y-dZ/Z$. For
$$
 U_d(Z)=R_d(\exp_{E_1}(Z/\bar\lambda)),\qquad
 a_n=[Z^{n-1}]\frac{d\log U_d(Z)}{dZ},
$$
one has $L_j=\tfrac12\sum_{n\ge1}a_n Z^n/n^{j+1}$. The primitive marked value formula gives $a_n=-4d^{n/2}c_n(d)$ at every odd $n>2$. In particular $a_3,a_5$ are fixed nonzero algebraic numbers. A global Dwork correction $L_3(Z)-p^{-4}\sigma L_3(Z^p)$ would require for all $t\ge1$ the congruence $a_{tp}-\sigma a_t\in p^{4(1+v_p(t))}\mathcal O$, as well as integrality at indices prime to $p$. The original test is only the tangent index $t=1$, with $a_1=0$.

For sufficiently large inert $p$, set $q=p^2$. In the strict Lubin–Tate frame of the prescribed differential,
$$
 z(w)=w+\lambda_qw^q+\lambda_{2q-1}w^{2q-1}+\cdots,\quad
 v_p(\lambda_q)=-1,\qquad v_p(\lambda_{2q-1})>0.
$$
These claims follow directly by substituting $-pw+w^q$ into the logarithm. The only possible positive exponents are $1$ modulo $q-1$. In this frame $Z=z(w)$. The unique lift with $z(H(w))=z(w)^p$ is the inverse formal logarithm applied to $z(w)^p$. Its first correction $p\lambda_q w^{p+q-1}$ is integral. In degree $p+2(q-1)$ its coefficient is $\binom p2\lambda_q^2+p\lambda_{2q-1}$, of exact valuation $-1$; the nonlinear correction of the inverse logarithm only starts in degree $pq$. This proves explicitly that the lift preserving $dZ/Z$ is integral only to finite order.

There is also an earlier, sharp loss of integrality on the genuine marked function. In strict $w$ it has series $1+r_3w^3+\cdots$, with $r_3$ a unit at all sufficiently large primes by the nonzero $a_3$ and $G_d(0)=0$. The inverse coordinate is $w(Z)=Z-\lambda_qZ^q+\cdots$. Thus $U_d(Z)$ is integral through degree $q+1$, and its coefficient of $Z^{q+2}$ is $r_{q+2}-3\lambda_qr_3$, of exact valuation $-1$. Likewise $L_0(Z)-p^{-1}\sigma L_0(Z^p)$ is integral through $q+1$ by the truncated version of the formal unit logarithm argument above. In degree $q+2$ its valuation is $-1$: the coefficient of $\log R_d(w)$ at $w^{q+2}$ is integral since $q+2$ is a unit and $d\log R_d$ integral, and the one nonintegral coordinate correction is $-3r_3\lambda_q$. The $\sigma$-term has no degree $q+2$.

Finally pass to the fixed fourth-root-of-unity component of $L_3$ with $n\equiv p\bmod4$. In degrees $n\le q+1$ the $a_n$ are integral by integrality of $U_d(Z)$ to that order. The bottom Dwork identity in $Z$ through $q+1$ implies $a_{5p}\equiv\sigma a_5\bmod p$; hence $a_{5p}$ is a unit for every sufficiently large inert $p$. The only index divisible by $p$ in that component for $1\le n<5p$ is $n=p$. It follows that the whole component of this characteristic-zero $L_3$ is integral through degree $5p-1$ if and only if the original $c_p(d)$ belongs to $p^4\mathbf Z_p$. If the original condition fails the first nonintegral degree is $p$; if it holds the first nonintegral degree is $5p$ and its coefficient has valuation exactly $-4$. The fixed split/inert-compatible ordinary-number criterion at $p$ is not tested by the nonzero later value $a_{5p}$. The extension to this finite window does not prove infinitely many primes satisfying the requested usual-Selmer conclusion.

The component indexed by n≡p modulo 4 in the last paragraph is the stated fourth-root-of-unity component. It is not identified with the entire weight-one tame branch modulo p²−1. Only its degree-p coefficient is used for the original c_p test.
