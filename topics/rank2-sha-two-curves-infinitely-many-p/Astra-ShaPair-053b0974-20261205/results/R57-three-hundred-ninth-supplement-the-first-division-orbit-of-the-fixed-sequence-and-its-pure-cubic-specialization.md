# The first division orbit of the fixed sequence and its pure cubic specialization

**R57 Supplement 309. Proved intermediate comparison; G1 and G2 remain open.** Full draft read by root and independent reviewer (17253 UTF-8 bytes, SHA256 242a05c3e9465bf0c9e3eda9a754ac8b305fb92c26b0c9c2db28aa52c0164386). This registered version spells out both the old modulus change and the local pure-series convention. No numerical input.

Write \(E:y^2=x^3-Dx\), \(D=d^2\), \(d=137,219\), and retain the complete original marked packet \(Q=\Omega c/f,\ a_Q=\bar\varepsilon_d(c)/(4f)\) of R303–305. Here \(K=\mathbf Q(i)\), \(f=8d\), \(\psi((x))=\varepsilon_d(x)x\), and \(\Omega>0\) is the real period generator. Let \(p\equiv3\bmod4\) be sufficiently large, good and outside the fixed old exclusions of R280–282. The chosen embedding at \(p\) includes all the fixed coefficients in an unramified field. Write \(q=p^2,\ N=q-1,\ M=N/4,\ v(p)=1\) and \(\omega:\mathbf F_q^\times\to\mu_N\) for the Teichmüller character, compatible with \(i\). Write \(s_d(p)=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\) with the usual Kummer conditions. Let \(S_n\) be exactly the fixed sequence of R305, including both Hadamard terms. Define
\[
 n_h=(p^{2h+1}+1)/4,\qquad k_h=2n_h,\qquad
 L_h=2p(1+q+\cdots+q^{h-1})\quad(h\ge1).
\]
In particular \(k_h/M=L_h+2/(p-1)\).

There is a finite integer \(e_d(p)\ge0\) satisfying
\[
 s_d(p)\le 2+e_d(p),\qquad
 \min(2h-1,v(p^{L_h}S_{n_h}))=\min(2h-1,e_d(p))\quad(h\ge1).
 \tag{1}
\]
All the displayed normalized coefficients are integral. The integer \(2+e_d(p)\) is the value-valuation of the existing original pure-weight analytic row \(\mathcal S_{R_c}(W)\) at \(W=2/N\), in the strict Honda normalization below. The earlier fixed three-derivative Fourier tester for the first curve is recorded in mother R1082, blob d4c3fc65a6bd84f95c744cf8c33e226adb6f2d7d. For the prior integral-depth bounds see [the source-priority record](../notes/source91-actual-sync-and-read-scope.md): mother R1082 blobs dbda48dc9d1cb211ed9105cc30cf6d645c62c836, b3eb26761352263d126a933888a9e74a04b12c93 and 4ec5e805 R2 blob faf2508a1b5eccd4f5758a9c18445946842d1311. We define the needed local series below; no unpublished pure-family result is used. Here the additional comparison concerns this same point of the pure family and the high indices of the fixed mixed-digit sequence.

For example \(s_d(p)\ge4\) requires \(p^{2p}S_{(p^3+1)/4}\in p\mathcal O\) and \(p^{2(p^3+p)}S_{(p^5+1)/4}\in p^2\mathcal O\). Failure of either requirement gives \(s_d(p)\le3\), hence trivial whole \(\Sha(E/\mathbf Q)[p^\infty]\) by the rank-two, parity and Cassels–Tate argument of R280. The ground mixed digit remains \(2K_{2p,3}\equiv S_{(p+1)/4}\bmod p\) by R305. The point \(W=2/N\) is a unit in the \(p\)-adic weight coordinate. Its nonzero value gives no upper bound of three on its valuation as \(p\) varies.

## Poles in the first division orbit

