# The entire physical logarithmic moment on the first étale kernel

We retain \(K,E,Z,d,s_1,S,\widetilde P,H_1\), the split prime \(p=\pi V\), \(V=\bar\pi\), and the physical place \((\pi)\) from [the finite residue calculation](2026-12-08-the-physical-first-derivative-on-one-etale-kernel-and-the-two-old-residue-points.md). In particular the full additive theta measure is \(\mu\), \(H_1\) is its unit restriction in the coordinate \([1+p]-1\), \(b_Q\) is its level-one cell at the nonzero point \(Q=uX\in E[V]\), and \(\sum_{Q\ne O}b_Q=0\) exactly. As in the finite calculation the rational old function \(f(P)=\widetilde P(P)=P_1(Z+P)\) is integral and invertible at these points. The division function \(G(P)=g_V(P+Z)\) has
\[
                  G(Q)=-p\,a(Q+Z)\in\mathcal O^\times,\qquad
                  a(P)=\zeta(P)-\bar P/A_\Lambda ,                \tag{1}
\]
where the reduced zeta is evaluated with an elliptic logarithm. Indeed \(VQ=O,\ VZ=Z,\ a(Z)=0\). Its integrality and nonzero reduction follow also from \(G(Q)=h_Q-pg(Q,Z)\), where the nonzero additive character \(Q\mapsto\bar h_Q\) was proved in (6)–(7) of the finite calculation.

The formula below recovers the **characteristic-zero** original derivative from these same \(p-1\) étale points, at every precision, without any higher torsion as input. It contains a finite linear form in logarithms of algebraic numbers and an explicitly convergent remainder defined by a fixed differential operator.

## All centered moments on each original additive coset

Write \(D\) for the Néron derivative. Define fixed rational functions by
\[
 C_0=f,\quad C_1=Df,\qquad
 C_{j+1}=D C_j-jd\,x(P+Z)\,C_{j-1}\quad(j\ge1).
                                                               \tag{2}
\]
Put \(J_j(Q)=C_j(Q)/f(Q)\), in particular \(J_0=1\). For every good study prime as above and every \(j\), these values are integral at the physical place. Indeed work in the smooth integral model near \(Q\). The vector field \(D\) preserves regular functions there, \(x(Q+Z)\) is regular since the reductions of \(Q,Z\) have coprime orders, and \(f\) is invertible. The recurrence has integer coefficients and thus gives the assertion simultaneously for all \(j\).

For a chosen complex lift \(q\) of \(Q\) consider the centered analytic function
\[
 L_Q(z)= \frac{\sigma(q+Z+z)}{\sigma(q+Z)}
                         \exp[-\zeta(q+Z)z] .
\]
This is independent of any period added to the lift of \(q+Z\). It has value 1, first derivative zero, and \(D^2\log L_Q(z)=-x(Q+Z+z)\). The Taylor coefficient in divided-power notation of \(L_Q(z)^d f(Q+z)\) at index \(j\) equals \(C_j(Q)\). To verify this, introduce an auxiliary variable \(y\) and use the derivative
\(\mathscr D=D-x(P+Z)\partial_y+dy\), where the last \(dy\) means multiplication by \(d\cdot y\). Its horizontal trajectory sends \(P\) to \(P+z\) and \(y\) to \(y+\zeta(P+Z+z)-\zeta(P+Z)\). The integrating factor is \(\exp(dyz)L_P(z)^d\). It follows that
\(\mathscr D^j f=\sum_{k=0}^j\binom jk(dy)^{j-k} C_k(P)\):
evaluate at \(y=0\) after each differentiation to obtain exactly (2). This argument identifies algebraic Taylor coefficients and does not require evaluating any complex or \(p\)-adic exponential at a torsion parameter.

