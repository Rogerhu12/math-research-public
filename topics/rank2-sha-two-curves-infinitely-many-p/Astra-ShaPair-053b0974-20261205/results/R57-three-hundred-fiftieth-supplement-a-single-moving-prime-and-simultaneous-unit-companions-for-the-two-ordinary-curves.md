# A single moving auxiliary prime and simultaneous unit companions for the two ordinary curves

R57 Supplement 350. Joint work with global_review. This refines R348 by keeping a fixed prime over five in the finite ray characters, and counts the exceptions for the integral unit property.

Let \(K=\mathbf Q(i)\), and take the original curves \(E_d:y^2=x^3-d^2x\), \(d=137,219\). For each sufficiently large split study prime \(p\), the two curves have Castella triples with the same two weight-one factors. Only one auxiliary prime \(q\) moves. It can be chosen with
\[
                            q\le(1+o(1))\log p.                         \tag{1}
\]
The rational tame level is \(O(\log p)\). Moreover, for each fixed \(\delta>0\), all but \(O_\delta(\log\log X)\) split study primes \(X<p\le2X\) admit such a \(q\le(1+\delta)\log p\) for which the three auxiliary central values on each of the two curves are units in their full integral Robert normalization at **every** place over \(p\). The constants may depend on the two fixed curves. The original central value of each \(E_d\) is zero.

## The fixed prime above five

Fix \(\mathfrak r\mid5\) in \(K\). Reduction maps \(\mu_4(K)\) isomorphically to \(\mathbf F_5^\times\). Let \(\lambda_r\) be the character inverse to that reduction, viewed as a character with values in \(\mu_4(K)\). For each sufficiently large \(q\equiv1\bmod4\), distinct from every fixed bad prime, choose one \(\mathfrak q\mid q\). On \(\mathbf F_q^\times\) choose a faithful character \(\lambda_q\) whose restriction to the reduction of \(\mu_4(K)\) equals \(\lambda_r|_{\mu_4(K)}\). Either a generator of the character group or its inverse has this restriction. For a principal ideal prime to \(5q\) put
\[
 \lambda((z))=\lambda_q(z\bmod\mathfrak q)/\lambda_r(z\bmod\mathfrak r),
 \qquad \phi=\lambda/\lambda^c ,
\]
where \(c\) is complex conjugation. The unit restrictions cancel, so class number one gives a ray character of one-sided conductor \(\mathfrak r\mathfrak q\). Its quotient \(\phi\) is a ring class character, since it is trivial on rational local ideles and factors through the projective residue group of modulus \(5q\). Its order is \(n=q-1\), by the independence of the two split residue coordinates at \(q\). For \(1\le e\le4\) put \(Q_e=5q\) for \(e\le3\) and \(Q_4=q\). The local character \(\phi^e\) has exact conductor \(Q_e\mathcal O_K\). At each of the split primes over 5 the character of order four disappears exactly when \(4\mid e\).

Write \(p=\pi\bar\pi\), \(\pi=a+bi\), where \(a,b\in\mathbf Z\); choose the same Gaussian generator for the two rows. The ring character is independent of this choice. Define \(u_0\in\mu_4(K)\) by \(\pi/\bar\pi=u_0\bmod\mathfrak r\). Then
\[
 \phi((\pi))=1
 \ \Longleftrightarrow\
 \pi/\bar\pi=u_0\bmod\mathfrak q.
                                                                    \tag{2}
\]
This follows from faithfulness on \(\mathbf F_q^\times\) and the matching restrictions. According as \(u_0=1,-1,i,-i\), the difference \(\pi-u_0\bar\pi\) is \(2bi,2a,(1-i)(a-b),(1+i)(a+b)\). In particular every excluded \(q\) in (2) divides a **single nonzero rational integer** of absolute value at most \(\sqrt{2p}\) after omitting the dyadic unit factor. Here \(p>2\) is prime, so \(ab(a-b)(a+b)\ne0\).