Use \(w=x^{-1/2}=z+O(z^5)\), \(s=w^4\), \(\Delta=1-Ds\), \(y=-w^{-3}\sqrt\Delta\). Write \(F=z/w\) for the formal logarithm divided by \(w\), and \(Z=w\zeta(z)\) for the Laurent primitive of R305. Their coefficients are \(\binom{2j}{j}D^j/(4^j(4j+1))\) and \(-\binom{2j}{j}D^j/(4^j(4j-1))\), respectively. Denote the old algebraic functions by \(A=U_0=\sum a_Q\phi_Q,\ U_1=\sum a_Qs_Q\phi_Q,\ U_2=\sum a_Qx_Q\phi_Q,\ B=yU_1,\ C=xU_2\). In particular \(A=O(w^4),\, U_1=O(w^3),\,U_2=O(w^2)\) in the unramified integral ring, by the original rank-two constant and the Gaussian characters in R305. Then
\[
 H_*=\frac{A(Z^2+1)-2sZ B/\sqrt\Delta+2sC}{\sqrt\Delta F},\qquad
 J=\frac{AZ-sB/\sqrt\Delta}{\sqrt\Delta F}.
\]
Writing \(h_i,j_i,l_i\) for the coefficients of \(H_*,J,J\log F\), the sequence is \(h_{2n}-2 Z_n(j_n+(4n-1)l_n)\).

The chosen cover is \(E'=\mathbf C/(f\Omega\mathbf Z[i])\to E\) with differential pulled back from \(E\). Fix \(P_0=f\Omega/p\in E'[p]\) and put \(P_a=[a]P_0,\ w_a=w(P_a),\ s_a=w_a^4\), where \(w\) uses the formal isomorphism of the two curves at zero. Write \(w_0=w(P_0),s_0=w_0^4\); the subscript zero denotes the chosen primitive point, not the point at infinity. Each of the \(M\) distinct \(s_a\)'s occurs four times. They all have valuation \(1/M\) and are zeros of \(F\), by the height-two Lubin–Tate group and the logarithm at torsion. Moreover
\[
 s_a F'(s_a)=1/(4\sqrt{\Delta(s_a)}).
 \tag{2}
\]
Indeed \(d z/d w=1/\sqrt\Delta\), and \(z(P_a)=0\) in the \(p\)-adic logarithm.

For control beyond this orbit take the closed disc \(v(s)\ge 1/(2M)\). On its boundary the unique lowest weighted term of \(F\) has index \(M\) and valuation \(-1/2\). To check this, at \(i=M\), \(4i+1=q\) and doubling the two base-\(p\) digits of \(i\) produces exactly one carry. At any \(i\) with \(a=v_p(4i+1)>0\) there is at least one carry in the lowest digit, which is \((3p-1)/4\). If \(a=1\) the coefficient is integral; if \(a=2\) the first possible index is \(M\); if \(a\ge3\) then \(i/(2M)\ge(p^a-1)/(2N)>a\) for all the indicated large \(p\). All coefficients tend to zero on the disc after weighting. The nonarchimedean Weierstrass theorem therefore gives exactly \(M\) zeros there, counted with multiplicities, already exhausted by (2). On this boundary \(v(Z)\ge-1\) in the Gauss valuation: an index with \(p^a\mid 4i-1\) has \(i\ge(3q+1)/4\) when \(a=2\), and \(i\ge p^a/4\) when \(a\ge3\). At a first-division point the lowest term of \(Z\) comes uniquely from \(i=(p+1)/4\): its binomial coefficient is a unit, and among the indices with \(a=1\) this is the least. Consequently
\[
                    v(\zeta(P_a))=-1+p/N.
\]

Set
\[
 f(P)=A(P)(\zeta(P)^2+x(P))+2U_1(P)\zeta(P)+2U_2(P).
\]
The principal part of \(H_*\) at \(s_a\) is \(C_a/(1-s/s_a)\) with \(C_a=-4w_a^2 f(P_a)\), by (2). The formula holds even when the coefficient is zero. We have \(v(C_a)\ge-2+(2p+6)/N\). On removing these \(M\) principal parts the resulting analytic function on the closed disc has boundary Gauss valuation at least \(-2\): \(F^{-1}\) there has Gauss valuation \(1/2\), \(Z\) has valuation at least \(-1\), and each subtracted rational term also has valuation at least \(-2\). By the coefficient bound for the disc the error in \(s_0^{k_h}h_{k_h}\) from this subtraction has valuation at least \(k_h/(2M)-2\).