Let \(\epsilon=\Omega_*\pi/V\), using the ordinary frame \(P^*\omega=\Omega_*\,dT/(1+T)\) from [the complete additive cell identity (7)](2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md). The ordinary height-one frame is chosen over the valuation ring of the completed maximal unramified extension; its derivative \(\Omega_*\) is a unit. In particular \(v(\epsilon)=1\). Set
\[
                 t_Q=\epsilon d\,a(Q+Z)=-d\Omega_*G(Q)/V^2 .
\]
The genuine Fourier cell identity, differentiated at the origin of its variable \(T\), says that for \(n\ge0\)
\[
       \int_{u+p\mathbf Z_p}(x-t_Q)^n\,d\mu(x)
                            =b_Q\,\epsilon^n J_n(Q).             \tag{3}
\]
For its precise phase, in the reduced Weyl translate \(T_q^d s_1(z)\), divide by its value at zero. Its factor from \(S^d\) and the Weyl translate is
\(\exp[d\,a(Q+Z)z]L_Q(z)^d\). The exponential includes
\(-d(\bar q+\bar Z)z/A_\Lambda\) and the linear term of \(\log\sigma\) at \(q+Z\). The other factor is \(f(Q+z)/f(Q)\). The normalization at zero therefore removes even a possible period phase of the lift without changing the result. Substitute \(z=\epsilon\log(1+T)\) in the germ identity and differentiate in \(\log(1+T)\), after removing its factor \(\exp[t_Q\log(1+T)]\). The left side is the bounded Amice transform on this additive coset, giving precisely (3). All uses of these Taylor germs can be made formally to each finite order.

Since \(G(Q)\) is a unit, so is \(t_Q\). More precisely \(t_Q\equiv u\bmod p\) in the completed unramified ring. For (3) with \(n=1\), the coset support gives \(\int x\,d\mu\equiv u b_Q\bmod p\), while the right side in (3) lies in \(p\mathcal O\). The mass \(b_Q\) is a unit, proving the congruence. This also specifies the original Weil unit of the residue formula. Its small-transform generator \(Y\) satisfies \(e_{dp}(X,Y)=\zeta_p^{-1}\); the level-one definition of \(X\) gives \(e_{dp}(\pi^{-1}X,V^{-1}P_1)=\zeta_p^{-1}\) on the two complementary cyclic groups, where \(P_1=P(\zeta_p-1)\) denotes the connected generator, not the rational old function. By adjunction for \(\pi^{-1}\), \(Y=[V^{-2}]P_1\). Thus
\(\lambda=\bar\Omega_*/\bar V^2=-1/(d\bar h_X)\), the last equality coming from \(t_X\equiv1\) and \(\bar G(X)=\bar h_X\).

## The exact logarithm and its uniform precision

Use the \(p\)-adic logarithm on units, zero on roots of unity and equal to the logarithm power series on \(1+p\mathcal O\). All logarithms of \(G(Q)\) or \(t_Q\) take unit arguments. For each \(x\in u+p\mathbf Z_p\) one has \((x-t_Q)/t_Q\in p\mathcal O\). The expansion around \(t_Q\) of \(\log_p x\) therefore converges uniformly on that original coset and may be integrated against the bounded measure. The mass relation cancels the common \(\log_p(-d\Omega_*/V^2)\) from the terms \(b_Q\log_p t_Q\). From (3) and \(\epsilon/t_Q=-p/(dG(Q))\) we obtain
\[
 \boxed{\displaystyle
 \log_p(1+p)\,H'_1(0)=
  \sum_{Q\in E[V]-\{O\}} b_Q
    \left(\log_p G(Q)
       -\sum_{j=1}^{\infty}
             \frac{p^j J_j(Q)}{j\,d^j G(Q)^j}\right).}             \tag{4}
\]
This uses \(\log_p x=\log_p\langle x\rangle\) on the original unit group. Conditional signs in the logarithm series and the negative in \(\epsilon/t_Q\) yield a minus for every positive \(j\). Every summand of its inner series has valuation at least \(j-v_p(j)\). This estimate is simultaneous in \(Q\) and \(j\) and independent of the depth of the requested precision. For example truncation after \(j=M\) has valuation at least \(\min_{j>M}(j-v_p(j))\), which tends to infinity, before dividing by \(\log_p(1+p)\). The finite sum does not lose any digits.

