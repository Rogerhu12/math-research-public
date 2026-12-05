# R27. Both original negative moments from three lemniscatic coefficients

**Proved intermediate result.** The same three coefficient positions recover both original negative moments modulo the fourth power of the study prime, with their resonant denominators retained. A fixed hypergeometric series and two truncated reversals reconstruct the required division polynomial to the necessary precision. The original complete sum and usual local conditions are retained; no infinitude of successful study primes is established.

The common numerator and torsion-jet comparison of [R26](R26-common-holonomic-numerators-and-original-shell-pade-cost.md) was committed in 4474ea988082d3abfecc7d1442dbae3ef97a80b2.


Let \(d=137,219\), \(p\) an allowed sufficiently large split prime, \(m=p-1=4n\), and \(\pi\) the primary Gaussian generator for the connected line of the chosen place of \(E_1:y^2=x^3-x\). Write \(t=-x/y,\ z=Z(t)\) for the invariant integral, and use the fixed coordinate \(X=-4t^4\). Let \(T_b\), \(g_k\), \(\Omega_1\) and \(M_d\) have the normalizations of [R22 supplement (16)](R22-supplement-first-shell-residues-of-the-complete-fixed-germs.md). The fixed old marking field at the place may be enlarged unramifiedly. From [R26 (2)–(3)](R26-common-holonomic-numerators-and-original-shell-pade-cost.md) put
\[
 F_{1,d}(X)=K_d(t)/t,\quad F_{2,d}(X)=J_d(t)/t^2,\quad
 B_k=4X\partial_X+k .
\]
Here \(K_d=\int f_d^0\omega_E,\ J_d=\int K_d\omega_E\), with zero constants,
\(f_d^0=\tfrac14\sum_{\epsilon\in\mu_4} f_d([\epsilon]P)\), and
\(f_d=D\log R_d\) for the complete minimum Robert unit. The two sources are
\[
 B_1F_{1,d}=r_d(-X/4),\qquad B_2F_{2,d}=(1-X)^{-1/2}F_{1,d},          \tag{1}
\]
where \(r_d(t^4)=dK_d/dt=f_d^0/\sqrt{1+4t^4}\) is a fixed rational function. Both \(F_{k,d}(0)=0\). These definitions keep every old mark and the full native character.

## The connected polynomial and the exact weight