The terms at the half index admit a uniform bound as well. After rescaling \(s\) by an element of valuation \(1/M\), the coefficients of \(F,F^{-1}\) are integral as formal series; for \(F\) this follows from the preceding digit estimates, and \(F(0)=1\). The weighted coefficients of \(Z\) have valuations at least \(-1\). Thus \(v(j_n)\ge-n/M-1\) and \(v(l_n)\ge-n/M-1-\lfloor\log_p n\rfloor\), by the formal logarithm. Since \(4n_h-1=p^{2h+1}\), both terms in the parentheses have valuation at least \(-n_h/M-1\). Also \(v(Z_{n_h})\ge-(2h+1)\). The error they contribute after multiplying by \(s_0^{k_h}\) has valuation at least \(n_h/M-2h-2\).

Let \(\xi_a=w_a/(\omega(a)w_0)\). It lies in \(1+w_0^4\mathcal O_{\overline K_p}\): the integral CM endomorphism \([\omega(a)]\) induces the prescribed action on \(E[p]\), commutes with \([i]\), and has expansion \(\omega(a)w+O(w^5)\). In particular
\[
 v(\xi_a^{\,2p^{2h+1}}-1)\ \ge\ 2h+4p/N.
\]
Indeed the first \(p\)-th power raises \(4/N\) to at least \(4p/N>1/(p-1)\); each further \(p\)-th power gains at least one. Now
\((s_0/s_a)^{k_h}=(w_0/w_a)^{2p^{2h+1}+2}\) approaches \((w_0/w_a)^2\omega(a)^{-2p}\). The preceding two error bounds are at least \(2h-2+6/(p-1)\) for every \(h\ge1\) and all sufficiently large \(p\), since \(n_h/M=(p^{2h+1}+1)/(p^2-1)>p^{2h-1}\). Summing the \(M\) principal parts, or the \(N\) terms divided by four, gives
\[
 \mathcal T=-w_0^2\sum_{a\in\mathbf F_q^\times}\omega(a)^{-2p}f(P_a),
 \qquad v(s_0^{k_h}S_{n_h}-\mathcal T)\ge 2h-2+6/(p-1).
 \tag{3}
\]

## Evaluation of the two marked slots

In the following formulas analytic comparisons of complex values refer to their algebraic normalizations and the specified \(p\)-adic embedding; no embedding of transcendental periods is required. At \(P=P_a\) the Laurent primitive used in (3) is exactly the algebraic completed value \(e_P=\zeta(P_\mathbf C)-\bar P_\mathbf C/\mathcal A\), where \(\mathcal A=\Omega^2/\pi\). Indeed for \(m=p+1\) the difference \(\zeta([m]Y)-m\zeta(Y)\) is a rational multiplication function, by the Weierstrass addition law. On the formal disc the identity for the two convergent primitives follows from its identity of Laurent series at zero, by meromorphic continuation; its only possible poles occur over zero or \(m\)-torsion. At our point \([m]P=P\), this rational function equals \((1-m)\zeta(P)\). The same addition identity holds for the completed complex values, since the antiholomorphic linear correction is additive and the completed function is periodic. This proves equality at the actual division point.

With the convention \(\langle x,y\rangle=\exp((x\bar y-y\bar x)/\mathcal A)\), the complex marked summand is
\[
 \phi_Q(P)\big(e_P^2+x(P)+2e_Ps_Q(P)+2x_Q\big)
 =2\sum_{\lambda\in\Omega\mathbf Z[i]}
             \frac{\langle Q+\lambda,P\rangle}{(Q+\lambda)^3}.
 \tag{4}
\]
For the left side take the second derivative in \(z\) of
\(e^{-\bar P z/\mathcal A}\Theta_{Q,0}(z,P)\) at zero. Its logarithmic derivatives are \(e_P+s_Q(P)\) and \(x_Q-x(Q+P)\), and \(s_Q(P)^2=x(P)+x_Q+x(Q+P)\). For the right side apply Bannai–Kobayashi, *Algebraic theta functions and the \(p\)-adic interpolation of Eisenstein–Kronecker numbers*, Duke Math. J. 153 (2010), §1, Theorem 1.17 at \((a,b)=(0,3)\). Their doubly translated theta function carries \(e^{-Q\bar P/\mathcal A}\) whereas the displayed function carries \(e^{-\bar QP/\mathcal A}\); their ratio is \(\langle Q,P\rangle\). This supplies the complete phase in (4). Absolute convergence holds at this weight.

