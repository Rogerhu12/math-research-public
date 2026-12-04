# R1138 — The original fourth digit as a self-dual étale torsion sum

**Proved.** Work on the original \(E:y^2=x^3+17\), with \(\omega=dx/(2y)\). Let \(g\in\mathbb Q(E)\) be the actual rational primitive in R1136, with \(D_\omega g=S\); its nonempty set of poles \(\mathcal A\) comprises distinct nonzero torsion points. Each pole is simple. Choose one fixed positive rational integer \(r\) annihilating them, and put \(c_A=\operatorname{Res}_A(g\omega)\ne0\). These coefficients belong to \(K=\mathbb Q(\sqrt{-3})\): in the additive parameter relative to \(\omega\), each coefficient is the negative of the leading double-pole coefficient of \(S\). The translated \(x\) has leading coefficient one; its rotated, weighted translates, the common rational frame and the averaging denominator have all factors in \(K\). The residues are Galois-equivariant, and \(\sum c_A=0\).

Use a uniformizer at \(O\) with \(dt(O)=\omega(O)\) to normalize the leading Laurent coefficients below. For nonzero \(B\in E[r]\), let \(J_B\) be the unique function with
\[
  \operatorname{div}J_B=[r]^*([B]-[O]),\qquad J_B=t^{-1}+O(1).
\]
Existence follows because pullback on \(\operatorname{Pic}^0(E)=E\) is multiplication by \(r\). The poles are simple and supported on \(E[r]\). Define the fixed function
\[
  G_*(P)=\sum_{A\in\mathcal A} c_A J_{-A}(P).
\]
It is defined over \(\mathbb Q\), since divisor and leading coefficient commute with Galois and the residues are equivariant. Also \(J_{uA}(uP)=u^{-1}J_A(P)\) for \(u\in\mu_6\), while \(c_{uA}=u c_A\), so \(G_*\) descends to the quotient by \(\mu_6\). The \(J_B\) have distinct characters under translation by \(E[r]\). Indeed translation scales each by a scalar. If \(J_B/J_C\) were invariant for \(B\ne C\), it would descend by \([r]\), forcing \([B]-[C]\) to be a principal degree-zero divisor. This is impossible. Hence the \(J_B\) are linearly independent, \(G_*\ne0\), and its pole degree is at most \(r^2\).

## Isogeny reciprocity

