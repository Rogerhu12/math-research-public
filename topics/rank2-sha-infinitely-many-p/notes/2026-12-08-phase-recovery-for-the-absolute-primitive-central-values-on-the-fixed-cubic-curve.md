# Phase recovery for the absolute primitive central values on the fixed cubic curve

Let \(D:y^2=x^3-648\). Use the primitive row \(H_D(n)\) in [the certified two-curve jets](2026-12-08-two-fixed-jet-determinants-of-the-cubic-packet-and-every-positive-even-diagonal.md), formula (3), and the [fixed unary theta sections](2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md). For every integer \(k\ge1\),
\[
                H_D(6k)=2r_k^2,\qquad r_k\in\mathbf Q^\times .       \tag{1}
\]
The value \(r_1\) can be taken to be \(136080\). A single theta section, in one rational normalization and one fixed differential system, specifies a coherent choice of all \(r_k\). This is a statement about each absolute primitive value, including its valuations away from the study prime. It is stronger than a squareclass statement over an unspecified algebraic number field, or a quotient by a second central value. We give the phase determination, since taking square roots of algebraic Dirichlet values individually would not suffice.

## The first nonvanishing jet and its period

Write \(\delta=\sqrt{-3}\), \(K=\mathbf Q(\delta)\), \(\mathcal O=\mathcal O_K\), \(s^2=3\sqrt3\), and \(\phi_D\) for the original Hecke character. In this note \(u_n\) denotes the numerator row \(u_{1,n}=(\mathcal L^nP)(-1,0,0)\) of the linked unary construction. One can choose its full finite function \(a\) with spherical components \({\bf1}_{\mathbf Z_v}\) outside 2 and 3. The denominator of the support \(M\) and the period \(B\) of \(a\) may thus be taken to have no other prime factors. Write
\[
 F_a(X)=e^{-X^2/(8\pi)}\sum_{t\in M^{-1}\mathbf Z}
               a(t)e^{-\pi s^2t^2+stX}.
\]
The sum uses precisely the primitive dyadic row and the ramified triadic vector; the values \(a(t)\) can be chosen real.

The same two finite vectors and the same Yang normalization in the cited result work for \(6\mid n\). The original splitting character \(u=\phi_{D_0}/\sqrt N\) has sixth-root values on compact finite units. At 3 its value on the uniformizer satisfies \(u_3(\delta)^2=u_3(-3)=\epsilon_{K,3}(-3)\), so \(u_3^{12}=1\) there. At 2 its uniformizer value is \(-1\), and the dyadic primitive twist is unchanged in the odd power \(2n+1\). At good inert places the character is unramified with uniformizer value \(-1\). At split places the standard finite vector works for all unramified values. The infinity sign in the local dichotomy is unchanged for the even \(n\) in question. The archimedean norm and index are still \((4\pi)^{n/2}/\sqrt{n!}\) times the \(n\)-th Hermite function. Thus the same constant \(C_D>0\) gives
\[
 L_K(\phi_D^{2n+1},n+1)=C_D(4\pi)^n F_a^{(n)}(0)^2/n!
                       \quad (6\mid n).
\]
Here all finite Euler factors and the source normalization are as in the linked paper, and \(F_a^{(n)}(0)\) is real.

In fact \(F_a^{(n)}(0)=0\) for \(6\nmid n\). For a rational unit \(\gamma\in\mu_6\), the global theta functional is invariant under its rational Weil action. On the finite vector the compact torus acts by the same character as at \(n=0\). On the archimedean Hermite eigenvectors the ratio to the \(n=0\) eigencharacter is \(\gamma^n\) or \(\gamma^{-n}\), according to orientation. At zero the product of the *characters*, independent of the vanishing of the evaluated theta sum, is one since the character used in the lift is automorphic. Orthogonality under \(\mu_6\) gives the assertion. The original weight-two value is zero and the certified original \(H_D(6)=37035532800\) is nonzero. Thus \(F_a\) has exact order six at \(X=0\).