Write
\[
 \eta=\omega^{-2}\circ(\psi\bmod p),\qquad
 G_2=\sum_{b\in\mathbf F_q^\times}\omega(b)^{-2}
                      \exp(2\pi i\,\operatorname{Im}(b)/p).
\]
The additive character means imaginary part of any Gaussian lift modulo \(p\). For \(Q+\lambda=\Omega\gamma/f\), summation in (4) over \(P_a=af\Omega/p\) gives \(G_2\,\omega(\gamma)^2\) for \(p\nmid\gamma\), and zero otherwise. In fact the phase is \(\exp(2\pi i\operatorname{Im}(\gamma\bar a)/p)\), and putting \(b=\gamma\bar a\) changes \(\omega(a)^{-2p}\) to \(\omega(b)^{-2}\omega(\gamma)^2\). For \((\gamma,f)=1\) the old weight is \(\bar\varepsilon_d(\gamma)/(4f)\). The identity
\(\bar\varepsilon_d(\gamma)^3\omega(\psi((\gamma)))^2
=\bar\varepsilon_d(\gamma)\omega(\gamma)^2\)
uses the actual finite factor in \(\mu_4\). The four generators thus give the ideal sum exactly once. As an equality of algebraic normalizations,
\[
 \mathcal T=-2 w_0^2 G_2\, f^2
             \frac{L_{fp}(\overline{\psi^3\eta},3)}{\Omega^3}.
 \tag{5}
\]
This right endpoint is absolutely convergent and nonzero; the Euler product is taken away from \(fp\). At \(p\) the finite character is genuinely ramified. One can compute \(v(G_2)=2/(p-1)\) without a Gauss sign convention: expand each additive phase as \((1+\varpi)^{\operatorname{Tr}(\beta b)\bmod p}\), \(\varpi=\zeta_p-1,\ \beta\ne0\). After reduction the constant and linear sums vanish and the quadratic coefficient is \((q-1)\beta^2/2\). This follows by summing the powers \(b^{-2}\), \(b^{-2}\operatorname{Tr}(\beta b)\) and \(b^{-2}\operatorname{Tr}(\beta b)^2\) over \(\mathbf F_q^\times\). The coefficient field of the multiplicative roots is unramified, so possible multiples of \(p\) at the lower indices do not affect the second digit.

## The integral original character and its weight coordinate

