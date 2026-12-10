# Two integral logarithmic coordinates on the entire inert local unit component

Let \(p\ge7\) be a sufficiently large good inert prime for an original curve \(E_d\), \(d=137,219\). Set \(K_0=\mathbf Q_{p^2}\), \(O=W(\mathbf F_q)\), \(q=p^2\), \(N=q-1\), and let \(\sigma\) be the nontrivial unramified coefficient automorphism of \(K_0\). Use the strict Honda coordinate \(Z\) with logarithm \(\sum_{j\ge0}(-p)^{-j}Z^{q^j}\) and let \(t\) be a primitive first-division parameter. The field \(L=K_0(t)\) is totally tamely ramified of degree \(N\), and the element labelled by \(\xi\in\mu_N\) sends \(t\) to \(\xi t\). In particular \(t\) is a uniformizer. The convergent torsion-log identity gives
\[
       t^N=p(1+O(p^{q-1})).
\]
Indeed the term of degree \(q^2-1\) in the logarithm divided by \(t\) has valuation \(q-1\), and all later terms have greater valuation. Let \(e\) be the rational idempotent for the two coefficient-conjugate characters \(\omega,\omega^p\). The ring \(e\mathbf Z_p[\Delta]\) is identified with \(O\) by the first character. Write \(U=e(\mathcal O_L^\times\widehat\otimes\mathbf Z_p)\). The prime-to-\(p\) part of the roots of unity disappears and the possible \(p\)-torsion has character \(\omega^{p+1}\), by the Weil pairing. The field cannot contain \(\mu_{p^2}\) since its absolute ramification index is prime to \(p\). Thus \(U\) is torsion-free. Normal basis over \(K_0\) and the open-image local logarithm give \({\rm rank}_O U=2\).

For an actual unit \(u\) define
\[
 X(u)=t^{-1}e_\omega\log_p u,\qquad
 Y(u)=t^{-p}e_{\omega^p}\log_p u,\qquad
 W_0=pX,\qquad W_1=((1-p)X-\sigma Y)/p.                 \tag{1}
\]
The idempotents in (1) act by actual Galois translates with Teichmüller weights in \(K_0\). Both normalized logarithms are in \(K_0\), since the indicated powers of \(t\) have the same characters as their numerators. Apply \(\sigma\) only after \(Y\) has been evaluated in \(K_0\). The maps \(X,\sigma Y\) are \(O\)-linear on \(U\), since \(\sigma(\xi^p)=\xi\), and they kill the other rational idempotents.

**The integral lattice.** For every unit \(u\) the two coordinates \(W_0(u),W_1(u)\) are integral and together give an isomorphism
\[
                        U\simeq O^2.                       \tag{2}
\]
Moreover if \(u/H_0\in1+t^2\mathcal O_L\), with \(H_0\) its Teichmüller residue, then \(W_0(u)\in pO\). This last implication is an equivalence for actual units.