Take \(\Omega_D>0\) in \(\Lambda_D=\Omega_D\mathcal O\), for \(dx/(2y)\), as in the primitive row. For \(E:y^2=x^3+1\) choose \(\tau^6=-648\); scaling coordinates by \(\tau^2,\tau^3\) gives \(\Lambda_E=\tau\Omega_D\mathcal O\). In the notation of the unary construction write \(P_{\rm per}=2\pi sB,\ Q_{\rm per}=2\pi i M/s\). The ratio \(Q_{\rm per}/P_{\rm per}=M\delta/(9B)\) has denominators supported at 2 and 3. We may therefore take the scale of the cover to be
\[
       c=\frac{h_0P_{\rm per}}{\tau\Omega_D},
\]
where \(h_0\) is a positive integer supported at 2 and 3, chosen sufficiently divisible that \(c\Lambda_E\) is a sublattice with even line degree and trivial semicharacter, as in the unary construction. Indeed \(h_0\mathcal O\subset2(\mathbf Z+\mathbf Z M\delta/(9B))\) for such a choice. The index of the sublattice is supported at 2 and 3. The polynomial \(P\) over \(\overline{\mathbf Q}\) and the common sigma section \(S\) then give \(F_a(cz)=C S(z)^d P(x(z+z_0),y(z+z_0))\) and \(F_a^{(n)}(0)=C c^{-n}u_n\).

For \(6\mid n\) the primitive normalization is
\[
 H_D(n)=6n!(2\pi/\sqrt3)^n\, f_D\Omega_D^{-2n-1}
                    L_K(\phi_D^{2n+1},n+1),\qquad f_D=72 .
\]
Consequently the power per index in \(H_D(n)/u_n^2\) is \(8\pi^2/(\sqrt3\Omega_D^2 c^2)=2\tau^2/(9h_0^2 B^2)\). Its sixth power is the square of a nonzero *rational* number
\[
       b=-648\left(\frac{2}{9h_0^2B^2}\right)^3,\qquad
 \frac{H_D(6k)}{H_D(6)}
    =b^{2(k-1)}\left(\frac{u_{6k}}{u_6}\right)^2.                  \tag{2}
\]
The actual \(H_D(6k)\) are rational, and formula (2) of the cited two-curve result R1380 gives \(v_{13}H_D(12j)=2(1+v_{13}j)\) for \(j\ge1\) and \(v_{13}H_D(12j+6)=0\) for \(j\ge0\). These are the two required progressions and prove nonvanishing for every positive \(k\). Up to this point (2) only shows that the squares of the normalized algebraic coefficients are rational. Determining the coefficient field itself requires the following argument.

## Recovery of a finite vector from the squares of its Hermite coefficients