Write \(\varphi\) for the complex lemniscatic sine with \(\varphi'(0)=1\), \((\varphi')^2=1-\varphi^4\). The equation \((dt/dz)^2=1+4t^4\) and initial data give \(\varphi((1+i)z)=(1+i)t(z)\). The Gaussian multiplication formula of Cox–Hyde, *J. Number Theory* **135** (2014), 43–59, Thm. 2.1(1)–(6), pp. 46–47, now gives
\[
 P_\pi(X)=X^n+\pi A_\pi(X),\quad A_\pi\in\mathbf Z[i][X],\
 \deg A_\pi<n,\quad A_\pi(0)=1,\qquad
 \frac{[\pi]t}{t}=\frac{X^n+\pi A_\pi(X)}
                  {1+\pi X^n A_\pi(1/X)}.                            \tag{2}
\]
The parameter \([\pi]t\) stands for \(t([\pi]P)\). The normalization at the dyadic conductor is exactly the primary generator in the cited theorem. Multiplication by a Gaussian unit leaves the connected points unchanged. The \(n\) roots of \(P_\pi\) are \(X_b=-4t(T_b)^4\), indexed by \(b\in\mathbf F_p^\times/\mu_4\). The Eisenstein polynomial gives a totally tamely ramified field of degree \(n\) over the unramified marking base. See [Cox–Hyde, original article](https://pages.vassar.edu/thyde/files/2023/08/Cox-Hyde-The-Galois-theory-of-the-lemniscate.pdf).

In the integral local power series ring let \(h=A_\pi^{1/m}\) with constant one. Put \(\lambda_p=t(T_1)/h(X_1)\). Then
\[
 \lambda_p^m=-\pi/(-4)^n,\qquad
 t(T_b)=\omega(b)\lambda_p h(X_b).                                   \tag{3}
\]
Indeed all the ratios \(t(T_b)/h(X_b)\) have the indicated \(m\)-th power by (2). Their ratios to the one at \(b=1\) reduce to \(b\) since \([b]t=bt+O(t^2)\) and \(h(X_b)\equiv1\). Reduction injects the \(m\)-th roots of unity. Let \(\operatorname{tr}\) be the normalized local trace in the degree-\(n\) field above. The exact rotation projections used in R26 (9), followed by (3), give
\[
 M_d(-k)=e_{p,k}\,N_{k,d},\qquad
 e_{p,k}=\frac{m\lambda_p^kg_k}{p\Omega_1^k},\quad
 N_{k,d}=\operatorname{tr}\big(A_\pi^{k/m}F_{k,d}\big),\qquad k=1,2.
                                                                        \tag{4}
\]
In fact each fourth-root orbit has four equally weighted terms after dividing \(K_d\) or \(J_d\) by \(t^k\); the full sum contributes \(4n=m\). The factor \(e_{p,k}\) is common to the two marked rows and is a local unit by \(v_p(g_k)=1-k/m\) and \(v_p(\lambda_p)=1/m\). No particular algebraicity of \(\Omega_1\) is required.

## Three coefficients with the resonance retained

For both original rows and for \(k=1,2\) the following congruence uses the same three coefficient positions:
\[
 \boxed{\displaystyle
 N_{k,d}\equiv\sum_{j=1}^{3}\frac{(-\pi)^j}{jm+k}
       [X^{jn}] A_\pi(X)^{\,j+k/m}\,B_k F_{k,d}(X)
        \pmod{\pi^4}.}                                                 \tag{5}
\]
In particular \(jm+k=kp\) at \(j=k\). Retaining this denominator is necessary at fourth precision.

To prove (5), make the integral change \(Y=X A_\pi(X)^{-1/n}\) with inverse \(X=X(Y)\) of linear coefficient one. On the connected shell \(Y_b^n=-\pi\) holds exactly. The \(n\) roots are distinct, since the integral formal changes are inverse throughout the open unit disk. The normalized trace in (4) of a convergent series in \(Y\) selects its coefficients at multiples \(jn\) and weights them by \((-\pi)^j\). For \(j\ge1\), formal Lagrange inversion gives the coefficient of \(Y^{jn}\) in \(A_\pi(X(Y))^{k/m} F(X(Y))\) as
\[
 \frac1{jn}[X^{jn-1}]\!
 \left(F' A_\pi^{j+k/m}+\frac{k}{m}F A_\pi^{j+k/m-1}A_\pi'\right)
 =\frac1{jm+k}[X^{jn}]A_\pi^{j+k/m}(4XF'+k F).
\]
The last identity uses the derivative of \(F A_\pi^{j+k/m}\) and \(4n=m\). The constant vanishes by the true initial data. The substitutions are analytic for \(|X|<1\): their nonconstant inputs lie in \(X\mathcal O[[X]]\), and the primitive coefficients have at most logarithmic valuation loss.

Here are bounds for the discarded terms. Locally
\(\exp K_d=\prod_{\epsilon\in\mu_4}(R_d(\epsilon t)/R_d(0))^{\epsilon^{-1}/4}\)
is integral, since the exponents belong to \(\mathbf Z_p\). Its first nonconstant term is of order at least five from \(f_d^0(0)=0\) and the fourth-root sector. Therefore through \(X^L\) the coefficients of \(F_{1,d}\) have valuation at least \(-\max(0,\lfloor\log_p((4L+1)/5)\rfloor)\), by expanding the logarithm. In particular \(F_{1,d}\) and both sources (1) are integral through \(X^{5n}\). All factors \(A_\pi^{j+k/m}\) are integral. For \(j=4,5\), \(jm+k\) is a unit and the summand lies in \(\pi^4\mathcal O\). For \(j=6,7\) at most one denominator from the logarithm occurs and \(jm+k\) is still a unit. For \(j\ge8,\ p\ge17\), the total valuation is at least \(j-2-2\log_p j\), which exceeds four and tends to infinity. This also proves convergence of the complete trace expansion and the uniform tail estimate.

## Two reversals of a fixed hypergeometric series

Put
\[
 B(X)=Z(t)/t=\sum_{\ell\ge0}
      \frac{(1/2)_\ell}{\ell!(4\ell+1)}X^\ell,\qquad
 B_0=[B]_{<n},\qquad
 {\cal T}_n C=[B_0(X)X^n C(1/X)]_{<n}\quad(\deg C<n).
\]
All coefficients of \(B_0\) are \(p\)-integral. An explicit common polynomial for both rows and both \(k\) in (5) is
\[
       A_\pi(X)\equiv B_0+\pi{\cal T}_nB_0
                         +\pi^2{\cal T}_n^2 B_0\pmod{\pi^3}.          \tag{6}
\]
Indeed \(t(\pi Z(t))/(\pi t)\equiv B(X)\pmod{\pi^4,X^n}\). Up through \(t^{4n-3}\) all coefficients of \(Z\) and its inverse \(t(z)\) are integral since \(4n-3<p\). The inverse has exponents \(1\bmod4\), so its nonlinear terms after dividing by \(\pi\) are in \(\pi^4\). Equation (2) modulo \(X^n\), divided by \(\pi\), now gives
\(A_\pi\equiv B_0+\pi{\cal T}_n A_\pi\pmod{\pi^4}\), on coefficient vectors of length \(n\). Iterating gives (6), and, if desired, one more term \(\pi^3{\cal T}_n^3 B_0\) gives fourth precision.

Third precision in (6) suffices in (5). Every term except \(k=j=1\) has its prefactor in \(\pi\mathcal O\). At \(k=j=1\) the exponent is \(p/m\); changing a polynomial with constant one by a multiple of \(\pi^3\) changes its \(p/m\)-th power by a multiple of \(\pi^4\). This follows either from the binomial expansion of the quotient or via coefficientwise differentiation through degrees \(3n<p\). The degree bound makes all binomial denominators in the truncated \(X\) calculation prime to \(p\).

For the first reversed vector one can explicitly compare the opposite end of the same fixed series. Write \(B_\ell=(1/2)_\ell/(\ell!(4\ell+1))\), \(H_n=(1/2)_n/n!\). For \(1\le l\le n\),
\[
 B_{n-l}=\frac{H_n\,(-n)_l}{(1/2-n)_l(p-4l)}
 \equiv-\frac{H_n}{4l}\frac{(1/4)_l}{(3/4)_l}\pmod\pi .             \tag{7}
\]
Each denominator on this segment is a unit. The exact expression before reduction can be used for the higher digits. Thus the truncated reversal in (6) is determined by the same two opposite hypergeometric coefficient strings at every split prime. The truncation point \(n\) remains the one attached to the actual conductor.

By R8, \(v_p(c_p(d))\ge4\) is equivalent to the vanishing of the \(k=1\) expression (5) modulo \(\pi^4\). An infinite usual primary group additionally forces the \(k=2\) expression to vanish to the same depth by the usual-corank implication in the R22 supplement (18). The three columns in (5) evaluate one congruence for each \((k,d)\); the summands do not separately inherit its higher valuation. No simultaneous horizontal bound on these congruences is used.
