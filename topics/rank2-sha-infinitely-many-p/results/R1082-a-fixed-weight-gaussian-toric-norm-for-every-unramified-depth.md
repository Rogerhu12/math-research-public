# A fixed-weight Gaussian toric norm for every depth on the ordinary input packets

**已证明。** 固定研究素数 \(p\) 后，取一张权 \(p^2-1\)、导子 \(32\) 的 Gaussian CM 本征新形式。它同时适用于所有移动 \(K\) 及全部无分歧深度。真实反圆分循环商的全部扭曲周期之积取一次 \(p\) 后的首位，精确给出原 \(137\) 属母的指定一次矩。还须证明这个乘积对无穷多个研究素数具有估值一。

Keep the actual genus \(\gamma\), positive \(32\)-flag and transported primitive differentials \(\omega_{\mathfrak a}\) of the [single-eigenform integral comparison](R1082-one-classical-gaussian-eigenform-reads-the-complete-logarithmic-hilbert-derivative-mod-p-squared.md). The base differential has Hasse invariant one modulo \(p\). Use the [unramified anti-cyclotomic logarithm](R1082-a-canonical-arbitrarily-deep-unramified-anticyclotomic-label-on-the-moving-frobenius-packets.md). Its image on \(G=\operatorname{Pic}(\mathcal O_K)\) has order \(q=p^e\), \(e\ge1\). For an ideal prime to \(2\cdot137p\), write \(\mathfrak a^m=(\alpha)\) and
\[
 t(\mathfrak a)=q\,L(\alpha)/m\in\mathbf Z_p,\qquad
 t((v)\mathfrak a)=t(\mathfrak a)+q L(v).
\]
Thus \(t\bmod q\) is a surjection from \(G\) onto \(\mathbf Z/q\), \(d_K=t\bmod p\). The embedding \(i\) on the Hodge line is the one at which the generator \(\beta\) of the previous construction is a unit. If \((\beta)=\mathfrak p_\beta^{p^k}\), then the connected Frobenius ideal for this orientation is \(\bar{\mathfrak p}_\beta\). In particular its ideal-quotient label has the negative of the displayed logarithm of \(\mathfrak p_\beta\). All formulas below use the ideal-quotient, rather than the inverse Galois, labelling throughout.

Put
\[
 \kappa=p^2-1,\qquad w=(p^2-1)/2,\qquad
 v=(1+p)^{1/q},\quad \varpi=v-1.
\]
Choose any one root \(v\) in the algebraic closure of the \(p\)-adic field. The polynomial \((1+T)^q-(1+p)\) is Eisenstein. Hence \(v_p(\varpi)=1/q\) and the extension remains totally ramified of degree \(q\) over the completed maximal unramified base \(K_0=\operatorname{Frac}W(\bar{\mathbf F}_p)\). In particular \(p\in(\varpi)^2\). Its \(q\) embeddings send \(v\) to \(\zeta_q^j v\), \(0\le j<q\). These are embeddings into a normal closure, not assumed to be automorphisms of \(K_0(v)\).

For \(z\in\mathbf Z_p\) define \(v^z\) by \(\sum_{r\ge0}\binom zr\varpi^r\), or by continuous integer powers. The group law follows by continuity from integer exponents. This definition is important because the ordinary \(p\)-adic exponential of \(z\log_p(v)\) need not converge or recover \(v^z\) at this depth. Define
\[
 \lambda_w(\mathfrak a)=v^{\,w t(\mathfrak a)}.
\]
On principal ideals prime to \(p\) its factor is \((1+p)^{w L(\alpha)}=(i(\alpha)/\bar i(\alpha))^w\), using \(p-1\mid w\). Thus it gives a true algebraic Hecke character of type \((w,-w)\), unramified at every finite prime: extend to ideals meeting \(p\) by this principal formula and a coprime representative. Its values on ideals prime to \(p\) are in \(K_0(v)\) and are algebraic over \(\mathbf Q\), by taking the \(m\)-th power as above. We have
\[
 \lambda_w(\mathfrak a)^{-1}\equiv
       1-w\,d_K([\mathfrak a])\varpi \pmod{\varpi^2}.
 \tag{1}
\]
For the primitive finite unramified character \(\epsilon([\mathfrak a])=\zeta_q^{w t(\mathfrak a)\bmod q}\), the \(j\)-th embedding sends \(\lambda_w(\mathfrak a)\) to \(\epsilon([\mathfrak a])^j\lambda_w(\mathfrak a)\), by continuity from integer exponents. Here \(p\nmid w\), so this covers all characters of the specified cyclic quotient.