Let \(\phi=[\pi^m]\) at a good ordinary split prime \(p\nmid r\), where \(\pi=\psi_E(\mathfrak p)\) reduces to the \(p\)-power Frobenius at the chosen place. Its dual \(\widehat\phi=[\bar\pi^m]\) has degree \(p^m=l\), and \(\phi^*\omega=\pi^m\omega\). Write \(H=\ker\phi\). For \(0\ne Q\in\ker\widehat\phi\), let \(K_{\phi,Q}\) have divisor \(\phi^*([Q]-[O])\) and simple-pole leading coefficient one at \(O\). These functions exist by the identification of dual isogenies with pullback on \(\operatorname{Pic}^0\). Since \((r,l)=1\), write \(Q'=Q/r\) for the unique inverse in \(\ker\widehat\phi\). For every nonzero \(B\in E[r]\),
\[
  K_{\phi,Q}(B)=-\frac{\pi^m}{r}J_{\phi B}(Q'). \tag{1}
\]
To prove this, apply tame-symbol reciprocity to \(f=K_{\phi,Q'}\) and \(j=J_B\). The two divisors meet only at \(O\), where both functions have a normalized simple pole, so the tame symbol there is \(-1\). All other points of \(\operatorname{div}f\) have \(p\)-power order, whereas those of \(\operatorname{div}j\) have order dividing \(r^2\). Reciprocity gives
\[
 \frac{\prod_{[r]U=B} f(U)}
      {\prod_{U\in E[r]\setminus\{O\}}f(U)}
 =-\frac{\prod_{\phi V=Q'}j(V)}
          {\prod_{V\in H\setminus\{O\}}j(V)} .
\]
The numerator on the left is \(N_{[r]} f(B)\); its norm divisor is \(\phi^*([Q]-[O])\) since \([r]\) maps each \(\phi\)-fibre bijectively onto the indicated fibre. At \(O\) its leading coefficient is \(r\prod_{U\in E[r]\setminus\{O\}}f(U)\) because \(t([r]z)=r t(z)+O(t^2)\). The analogous norm \(N_\phi j\) has divisor \([r]^*([\phi B]-[O])\) and leading coefficient \(\pi^m\prod_{V\in H\setminus\{O\}}j(V)\). Substitution gives (1). All statements thus far are characteristic-zero identities.

Each \(K_{\phi,Q}\) has an \(H\)-translation character \(\chi_Q\). The trivial character cannot occur: an invariant function would descend by \(\phi\), with impossible divisor \([Q]-[O]\). Two distinct \(Q\) cannot yield the same character by the same ratio argument. The labeling is additive: for \(Q_1,Q_2,Q_3=Q_1+Q_2\ne O\), the quotient \(K_{\phi,Q_1}K_{\phi,Q_2}/K_{\phi,Q_3}\) has divisor \(\phi^*([Q_1]+[Q_2]-[Q_3]-[O])\), the pullback of a principal divisor, and so is invariant. When \(Q_1+Q_2=O\) use the product without the denominator. Hence these characters identify \(\ker\widehat\phi\) with \(H^\vee\). Define
\[
 e_\chi g(Z)=l^{-1}\sum_{h\in H}\chi(h)^{-1}g(Z+h).
\]
For \(0\ne Q\) the equality
\[
 e_{\chi_Q}g(Z)=l^{-1}\sum_A c_A K_{\phi,Q}(Z-A)
\]
follows by comparing residues at \(A+h\): on each side they equal \(l^{-1}c_A\chi_Q(h)\). Distinct \(A\)'s give disjoint pole orbits. A remaining constant cannot transform by a nontrivial character. At \(Z=O\) formula (1) now yields
\[
 e_{\chi_Q}g(O)=-\frac{1}{r\bar\pi^m}G_*(Q/r). \tag{2}
\]
Indeed \(\pi^m\) acts on \(E[r]\) by the chosen arithmetic Frobenius to the \(m\)th power, because both induce Frobenius on the special fibre and prime-to-\(p\) torsion specializes injectively. Since \(p\) splits in \(K\), all \(c_A\) are fixed at this place. Thus \(\mathcal A\) is permuted with its coefficients, and the sum \(\sum_A c_A J_{-\pi^m A}\) is exactly \(G_*\).

## Finite Fourier masses and the original fourth digit

Fix the integral formal-group trivialization \(\eta:\widehat E\cong\widehat{\mathbb G}_m\) over the completed maximal unramified coefficient ring \(W\), with \(\eta^*d\log(1+T)=b\,\omega\) for \(b\in W^\times\). This ordinary CM isomorphism and the power-series/measure correspondence are described in Bannai–Kobayashi, *Algebraic theta functions and \(p\)-adic interpolation of Eisenstein–Kronecker numbers*, Duke Math. J. 153 (2010), §3, [arXiv:math/0610163](https://arxiv.org/abs/math/0610163). Outside a fixed finite set \(g\) is integral on the formal disk, so its expansion in \(T\) represents a bounded integral measure \(\mu\) on \(\mathbb Z_p\), namely \(g(\eta^{-1}(T))=\int(1+T)^x\,d\mu(x)\). Hence
\[
 D_\omega^{p-1}g(O)=b^{p-1}\int x^{p-1}\,d\mu(x).
\]
The isomorphism identifies \(H\) with the formal \(\mu_l\); choose the unique \(Q_m\) for which \(\chi_{Q_m}(h)=1+\eta(h)\) on \(H\). It generates \(\ker\widehat\phi\). Orthogonality of the \(l\)th roots of unity yields the exact characteristic-zero equality
\[
 \mu(a+l\mathbb Z_p)=e_{\chi_{aQ_m}}g(O)
 =-\frac1{r\bar\pi^m}G_*(a Q_m/r)\quad (a\not\equiv0\bmod l). \tag{3}
\]
For \(m=4,\ p\ge7\) the fourth-digit formula is therefore
\[
 \boxed{\ D_\omega^{p-2}S(O)=D_\omega^{p-1}g(O)
 \equiv -\frac{b^{p-1}}{r\bar\pi^4}
 \sum_{a\in(\mathbb Z/p^4)^\times}a^{p-1}G_*(aQ_4/r)
 \pmod {p^4W}.\ } \tag{4}
\]
The representative of \(a\) is immaterial modulo \(p^4\), and nonunits contribute zero since \(p-1\ge4\). The prefactor is a unit. The same proof works for precision \(m\le p-1\). It proves a fourth-digit equivalence for the actual original central derivative and a single fixed rational function, with all \(p\)-dependence outside that function explicit.

For all large good split \(p\), the reduction of \(G_*\) is nonzero and regular at each nonzero étale \(p^m\)-torsion point. These points are distinct on reduction and its pole degree is at most \(r^2\). Thus at each level \(m\) at most \(r^2\) of the nontrivial masses in (3) can vanish modulo \(p\). The roots of a fixed reduced function bound the number of zero frequencies; this does not control cancellation in the complete sum (4).

## The finite conductor character recovers the original primitive

Write \(\Lambda=\Omega\mathcal O_K\), \((f)=\mathfrak f\) for the conductor of the actual Hecke character, and \(T=\Omega/f\). Take \(r\in\mathbb Z_{>0}\) with \(s_0=r/f\in\mathcal O_K\). On \(U=(\mathcal O_K/(f))^\times\) define the primitive finite character \(\epsilon\) by \(\psi_E((\alpha))=\alpha\epsilon(\alpha)\). Class number one and the conductor definition give this factorization and primitivity. Its values lie in \(\mu_6\), since a Hecke value generates the ideal. For \(u\in\mu_6\) one has \(\epsilon(u)=u^{-1}\). Conjugation on the curve over \(\mathbb Q\) gives \(\psi_E(\overline{\mathfrak a})=\overline{\psi_E(\mathfrak a)}\), so \((\bar f)=(f)\) and \(\epsilon(\bar\alpha)=\overline{\epsilon(\alpha)}\). Set \(\theta=\epsilon^{-1}\).

The image of CM Galois on \(E[f]\) is exactly \(\{\epsilon(\alpha)\alpha:\alpha\in U\}=\ker\epsilon\): the first description is prime-to-conductor Artin reciprocity on the torsion, and the second follows since every \(\alpha\in\ker\epsilon\) itself occurs and \(\epsilon(\epsilon(\alpha)\alpha)=1\). See Coates–Liang–Sujatha, *The Tate–Shafarevich group for elliptic curves with complex multiplication*, [arXiv:0901.3832](https://arxiv.org/abs/0901.3832), §2, for the CM character action. Its orbit on \(T\) has trivial stabilizer in the image. Every \(\beta\in U\) has the unique form \(\beta=-u^{-1}h\) with \(u\in\mu_6,\ h\in\ker\epsilon\). At \(A=\beta T\) the summand \(u\,x(hT+uZ)/6\) in the original \(S\) has double-pole coefficient \(u^{-1}/6\). As \(\epsilon(\beta)=-u\), the residue in the primitive is therefore
\[
 c_{\beta T}=C\theta(\beta)\quad(\beta\in U)
\]
for one nonzero common constant \(C\), including the rational framing of R1136. At other points the residue is zero. This verifies directly the character of the *actual* weight projection.

Put \(B_0=\Omega/r\) and \(\chi_X(B)=J_X(Z+B)/J_X(Z)\) for \(X,B\in E[r]\), with \(\chi_O=1\). This is the function construction of the Weil pairing (or its inverse, according to convention), so Rosati duality gives \(\chi_X(\beta B_0)=\chi_{\bar\beta X}(B_0)\). Define the sign convention of the following Gauss sum by the functions themselves:
\[
 e_f(\alpha)=\chi_{-\alpha T}(B_0),\qquad
 \tau=\sum_{\alpha\in U}\theta(\alpha)e_f(\alpha).
\]
The additive character \(e_f\) is primitive: if \(e_f(\delta\gamma)=1\) for every \(\gamma\), the point \(-\delta T\) pairs trivially with every \(\bar\gamma B_0\). These span \(E[r]\) and the Weil pairing is perfect, so \(\delta T=O\). For the pole coefficient of \(G_*\) at \(B=\beta B_0\) we now have
\[
 \operatorname{Res}_B(G_*\omega)
 =C\sum_{\alpha\in U}\theta(\alpha)e_f(\bar\beta\alpha)
 =\tau c_{\beta T}.
\]
For invertible \(\bar\beta\) this uses \(\theta(\bar\beta)^{-1}=\theta(\beta)\). For noninvertible \(\bar\beta\), put \(\mathfrak d=(\bar\beta,f)\). By primitivity of \(\theta\) there is a unit class \(\gamma\equiv1\bmod (f)/\mathfrak d\) with \(\theta(\gamma)\ne1\). Multiplying by \(\gamma\) fixes the additive phase, forcing the sum to vanish. The reduction maps of unit groups onto those for a divisor of the modulus are surjective by the local Chinese remainder theorem. Conjugation preserves the conductor, so noninvertibility is the same for \(\beta\). Parseval on the additive group \(\mathcal O_K/(f)\), using this vanishing off \(U\), gives \(|\tau|^2=N(\mathfrak f)\).

Since \([s_0]B=\beta T\), \(\operatorname{Res}_B((g\circ[s_0])\omega)=c_{\beta T}/s_0\). Both sides have poles only in \(E[r]\), all simple. Thus
\[
 G_*=s_0\tau\,g\circ[s_0]+C_0.
\]
We now compute the constant. Let \(\eta_\Lambda:\mathbb C\to\mathbb C\) be the real-linear extension of the quasiperiods of the Weierstrass zeta function. In the additive coordinate \(Z\), the normalized function \(J_B\) is
\[
 r\,e^{-\eta_\Lambda(-B)rZ}
 \frac{\sigma(rZ-B)}{\sigma(rZ)\sigma(-B)}.
\]
Indeed it has the required divisor and normalized pole; its period multiplier is one by the Legendre relation and \(rB\in\Lambda\) (using any lift of \(B\)). Its constant term is \(rE_1^*(-B)\) with \(E_1^*(z)=\zeta_\Lambda(z)-\eta_\Lambda(z)\). The Kronecker theta expansion identifies this function with the continuation to \(v=1\) of
\[
 E_v(z)=\sum_{\lambda\in\Lambda}\frac{\overline{\lambda+z}}{|\lambda+z|^{2v}}
 \qquad(z\notin\Lambda);
\]
see Bannai–Kobayashi, cited above, §1, especially Theorem 1.17. As \(\sum c_A=0\) and \(g(O)=0\),
\[
 C_0=G_*(O)=rC\sum_{\alpha\in U}\theta(\alpha)E_1^*(\alpha\Omega/f).
\]
For \(\operatorname{Re}(v)>3/2\), grouping the absolutely convergent series by nonzero \(\delta\in\mathcal O_K\) coprime to \(f\) gives
\[
 \sum_{\alpha\in U}\theta(\alpha)E_v(\alpha\Omega/f)
 = 6\,\frac{\overline{\Omega/f}}{|\Omega/f|^{2v}}
 L_{\mathfrak f}(\bar\psi_E,v).
\]
In fact the six unit associates contribute identical values since \(\theta(u)=u\). Continuation to \(v=1\) proves \(C_0=0\): the CM \(L\)-function is \(L(E/\mathbb Q,v)\), up to the harmless choice of conjugate and the imprimitive factors, and positive Mordell–Weil rank gives \(L(E/\mathbb Q,1)=0\) by the analytic-rank-zero implication of Coates–Wiles (also Gross–Zagier–Kolyvagin). This uses the already proved rank bound of the original curve and no \(p\)-adic regulator assumption.

Finally, \(g\circ[s_0]\) is rational over \(\mathbb Q\): its definition over \(K\) is stable under conjugation because \(\bar s_0/s_0\in\mu_6\) and \(g\) is \(\mu_6\)-invariant. Consequently \(s_0\tau\in\mathbb Q^\times\), as the ratio of two nonzero rational functions defined over \(\mathbb Q\) which is a constant. Its complex absolute value is \(r\), by the Gauss sum norm. Thus \(G_*=\pm r\,g\circ[r/f]\). There is a fixed sign \(\delta\in\{\pm1\}\) such that
\[
 \mu(a+p^m\mathbb Z_p)=\frac{\delta}{\bar\pi^m}\,
 g(aQ_m/f)\qquad(a\not\equiv0\bmod p^m)
\]
and, in particular,
\[
 \boxed{\ D_\omega^{p-2}S(O)\equiv
 \frac{\delta b^{p-1}}{\bar\pi^4}
 \sum_{a\in(\mathbb Z/p^4)^\times} a^{p-1}g(aQ_4/f)
 \pmod {p^4W}.\ } \tag{5}
\]
Division by \(f\) in (5) takes place in the étale kernel, where it is invertible. Its prefactor is a \(p\)-adic unit. No numerical sign is asserted or needed for the valuation. This formula retains the original primitive on the opposite torsion axis. The lower bound on the number of unit summands does not decide the valuation of the complete weighted sum. The infinitude of primes with finite whole usual primary Tate–Shafarevich group for the fixed rank-two curve remains open.