Let \(a,b'\) be real finite Schwartz functions whose spherical factors outside 2,3 are \({\bf1}_{\mathbf Z_v}\). They need not factor separately at 2 and 3. We evaluate them on \(\mathbf Q\subset\mathbf A_f\). Suppose the Hermite coefficients of both corresponding functions \(F\) vanish off \(6\mathbf Z\), and
\[
          F_a^{(n)}(0)^2=F_{b'}^{(n)}(0)^2\quad(n\ge0).
\]
We show \(b'=a\) or \(b'=-a\). All Fourier transforms here use one rational global additive character, with archimedean factor \(e^{2\pi i t}\), and the corresponding self-dual measures. For the finite Wigner transform use
\[
 W_a(x,z)=\int_{\mathbf A_f}a(x+y)\overline{a(x-y)}\,
                                 \psi_f(zy)\,dy .
\]
Changing the sign of the second argument in both transforms has no effect on this argument. The reality of \(a\) makes this transform unchanged under \(z\mapsto-z\). At any \(v\nmid6\) its factor is \({\bf1}_{\mathbf Z_v^2}(x,z)\), since 2 is a unit. It is Schwartz at 2 and 3. Use the identification \(\alpha=x+\delta z/18\in K\); then
\[
                       N\alpha=x^2+z^2/108 .
\]
Outside 2 and 3 the displayed coordinate lattice is exactly \(\mathcal O_v\).

First, \(W_a(\gamma\alpha)=W_a(\alpha)\) for \(\gamma\in\mu_6\). One can see the claim at the level of the *finite vectors*, without inferring local equivariance from equality of a single theta value. For the rational rotation \(\gamma\), apply the invariant global theta functional to every archimedean Hermite eigenvector. It shows that the generating function of the finite vector \(\omega_f(\gamma)a\) has coefficients multiplied by the inverses of the respective archimedean eigencharacters. On \(6\mathbf Z\) these are a single scalar of absolute value one; all other coefficients are zero. The map \(a\mapsto F_a\) is injective: after multiplying by \(e^{X^2/(8\pi)}\), imaginary \(X\) gives a convergent Fourier series separating every rational index \(t\), and the rationals are dense in \(\mathbf A_f\). Hence \(\omega_f(\gamma)a\) is that scalar times \(a\). The Wigner transform is unchanged by such a scalar. Its covariance under the linear symplectic action follows from the Schrödinger translation and modulation relations (or by applying these relations to the matrix coefficient of a Weyl operator). With the convention above the momentum corresponding to displacement \(x\) and frequency \(z\) is \(z/2\); a simultaneous reversal of its sign conjugates the rotation. In the rational CM basis the corresponding element is \(\delta x+(-1/3)z/2=\delta\alpha\), giving exactly the indicated \(\mu_6\) action. Since \(\mu_6\) is stable under conjugation the orientation does not affect the invariance. The same argument applies to \(W_{b'}\).

For \(-1<r<1\) combine the squares of the Hermite coefficients with \((4\pi r)^n/n!\). The Mehler sum for the normalization \(H_{n+1}(t)=tH_n(t)-nH_{n-1}(t)/(4\pi)\) gives, up to \((1-r^2)^{-1/2}\), the sum over \(l,m\in\mathbf Q\) of
\[
 a(l)a(m)\exp\big[-2\pi s^2(Tx^2+T^{-1}y^2)\big],
 \qquad x=(l+m)/2,\quad y=(l-m)/2,\quad T=(1-r)/(1+r).
\]
The individual summands with absolute values of the Hermite products are controlled on \(|r|<1\) by Cauchy–Schwarz and the diagonal positive Mehler kernel. The finite rational lattices and Gaussian decay therefore justify the summations. Apply Poisson summation in the rational variable \(y\). The transform at infinity of the Gaussian is \(\sqrt{T/(2s^2)}\exp[-\pi T z^2/(2s^2)]\). The result, after a nonzero factor independent of the finite vector, is
\[
                 \sum_{\alpha\in K} W_a(\alpha)
                                 e^{-2\pi s^2 T\,N\alpha}.          \tag{3}
\]
This argument is equivalently a finite Fourier transform in each period of \(y\) and the ordinary Gaussian Poisson formula. In particular equality of the componentwise squares implies equality in (3) for every \(T>0\). After a common integer dilation supported at 2,3, both supports lie in \(\mathcal O\). By uniqueness of power series in \(e^{-cT}\), their sums over every integral norm shell agree.

In this setting the norm-shell sums recover the entire finite Wigner transforms, including the old nonunit strata. Lay out the argument for their difference \(W\), incorporating the common dilation. At the old places \(W\) is locally constant on \(K_2\times K_3\), and at other places it has the factor \({\bf1}_{\mathcal O_v}\). It is invariant under multiplication by all six global units and under conjugation. Fix any old pair \((x_2,x_3)\) of local integers of respective valuations \(A,B_3\), both finite. The rational prime 2 is inert and the prime 3 is ramified. Multiplying by \(2^{-A}\delta^{-B_3}\) gives two local units (the factor from the other old prime is a unit). In the following argument the periods of local constancy can be arbitrarily fine. Choose a residue class of generators modulo a \(2,3\)-primary modulus which approaches these two units as closely as needed, simultaneously by the Chinese remainder theorem. By the ray class theorem (or Chebotarev), this class contains a prime ideal of residue degree one, lying over a rational split prime \(\ell\nmid6\). More explicitly apply the theorem to the ray class of an integral lift of those two units, discard the zero-density degree-two primes, and use \(h_K=1\) to choose a generator \(v\) with the prescribed residues up to a common global unit. The integer \(2^A\delta^{B_3}v\) now approaches the original two coordinates for \(W\). Every integral element of norm \(2^{2A}3^{B_3}\ell\) belongs to its orbit under conjugation and multiplication by \(\mu_6\): the two old prime ideals are unique, and at \(\ell\) exactly one of the two conjugate prime ideals occurs. Every element of the shell therefore has the same value of \(W\). Its sum being zero, that value is zero. Old pairs with a zero local coordinate follow by local constancy. Values outside the support vanish by construction. This proves \(W_a=W_{b'}\) on the full finite phase space. It uses both nonsplitting statements; at an old split prime a fixed norm could have several inequivalent distributions between its two valuations.

Inverse Fourier transformation in \(z\), then the invertible linear change \((x,y)\mapsto(x+y,x-y)\) on \(\mathbf A_f^2\), recovers
\(a(l)\overline{a(m)}=b'(l)\overline{b'(m)}\) everywhere. Choosing one nonzero value proves the asserted common sign. The argument has not transported a \(p\)-adic valuation across distinct coefficient places.

## The rational line and the fixed squareclass

Let \(\sigma\in G_{\mathbf Q}\). Replace \(P\) by its coefficient conjugate \(P^\sigma\), keeping the complex sigma function, variable, fixed rational differential system and the point \((-1,0)\). Thus the new derivatives in the invariant \(z\) coordinate are exactly \(\sigma(u_n)\). At degree six normalize the new section by a scalar so that its \(X\)-derivative equals \(F_a^{(6)}(0)\); the scale exists by the nonzero certified value. By (2), by the rationality of \(b\), and by the vanishing off \(6\mathbf Z\) (including degree zero on this row), the new section in \(X\) has real derivatives and their squares are equal to \(F_a^{(n)}(0)^2\) at every degree. The two sections transform under the same reduced elliptic multiplier on \(c\Lambda_E\): the replacement of \(P\) only changes the elliptic numerator.

For completeness the normalized conjugate is itself \(F_{b'}(X)\) with real finite \(b'\) and spherical components outside 2,3. Choose a rectangular sublattice of \(c\Lambda_E\) with periods \(P',Q'\) given by positive \(2,3\)-smooth multiples of \(P_{\rm per},Q_{\rm per}\). This is possible from the support of the preceding lattice index. Write \(P'=2\pi s B'\), \(Q'=2\pi i M'/s\), \(B',M'\) positive \(2,3\)-smooth integers. The semicharacter on this sublattice is trivial. Multiplying a section by \(e^{X^2/(8\pi)}\) makes it \(Q'\)-periodic. Its Fourier coefficients, indexed by \(t\in (M')^{-1}\mathbf Z\), have the form \(b'(t)e^{-\pi s^2 t^2}\); translating by \(P'\) forces \(b'\) to be periodic with period \(B'\), precisely as in the shift-and-clock construction. The reality of the derivatives implies \(F(\bar X)=\overline{F(X)}\); uniqueness of the Fourier expansion then gives real \(b'\). Extend the finite table to \(\mathbf A_f\) via the old residue function and the spherical factors elsewhere. The result just proved applies and gives \(b'=a\) or \(b'=-a\). The already equal nonzero sixth derivatives fix the positive sign. It follows that every \(\sigma\) fixes every \(u_{6k}/u_6\).

In fact \(P/u_6\), as a function on \(E\), is defined over \(\mathbf Q\): equality of the entire conjugate sections, divided by their degree-six normalizations, implies equality of the rational functions after cancelling \(S^d\). Thus the Galois orbit of this normalized global numerator spans one rational line. Its underlying section has zero mass, so passage to the Galois span supplies no rank-zero mass. Evaluating (2) and using \(37035532800=2\cdot136080^2\) proves (1), with the rational choice
\[
                 r_k=136080\,b^{k-1}\,u_{6k}/u_6.
\]
Away from finitely many denominator primes this choice is integral, since the coefficient derivation, the base point, and the normalized polynomial are defined over fixed localizations of \(\mathbf Z\). In particular for **every** rational prime \(q\),
\(v_q H_D(6k)\equiv v_q(2)\pmod2\), including primes at which a chosen presentation of the polynomial or of \(b\) has a denominator. The identity determines the parity, not the size of \(v_p(r_{(p-\epsilon_K(p))/6})\) at infinitely many study primes.