Use exactly \(f_\kappa=\theta(\psi^{\kappa-1})\), where \(\psi\) is the Gaussian primary Hecke character of the fixed \(X_0(32)\). The exponent is odd and the primitive conductor remains \((2+2i)\). The nebentype is trivial. At every Gaussian unit away from the inert prime \(p\), the \(\kappa\)-th power is one modulo \(p\). The inverse-generator and conjugation calculation in the integral comparison therefore gives \(f_\kappa(q_{\rm Tate})\equiv f^{(-1)}(q_{\rm Tate})\bmod p\) coefficient by coefficient; indices divisible by \(p\) again give zero. On the actual ordinary CM open multiply the weight-zero BP function by \(H^{\kappa/(p-1)}\), \(H=E_{p-1}\), and use the mod-\(p\) \(q\)-expansion principle at equal weight. On the transported Hasse-one frames this yields
\[
 f_\kappa(P_{\mathfrak a}^+,\omega_{\mathfrak a})\equiv U_+([\mathfrak a])
       \pmod p .
\]
All values on the left are in the unramified base: take the canonical lifts over the unramified integer ring, lift the prime-to-\(p\) subgroup, and transport the differential through prime-to-\(p\) isogenies. One can use a curve with an auxiliary prime-to-\(p\) fine mark if needed and then forget it. The algebraic normalized differential chosen on the principal input may be taken over a finite unramified extension. These integral values are fixed by all the \(q\) embeddings. Since \(N(\mathfrak a)^{-w}\equiv1\bmod p\), all three congruences are also valid modulo \(\varpi^2\) after lifting \(U_+\) to the same integral BP values \(\Psi(P_{\mathfrak a}^+)\). Their genus-weighted unramified base sum is zero by the exact theorem; its reduction modulo \(p\) already suffices here.

Set
\[
 T_j=\sum_{[\mathfrak a]\in G}\gamma(\mathfrak a)\,N(\mathfrak a)^{-w}
       \lambda_w(\mathfrak a)^{-1}\epsilon([\mathfrak a])^{-j}
       f_\kappa(P_{\mathfrak a}^+,\omega_{\mathfrak a}) .
\]
These are representative-independent classical CM toric evaluations, as the differential scale \(i(v_0)^{2w}\) for a principal multiplier \(v_0\) is cancelled by the two inverse coefficients. Unlike the weight of the previous integral construction, \(\kappa\) now depends only on the study prime. Equation (1) gives
\[
 T_0\in\varpi W(\bar{\mathbf F}_p)[v],\qquad
 T_0/\varpi\bmod\varpi
       =-w M_K,\quad
 M_K=\sum_{g\in G}\gamma(g)d_K(g)U_+(g)\in\mathbf F_p .
\]
To check the field of the last residue independently, Frobenius translates all labels by \(s\), with \(\gamma(s)=1\); the extra constant \(d_K(s)\) multiplies the zero complete genus trace.

Finally \(\prod_{j=0}^{q-1}T_j=N_{K_0(v)/K_0}(T_0)\). The odd Eisenstein degree gives \(N(\varpi)=p\). On integral elements the residue of the norm is the \(q\)-th power of the residue, since the extension is totally ramified. It follows that
\[
 \boxed{\quad
  \frac{\prod_{j=0}^{q-1}T_j}{p}\equiv (-wM_K)^q=-wM_K\pmod p .
 \quad}
\]
This includes the case that any term is zero, in which case every conjugate is zero. In particular the product has valuation one exactly when the complete old moment is nonzero. The \(q\) factors are the whole orbit at the specified local coefficient place. The formula makes no assertion about other prime places of a globally generated coefficient field. The normalized original two-flag \(2b(1-c)\) donor is \(4b M_K\). A change of the chosen root \(v\) permutes the factors. There is no assumption on the exponent or the number of the remaining ideal class factors. A valuation-one example on infinitely many study primes is still missing.
