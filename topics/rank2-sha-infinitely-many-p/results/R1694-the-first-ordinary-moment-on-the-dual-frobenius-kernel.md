# R1694 — The first ordinary moment on the dual Frobenius kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-first-ordinary-logarithmic-moment-from-the-dual-frobenius-kernel-and-the-marked-theta-derivative.md)。以下保留全部证明正文。

# The first ordinary logarithmic moment as one weighted sum on the étale kernel of Frobenius's dual

Let \(q>90\) be a good split prime of \(K=\mathbf Q(\sqrt{-3})\) for the original ordinary construction. Use the prime \(\mathfrak q\) at which the reduction of \(E_1:y^2=x^3+1\) is being read. Choose \(\pi=\psi_{E_1}(\mathfrak q)\) so that its reduction is the absolute \(q\)-Frobenius of this model. Put \(a=\bar\pi\), \(a\pi=q\), and \(H=a\bmod\mathfrak q\in\mathbf F_q^\times\). Multiplication by \(\pi\) acts on the étale kernel \(E_1[a]\) by the integer \(H\), since \(\pi+a\in\mathbf Z\). Other unit choices of the original generator are absorbed in the physical cubical normalization. Write \(s\) for the rigidified section of \(\mathcal L=\mathcal O([O])\) represented by sigma, and set
\[
 C=s^{90}R,\qquad R=P_{225}(x^3),\qquad D=d/\omega,\qquad\omega=dx/(2y).
\]
At an opposite division point \(P\) use its true marked vector \(x_P\) of the dual theta line. Thus \(s_a(P)=s(x_P)\) and \(C_a(P)=s_a(P)^{90}R(P)\). All occurrences at nonzero \(a\)-torsion have their canonical prime-to-\(\mathfrak q\) étale lifts in characteristic zero. Use the scalars \(k_2\) and \(\lambda_a\) in the original normalizations
\[
 \mu_{\pi,C}(b+q^2\mathbf Z_q)=k_2\, C_a([b]P),\qquad
  W_a C:=\operatorname{Tr}_{[a]}[\pi]^*C=\lambda_a C.                 \tag{1}
\]
Here \(P\) is the actual opposite point dual to the chosen additive marking at \(q^2\). The second formula identifies the equal norm pullbacks of \(\mathcal L\) by their cubical frames and uses the unnormalized trace. In the convention of that transform, \(k_2=\eta_\pi^2/a^2\) and the split operator at the opposite prime gives \(\lambda_a=a\eta_a\). Both scalars are native units. Keeping the scalar in the form (1) allows either convention for the primary generator. The first formula is the [opposite-ray Fourier transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). The second is the spherical split eigenrelation for the same original section. The sign in what follows uses \(bP\) in (1). The six-rotation invariance of \(C\) includes the change \(P\mapsto-P\).

Write \(\psi_b(z)=\sigma(bz)/\sigma(z)^{Nb}\) for the division function, up to a scalar which does not enter the formulas, and \(J_b=D\psi_b/\psi_b\). On the nonzero characteristic-zero kernel of \([a]\) put
\[
       \Gamma_a(V)=\frac{D^2\psi_a(V)}{2D\psi_a(V)},\qquad
       \gamma(V)=\Gamma_a(V)\bmod\mathfrak q .
\]
For every such \(V\), \(\Gamma_a(V)\) is a native unit. The first logarithmic moment \(m_\pi=\int_{\mathbf Z_q^\times}\log\langle b\rangle/\log(1+q)\,d\mu_{\pi,C}(b)\) satisfies
\[
 \boxed{\quad
  \frac{\overline{m_\pi}^{\,q}}{\bar k_2^{\,q}\bar\lambda_a}
   =\sum_{0\ne V\in E_1[a]}
       \left\{\bar C_a(V)\,
                 \overline{\frac{\log_\pi\Gamma_a(V)}q}
       -\frac{\bar s_a(V)^{90}(D\bar R)(V)}{90\,\gamma(V)}
       \right\}.
 \quad}                                                            \tag{2}
\]
All reductions are taken at the specified native place. The logarithm of the Teichmüller unit is zero. Only the first étale level occurs on the right, and the lift of \(\Gamma_a(V)\) through \(q^2\) suffices. In particular a nonzero value in (2) proves the nonvanishing of the original tangent at this prime. The summand with \(D\bar R\) is the derivative of the fixed rational part of the actual degree-ninety section.

