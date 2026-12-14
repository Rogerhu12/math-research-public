# R4651 — The fixed CM theta quotient has the full inert valuations of the rational Fermat period and transports its first digit across positive weights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-fixed-cm-theta-quotient-has-the-full-inert-valuations-of-the-rational-fermat-period-and-transports-its-first-digit-across-positive-weights.md)。以下保留全部证明正文。

# The fixed CM theta quotient has the full inert valuations of the rational Fermat period and transports its first digit across positive weights

Fix \(q=19\) or \(37\), \(K=\mathbf Q(\sqrt{-3})\), and the cubic character \(\nu\) of [the divided classical theta test](../notes/2026-12-14-one-divided-classical-cm-theta-value-on-fixed-elliptic-curves-tests-the-original-fermat-digit-at-every-large-inert-prime.md), ordered so that \(L(D\nu,1)=0\) and \(L(D\bar\nu,1)L(D,1)\ne0\). Write \(d=D/\sqrt{N}\) and \(w=\theta(\nu)\). For positive \(6\mid s\) write \(g_{+,s}=\theta(D^s\nu)\) and \(g_{-,s}=\theta(D^s\bar\nu)\). These are equivalently the two theta rows with coefficients \(\nu((a))a^s,\nu((a))\bar a^s\), respectively. Let \(r_q(s)\) be the [signed rational extreme](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md). We use both fixed old compact matrix units \(P_-,P_+\) of [the divided toric test](../notes/2026-12-14-the-first-coordinate-of-the-crystalline-fermat-gram-vector-detects-the-inverse-rubin-value-by-a-divided-cm-period.md) as geometric functionals on the same framed CM curves; their choice and the common degree normalization are specified below. Form the algebraic quotient
\[
                  R_s=P_-(g_{-,s})/P_+(g_{-,s}).
\]
There is a fixed finite exceptional set of rational primes. For all sufficiently large \(6\mid s\) both entries are nonzero, \(R_s^3\in K\), and for **every** inert \(\ell\) outside that set, at every place of the joint fixed coefficient field above \(\ell\),
\[
                        v_\ell(R_s)=v_\ell(r_q(s)).                       \tag{1}
\]
At \(s=p+1\) for a sufficiently large inert \(p\), the unnormalized number \(J_{q,p}\) in the divided classical theta test is nonzero and has exactly \(v_p(r_q(p+1))\) as its marked valuation. In particular this is a characteristic-zero identification of the full valuation in the chosen fixed field.

There is also a comparison between *different* weights on the original rational sequence. For every sufficiently large inert \(\ell\), simultaneously for \(1\le m<\ell\), put \(s=m(\ell+1)\). Then \(r_q(s)\in\ell\mathbf Z_{(\ell)}\) and
\[
       \left(\frac{r_q(m(\ell+1))}{\ell}\right)^2
          \equiv m^2\left(\frac{r_q(\ell+1)}{\ell}\right)^2
                      \pmod\ell .                                        \tag{2}
\]
Thus one can use **any** of these positive classical weights to detect the original first digit at \(\ell\); every denominator period required in this range is a unit. The square allows the signed rational conventions at distinct weights without identifying their signs.

## The holomorphic torus character and the old compact vectors

Use the split modular curve, with the standard embedding of \(K\) for the holomorphic CM evaluation, and the toric factors in the convention \(L(1/2,\pi_K\otimes\Omega)\). The two characters are
\[
                         \Omega_\pm=d^{s+1}\nu^{\pm1}.
\]
Their restriction to rational ideles is the inverse central character \(\epsilon_K\) of the theta rows. On finite old units their values are exactly those of \(d\nu^{\pm1}\), since \(6\mid s\) and the unit part of \(D\) has order dividing six. At infinity they cancel the holomorphic weight \(s+1\) on the selected CM torus, just as \(d\nu^{\pm1}\) does in weight one. The quotient of finite ideles of \(K\) by principal ideles is represented by units since \(K\) has class number one. The finite torus sum in each period is consequently the same finite old operator used for the framed weight-one tests. The finite-root factors compensate the action of the global units, since \(s+1\equiv1\bmod6\).

More explicitly, choose the CM curve \(E_0\) of maximal order and its differential over \(K\). At \(q\) use first one fixed midpoint lattice change from the conductor-two newvector, and then compact matrices of \({\rm GL}_2(\mathbf Z_q)\); at \(3\) use the lattice \(\mathfrak o_{K_3}\) term with its compact matrices. The further torus representatives are units. Taking a common central multiple to clear denominators, every term in the two resulting operators has the **same positive isogeny degree** \(d_0\): the midpoint determinant valuation is the one noncompact valuation in this construction, and all the other matrices have unit determinant. The same central multiple and the same midpoint are used for both signs. Character projectors and a single compact translate giving nonzero matrix units can be taken over \(K\). All frames on the quotients are defined by pullback to the chosen original differential. Use the coefficient \(b_i/d_0\) with \(b_i\) the coefficient of the corresponding finite signed term. This gives \(P_-\) of the divided classical theta test exactly; use the same convention for \(P_+\). The passage to the unitary class-sum realization of a holomorphic form in weight \(s+1\) has a single period and determinant scale common to both sums: the frames are obtained by pullback, the isogeny degrees agree and the archimedean vector is identical. Thus this passage does not change \(R_s\); it also preserves exact vanishing of a single period. All values here are algebraic in a fixed finite old division field \(F/K\), enlarged once if necessary.

