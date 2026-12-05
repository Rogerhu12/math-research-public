# R29. One fixed hypergeometric series for the connected denominator and both original negative moments

**Proved intermediate result. The original infinitude problem remains open.**
2026-12-05. The same two full marked moment tests and their fourth-digit precision are retained.

Retain the complete minimal Robert units for \(E_{137},E_{219}\), \(t=-x/y\) on \(E_1:y^2=x^3-x\), \(z=\int dx/(2y)\), \(u=(1+i)t\), and \(X=u^4=-4t^4\). Let \(p=\pi\bar\pi\) be an allowed large split prime, with \(\pi\) the primary generator of the connected ideal, \(m=p-1=4n\). We give a single characteristic-zero series, explicitly
\[
     H(X)=-\sum_{\ell\ge1}\frac{(1/4)_\ell}{4\ell(3/4)_\ell}X^\ell,     \tag{1}
\]
which recovers every coefficient of the complete connected division polynomial required in [R27 (5)](R27-original-negative-moments-from-three-lemniscatic-coefficients.md). One reversal of the degree-\(n\) truncation of a cubic expression in \(H\) suffices for both original moments modulo \(\pi^4\). The full denominator values at the fixed old marked points admit a separate, all-precision description by fixed algebraic numbers.

## The normalized denominator cocycle