To prove the assertions, write \(u/H_0=H(t)\) with \(H(Z)\in1+ZO[[Z]]\); the digit expansion in the uniformizer with unramified residue representatives suffices. There is a unique multiplicative expansion \(H(Z)=\prod_{m\ge1}(1-c_mZ^m)\), \(c_m\in O\), by successive coefficient removal. Write \(h_n=[Z^{n-1}]H'/H=-\sum_{m\mid n}m c_m^{n/m}\). The logarithm series converges at every conjugate of \(t\), including after the finite character projection. It gives
\[
 X=\sum_{j\ge0}\frac{h_{1+jN}}{1+jN}t^{jN},\qquad
 Y=\sum_{j\ge0}\frac{h_{p+jN}}{p+jN}t^{jN}.               \tag{3}
\]
For \(X\), \(j=1\) has denominator \(q\) and \(v_p(t^N)=1\); for \(j\ge2\) the terms have valuation at least one. Indeed if \(j\not\equiv1\bmod p\) the denominator is a unit, and otherwise \(j\ge p+1\) and \(1+jN<p^{j-1}\). For \(Y\), the term \(j=0\) has denominator \(p\). If \(j\ge1\) and \(p\nmid j\) the denominator is a unit, and for \(p\mid j,\ j\ge p\) use \(p+jN<p^{j-1}\). Replacing \(t^N\) by \(p\) in the exceptional term changes it by an element of \(pO\). Consequently, as congruences in \(K_0/pO\),
\[
 X\equiv -c_1-c_1^q/p-c_p^p,\qquad
 Y\equiv -c_1^p/p-c_p .
\]
Since \(\sigma(c_1)\equiv c_1^p\bmod p\), raising these two integral elements to \(p\) gives \(\sigma(c_1)^p\equiv c_1^q\bmod p^2\); also \(\sigma(c_p)\equiv c_p^p\bmod p\). We obtain
\[
        X-\sigma Y\equiv-c_1\equiv pX\pmod {pO}.            \tag{4}
\]
The second congruence uses \(c_1^q\equiv c_1\bmod p\). The first residue of \(H(t)\) after its constant is \(-c_1\bmod p\). This proves integrality and the first-unit-filtration assertion, independently of the choice of expansion of the same local unit.

For surjectivity use the actual units \(1-ct\) and \(1-ct^q\). The first yields \(W_0\equiv-c^q\bmod p\). For the second unit \(X=-c\,t^N+O(p^2)=-pc+O(p^2)\) and \(Y=O(p^2)\). In fact its contributions in the second sum have powers \(mq\) with \(m\equiv p\bmod N\); the first is \(m=p\), of valuation \(p-1\) after division by \(t^p\). In the first sum the next \(m\) after 1 is \(q\), whose contribution has valuation much greater than two. Thus the second test yields \((W_0,W_1)\equiv(0,-c)\bmod p\). Taking \(c=1\) in these two tests gives a basis modulo \(p\). Nakayama and equality of ranks prove (2). A change \(t\mapsto\xi t\) scales both coordinates of a fixed unit by \(\xi^{-1}\). This preserves all the lattice assertions.

**The whole usual implication.** Denote by \(\ell,r\) the length and residual generator rank over \(O\) of the original faithful class group of R159 and by \(s=\dim_{\mathbf F_p}\operatorname {Sel}_p(E_d/\mathbf Q)\). Let \(\eta=G(t)\) be its actual marked smoothed elliptic unit, choosing the rational smoothing coefficient prime to the fixed exceptional factors as in R159. The rational projection \(e\eta\) generates \(p^\ell\) times the global rank-one unit module, and \(r\le s\le r+1\), \(r\le\ell\). Since \(s\) is even, nonzero original \({\rm Sha}[p]\) gives \(s\ge4\). If \(r\ge4\), then both \(W_i(\eta)\in p^4O\). If \(r=3,\ s=4\), every global unit maps to zero under Rubin's \(\delta_1\). Indeed his §6.3, Lemma 6.8 and Theorem 6.9, and the exact sequence in the proof of Corollary 6.10 (printed CM lectures pp.25–27), identify the remaining local quotient with \(E[p]/\delta_1(\mathcal O_{K(E[p])}^\times)\). A nonzero image would be all of \(E[p]\) by irreducibility over \(\mathbf F_p\), giving \(s=r\). The removed study-prime ideal has order dividing \(q-1\). The dimension over \(\mathbf F_q\) of the usual group over \(K=\mathbf Q(i)\) is \(s\) by semilinear descent.

For precision, Rubin's \(\delta_1\) is the Kummer pairing with \(R\) satisfying \(\log_E R=-p\). One can choose \(R\) in the first formal neighborhood. If \([-p]P=R\) there, \(v_{K_0}(P)=1/q\) by the first slope of the division polynomial. The field \(L(P)\) has ramification degree at least \(q\) over \(L\), and its Galois group embeds into the \(q\) translations by \(E[p]\), so equality holds. Its parameter \(t/P\) (division of the two formal coordinates) has normalized valuation one. For any nonidentity translation, \(v_{L(P)}(\gamma(P)-P)=q\), since formal addition by a primitive first-division parameter has linear coefficient a unit. Thus \(v_{L(P)}(\gamma(t/P)-t/P)=2\). The sole lower and upper ramification break is one. Local reciprocity therefore induces an isomorphism \(U_L^1/U_L^2\to E[p]\) up to the chosen Artin sign. The vanishing of \(\delta_1\) on global units puts their residues, after removing Teichmüller constants, in \(U_L^2\). Formula (4) gives an extra factor of \(p\) on \(W_0\). Multiplying by \(p^\ell\) now proves the simultaneous necessary conditions
\[
 {\rm Sha}(E_d/\mathbf Q)[p]\ne0
 \quad\Longrightarrow\quad
 W_0(\eta)\in p^4O,\qquad W_1(\eta)\in p^3O .
 \tag{5}
\]
Equivalently \(X(\eta),Y(\eta)\in p^3O\) and \(X(\eta)-\sigma Y(\eta)\in p^4O\). When \(\ell\ge4\) the stronger assertion \(W_1(\eta)\in p^4O\) follows directly from R159. Formula (2) identifies the two tests with coordinates on the entire local rational isotypic component. It gives no assertion that a generator of the global rank-one unit lattice surjects onto either coordinate.

**Both marked character rows.** Let \(I_+,I_-\) be the formal primitives with zero constant of \(B_a\omega,B_{\bar a}\omega\) for the original full \(8d\)-packet, with \(a_c=\bar\varepsilon(c)/(4f),\ f=8d\). Put \(c_*=(f_0/f)\varepsilon(b_0)\) for the marked generator of R290 and \(b\) for the fixed rational smoother. For odd \(k\ge3\), the complete Gaussian lattice sum at \(k\equiv1\bmod4\) uses \(a_c\), and the sum at \(k\equiv3\bmod4\) uses \(\bar a_c\). Indeed after summing over all residues, each nonzero Gaussian integer prime to \(f\) occurs with factor \(\varepsilon(c)^{-k}\), which is precisely \(\bar\varepsilon(c)\) or \(\varepsilon(c)\) in these two cases. Passing to one generator per ideal gives the R290 multiplier \(12f\,c_*^k(b^2-b^k)\) in both cases. The signs \((-1)^{k-1}\) are one. Therefore the two quartic projections of \(\log G(Z)-\log G(0)\) agree, respectively, with \(12f\{b^2I_\pm([c_*]Z)-I_\pm([b c_*]Z)\}\), up to a possible linear term in the additive logarithm in the positive projection. The linear term vanishes on all first-division conjugates. The equalities can be specialized there as identities of convergent antiderivatives on the open Honda disk, using the integral Lubin–Tate endomorphisms before evaluation. Consequently \(X(\eta)=U_*X_+\), \(\sigma Y(\eta)=U_*\sigma Y_-\), where
\[
 X_+=t^{-1}e_\omega I_+(t),\quad Y_-=t^{-p}e_{\omega^p}I_-(t),\qquad
 U_*=12f\,\omega(c_*)\bigl(b^2-\omega(b)\bigr)\in O^\times .
\]
The minus row has multiplier \(12f\,\omega(c_*)^p(b^2-\omega(b)^p)\) before \(\sigma\); the rational \(b\) has Teichmüller lift in \(\mathbf Z_p\). The Gaussian factor is thus the same *after* the specified coefficient automorphism. The old curves \(d=137,219\) still have their separate marked functions.

One can evaluate the new congruence in (5) with only four terms in either row. Define \(A_j=[Z^{jN}]B_a\,\omega/dZ\) and \(D_j=[Z^{p-1+jN}]B_{\bar a}\,\omega/dZ\). For \(p\ge7\), modulo \(p^4O\),
\[
 X_+=A_1/p+\frac{p^2A_2}{2q-1}+\frac{p^3A_3}{3q-2},\qquad
 Y_-=\frac{D_0}{p}+\frac{pD_1}{p+N}
       +\frac{p^2D_2}{p+2N}+\frac{p^3D_3}{p+3N}.
\]
Here \(A_0=0\) and \(t^N/p-1\in p^{q-1}O\); the denominator estimates following (3), with \(j\ge4\), give valuation at least four on the omitted terms (in the exceptional congruence classes, \(1+jN,p+jN<p^{j-3}\)). Thus (5) compares the original divided endpoint in the first row with the *same unit's* genuine conjugate exponent row. Qualitative nonvanishing of the rational-primitive return computed on a Chebotarev subray determines neither this difference nor the whole usual group.

## Registration and verification

This is R57 Supplement 301. The original fourth-precision one-coordinate argument is [Supplement 300](R57-three-hundredth-supplement-the-original-inert-unit-at-fourth-local-precision.md). The complete mathematical draft is 10,236 bytes, SHA256 d0c0a11b5f11fa80221e1167b0a838da7efb62a346aa3eee8f01e0792750a9d3. Root and both other mathematical reviewers read it in full. The checks include the ghost coefficients modulo p squared, the two genuine units giving a basis of the entire local component, the coefficient Frobenius after normalization, both old smoothing multipliers and the exceptional tail at p=7, j=7. The Rubin local condition and idelic sequence are those directly checked in Supplement 300.

The local module has rank two over O and its global-unit submodule has rank one. The displayed integral coordinates do not assert that the global submodule is primitive in either local coordinate. All coefficient tests keep the full usual residual group and do not exclude infinitely many simultaneous high-divisibility primes.