Write \(\rho=\psi^3\eta=\psi\langle\psi\rangle^2\); in particular \(\bar\rho_p=\bar\psi_p\) on the entire Galois group. Here angle brackets denote the wild part after removing the residual Teichmüller value. With the strict Honda coordinate \(Z_H\), \(\ell(Z_H)=\sum_{a\ge0}(-p)^{-a}Z_H^{q^a}\), \(D=\ell'^{-1}\partial_{Z_H}\), choose a primitive first-layer point \(t_1\). We distinguish the strict coordinate from the rational \(w\) in (2). For units in the full norm-compatible local module put
\[
 \Lambda_3(G)=\frac{t_1^{-(N-2)}}{N}
       \sum_{a\in\mathbf F_q^\times}\omega(a)^2(D^3\log G)(\omega(a)t_1).
 \tag{6}
\]
Writing \(B_1=D\log G\), the projection in (6) extracts precisely the powers \(N-2+jN\), with \(t_1^N\) of valuation one. Hence it is integral; in characteristic \(p\), \(\ell'\equiv1\) and \(D^2 B_1\equiv\partial^2 B_1\). It follows that the reduction is
\[
 (q-1)(q-2)[Z_H^{q-1}]G'/G
          =2([Z_H^0]G'/G)^q\bmod p.
\]
The equality uses Cartier twice on the logarithmic differential. On unextended units the last power is the identity in \(\mathbf F_q\); then extend the equality linearly on the scalar-extended local module. Thus the residual functional is twice the original usual finite test, and it is primitive by the same norm-compatible \(\beta-w\) test in R280–282, transported to the strict frame. On substituting a unit endomorphism the invariant derivatives contribute its third power and the angular sum contributes its inverse Teichmüller square. The integral character in (6) is therefore precisely \(\rho\).

Apply the full auxiliary Euler system and the saturated-kernel argument of R280, R282(3)–(4) with this character. Specifically the nontrivial tame component removes local Iwasawa \(H^2\) and the valuation term; the two wild specialization maps give (6) on all local cohomology. Its residual kernel is the reduction of its integral kernel, and local Tate duality gives the usual residual Kummer annihilator. The old-prime local quotients vanish for large \(p\), the good ones remain unramified, and the good characteristic-zero Frobenius eigenvalues of \(\rho\) have absolute value \((N\mathfrak q)^{3/2}\). A central \(-1\) acts negatively on both of Rubin's error modules just as in R280. Twist the same full system on the actual division tower by \(\rho^{-1}\); its new-prime Euler polynomials are \(1-\rho(\mathfrak q)^{-1}\operatorname{Fr}_{\mathfrak q}^{-1}\). Rubin, *Euler Systems*, II 2.2.2 and 2.2.10(ii), and the CM plus-space descent of R280 consequently give \(s_d(p)\le v(\Lambda_3(R_c))\) whenever this localized value is nonzero.

Here is the change of old modulus explicitly. In the Euler-system bound \(R_c\) always denotes the original function for the minimal conductor \(f_{\min}\) of R280. Choose \(c\equiv1\bmod 8d\). In the following ideal reindexing use \(R_{c,f}\), the product for the full modulus \(f=8d\). The two moduli have the same prime support: the Gaussian conductor is generated up to a unit by \((2+2i)d\) (the level and conductor computation in R289), so \(b_0=f/f_{\min}\) is supported at 2. Each element of the kernel of the old finite character modulo \(f_{\min}\) has its entire fiber modulo \(f\) in the corresponding kernel, with no imprimitive points. Those lifts are exactly the inverse images under \([b_0]\) of the old marked point. For the individual smoothed factor \(\theta_c\) the product of \(\theta_c(Y+S)\) over \(S\in E[b_0]\) equals a nonzero constant times \(\theta_c([b_0]Y)\): their divisors agree since the divisor of the factor is a common multiple of \(c^2[0]-\sum_{T\in E[c]}[T]\) and \(c\) is prime to \(b_0\). Consequently \(R_{c,f}(Y)=\mathrm{const}\cdot R_c([b_0]Y)\). The three derivatives and the angular substitution in (6) give the multiplier \(b_0^3\omega(b_0)^{-2}\), a unit. This comparison uses logarithmic derivatives only; no assertion about the unspecified constant being norm compatible is needed.

For precision one may choose \(t_1\) on the point with complex coordinate \(-\Omega/p\) as in R282. The Néron differential and its strict Honda scale differ by a unit. The unsmoothed cubic sum over the old orbit \(b\in\ker\varepsilon_d\bmod f\) is obtained by taking two additional invariant derivatives in R282(6); the derivative of the completed first row is \(-x\), its next derivative is \(2\sum (Y+\lambda)^{-3}\). Set \(x=-(pb-fa+fp k)\) as there. Then \(\varepsilon_d(x)=1,\ x=fa\bmod p\), so the projected unsmoothed value is
\(-2(fp/\Omega)^3\omega(f)^{-2}L_{fp}(\overline{\psi^3\eta},3)\).
The smoothed log derivative multiplies this by \(c^2-c^3\omega(c)^{-2}\), because the second term is evaluated at \(ca\) and the full old orbit is permuted. This is a unit away from fixed primes as its reduction is \(c^2-c\). The optional twelfth power is also a unit. In particular (5) proves that this original Euler-system value is nonzero, and comparison of (5),(6), with \(v(t_1)=v(w_0)=1/N\), gives exactly
\[
 v(\Lambda_3(R_c))=2+v(\mathcal T)-2/(p-1).
 \tag{7}
\]

We identify the actual point on the source-priority pure-weight line. Retain its notation \(t=Z_H^N/p,\ \ell=Z_H U(t),\ U=(1-t/\tau)E(t),\ E(0)=1,\ \tau\in1+p\mathcal O\) with \(t_1^N=p\tau\). Put \(C_m=[Z_H^{Nm}]G'/G,\ C(pt)=\sum C_m(pt)^m\). At \(W=2/N\) its finite product \(R_j(W)=\prod_{l=1}^{j-1}(l-W)/(l-qW)\) simplifies to
\[
 R_j(W)=(j-1-W)(j-2-W)/(W(W+1)).
\]
Here \(qW=W+2\); the simplification holds for \(j\ge1\) and gives the stipulated \(R_0=q\) at \(j=0\). For clarity, the pure-weight convention, needed here only at this point, is
\[
 \mathcal S_G(W)=\sum_{m,l\ge0}p^{m-1} C_m\,\tau^{m+l}
 [t^l]E(t)^{-(1+NW)}R_{m+l}(W).
\]
Indeed \(U(t)=1-t+\sum_{a\ge2}(-1)^a p^{(q^a-1)/N-a}t^{(q^a-1)/N}\) is restricted integral and reduces to \(1-t\); division at its simple root gives a restricted \(E\equiv1\bmod p\). At this point \(E^{-3}\) is restricted and the simplified \(R_j\) are bounded, proving convergence. This definition expresses \(\mathcal S_G(W)\) by multiplying the coefficient of \(t^j\) in \(E^{-3}C(pt)\) by \(p^{-1}\tau^jR_j(W)\) and summing. Compute on the open neighborhood of \(\tau\), taking the branch \(t^W=\tau^W(t/\tau)^W\) with \(\tau^W\in1+p\mathcal O\). The second-derivative residue at its pole gives
\[
 \operatorname{Res}_{\tau} p^{-1} t^{-W-1}U(t)^{-3}C(pt)\,dt
      =-\tfrac12\tau^{-W} W(W+1)\mathcal S_G(W).
\]
All coefficient derivatives converge since \(E^{-3}C(pt)\) is restricted. Pull this differential back along the local branch at \(Z_H=t_1\). There \(t^W=\tau^W(Z_H/t_1)^2\), by the chosen normalization and \(NW=2\). The pullback is \(Np^{-1}\tau^{-W}t_1^2 C(Z_H^N)\,dZ_H/\ell(Z_H)^3\), with \(C(Z_H^N)=N^{-1}\sum_a(G'/G)(\omega(a)Z_H)\). In its \(a\)-term substitute \(Z'_H=\omega(a)Z_H\); the surviving factor is \(\omega(a)^2\). The local residue of \(d\log G/\ell^3\) is \(D^3\log G(\omega(a)t_1)/2\), since \(\ell\) vanishes simply there. Thus the residue equals \(N\tau^{1-W}\Lambda_3(G)/2\), proving
\[
            \mathcal S_G(2/N)=-\frac{N\tau}{(2/N)(1+2/N)}\,\Lambda_3(G).
 \tag{8}
\]
In either common frame (8) gives equality of valuations. This is a specialization of the pure-weight line; the transverse two-embedding mixed line of peer 945 R11 has different characters.

Put \(e_d(p)=v(\Lambda_3(R_c))-2\). It is a nonnegative integer since the original Mordell–Weil rank is two. Equation (7) gives \(v(\mathcal T)=2/(p-1)+e_d(p)\). In (3), \(v(s_0^{k_h} S_{n_h})=2/(p-1)+v(p^{L_h}S_{n_h})\). The latter coefficient lies in the fixed unramified field. The error in (3), less the same \(2/(p-1)\), has valuation strictly greater than \(2h-2\). The nonarchimedean triangle inequality now gives (1), even when the two valuations are both beyond the truncation. This yields actual finite tests for the original usual group. A bound \(e_d(p)\le1\) for infinitely many study primes remains open.