If \(\phi((\pi))\ne1\), take \(j=2\), except that if this value has order two take \(j=3\). Both \(\phi((\pi))\) and \(\phi((\pi))^j\) are nontrivial. Put
\[
 \lambda_1=\lambda,\quad\lambda_2=\lambda^j,\qquad
 \lambda_{0,d}=\psi_d\,(\lambda^c)^{-1-j}.
\]
The four Hecke factors are the original \(\psi_d\) and its twists by \(\phi,\phi^j,\phi^{1+j}\). Their central characters have the required product. At \(q\) the three inducing characters have conductor on only one side, to exponent one, since \(n>4\). At 5 each exponent is at most one, and the weight-two twist loses 5 completely when \(j=3\). At 2 the two finite inducing characters are unramified. No other odd prime divides all three levels. Thus Castella's condition (T) in the author’s accepted *American Journal of Mathematics* version holds, including its requirement on the primes dividing the square part of the common gcd. At \(p>q\) reduction of \(\mu_n\) is injective, so (2) and the choice of \(j\) imply \(p\)-distinction for both finite factors. For \(\lambda_{0,d}\) the two values have different valuations, since the original curve is ordinary and the remaining factors are roots of unity. Thus Theorems A and B apply once the three auxiliary values are nonzero. The statement of Theorem B allows any triple satisfying its hypotheses; the two distinct primes in its §6.1 existence proof are not an assumption of that theorem. The newforms have levels \(4\,\mathrm N(\operatorname{cond}\lambda_i)\), so their least common multiple is \(O_d(q)\).

## Algebraicity, signs, and the complete moving-prime average

For each \(d\), use the fixed conductor generator \(f\) of \(\psi=\psi_d\), the Néron period \(\Omega=\Omega_d\), and one integer \(c_0>1\) as in R282, congruent to 1 modulo \(f\) and prime to 5. Omit its fixed prime divisors. On \((\mathcal O_K/Q_e)^\times\) define \(\rho_e(a)=\lambda_q(a/\bar a)^e\,\lambda_r(a/\bar a)^{-e}\), reading the two factors at their named split places. At \(e=4\) omit the second factor. At \(P=-\Omega/Q_e\) put
\[
 V_{d,e}=\sum_{a\in(\mathcal O_K/Q_e)^\times}
                   \rho_e(a)^{-1}\,(D\log R_{c_0})([a]P).
\]
Here \(R_{c_0}\) is the complete R282 old Robert orbit, and its fixed smoothing is retained. Exactly,
\[
 V_{d,e}={fQ_e\over\Omega}\,(c_0^2-c_0)\,
               \rho_e(-f)\,L_{fQ_e}(\bar\psi\,\bar\phi^{\,e},1).             \tag{3}
\]
Indeed take old \(b\bmod f\) in the kernel of the finite character \(\varepsilon_d\), \(\psi((z))=\varepsilon_d(z)z\). Apply the two complete-cell Kronecker rows of R282 (6) to \(-a/Q_e+b/f\). Put \(x=Q_e b-fa+fQ_e k\). Since \(Q_e\equiv1\bmod4\) and the odd finite part on rational \(Q_e\) is a quadratic character of its squared norm, \(\varepsilon_d(Q_e)=1\). These \(x\) are therefore precisely the selected Gaussian generators of ideals prime to \(fQ_e\), once each. The congruence \(x=-fa\bmod Q_e\) gives \(\rho_e(a)^{-1}=\rho_e(-f)\bar\phi((x))^e\). Rational scaling by \(c_0\) has \(\rho_e(c_0)=1\), producing the stated smoother factor. Reindex before continuing from absolute convergence to the center. At \(e=4\) this proof with \(Q_4=q\) includes both Euler factors at 5. Working instead always with \(5q\) deletes those two factors. Their product is nonzero by complex absolute values, but the primitive formula above avoids any unverified study-unit comparison for moving characters in those Euler factors.

Take \(G=(\mathbf Z/n)^\times_{u\equiv1\bmod4}\), the full group over \(K\) on \(\mu_n\). For \(\sigma\) inducing \(u\), its action on \(P\) multiplies it by a unit modulo \(Q_e\). Thus \(\sigma V_{d,e}\) is a root of unity times the same sum with \(\rho_e^u\); the fixed factor at 5 stays fixed. In particular central nonvanishing for any such conjugate ensures it for the specified character.

