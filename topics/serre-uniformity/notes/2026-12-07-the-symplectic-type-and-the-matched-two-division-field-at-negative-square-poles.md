# The symplectic type and the matched two-division field at negative square poles

Let \(p^h\) be an attained exceptional nonsplit-Cartan depth, with \(p>37\). Use the negative-square pole setting of [the two rational points](2026-12-07-two-horizontal-tangents-and-the-selmer-group-of-the-original-eisenstein-comparison.md). Thus \(M=\mathbf Q(\zeta_3)\) is the original Cartan field, \(p\equiv2\bmod3\), \(u,v>1\) are coprime, and \((uv,6)=1\). Put
\[
 S=u^2-v^2,\quad D=u^2+v^2,\qquad
 C:y^2=x^3-3S^2x+2DS^2 .
\]
Write \(w=v_2S\ge5\). By [the rational three-kernel result](2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md) there is a positive cube-free \(b\) and a \(G_{\mathbf Q}\)-module isomorphism \(C[p^h]\simeq A[p^h]\), where \(A:y^2=x^3+b^2\). All statements below concern this same \(A\). The original pole conditions give \(p^h\mid v_q(uv)\) and \(q\equiv\chi_{-3}(q)\bmod p^h\) at every \(q\mid uv\). In particular \(u=x^{p^h},v=y^{p^h}\) for positive coprime integers \(x,y\).

## 1. The local comparison at three determines the global symplectic type

The determinant of every \(G_{\mathbf Q}\)-isomorphism \(C[p^h]\to A[p^h]\), measured in symplectic bases, is a square in \((\mathbf Z/p^h)^\times\).