The coefficient of \(\log_p G(Q)\) is the original level-one algebraic cell, with the genuine finite tower normalization. For each \(j\), the sum over the complete kernel of \(b_Q J_j(Q)/G(Q)^j\) lies in \(K\), by Galois equivariance of the algebraic cell and by (1)–(2). The full right side lies in the physical completion of \(K\). In its first digit (4) gives
\[
 \overline{H'_1(0)}
   =\sum_Q\bar b_Q\,
       \overline{\left(\frac{\log_p G(Q)}p-
                      \frac{D\log f(Q)}{dG(Q)}\right)}.           \tag{5}
\]
This also follows from the earlier divided Frobenius formula. Indeed \(G([\pi]Q)=\mathrm{Frob}(G(Q))\), so the reduction of
\((G([\pi]Q)-G(Q)^p)/(pG(Q)^p)\) equals the Frobenius of
\(\log_p(G(Q))/p\), since \(G(Q)\) is an unramified unit. Reindex the complete sum by \([\pi]\) and use the unit \(\lambda\) identified above. Higher digits of (4) retain all the terms required by their valuations.

## The fixed resolvent and the algebraic obstruction

The inner series of (4) is a specialization of a fixed formal expression. With \(y\) now an independent affine coordinate, let
\[
 \mathcal L_f(P,y)=f(P)\log y
       -\sum_{j\ge1}\frac{C_j(P)}j\left(-\frac1{dy}\right)^j,\qquad
 R_f(P,y)=\partial_y\mathcal L_f=
       \frac1y\sum_{j\ge0} C_j(P)\left(-\frac1{dy}\right)^j ,
                                                               \tag{6}
\]
where \(dy\) in these denominators means \(d\cdot y\). The formal series after the logarithm and its derivative are Laurent series at \(y=\infty\) with coefficients in \(K(E)\), independent of the study prime. At \(P=Q,\ y=a(Q+Z)=-G(Q)/p\), their actual \(p\)-adic evaluations converge by (2). Extend the unit logarithm with \(\log_p p=0\); its value on \(y\) then equals \(\log_p G(Q)\). Any other uniformizer branch changes all these values by the same constant, killed by \(\sum b_Q=0\). Thus the full right hand side of (4) is also
\(\sum_Q b_Q\,\mathcal L_f(Q,a(Q+Z))/f(Q)\).
No assumption of joint convergence over an entire affine \(y\)-line is necessary.

There is a first-order algebraic differential equation
\[
        \big(D-x(P+Z)\partial_y+d\cdot y\big)R_f=d\cdot f(P).
                                                               \tag{7}
\]
Substitution of (6) proves this by (2), including the constant term \(d f\). This differential equation admits no solution algebraic over \(\overline K(E)(y)\) when \(f\ne0\). First, a solution in a finite algebraic extension would give a rational solution by the normalized field trace. In characteristic zero the derivation extends uniquely and commutes with that trace. Suppose a rational solution had a finite pole in \(y\) over the algebraic closure of \(\overline K(E)\), at \(y=\eta\). The term of one higher pole order in \((D-x(P+Z)\partial_y)R_f\) cannot be cancelled by multiplication by \(d y\) or by the right hand side. Its coefficient forces \(D\eta=-x(P+Z)\). Taking the trace in the finite function-field extension containing \(\eta\) would give a rational primitive on \(E\) of \(-x(P+Z)\omega\). This second-kind differential has one double pole, and any rational primitive would have just one simple pole, impossible on \(E\). Hence a rational solution has no finite \(y\)-pole and is a polynomial in \(y\) over \(\overline K(E)\). Its nonzero highest coefficient produces an uncancelled term of one higher degree from \(d\,yR_f\), contradicting the right hand side. The zero polynomial also fails since \(f\ne0\). This proves the claim and therefore the transcendence of the specified formal resolvent.

It follows in particular that \(\mathcal L_f\) is not globally an algebraic function plus a finite *constant-coefficient* linear combination of logarithms of algebraic functions: its \(y\)-derivative under such a representation would be algebraic. This assertion concerns the fixed unsummed formal function; it does not decide cancellations among its specialized values in (4). The traces of the individual algebraic coefficients, the finite logarithmic term and the uniform tail have all been kept. An arithmetic bound for the entire trace at infinitely many physical places remains to be proved.