At \(q\) the two inducing characters of \(g_{-,s}\) have the two different nontrivial cubic unit characters. On the finite principal type take the difference between the diagonal-character and Borel-character projectors for each sign. In the induction ordering matching that Borel the difference gives the one character vector on the open orbit, supported on unit slopes in the induced model. A torus translate of nonzero valuation difference has disjoint support. On the units the normalized matrix coefficient is the inverse integrating character. Hence the raw local matrix coefficient integral divided by the norm of the vector is just the volume of the projective units, for both signs, with no dependence on the unramified inducing parameters. The squared norm ratio of the two compact moves on the common midpoint line is a fixed strictly positive algebraic number: the midpoint line is the sole diagonal-invariant line in the fixed finite type, which has an invariant Hermitian form unique up to scalar. These descriptions, including the possible interchange of the induction orderings, are the compact tests proved in the divided toric test above. The \(g_{+,s}\) representation likewise has these unit types.

At \(3\) the two colors have identical local character. Both theta series have the same principal type induced from one unramified and one quadratic unit character, up to an unramified twist. The chosen character vector is supported on the unit orbit in the flag model. In the basis \(1,\delta=\sqrt{-3}\), a unit \(a+b\delta\) has bottom row \((b,a)\) with \(a\) a unit, while \(\delta(a+b\delta)\) has bottom row \((a,-3b)\) in the complementary residue line. Hence the odd coset of the torus does not contribute; the unit orbit gives a nonzero integral. This is unchanged by the unramified twist, including the two parities of \(s/6\). The infinite test is the holomorphic lowest-weight vector on both sides, and the other finite tests are unramified spherical tests. This verifies the local conditions on the split algebra where the modular points are evaluated.

## The four genuine central factors and the global phase