## The Artin–Schreier coordinate and the differentiated split trace

In characteristic \(q\), \(J_a\) has a simple pole at each point of the kernel of \([a]\), with residue \(1\) relative to the invariant parameter. At the origin its characteristic-zero residue is \(1-q\), which also reduces to \(1\). It follows that \(J_a(P+V)-J_a(P)\) is constant in \(P\). As a function of \(V\in E_1[a]\) this gives an additive character with values in the additive residue field. It is nonzero: if \(J_a\) were invariant under the whole kernel, it would descend to a function of the quotient with just one simple pole, which cannot exist on a genus-one curve. Since the kernel is cyclic of prime order, the character is nonzero at every nonzero \(V\). The constant term of \(J_a\) at the origin is zero by oddness. Its constant term at \(V\ne O\) is precisely \(\gamma(V)\), by expanding the division function to order two. Consequently the additive character is \(\gamma\). These local expansions only use order two in an invariant parameter, with \(2\) invertible. They also prove the asserted unit property for the actual integral division jets. For example at an étale point the reduction of the normalized division function has a simple zero and its first derivative is a unit in a local integral frame.

The marked second-kind value in characteristic zero is explicit. In the original equianharmonic complex lattice of area divided by \(\pi_{\mathbf R}\) equal to \(A_\Lambda\), put \(Z(V)=\zeta(z_V)-\bar z_V/A_\Lambda\). The translated expansion of \(\sigma\) at \(az_V\) and the logarithmic derivative of its denominator show that
\[
                    \Gamma_a(V)=-q Z(V),\qquad
           J_n(V)/n=Z([n]V)-n Z(V)\quad(q\nmid n,\ n\in\mathbf Z_{>0}).
\tag{3}
\]
Indeed the quasi-period of \(az_V\) is \(\overline{az_V}/A_\Lambda\), so its contribution after the derivative in \(z\) is \(q\bar z_V/A_\Lambda\). The rational left sides fix the algebraic normalizations in (3).

In the native special fiber form the trace
\[
                   M_a C=\operatorname{Tr}_{[a]}(J_a\, [\pi]^*C).
\]
It is determined by the original rational derivative:
\[
     M_a C=-\frac{H}{90}\,s^{90}D\bigl((W_a C)/s^{90}\bigr)
           =-\frac{H\bar\lambda_a}{90}\,s^{90}D\bar R .             \tag{4}
\]
To check this, in the rational frame \(s([a]P)^{90}\) the traced input is
\((\psi_\pi(P)/\psi_a(P))^{90}R([\pi]P)\). At the native prime \([\pi]\) is Frobenius, \(\psi_\pi\) reduces to a nonzero constant in the cubical frame, and \(R([\pi]P)=\bar R(P)^q\). The first assertion follows either by pulling back the divisor of \(s\) by Frobenius or by the equality of the rigidified Frobenius frames. Thus the derivative in \(P\) of the input in this rational frame is \(-90 J_a\) times the input. Since \([a]\) is étale with differential \(H\), differentiation on the source followed by trace equals \(H\) times differentiation of the trace on the target. This proves (4) as a rational identity. In fact the right side in this case is holomorphic: \(R\) has pole order \(84\) at the origin, and \(s^{90}\) cancels the derivative's pole there. Equivalently the only potential new polar term of the trace lies above the origin and is proportional to \((W_a C)(O)=0\).

## The actual second layer and cancellation of its basepoint