Set \(b'=S\sqrt{2D}\in\mathbf Q_3\). The square root exists since \(3\mid S\) and \(2D\equiv 4v^2\bmod3\). The comparison in [the cubic descent note, Section 3](2026-12-07-the-size-and-three-descent-of-the-original-cubic-twist-at-negative-square-poles.md) gives \([b]_3=[b']_3\) in \(\mathbf Q_3^\times/\mathbf Q_3^{\times3}\). In particular \(A_{b'^2}:y^2=x^3+b'^2\) is isomorphic to \(A\) over \(\mathbf Q_3\). The isomorphism on \(p^h\)-torsion between \(C\) and \(A_{b'^2}\) used in that comparison preserves the Weil pairing. Indeed both curves have the same smooth special fibre over a common finite extension, with the same descent action. Specialization is an isometry for the prime-to-three Weil pairing, and the identification of the two special fibres is an isomorphism of elliptic curves sending origins to origins. Composing with the rational local isomorphism of the CM models gives a symplectic \(G_{\mathbf Q_3}\)-isomorphism.

To determine its centralizer modulo \(p\), take \(\lambda_0^2=\sqrt{-3}\) and \(L=M_3(\lambda_0)\), of residue field \(\mathbf F_3\). The reference \(A_1:y^2=x^3+1\) has good reduction \(Y^2=X^3-X\) there. Its degree-one Frobenius eigenvalues on the two CM lines have ratio \(-1\), by the count of four points over \(\mathbf F_3\). A cubic twist multiplies that ratio by a cube root of unity. Thus a lift of this Frobenius in \(G_L\) acts on \(A[p]\) by a nonscalar element in the nonsplit Cartan \(\mathbf F_{p^2}^\times\). Its centralizer is that Cartan. An element of \(G_{\mathbf Q_3}\setminus G_{M_3}\) exchanges the two CM lines, so the simultaneous centralizer consists of scalars. Every isomorphism restricted to this decomposition group consequently has the same symplectic type as the isomorphism constructed above. A unit which is a square modulo the odd prime \(p\) is a square modulo \(p^h\).

## 2. Every reversed cubic inertia prime is a quadratic residue

For \(q\ge5,\ 3\nmid v_qS\) put \(s_q=v_qS\). The matching exponents satisfy \(v_qb\equiv \pm s_q\bmod3\). Call the prime reversed if \(v_qb\equiv-s_q\bmod3\). The prime \(p\) cannot be reversed, by its actual local comparison. For every reversed \(q\) one has
\[
                           \left(\frac{q}{p}\right)=1.                    \tag{1}
\]
When \(q\) splits in \(M\), one also has \(q\ge 3p^{2h}/4\).

Indeed \(2D=4v^2+2S\) has a square root in \(\mathbf Q_q\) congruent to \(2v\bmod q\). Write \(b'_q=S\sqrt{2D}\). Over an extension containing \(\lambda^3=b'_q\), both \(C\) and \(A_{b_q'^2}\) reduce under \(x=\lambda^2X,\ y=\lambda^3Y\) to \(Y^2=X^3+1\), with the same descent action. The linear coefficient of the scaled \(C\) has positive valuation \(2s_q/3\). As in Section 1 this identifies their \(p^h\)-torsion symplectically over \(G_{\mathbf Q_q}\). On inertia the cubic twists by \(b\) and \(b'_q\) have opposite nontrivial characters on the specified CM line at a reversed prime. Thus a comparison between them exchanges the two CM lines.

If \(q\) splits, the ratio of the Frobenius eigenvalues of \(A_1\) is \(\pi/\bar\pi\) for an Eisenstein integer of norm \(q\). Both twisting characters have order dividing three. Exchanging the lines therefore gives \((\pi/\bar\pi)^3=1\bmod p^h\). The three roots of unity modulo \(p^h\mathcal O_M\) of order dividing three lift uniquely to \(\mu_3(M)\). Choose \(\epsilon\in\mu_6(M)\) so that \(\epsilon\pi\equiv\overline{\epsilon\pi}\bmod p^h\). If \(\epsilon\pi=X+Y\zeta_3\), then \(p^h\mid Y\) and \(Y\ne0\), since \(q\) is not a rational square. The norm is a nonzero square modulo \(p\) and is at least \(3Y^2/4\), proving both assertions for split \(q\).

If \(q\) is inert, use one symplectic identification over \(\overline{\mathbf Q}_q\) of each twist with \(A_1\), from its actual cube root. These identify the modules with the same \(\mathbf F_{p^2}\)-line modulo \(p\). Write \(\sigma(z)=z^p\). Arithmetic Frobenius on \(A_1[p]\) is \(c\sigma\) with \(N(c)=-q\bmod p\), by its trace zero and determinant \(q\). It acts on the two twists by \(c_1\sigma,c_2\sigma\), where \(c_i/c\in\mu_3\). The line-exchanging local comparison has the form \(a\sigma\), so \(a^{p-1}=c_1^p/c_2\), which belongs to \(c^{p-1}\mu_3\). Since \(3\mid(p+1)/2\), raising this relation to \((p+1)/2\) gives
\[
  \left(\frac{N(a)}p\right)=\left(\frac{N(c)}p\right)
                        =\left(\frac{-q}p\right).
\]
The determinant of \(\sigma\) is \(-1\). The symplectic type of this line-exchanging comparison is therefore \((q/p)\). Section 1 fixes it to \(+1\), proving (1).

## 3. Equality of the two genuine two-division fields

Suppose
\[
                        \mathbf Q(C[2])=\mathbf Q(A[2])
\]
and the common extension of \(M\) has degree three. There is an actual choice
\[
                 F\in\{u+v,u-v\}\quad\hbox{with}\quad[b/S]=[F]
                   \quad\hbox{in }\mathbf Q^\times/\mathbf Q^{\times3}. \tag{2}
\]
For either of the two signs of \(u-v\) this defines the same class. The choice does not vary with the place.

To verify (2), put \(U=u+v,\ V=u-v\) and \(z^3=U/V\). A root of the cubic for \(C[2]\) is \(-S(z+z^{-1})\), by \(S=UV\) and \(z^3+z^{-3}=2D/S\). Its splitting field over \(M\) is \(M(z)\) in the nontrivial case. For \(A\) the splitting field is \(M(\sqrt[3]b)\). Equality says \([b]=[U/V]^{\pm1}\) over \(M\) and also over \(\mathbf Q\), since the quadratic extension preserves injectivity on cubic classes. Dividing by \(S=UV\) gives \([F]=[V]\) or \([U]\).

One then has
\[
             v_2F\equiv1\bmod3,\qquad 3\mid v_3F,\qquad 3\mid v_pF.     \tag{3}
\]
For the first assertion, \(D/2=v^2+S/2\equiv v^2\bmod16\) since \(w\ge5\), so \(b'_2=S\sqrt{2D}\) is in \(\mathbf Q_2\) with valuation \(w+1\). The common good reduction used at 2 is \(Y^2+Y=X^3\) after \(\lambda^3=2b'_2,\ x=\lambda^2X,\ y=\lambda^3(Y+1/2)\). This is also the good model for \(A_{b_2'^2}\); for \(A\) replace \(b'_2\) by \(b\). Equivalently \(A_4:y^2=x^3+16\) is the good reference at 2. Over the unramified quadratic extension the cubic inertia characters in the comparison coincide or are inverse, with a trivial character on one side exactly when the other is trivial. Thus \(v_2 b+1\equiv\pm(w+2)\bmod3\). Subtracting \(w\) gives \(v_2 F\equiv 1\) or \(w\bmod3\). The two possible valuations are exactly 1 and \(w-1\). Their residues have only 1 in common with the allowed pair of residues. At 3, Section 1 gives \(v_3b\equiv v_3S\bmod3\). At \(p\) this follows from the actual good supersingular comparison in the rational three-kernel result.

In particular, when \(w\not\equiv2\bmod3\), \(F\) must be the factor of 2-adic valuation exactly one. The prime divisors 3 and \(p\) divide the same one of \(u+v,u-v\), since the pole conditions give
\[
                  u\equiv\chi_{-3}(u),\quad v\equiv\chi_{-3}(v)
                         \pmod {p^h}.
\]
If \(3\nmid v_3S\) or \(3\nmid v_pS\), (3) forces \(F\) to be the other factor. Consequently
\[
 \left.
 \begin{array}{c}
  w\not\equiv2\bmod3,\\
  3\nmid v_3S\ \text{or}\ 3\nmid v_pS
 \end{array}\right\}
 \quad\Longrightarrow\quad
                   \left(\frac{3}{uv}\right)=+1                       \tag{4}
\]
on the equal-field branch. Indeed the factor of 2-adic valuation one is \(u+v\) exactly when \(u,v\) agree modulo four. The factor prime to 3 is \(u+v\) exactly when \(u,v\) agree modulo three. Agreement of these two tests is \(\chi_{-4}(uv)\chi_{-3}(uv)=+1\). The earlier direct condition on \(p\equiv5\bmod12\) for the full negative-square locus already imposed this particular sign there. Formula (4) also covers \(p\equiv11\bmod12\) on the stated equal-field branch.

## 4. A necessary divisor of the original integer roots

At every \(q\ge5\) dividing \(F\) with \(3\nmid v_qF\), one has \(v_qS=v_qF\) since \((U,V)\mid2\). Equation (2) gives \(v_qb\equiv2v_qF\), so this \(q\) is reversed. In particular \(q\ne p\) and \((q/p)=1\). Write
\[
                 B_F=\frac{|F|}{2^{v_2F}3^{v_3F}p^{v_pF}} .
\]
If \((B_F/p)=-1\), there exists a prime \(q\ge5\), \(q\ne p\), with
\[
 \left(\frac qp\right)=-1,\qquad v_qF\equiv3\bmod6 .
\]
Moreover the same prime divides the original \(x+y\) or \(x-y\) with exactly that valuation, according as \(F=u+v\) or \(u-v\). Indeed \(x/y\bmod q\) has order dividing \(2p^h\). If that order is divisible by \(p\), then \(q\equiv1\bmod p\), which would make \(q\) a square modulo \(p\). Thus \(x/y\equiv-1\) for the plus factor and \(+1\) for the minus factor. The prime is odd and coprime to \(p\), so lifting the exponent gives the valuation equality.

For example, suppose \(p\equiv11\bmod12,\ u,v\equiv2\bmod3,\ v_2(u+v)=1\), and \(w\not\equiv2\bmod3\). Then \(F=u+v\), the numerator \(F/2\) is prime to \(6p\), and \(F/2\equiv-1\bmod p\). A matching of the two two-division fields forces an odd prime occurring to exponent \(3\bmod6\) in \(x+y\). The same conclusion holds with \(w\) unrestricted if instead \(3\nmid v_3S\) or \(3\nmid v_pS\). Thus a square-free or cube-free odd part of \(x+y\) excludes the matched field in this case even when both contact products and the number of split poles are unbounded. If the two-division fields differ, the estimates for that separate case must be applied to their genuine characters. None of the arguments here asserts a bound on \(p\) merely from the absence of a match.