The sign of every primitive \(\psi\phi^{eu}\) above is \(+1\). For completeness normalize \(\psi\) to a unitary character. At the formerly unramified split primes where the new finite characters ramify, the local characters on the two sides are inverse on units, and the unramified uniformizer terms, including those of \(\psi\), cancel between the two sides since their product on the rational uniformizer is one. The product of normalized Gauss sums for inverse characters is their value at \(-1\). At \(q\) this gives \(\lambda_q(-1)^{eu}\); at 5 it gives \(\lambda_r(-1)^{-eu}\), and these cancel by the matching unit restrictions. At \(e=4\) both signs are one. At the old odd places the unramified corrections cancel by equal conductor exponents on conjugate prime ideals and triviality on rational ideles. At the place \(1+i\) the unramified twist is one on the uniformizer, since \((1+i)/(1-i)=i\) and the global \(\lambda\) is trivial on Gaussian units. Infinity is unchanged. The resulting sign is the original sign of \(E_d\). The primitive conductor is \(4\mathrm N(f)Q_e^2\).

Here are details of the moving-prime mean, since the character need not have exact order \(q-1\) at \(e=2,3,4\) and \(q\) is split. Mellin splitting at the Fricke fixed point gives (R282 (8))
\[
 L(\psi\phi^{eu},1)=2\sum_{(\mathfrak a,fQ_e)=1}
 {\psi(\mathfrak a)\over \mathrm N\mathfrak a}
       \phi(\mathfrak a)^{eu}\exp(-b_{d,e}\mathrm N\mathfrak a/q)
\]
with \(b_{d,e}>0\) independent of \(q,u\) (one constant for \(Q_e/q=5\) and another for \(Q_e/q=1\)). The contributing elements \(\alpha=\psi(\mathfrak a)\bmod q\) lie on the \(q-1\) projective lines \(\ell\) of \(\mathbf F_q^2=(\mathcal O_K/q,+)\) off the two zero-coordinate lines in the split residue algebra. The map \(\alpha\mapsto(\alpha/\bar\alpha)\bmod\mathfrak q\) gives a bijection of these directions with \(\mathbf F_q^\times\). In the mean over \(u\), the weight from 5 is fixed since \(u\equiv1\bmod4\); it has absolute value one. The inverse image of \(\ell\) in \(\mathbf Z[i]\) has index \(q\). If \(t_\ell\) is its shortest vector length, its unsigned radial sum is \(O_d(\log q/t_\ell+q^{-1/2})\), by counting \(O(R/t_\ell+R^2/q)\) vectors in each disk of radius \(R\ge t_\ell\) and summing dyadic shells with the Gaussian cutoff. There are \(O(H^2)\) directions with \(t_\ell\le H\) for \(H\ll\sqrt q\).

For a root \(z\in\mu_n\) of order \(h\), the mean \(B(z)=|G|^{-1}\sum_{u\in G}z^u\) satisfies \(|B(z)|\le 2/\varphi(h)\) by the normalized Ramanujan sum on the odd part; the determined class modulo four removes at most the stated factor at two. Consequently \(\sum_{\ell}|B(\lambda_q(\ell)^e)|\le 2e\,\tau(n)\), by faithfulness and the at-most-\(e\)-to-one power map.

Given \(\epsilon>0\), choose \(0<2a<b,\ 2a+2b<\epsilon,\ a<1/4\). In \(Y/2<q\le Y\) discard primes for which an \(\alpha\in\mathbf Z[i]\) with \(0<|\alpha|\le Y^a\) and \(\alpha/\bar\alpha\notin\mu_4(K)\) has residue ratio of order \(\le4Y^b\). Each such prime divides the integer product of \(|\mathrm N(\alpha^k-\bar\alpha^k)|\) for \(1\le k\le4Y^b\); it is nonzero and its log is \(O(Y^{2b}\log Y)\). Summing over the \(O(Y^{2a})\) possible \(\alpha\) excludes \(O_\epsilon(Y^\epsilon)\) primes, for both choices of the prime over \(q\). Long directions, \(t_\ell>Y^a\), cost \(O(Y^{-a+o(1)})\) in the mean by the last \(L^1\) bound. Remaining short directions off the four rational axes and diagonals have \(|B|\le Y^{-b+o(1)}\), and together cost \(O(Y^{2a-b+o(1)})\). In the special four directions any vector off its actual rational line has length \(\gg q\); their contribution is exponentially small. The diagonal generators of even norm are absent. On the rational axes the chosen generators of the ideals \((m)\) are \(\chi_{-4}(m)m\), with \(\phi((m))=1\). Hence the mean tends to
\[
  2L_{\mathrm{old}}(1,\chi_{-4})>0 .
\]
Here old means that multiples of rational primes dividing \(2d\), and 5 when \(e\le3\), are omitted. Each deleted real Euler factor is positive; partial summation gives the limit. This proves \(V_{d,e}\ne0\) simultaneously for both \(d\) and \(1\le e\le4\) outside \(O_\epsilon(Y^\epsilon)\) split primes \(q\le Y\). All constants in the argument are independent of the choice of primitive \(\lambda_q\) with the specified restriction.

