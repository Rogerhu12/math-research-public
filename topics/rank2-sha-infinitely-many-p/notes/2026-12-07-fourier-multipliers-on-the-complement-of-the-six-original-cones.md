# Fourier multipliers on the complement of the six original cones

Let \(B=17\), \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and use the ordinary period, prime ray, two degree-17 sections \(U,V\), and actual measures \(\nu_U,\nu_V\) of the [six-cone calculation](2026-12-07-six-sigma-factors-and-the-original-exceptional-cones.md). In particular \(UV=-84S\), each factor transforms by \(\zeta^3\) under \(\mu_6\), and the common degree-34 partial core has scalar \(c=1/\bar\pi\). Write \(p>7\), \(n=p-1\), \(d=n/3\), \(\ell(x)=\log_p(x)/\log_p(1+p)\) on \(G=\mathbf Z_p^\times\), and \(\omega(x)\) for the Teichmüller lift. The prime is split, so \(6\mid n\). All congruences are in the ordinary integral coefficient ring, with the chosen \(p\)-adic embedding.

For \(F=U,V\), put
\[
 M_F(j)=\int_G\omega(x)^j\,d\nu_F(x),\qquad
 D_F(j)=\int_G\omega(x)^j\ell(x)\,d\nu_F(x).
\]
Only \(j\equiv3\bmod6\) occur. Let \(H_j=\sum_{i=1}^j i^{-1}\in\mathbf F_p\). For each such \(1\le j<n\) put \(k=n-j\). The six-cone generic integral has the following reduction:
\[
\begin{split}
 -504n I_{\rm gen}\equiv\sum_{j\equiv3\,(6)}
 \big[&6H_j M_U(j)M_V(k)\\
 &-3(1+2j)\{D_U(j)M_V(k)-M_U(j)D_V(k)\}\big]\pmod p.      \tag{1}
\end{split}
\]
In particular the two fixed-base Fermat quotients in the Fourier transform cancel for the actual measures. The first-digit moments \(D_F\) remain in (1).

## 1. The finite logarithm and the two multipliers