Write \(L_s^\xi=L_K(D^{2s+1}\xi,s+1)\) and \(L_0^\xi=L_K(D\xi,1)\). Multiplication of the two base-change characters by the indicated \(\Omega\), followed as needed by conjugating the ideals, gives
\[
\begin{array}{c|cc}
 &\Omega_-&\Omega_+\\ \hline
 g_{+,s}&L_s^1L_0^\nu&L_s^{\bar\nu}L_0^1\\
 g_{-,s}&L_s^\nu L_0^1&L_s^1L_0^{\bar\nu}.
\end{array}
\]
In particular \(P_-(g_{+,s})=0\) exactly. The two high central factors in the second row are nonzero for all sufficiently large allowed \(s\) by the bounded-conductor, positive-sign nonvanishing used in the signed extreme formula, from [Greenberg, Theorem 1](https://doi.org/10.1007/BF01388657). The preceding local tests therefore give both nonvanishings claimed for \(g_{-,s}\).

Define \(\beta_q=L_0^{\bar\nu}/L_0^1\), \(A_\nu(s)=L_s^\nu/L_s^1\), and
\[
              E_s(q)=\prod_{\lambda\mid q}
                 \bigl(1-D(\lambda)^{2s+1}/q^{s+1}\bigr)
                 \quad(s\ge0).
\]
Here \(D(\lambda)\) denotes the value on the ideal \(\lambda\), and \(s=0\) has its literal meaning. Divide the two Waldspurger formulas on the **same** vector system \(g_{-,s}\), using [Cai–Shu–Tian, §2, equation (2-1)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf). The global adjoint and newform norm cancel. The archimedean and \(3\)-factors agree, and the normalized good local integrals are one. At \(q\) the unnormalized local integrals agree after division by the squared norm, so the global \(L\)-values in the ratio are the \(q\)-deleted ones. In the numerator only \(L_0^1\) needs deletion, in the denominator only \(L_s^1\). With a single fixed positive algebraic constant \(c_q\) from the compact norms,
\[
 R_s\bar R_s=c_q\frac{E_0(q)}{E_s(q)}\,\frac{A_\nu(s)}{\beta_q}
       =\frac{9c_q}{q\beta_q^2}\,
          \frac{E_0(q)}{E_s(q)}\,r_q(s)^2.                              \tag{3}
\]
The second equality uses the signed rational extreme formula. The fixed ratio \(\beta_q\) is an algebraic nonzero number: the old CM central values are algebraic after their CM periods and the two curves are related by a fixed algebraic cubic twist. The bar on the left is complex conjugation of the algebraic evaluation.

To separate the two marked valuations in (3), use the actual CM marking action. Over \(K\), Galois on the torsion of \(E_0\) commutes with its full CM ring, hence acts on a full compatible old frame through \(\widehat{\mathfrak o}^{\,\times}\). It fixes the chosen differential, the finite operator coefficients in \(K\), and the rational Fourier coefficients of \(g_{-,s}\). At the translated, isogenous points it carries the quotient differential to the quotient differential, by the pullback convention. It therefore acts on each finite sum by left torus translation of its unit variable, before the fixed right matrix unit. Substitution in the sum multiplies \(P_\pm\) by its corresponding old unit character or the reciprocal with the opposite action convention. Their ratio transforms by a power of \(\nu^2\), of order dividing three. This proves \(R_s^3\in K\). For every inert rational \(\ell\), \(R_s^3\) and its complex conjugate thus have the same valuation at the unique place of \(K\) above \(\ell\), also after prolongation to \(F\). This argument uses neither a chosen real phase for \(R_s\) nor a Galois averaging of the marked digit.

For inert \(\ell\nmid q(q-1)\) each factor of \(E_s(q)\) is a unit at \(\ell\) for **all** \(s\ge0\). Its subtracted term has norm \(1/q\) from \(K\) to \(\mathbf Q\), which is different from one in the residual norm at \(\ell\). This also gives \(E_s(q)\ne0\) in characteristic zero. Removing the finitely many places of the fixed constants in (3) proves (1).

## Transport throughout the first unwrapped interval

For an inert prime \(\ell\) write \(t=\ell+1\) and put \(H_u=(g_{+,u}-g_{-,u})/\ell\) for \(t\mid u\). This is integral by the Fourier formula, since \(a^t\equiv\bar a^t\equiv Na\bmod\ell\). At every Fourier index, including those divisible by \(\ell\), the factorization \(X^m-Y^m=(X-Y)\sum_{j=0}^{m-1}X^jY^{m-1-j}\) gives
\[
 \bar H_{mt}=m\Theta^{m-1}\bar H_t,\qquad
              \bar g_{-,mt}=\Theta^{m-1}\bar g_{-,t}=\Theta^m w .
                                                                        \tag{4}
\]
All are identities of modular forms on the fixed old curve: the weights on the two sides of each identity are \(1+mt\), since the Katz operator raises weight by \(\ell+1\). One uses the integral expansion principle as in the divided theta test. In particular no comparison across weights by dividing a supersingular Hasse zero is involved.

On the reduced supersingular divisor \(Y\) put \(B=\mathrm{KS}^{-1}(dA)|_Y\), with the same sign convention throughout. The restriction of the Katz operator on a weight-\(k\) form is \(\varepsilon k B\) times its restriction, with \(\varepsilon=\pm1\) fixed by the KS convention. This follows from the usual formula for the Katz theta operator: the connection term is multiplied by the Hasse invariant and vanishes on \(Y\); the remaining term is the logarithmic derivative of the Hasse trivialization with its weight factor. Iterating from weight \(\ell+2\) in (4) gives the factor \(\varepsilon^{m-1}m! B^{m-1}\) for both terms, in addition to the explicit \(m\) on \(H_t\). The factor is nonzero for \(m<\ell\). All the CM reductions lie in \(Y\); all their \(B\)-values are the same \(d_0 B(E_0)\) in the pulled-back frames by the isogeny calculation (10) of the divided theta test. Hence this factor can be removed simultaneously from the numerator and denominator of the period ratio.

The denominator \(P_+(g_{-,t})\) is a unit for every sufficiently large inert \(\ell\). Indeed \(\bar g_{-,t}=\Theta w\) and \((\Theta w)|_Y=\varepsilon B w|_Y\). The fixed characteristic-zero weight-one value \(P_+(w)\) is nonzero by the two low factors \(L_0^{\bar\nu},L_0^1\) and the indicated local tests, as in the divided toric theorem; its reduction is a unit outside a fixed finite set. Thus all \(P_+(g_{-,mt})\) for \(m<\ell\) are units as well. Exact vanishing of \(P_-(g_{+,u})\) makes \(P_-(H_u)=-P_-(g_{-,u})/\ell\). We have obtained, in the fixed marked field,
\[
                    R_{mt}/\ell\equiv m R_t/\ell\pmod\ell.             \tag{5}
\]
The same congruence holds at every place over \(\ell\): the data reduce compatibly at every such place and the exceptional set is fixed. It therefore also holds after complex conjugation with the two marked places interchanged. For \(t\mid u\), \(D(\lambda)^t\equiv q\bmod\ell\) and \(q^t\equiv q^2\bmod\ell\); hence \(E_u(q)\equiv E_0(q)\bmod\ell\). Take the product of (5) and its conjugate and use (3) to obtain (2). At \(t=p+1\) the identity \(J_{q,p}=-P_-(g_{-,t})\) and the denominator unit give its stated full marked valuation. By the divided theta test, valuation one suffices for finiteness of the entire usual \(p\)-primary part of the corresponding Fermat curve. These formulas leave open whether valuation one occurs for infinitely many inert primes.