Fix \(U=[a]P\), of order \(q\), and for \(t\in\mathbf F_q^\times\) choose the positive integer \(t^\#\) representing its Teichmüller lift modulo \(q^2\). Set \(P_t=[t^\#]P\). Every unit label is uniquely \((1+qi)t^\#\bmod q^2\) for \(i\in\mathbf F_q\); the logarithmic weight reduces to \(i\). Its marked point reduces to \(P_t+[iHt]U\). This uses \([q]P=[\pi]U=[H]U\) and preserves the whole tame orbit. Also \(\sum_{V\ne O} C_a(V)=0\): the first-layer unit mass of the original numerator has zero augmentation, and any compatible first-layer marking runs through all the nonzero points.

Taking the \(q\)-th power of the finite reduced moment in (1) turns \(C_a(P_t+[iHt]U)\) into the value of \([\pi]^*C\) in the frame from the common point \(tU\). Indeed the cubical transports by \([a]\) and by \([\pi]\) use the same \(q\)-th power of the dual vector; the actual absolute Frobenius sends the marked lift to its \([\pi]\)-lift. The \(q\) points for a given \(t\) exhaust one full separable fiber. On it the additive coordinate gives the weight exactly:
\[
   i=\frac{J_a(P_t+[iHt]U)-J_a(P_t)}{Ht\,\gamma(U)} .
\]
The unweighted and weighted fiber sums are consequently the two traces in (1) and (4), with the subtraction \(J_a(P_t)(W_aC)(x_{tU})\) still present.

The multiplication law for division functions gives
\[
 aJ_n([a]P)+n^2 J_a(P)=nJ_a([n]P)+qJ_n(P).
\]
It follows on reducing and taking \(n=t^\#\) that
\[
 J_a(P_t)=tJ_a(P)+(H/t)\,J_{t^\#}(U).
\]
This identity is used at points where \(J_{t^\#}\) is regular. Put \(h_U(t)=\bar J_{t^\#}(U)/(t^2\gamma(U))\). In the weighted sum the single \(J_a(P)/\gamma(U)\) disappears because it multiplies \(\sum_{t}(W_aC)(x_{tU})=0\). After inserting (4) the remaining expression is
\[
 \frac{\overline{m_\pi}^{\,q}}{\bar k_2^{\,q}\bar\lambda_a}
    =-\sum_{t\in\mathbf F_q^\times}
       \left\{\frac{\bar s_a(tU)^{90}(D\bar R)(tU)}{90\gamma(tU)}
                              + h_U(t)\bar C_a(tU)\right\}.
\tag{5}
\]
Finally (3) gives
\[
 h_U(t)=\overline{\frac{\log_\pi\Gamma_a(U)-
                                  \log_\pi\Gamma_a(tU)}{q}}.
\]
Indeed \(\Gamma_a(tU)/(t^\#\Gamma_a(U))\) is \(1\bmod q\), and \(t^\#\) equals a Teichmüller unit modulo \(q^2\). The linear term of its logarithm modulo \(q^2\) gives the displayed identity with the specified sign. The term independent of \(t\) in (5) again vanishes against the total mass. This proves (2).

## A formula wholly in the residue field

One can replace the logarithmic unit digits in (2) by a finite sum in the special fiber. In formula (5) replace \(h_U(t)\), up to an additive constant independent of \(t\), by
\[
     \frac{1}{(q-1)\gamma(tU)}
             \sum_{n=1}^{q-1}\frac{\bar J_n([n^{-1}]\,tU)}{n}.       \tag{6}
\]
The inverse in \([n^{-1}]\) is taken on the étale group of order \(q\). All the arguments of the division functions in (6) are regular. In particular (5) with (6) uses only the first-level marked special fiber, the fixed \(R\), and the usual multiplication functions for integers \(1\le n<q\).

To verify it write \(Q_q(n)=(n^{q-1}-1)/q\bmod q\). The division-function product law applied to the two Teichmüller lifts, or (3) applied to their ratio of units, gives
\[
        h_U(nt)-h_U(t)=Q_q(n)+\frac{\bar J_n(tU)}{n^2\gamma(tU)}.
\tag{7}
\]
For example \(n^\#=n+qk\) satisfies \(k=nQ_q(n)\bmod q\). Replacing \([n]P_t\) by \([n^\#]P_t\) adds \([kHt]U\), whose additive coordinate is \(kHt\gamma(U)\). This yields the sign and the constant in (7). Average (7) with \(t\) replaced by \(n^{-1}t\) over \(1\le n<q\). The average of the first term on the right is independent of \(t\). Using \(\gamma(n^{-1}tU)=n^{-1}\gamma(tU)\) gives (6). For a smaller generating set of \(\mathbf F_q^\times/\mu_6\) the same \(h_U\) modulo constants is obtained by solving its difference equations (7) after subtracting the average of each rational-function term. The six actual CM rotations give \(h_U(\epsilon t)=h_U(t)\), by (3), since \(\Gamma_a(\epsilon V)=\epsilon^{-1}\Gamma_a(V)\) with a sixth root of unity in the marked characteristic-zero model. No assertion about a fixed integer being a primitive root as \(q\) varies is needed.

Thus a computation with the native first digit can use either a two-digit lift of one first-level division constant or the residue-field formula (6). The nonvanishing problem across different study primes is the noncancellation of the entire sum (2), with both terms and their relative sign.

## A trace on \((q-1)/6\) nodes with the original rigidification

There is also a residue-field evaluation of the theta frame in (5) with (6). Use the normalization of the original section \(s\) with its first derivative equal to one in the marked fiber at \(O\). The exact division identity \(s([a]P)=\psi_a(P)s(P)^q\) on the cubical lift, differentiated at an étale kernel point \(W\ne O\), gives
\[
                         D\psi_a(W)\,s_a(W)^q=a.
\tag{8}
\]
Indeed \([a]^\sharp x_W=x_O\), and the vertical derivative of the section over the origin is zero since \(s(O)=0\). Its horizontal differential in that marked fiber is \(a\). One can equally differentiate the good ordinary sigma multiplication formula at the opposite connected place, where its argument is in the formal group and the derivative of sigma at zero is one. The same derivation applies to a local section through \(x_W\), so that no connection on the line is needed. Equivalently (8) holds up to one common nonzero multiplier when the starting vector at \(O\) is scaled; the unit \(k_2\) in (1) uses the same frame. Frobenius preserves the marked lifting convention. In particular \(\bar s_a([H]W)=\bar s_a(W)^q=H/(D\bar\psi_a(W))\).

Put
\[
 {\cal B}(V)=\frac1{\gamma(V)}
    \left\{\frac{D\bar R(V)}{90}
      +\frac{\bar R(V)}{q-1}\sum_{n=1}^{q-1}
              \frac{\bar J_n([n^{-1}]V)}n\right\}.
\]
With the marked normalization just specified, (5), (6) and (8) yield
\[
  \frac{\overline{m_\pi}^{\,q}}{\bar k_2^{\,q}\bar\lambda_a}
     =-\sum_{W\in E_1[a]\setminus\{O\}}
              \left(\frac{H}{D\bar\psi_a(W)}\right)^{90}
                  {\cal B}([H]W).                                   \tag{9}
\]
The factors in (9) are all evaluated on the first étale subgroup and are algebraic over the prime residue field. In particular the numbers \(\gamma(V)\) here are the actual \((D^2\bar\psi_a)/(2D\bar\psi_a)\) at these roots. For \(\epsilon\in\mu_6\), \(D\bar\psi_a,D\bar R,\bar J_n\), and \(\gamma\) all transform by \(\epsilon^{-1}\) in the native embedding, while \(\bar R\) is invariant. Every summand is invariant under the six rotations.

More concretely the division function is \(\psi_a=P_a(x^3)\): it has only a pole of order \(q-1\) at \(O\), is even, and is fixed by \(\mu_6\), as follows directly from the sigma definition. Here \(P_a\) has degree \(d=(q-1)/6\) with leading coefficient \(a\). Its reduction has \(d\) distinct roots, since the étale kernel points are simple and avoid the branch locus of \(x^3\). Thus if \({\cal U}_a\) denotes the invariant summand of (9) in \(\mathbf F_q[T]/(\bar P_a(T))\), its full sum is \(6\operatorname{Tr}({\cal U}_a)\). One may take the coefficient of \(T^{d-1}\) in the remainder of \({\cal U}_a P'(T)\) modulo \(P(T)=H^{-1}\bar P_a(T)\) and multiply by six; this is the elementary trace formula for a monic separable polynomial. In (9) this trace carries the displayed minus sign. The degree-\(d\) nodes are the first-level kernel of the dual of the actual Frobenius. Their total weighted trace can vanish even when several individual summands are nonzero.