Outside the six exceptional ratios let \(r=\bar x/\bar y\in\mathbf F_p^\times\), \(R(t)=(1+t^3)/(1-t^3)\). Expanding once around \(\omega(r)\) gives
\[
 \ell(R(x/y))\equiv A(r)+B_1(r)(\ell(x)-\ell(y)),
 \quad A(r)=\ell(R(\omega(r))),\quad B_1(r)=\frac{6r^3}{1-r^6}.        \tag{2}
\]
Here \(B_1=tR'/R\) evaluated at \(r\). Set both functions to zero on the exceptional ratios. Define the unnormalized Fourier transform by \(\widehat f_j=\sum_{r\ne0}r^{-j} f(r)\).

For \(x\in\mathbf F_p\) write \(L(x)=\sum_{i=1}^{p-1}x^i/i\). If \(t=\omega(x)\) and \(x\ne\pm1\), the binomial theorem modulo \(p^2\) gives \(q_p(1-t)=-L(x)/(1-x)\), where \(q_p(u)=(u^{p-1}-1)/p\bmod p\). Also \(\ell(u)\equiv-q_p(u)\). As \(L(1)=0\) the quotient
\[
 D(X)=L(X)/(1-X)=\sum_{i=1}^{p-2} H_i X^i
\]
is a polynomial. Thus \(A(r)=D(-s)-D(s)\) with \(s=r^3\ne\pm1\). Its polynomial expression at the omitted arguments uses \(D(1)=-L'(1)=1,\ D(-1)=-q_p(2)\).

The cube map has fibers of size three onto \(C=\mu_d\subset\mathbf F_p^\times\). Only \(j=3m\) with \(m\) odd occur by the sign under \(s\mapsto-s\). For \(1\le m<d\) odd, Fourier summation of the polynomial over \(C\), followed by deletion of \(s=\pm1\), gives
\[
 \widehat A_{3m}/3
 =-2d(H_m+H_{m+d}+H_{m+2d})+2(1+q_p(2)).
\]
Since \(d=-1/3\) in \(\mathbf F_p\), successive differences in \(m\) yield \(H_m+H_{m+d}+H_{m+2d}=2H_d+3H_{3m}\); at \(m=0\) use \(H_{2d}=H_d\). Moreover \(H_d=-3q_p(3)/2\): for a primitive cube root \(z\), grouping by exponents modulo three gives \(L(z)+L(z^{-1})=H_d\), and reversing the sum gives \(L(z^{-1})=-z^{-1}L(z)\). Apply the two binomial formulas for \(q_p(1-\omega(z))\), \(q_p(1-\omega(z)^{-1})\) and add, using \((1-\omega(z))(1-\omega(z)^{-1})=3\).

For the second multiplier put \(h=d/2,\ b=(m-1)/2\). Passing from \(s\) to \(u=s^2\) gives \(\widehat {B_1}_{3m}/3=12\sum_{u\in\mu_h,\ u\ne1}u^{-b}/(1-u)\). The last sum is \((h-1)/2-b\), by inverse pairing at \(b=0\) and successive differences of \(-1\) for \(1\le b<h\). Consequently
\[
 \widehat A_j=6(H_j+1+q_p(2)-q_p(3)),\qquad
 \widehat{B_1}_j=-3(1+2j) .                                          \tag{3}
\]
These formulas concern the actual complementary test extended by zero. Assigning limiting values to the omitted ratios changes them. As a check, a direct Fourier transform for every \(j\) at \(p=13,19,31,37,43,61,73,97,229\), and a radix-\(2,3,17\) transform at \(p=13873\) with primitive root 5, agreed with (3) at every index. The latter comparison tested all 13,872 indices, including the 2,312 supported ones. These are finite checks of the multipliers.

For a direct check at a chosen \(p,j\), the following uses just integer arithmetic.

~~~python
def actual_multipliers(p, j):
    a_sum = b_sum = 0
    for r in range(1, p):
        if pow(r, 6, p) == 1:
            continue
        t = pow(r, 3*p, p*p)  # omega(r)^3 mod p^2
        value = (1 + t) * pow(1 - t, -1, p*p) % (p*p)
        digit = -((pow(value, p-1, p*p) - 1) // p)
        slope = 6*t * pow(1-t*t, -1, p)
        character = pow(r, -j, p)
        a_sum = (a_sum + character * digit) % p
        b_sum = (b_sum + character * slope) % p
    return a_sum, b_sum
~~~

## 2. The constant term cancels on the original measures

Let \(\mu=\nu_U\otimes\nu_V\) and
\(C_\pm=\{x,y\in G:\bar x/\bar y=\pm1\}\). For the minus cone put \(z=x+y,\ e=x-y\). It is \(z\in p\mathbf Z_p,\ e\in G\). Equation (5) of the six-cone calculation, the \(e\)-marginal \(84\nu_S\), and the original zero unit mass give
\[
 \mu(C_-)=84c\int_Gd\nu_S=0,\qquad
 \int_{C_-}\ell(x-y)\,d\mu=84cJ,\quad J=\int_G\ell\,d\nu_S.
\]
Replacing \(x\) by \(-x\) and using \([-1]_*\nu_U=-\nu_U\) gives \(\mu(C_+)=0\) and \(\int_{C_+}\ell(x+y)\,d\mu=-84cJ\). Teichmüller orthogonality, before reduction, now says
\[
       \sum_{j=0}^{n-1}M_U(j)M_V(n-j)=n\mu(C_+)=0.                   \tag{4}
\]
The same sign shows that each \(M_F,D_F\) vanishes at unsupported indices. Inverting (3) in (2), integrating, and applying (4) proves (1).

## 3. Computation with ordinary derivatives

For \(h_i(F)=F^{(i)}(0)\) and the fixed unit period \(\Omega\), the full \(i\)-th additive moment is \(\Omega^i h_i(F)\). Since \(j,k\ge3\), nonunits contribute zero modulo \(p^2\) even before division of a moment difference by \(p\). Expanding \(x=\omega(x)(1+p)^{\ell(x)}\) gives
\[
 \begin{split}
 M_F(j)&\equiv\Omega^j h_j(F)\pmod p,\\
 D_F(j)&\equiv\frac{\Omega^{n+j}h_{n+j}(F)-\Omega^j h_j(F)}{pn}\pmod p.
 \end{split}
\]
Thus (1) can equivalently be evaluated as
\[
 -504n I_{\rm gen}\equiv\Omega^n\sum_{j\equiv3\,(6)}
 \left[6H_j h_j(U)h_k(V)
 -\frac{3(1+2j)\Omega^n}{n}\,
  \frac{h_{n+j}(U)h_k(V)-h_j(U)h_{n+k}(V)}p\right].                 \tag{5}
\]
Each numerator divided by \(p\) here is integral. The common first-digit contribution to the period has canceled inside each determinant. For the formal parameter \(-x/y\), comparison of the leading coefficient of the multiplication-by-\(p\) series of the two formal groups gives
\[
 \Omega^{-n}\equiv \mathrm{Ha}(E)=[X^{p-1}](X^3+B)^{(p-1)/2}
   =\binom{n/2}{n/3}B^{n/6}\pmod p.
\]
Indeed an isomorphism from the formal multiplicative group with linear term \(\Omega\) gives \(\Omega=\mathrm{Ha}(E)\Omega^p\) in the residue field. Only this residue is needed in (5).

There is also an exact scaling for the generic integral of these sections. For any unit \(a\) with \(a^6=B\), the change of invariant parameter gives \(\sigma_B(z)=a^{-1}\sigma_1(az)\). Hence \(U_B(z)=a^{-3}U_1(az)\), \(V_B(z)=a^{-3}V_1(az)\). With the compatible ordinary period \(\Omega_1=a\Omega_B\) both measures are \(a^{-3}\) times the corresponding ones for the coefficient-one model. Changing the multiplicative parameter by an automorphism scales both additive coordinates by the same \(p\)-adic unit, which preserves the ratio test. Therefore
\[
                I_{\rm gen}^{(B)}=B^{-1}I_{\rm gen}^{(1)}
\]
for these specific, identically transported sections. The level-17 section and the ratio kernel are both retained in this statement.

## 4. Check against the original scalar derivative

Here \(\Omega^j h_j(F)=M_F(j)+pjD_F(j)\pmod {p^2}\) on the supported indices. Multiply for \(U,V\), sum, and use (4). For \(j\equiv3\bmod6\) one has \(\binom nj\equiv-1+pH_j\bmod p^2\). Leibniz's rule then transforms the right side of (1) into
\[
 \frac{6\Omega^n h_n(UV)}p
       -3\sum_{j\equiv3\,(6)}
            \{D_U(j)M_V(k)+M_U(j)D_V(k)\}\pmod p.
\]
The sum is \(n\int_{C_+}\ell(xy)\,d\mu\). On this cone \(4xy=(x+y)^2-(x-y)^2\) implies \(\ell(xy)\equiv2\ell(x+y)-\ell(4)\pmod p\). The mass and logarithmic identities above thus give
\[
 I_{\rm gen}\equiv \frac{\Omega^n h_n(S)}{pn}-cJ\pmod p .
\]
Together with the six-cone formula \(I_{\rm gen}\equiv(1-c)J\), this recovers the original unit moment, including the sign and normalization. Neither (1) nor (5) gives nonvanishing of their sum for infinitely many primes. Such a result would require additional arithmetic information on the specific Hurwitz derivatives or their first divided differences.

## 5. A coefficient formula on the coefficient-one model

There is a separate computation of the last moment in Section 4. Take \(t=x^{-1/2}\) with \(t=z+\cdots\), \(u=Bt^6\), so \(y=-t^{-3}\sqrt{1+u}\) and \(dz=dt/\sqrt{1+u}\). Define
\[
 F(u)={}_2F_1(1/6,1/2;7/6;-u),\qquad
 H(u)={}_2F_1(-1/6,1/2;5/6;-u).
\]
Integration of \(dz/dt\) gives \(z=tF(u)\); integration of \(d\zeta/dt=-x\,dz/dt\) with leading term \(t^{-1}\) gives \(\zeta(z)=t^{-1}H(u)\), where \(\zeta=\sigma'/\sigma\). Thus \(\sigma(z(t))=t\exp(g(u))\) for
\[
 6u g'(u)=A(u)-1,\qquad A(u)=H(u)/\sqrt{1+u},\qquad g(0)=0.
\]
Put \(P(u)=(1+u)(1-8u)(1-4u/7+16u^2/7)\). Directly from the six factors, \(S(z(t))=t^6 P(u)\exp(34g(u))\). For \(p=6m+1\), changing variables in the residue \(S(z)z^{-p}dz\) gives
\[
 \frac{h_{p-1}(S)}{(p-1)!\,B^{m-1}}
  =[u^{m-1}]P(u)(1+u)^{-1/2}\exp(34g(u))F(u)^{-p}.                 \tag{6}
\]
All series used on the right are \(p\)-integral through degree \(m-1\), including \(\log F\), so \(F^{-p}\equiv1-p\log F\bmod p^2\) to the required degree.

Here is one reproducible recurrence for (6), using \(M=m-1\) and \(Q=p^2\). Compute \(a_i=[u^i]A\) modulo \(Q\) and \(f_i=[u^i]F\) modulo \(p\):
\[
 a_0=f_0=1,\qquad a_i=-\frac{6i-4}{6i-1}a_{i-1},\qquad
 f_i=\frac{\binom{-1/2}{i}}{6i+1},\quad 1\le i\le M.
\]
The first recurrence follows from \(6u(1+u)A'+(2u-1)A=-1\). With \(L_i=[u^{i-1}]F'/F\bmod p\), let
\[
 \begin{split}
 L_i&=i f_i-\sum_{r=1}^{i-1}L_r f_{i-r}\pmod p,\\
 G_i&=\tfrac{17}{3}a_i-\tfrac{(-1)^{i-1}}2-pL_i\pmod Q,\\
 Y_0&=1,\qquad Y_j=j^{-1}\sum_{i=1}^jG_iY_{j-i}\pmod Q.
 \end{split}
\]
These are the logarithmic derivative and then the coefficients of \((1+u)^{-1/2}\exp(34g)F^{-p}\). Extract \(\sum_{i=0}^4 P_iY_{M-i}\), interpreting negative indices as zero, with \(7(P_0,\ldots,P_4)=(7,-53,-12,-80,-128)\).

Executing the recurrence in integer modular arithmetic for \(B=17,\ p=13873,\ M=2311\) gives the coefficient \(91964117\bmod p^2\), and \(h_{p-1}(S)=175729291=12667p\bmod p^2\). The Hasse invariant is \(2\). Therefore \(J=603\bmod p\), and \(\pi=1+68\delta\) gives \(\bar\pi=2\bmod\mathfrak p\), \(I_{\rm gen}=7238\bmod p\).

The full generating function \(P(u)(1+u)^{-1/2}\exp(34g(u))\) is not a solution of any nonzero linear ordinary differential equation over \(\mathbf C(u)\). After the finite elliptic coordinate cover we may write it as an algebraic factor times \(\sigma(z)^{34}\). Choose a period \(\gamma\) with nonzero quasi-period \(\eta_\gamma\), and if necessary take a multiple so that the algebraic factors return to the chosen germ. Successive continuation around this loop gives the original germ times nonzero constants and \(\exp(34r\eta_\gamma z)\), \(r\ge0\). These branches are linearly independent over \(\mathbf C\), while the solution germs of a fixed linear differential equation around a regular point have finite dimension. Formula (6) isolates hypergeometric terms but the remaining positive-degree theta section survives; a congruence at the moving index could still have a separate arithmetic explanation.

## 6. The ordinary Wronskian of the two weight-three columns

Writing \(X=x(z)^3,\ Y=x(w)^3\), their alternating tensor factors exactly:
\[
\begin{split}
 U(z)V(w)-V(z)U(w)
 ={}&108B\,\sigma(z)^{17}\sigma(w)^{17}x(z)x(w)(X-Y)\\
    &\qquad{}\cdot\{5XY+8B(X+Y)-16B^2\}.
\end{split}
\]
This is a polynomial multiplication with \(U,V\) as in the six-factor note. Since \(x'=2y\), differentiation in \(z\) on the diagonal gives
\[
 U'V-UV'=648B\,\sigma^{34}x^4y(5x^6+16Bx^3-16B^2).
\]
The generic kernel is symmetric in the two input variables: \(R(1/t)=-R(t)\) and \(\ell(-1)=0\). Therefore the entire alternating tensor pairs to zero with it, exactly. In (1) the first radial difference changes sign upon simultaneously exchanging the two columns and sending \(j\) to \(n-j\); the multiplier \(B_{n-j}=-B_j\bmod p\) changes sign too. The nonzero single-prime value thus cannot be recovered by retaining just this ordinary Wronskian.