For every primary odd Gaussian \(\alpha\), put \(n_\alpha=(N\alpha-1)/4\). The lemniscatic multiplication formula of Cox–Hyde, *J. Number Theory* **135** (2014), 43–59, Thm. 2.1(1)–(6), pp. 46–47, in this coordinate is
\[
 u([\alpha]P)=L_\alpha(u(P)),\quad
 L_\alpha(U)=U P_\alpha(U^4)/Q_\alpha(U^4),\quad
 Q_\alpha(X)=X^{n_\alpha}P_\alpha(1/X),\quad Q_\alpha(0)=1 .
\]
Here \(P_\alpha,Q_\alpha\) are coprime of degree \(n_\alpha\), \(P_\alpha\) is monic, and \(P_\alpha(0)=\alpha\) by the tangent at zero. The matching parameter follows from the solution \(\varphi((1+i)z)=(1+i)t(z)\) of \((\varphi')^2=1-\varphi^4\) with the normalized initial data. Put \(\Phi_\alpha(X)=X(P_\alpha(X)/Q_\alpha(X))^4\). See the [original Cox–Hyde article](https://pages.vassar.edu/thyde/files/2023/08/Cox-Hyde-The-Galois-theory-of-the-lemniscate.pdf).

The two homogeneous forms for \(L_\alpha\) are
\[
 U V^{4n_\alpha}P_\alpha((U/V)^4),\qquad
 V^{4n_\alpha+1}Q_\alpha((U/V)^4).
\]
They have common degree \(N\alpha\), no common projective zero and value \((0,1)\) at \((0,1)\). In particular at infinity the numerator's top coefficient is one. Compositions of two such pairs still have no common zero. Commutativity of the CM multiplications implies that the two orders of composition represent the same projective map. Their pairs have the same degree, so coprimality implies that they differ by one constant, which equals one at \((0,1)\). The second coordinates in the two orders therefore give the exact identity
\[
 Q_\beta(X)^{N\alpha}\,Q_\alpha(\Phi_\beta X)
    =Q_\alpha(X)^{N\beta}\,Q_\beta(\Phi_\alpha X).                    \tag{2}
\]
No scalar depending on a division generator enters this identity.

Let \(A=(1,0),\, A'=(-1,0)\) and let \(\Delta=[A]+[A']\) on \(E_1\). These are the two simple poles of \(u\), and primary \(\alpha\) fixes both since \(\alpha\equiv1\bmod2\). One has
\[
 \operatorname{div} Q_\alpha(u^4)=[\alpha]^*\Delta-(N\alpha)\Delta .
                                                                         \tag{3}
\]
Off \(\Delta\), zeros are exactly the preimages of the two poles under \([\alpha]\), with multiplicity one by the unramified complex isogeny and coprimality of the rational map. On \(\Delta\) the pole order of the denominator is \(4n_\alpha=N\alpha-1\), by its nonzero leading coefficient. This accounts for every point of (3).

## A double integral of the fixed algebraic function \(4t^2\)

For now define \(H(X(z))\) as the local solution with vanishing constant and linear terms of
\[
 \frac{d^2}{dz^2}H(X(z))
   =x(P+A)+x(P+A')=\frac{4x(P)}{x(P)^2-1}=4t(P)^2 .                 \tag{4}
\]
The chord formulas on \(E_1\) give the middle identity. Rotation by \(i\) sends the right side to its negative. The zero initial data show that the left primitive is invariant under \([i]\), hence is a power series in \(X\). Its second derivative is an elliptic function with a double pole of coefficient \(1\) and no simple part at each of \(A,A'\).

The second \(z\)-derivatives of \(\log Q_\alpha(X(z))\) and \(N\alpha H(X(z))-H(X(\alpha z))\) have the same principal parts everywhere by (3)–(4): a zero of order \(e\) in a meromorphic function gives coefficient \(-e\) in the second derivative of its logarithm. Pullback of the double pole in (4) includes the tangent factor \(\alpha^{-2}\), cancelled by the two derivatives in \(H(X(\alpha z))\). The difference is holomorphic elliptic, hence constant. Each second derivative transforms by minus one under \([i]\), so the constant is zero. At \(O\) both original local series start in degree at least four. Integrating gives the full formal identity
\[
                 \log Q_\alpha(X)=N\alpha\,H(X)-H(\Phi_\alpha(X)).
                                                                         \tag{5}
\]
It also uniquely characterizes \(H\) among series with zero constant: for a single rational \(b>1,\ b\equiv1\bmod4\), the degree-\(\ell\) diagonal of \(b^2-\Phi_b^*\) is \(b^2-b^{4\ell}\ne0\). This proves uniqueness successively by degree.

To calculate (1), set \(a=(1-X)^{-1/2}\), so \(dz/dt=a\). Integrating (4) once and using \(dX/dt=-16t^3\) gives
\[
 H'(X)=-\tfrac14 a(X) C(X),\qquad
 C(X)=\sum_{j\ge0}\frac{(1/2)_j}{j!(4j+3)}X^j.
\]
Indeed \(\int_0^t s^2a(-4s^4)\,ds=t^3C(X)\). The product \(W=a C\) satisfies \(4X(1-X)W'+(3-5X)W=1\), since \((4X\partial_X+3)C=a\). Thus \(W_0=1/3\), \((4j+3)W_j=(4j+1)W_{j-1}\). Integrating \(-W/4\) proves (1). The derivative is also \(-{}_2F_1(5/4,1;7/4;X)/12\). The hypergeometric ratio entering (1) already occurs in the opposite-end reduction R27 (7) and in [R19 (3)](R19-complete-dyadic-polynomial-and-fixed-original-robert-residues.md). Formula (5) identifies its primitive with the normalized characteristic-zero denominator for all the indicated multiplications.

## Precision for the two unchanged original probes

For the connected prime write \(P_\pi(X)=X^n+\pi A_\pi(X)\), \(A_\pi(0)=1\), \(\deg A_\pi<n\). All \(H_\ell\) with \(1\le\ell\le n\) are \(p\)-integral: the factors \(4j-1\) of the denominator of the Pochhammer quotient have maximum \(4n-1=p-2\), and \(n<p\). In the truncated ring \(\mathcal O_{I,\pi}[X]/(X^{n+1})\) we have \(\Phi_\pi(X)\in\pi^4 X\mathcal O_{I,\pi}[X]/(X^{n+1})\). Indeed any term of \(X(X^n+\pi A_\pi)^4\) using \(X^n\) vanishes in that quotient; the denominator is a unit of constant one. Thus \(H(\Phi_\pi)\) is zero modulo \(\pi^4\) on the whole truncation. Exponentiation of (5) is integral at this precision: every contributing exponential factorial is at most \(n! \) and hence a unit. Since \(Q_\pi=1+\pi X^n A_\pi(1/X)\), define
\[
 \begin{split}
 B_{\pi,n}(X)
   &:=X^n\left[\bar\pi H(Y)+\frac{\pi\bar\pi^2}{2}H(Y)^2
                      +\frac{\pi^2\bar\pi^3}{6}H(Y)^3\right]_{\le n}
                                     \bigg|_{Y=1/X},\\
 A_\pi(X)&\equiv B_{\pi,n}(X)\pmod{\pi^3}.                            \tag{6}
 \end{split}
\]
The actual polynomial on the first line has degree \(<n\). Its constant agrees with \(1\) modulo \(\pi^3\); set this constant **equal to one** and call the result \(\widehat B_{\pi,n}\). This retains (6) and gives the usual formal binomial powers with constant one.

In the notation of R27 let \(F_{1,d}=K_d(t)/t,\ F_{2,d}=J_d(t)/t^2\), with initial value zero and full old Robert marking. Let \(B_k=4X\partial_X+k\); the sources \(B_1F_{1,d}=r_d(-X/4)\) and \(B_2F_{2,d}=(1-X)^{-1/2}F_{1,d}\) are exactly R27 (1). At the same place and with the same unit \(e_{p,k}=m\lambda_p^k g_k/(p\Omega_1^k)\) of R27 (3)–(4), the complete scalar for each original row is
\[
 \frac{M_d(-k)}{e_{p,k}}\equiv
  \sum_{j=1}^3 \frac{(-\pi)^j}{jm+k}\,
        [X^{jn}]\,\widehat B_{\pi,n}(X)^{\,j+k/m} B_kF_{k,d}(X)
                   \pmod{\pi^4},\qquad k=1,2 .                        \tag{7}
\]
In particular the denominator at \(j=k\) is \(kp\). To verify the substitution, all \(j\le3\) have \(jn<p\). The fractional powers and both source truncations are integral there, by R27. Each prefactor except \(j=k=1\) has valuation at least one. At \(j=k=1\), \(j+k/m=p/m\). A change in a series of constant one by \(\pi^3\) changes its \(p/m\)-th power by \(\pi^4\) on those coefficients, by binomial expansion of the quotient. Thus (6) gives precisely the required accuracy in all three positions without increasing the number of coefficient extractions. The tail \(j\ge4\) and the full native Teichmüller and Gauss factors are exactly those proved in R27 (3)–(5).

## The untruncated denominator at the original fixed old points

Let \(Q\) be any marked point appearing in either of the minimum Robert divisors, including the fourth-root translates when taking the indicated sector. Write \(X_Q=u(Q)^4\). None of these points lies on \(\Delta\) and \(u(Q)\ne0\), since its odd coordinate has exact order ideal \(d\). Choose once and for all \(b=1+4\cdot137\cdot219\). It fixes all these points and is primary. Let \(\delta_Q=Q_b(X_Q)\), a fixed nonzero algebraic number since \([b]Q=Q\notin\Delta\). At the chosen ordinary prime \([\pi]\) acts on the old tame points as Frobenius \(\sigma\); equivalently one may keep the actual label \([\pi]Q\) in the formula. For rational \(b\), \(Q_b\) has rational coefficients, by conjugation and the normalized real lemniscatic multiplication. Apply (2) at \(Q\) to obtain the exact equality
\[
        Q_\pi(X_Q)^{b^2-1}
                   =\frac{\delta_Q^{\,p}}{\delta_{\sigma Q}} .         \tag{8}
\]
Outside finitely many primes all fixed data are units and \(p\nmid b^2-1\). Since \(Q_\pi(X_Q)=1+\pi X_Q^n A_\pi(1/X_Q)\), it is the unique principal unit with this \((b^2-1)\)-st power. Thus these full denominator values, and the actual \(A_\pi\) at the inverse points, are recovered to any fixed precision from the displayed fixed-number Frobenius quotients. The inverse points are again old fourth-power coordinates. Indeed \(t(P+A)=-1/(2t(P))\) by the chord, and translation by \(A\) permutes the dyadic generators after adjoining the four unit rotations. The mother topic's [fixed-unit Padé denominator, (4), (11)](../../../rank2-sha-infinitely-many-p/results/R31-fixed-unit-pade-denominator.md) already proves the corresponding normalized theta distribution principle for its Gaussian family. Here (2) verifies the precise denominator and scalar used by the present complete marked formulas.

Equations (6) and (7) use Taylor truncations at \(X=0\). Equation (8) evaluates a **full polynomial** on a fixed old point. No analytic evaluation of the infinite series \(H(X_Q)\) at a \(p\)-adic unit is needed. In particular (8) does not replace the truncated fractional powers in the resonant term of (7). The native \(k=1\) vanishing modulo \(\pi^4\) is equivalent to the original CLS fourth divisibility, and an infinite usual primary group forces vanishing of both displayed moment tests. A horizontal upper bound on these depths remains open.

## A forward truncation and a rational replacement for the connected generator

There is also a formula with no reversal. Put
\[
 B(X)=Z(t)/t=\sum_{\ell\ge0}\frac{(1/2)_\ell}{\ell!(4\ell+1)}X^\ell .
\]
The invariant logarithm satisfies \(Z(t([\pi]P))=\pi Z(t(P))\). Multiplying (5) by its exponential gives the exact formal identity
\[
 \frac{P_\pi(X)}{\pi}=
 \frac{B(X)\exp(pH(X))}
      {B(\Phi_\pi(X))\,\exp(H(\Phi_\pi(X)))}.
\]
Here the denominator has constant one. Since \(P_\pi=X^n+\pi A_\pi\) and \(\deg A_\pi<n\), its left side has truncation \(A_\pi\) in degrees \(<n\). All the relevant coefficients of \(B,H\) are \(p\)-integral in these degrees, including those used after composition. The divisibility of \(\Phi_\pi\) in the truncated ring now implies
\[
 A_\pi(X)\equiv
 A_p^\circ(X):=\left[B(X)\bigl(1+pH(X)+\tfrac{p^2}{2}H(X)^2
                                 +\tfrac{p^3}{6}H(X)^3\bigr)\right]_{<n}
                                 \pmod{\pi^4}.                         \tag{9}
\]
This polynomial has rational coefficients and constant one. Its subscripts specify the necessary truncation length and the rational parameter \(p\). In particular it is the same rational polynomial under complex conjugation of the connected ideal.

The remaining powers of \(\pi\) in (7) can also be calculated rationally at the same precision. Put
\[
 S_p=[X^n]\left(pH+\frac{p^2 H^2}{2}+\frac{p^3 H^3}{6}
                                +\frac{p^4 H^4}{24}\right)
           +\frac{(p[X^n]H)^4}{12}\,[X^{n-1}]B^4 .
\]
Then \(S_p\in\mathbf Q\cap p\mathbf Z_p\), and
\[
                          S_p\equiv\pi\pmod{\pi^5}.                   \tag{10}
\]
In this assertion \(\pi\) is evaluated at the chosen split place. To see it, work modulo \(X^{n+1}\). In that ring \(X(X^n+\pi A_\pi)^4\) equals \(\pi^4 X A_\pi^4\). The denominator of \(\Phi_\pi\) is one modulo \(\pi\), and (9) gives \(A_\pi\equiv[B]_{<n}\bmod\pi\). Therefore
\(\Phi_\pi\equiv\pi^4 X [B]_{<n}^4\bmod \pi^5\) on this truncation. Since \(H_1=-1/12\) and the \(H_\ell\) are integral through \(n\), equation (5) gives
\[
 Q_\pi(X)\equiv
  \exp(pH(X))+\frac{\pi^4}{12} X[B]_{<n}^4
                  \pmod{\pi^5,X^{n+1}} .
\]
The top coefficient of \(Q_\pi\) is exactly \(\pi\). First reduce its comparison modulo \(\pi^2\), obtaining \(\pi\equiv p[X^n]H\bmod\pi^2\). Substituting this into its own fourth power yields (10). The possibly nonintegral coefficient \([X^n]B\) is never used.

For an entirely rational version of the two readings, let \(h_{5,d}=[z^4]f_d(z)\ne0\), a unit outside a fixed finite set by R6 (1). Every coefficient of \(r_d(-X/4)/h_{5,d}\) and \(F_{1,d}(X)/h_{5,d}\) is rational. In detail, the old-mark argument of [#86 R43, the rational minor](../../Astra-ShaPair-c9c9d1e4-20261205/results/R43-four-high-coordinates-and-a-nonzero-rational-inert-minor.md) applies to the sector \(j\equiv1\bmod4\): over \(\mathbf Q(i)\) the Galois action on the odd coordinates permutes the complete mark by a common scalar, fixes the dyadic mark, and multiplies its norm Jacobi sign by one common sign. Thus all ratios \(h_{j,d}/h_{5,d}\) for \(j\ge5,\ j\equiv1\bmod4\) lie in \(\mathbf Q(i)\). These ratios are real by R6 (1), since \(\bar\lambda^{j-5}\) is real and the Hecke sums are real by conjugation of ideals in absolute convergence. The central coefficient vanishes. Substitution \(z=tB(X)\), passage to the indicated sector, multiplication by \((1-X)^{-1/2}\), and the primitive in (1) of R27 use only rational coefficients once the factor \(t\) is taken out. This proves the rationality assertion and the same conclusion for \(B_2 F_{2,d}/h_{5,d}\).

Consequently the rational number
\[
 D_{k,d}(p)=\sum_{j=1}^3\frac{(-S_p)^j}{jm+k}
             [X^{jn}](A_p^\circ)^{\,j+k/m}
                       \frac{B_kF_{k,d}}{h_{5,d}}
\]
satisfies
\[
       D_{k,d}(p)\equiv\frac{M_d(-k)}{e_{p,k}h_{5,d}}\pmod{\pi^4}
                       \qquad(k=1,2;\ d=137,219).                    \tag{11}
\]
Indeed (9) provides coefficient precision four for the common polynomial. In replacing \(\pi\) by \(S_p\) the coefficient error is at least five before division: at \(j=k\) the denominator \(kp\) loses exactly one digit, and all other denominators are units for sufficiently large \(p\). All truncated inputs in (11) are integral at \(p\). In the first slot of either row the coefficient of the source at \(X^0\) vanishes; hence in that slot one may also omit the forward truncation in (9) before extracting degree \(n\), using the formal identity with \(B\exp(pH)\) only in degrees \(<n\). The three slots in (11) still form a single scalar for each \((k,d)\). These rational congruences give no lower bound on the frequency of a nonzero reading.