## The study-unit count

There is one fixed integer \(C_d>0\) such that all \(C_d V_{d,e}\) are algebraic integers. At places away from \(5q\), an exact \(Q_e\)-division point has reduction of exact order \(Q_e\) on a good reduction model, and cannot hit an old torsion pole. At places over 5 for \(Q_e=5q\), its \(q\)-part retains exact order \(q\), so again no old pole is met. At the split prime \(q\), the étale \(q\)-part of the point has exact order \(q\): the multiplier \(a\) is a unit in both split residue components. Old poles have order bounded independently of \(q\). At the fixed bad places use a common finite extension with good reduction and clear the fixed vertical divisors as in R282. Enlarging \(C_d\) handles both curves' finite choices of marked data, independently of \(q,e\). For \(\sigma\) fixing \(K(\mu_n)\), the action on \(P\) just noted multiplies \(V_{d,e}\) by an \(n\)-th root of unity. Therefore \((C_dV_{d,e})^n\) belongs to \(K(\mu_n)\).

All archimedean conjugates obey \(|C_d V_{d,e}|\ll_d q^3\): the complete \(Q_e\)-grid has \(O(q^2)\) points and a fixed old pole is at distance \(\gg_d q^{-1}\), since the old torsion order is bounded. The fixed logarithmic derivative has only simple poles. The same estimate holds on both conjugate Gaussian embeddings. For \(V_{d,e}\ne0\) and \(F_q=K(\mu_n)\) this yields
\[
 \frac1n\log\big|\mathrm N_{F_q/\mathbf Q}((C_d V_{d,e})^n)\big|
                                   \ll_d q\log q.                         \tag{4}
\]
At a study prime \(p>5q\) outside the fixed exclusions, the complete fields \(K(E_d[Q_e],\mu_n)\) are unramified at \(p\), by good reduction and Néron–Ogg–Shafarevich. A nonunit at even one place has \(v_p(C_dV_{d,e})\ge1\) and contributes at least \(n\log p\) to the numerator of (4). In particular (4) bounds the sum of \(\log p\) over all rational study primes bad for that \(q,d,e\), including every possible choice of embedding.

For \(X<p\le2X\) put \(Y=(1+\delta)\log X\). The prime number theorem in the fixed progression gives \(\sum_{q\le Y,\ q\equiv1(4)}\log q=(1/2+o(1))Y\). Discarding the thin analytic exceptions costs \(o(Y)\). For each \(p\), (2) discards at most \(\tfrac12\log(2X)+O(1)\) in this same logarithmic sum, so \(\gg_\delta \log X/\log\log X\) candidate \(q\)'s remain. This proves (1) by allowing arbitrary fixed \(\delta>0\) for each sufficiently large \(X\). For the additional unit assertion a \(p\) with no successful candidate incurs a distinct bad pair \((q,p)\) on each of these candidates among the eight fixed rows. By (4), their aggregate number of bad pairs in the window is
\[
   \ll \frac1{\log X}\sum_{q\le Y}q\log q \ll_\delta\log X.
\]
This proves \(O_\delta(\log\log X)\) for the number of such \(p\). The unit conclusion concerns the three actual auxiliary factors of the triple, simultaneously in both rows. Its deduction uses no nonvanishing of the original specialized generalized Kato class.

F. Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, author’s accepted version, Introduction (T), Theorems A and B, §§2–3 and 6, https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf . The complete Robert distribution calculation and the angular mean are adapted from R282 (5)–(12); R348 gives the unanchored single-prime construction.
