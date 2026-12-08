# R1388 — 原分裂通常 Selmer 检验的阶数等于单个权导数阶数的两倍

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-order-of-the-split-usual-selmer-test-as-twice-one-weight-derivative-order.md)。以下保留全部证明正文。

# The split usual-Selmer test as twice the order of one ordinary quaternionic period

Let \(D=E_{-648}\), \(D'=E_{-200}\), \(R_0=E_{5625}\) and \(K=\mathbf Q(\sqrt{-3})\). Use [the primitive split characters and two toric factorizations](../notes/2026-12-08-the-weighted-ordinary-isogeny-trace-and-one-quadratic-central-value-at-both-types-of-prime.md) and [the simultaneous arithmetic normalization and normalizer phase](../notes/2026-12-08-the-normalizer-phase-of-the-two-original-split-toric-periods-and-the-ordinary-reference.md). Take \(p\equiv1\bmod24\) split completely in the fixed fields of the two old characters, of \(D'[2]\), and, for convenience in comparing the old arithmetic translations, of the fourth roots of \(2,3,5\). These are simultaneous complete-splitting conditions on one fixed number field. Exclude the finitely many bad primes of the cited comparisons. Put \(m=(p-1)/2,\ h=m/2\).

There is a single analytic ratio \(\mathcal R_p(X)\) of two **ordinary quaternionic Hida periods**, on a neighborhood of weight two in the connected weight variable \(X\), with
\[
 \mathcal R_p(0)=0,\qquad
 \operatorname{ord}_{T=0} A_{D,p}(T)
        =2\operatorname{ord}_{X=0}\mathcal R_p(X) <\infty .          \tag{1}
\]
Here \(A_{D,p}\) is the bounded Katz function on the original anticyclotomic branch of \(D\). In particular
\[
 \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}
 (D/\mathbf Q)\ \le\ 2\operatorname{ord}_0\mathcal R_p.
\]
Thus \(\mathcal R_p'(0)\ne0\), of **any finite valuation**, implies that the entire usual \(\Sha(D/\mathbf Q)[p^\infty]\) is finite. This is an assertion at the indicated split study primes; a horizontal nonvanishing assertion for this derivative is still needed. The proof needs one actual analytic family near weight two, not a collection of unrelated lifts congruent modulo \(p\).

## The connected weights and the primitive arithmetic factors

Fix the arithmetic CM type and put \(\Phi=\phi_{D'}\), \(\Phi_u=\Phi/N^{1/2}\), \(\sigma=\operatorname{Teich}(\widehat\Phi/\widehat{\bar\Phi})^{-h}\). Consider
\[
             n=n_r=mp^r,\qquad r=0,1,\ldots .
\]
Then \(n\equiv m\bmod 2(p-1)\), since \(p^r\equiv1\bmod4\). In particular \(12\mid n\), \(n/2\equiv h\bmod(p-1)\), and all four old Hecke and toric characters in the two factorizations have exactly the same finite type as at \(m\). The quartic character \(\sigma\) is fixed for this \(p\), and \(\sigma^2=\chi_{p^*}\circ N\), where \(p^*=p\) on this set. Set
\[
 \Pi_n=\operatorname{AI}(\Phi_u^{n+1}\sigma),\qquad
 \Omega_{\lambda,n}=\Phi_u^{n}\sigma\lambda,\qquad
 \Omega_{\xi,n}=\Phi_u^{n}\sigma\xi^{-1}.
\]
The compact old tests at \(2,3,5\) are the original full tests, including the uniformizer component at \(3\). The powers \(\Phi_u^{n}\) are trivial there, including the possible \((-1)^{n/2}\) on \(\sqrt{-3}\). At \(p\), \(\Omega_{\lambda,n}\) and \(\Omega_{\xi,n}\) are the same local character on the entire split torus, as the two old local Frobenius characters are trivial there. They therefore use the same local test, including the same radial normalization. At infinity take the same extreme line of degree \(n\).

For precision, the products with the base-change constituents \(\Phi_u^{n+1}\sigma\) and its inverse give one high and one low factor in each row. The high slot has finite factor \(\sigma^2\) and the low slot cancels \(\sigma\) exactly. The old identities
\[
       \Phi\xi=\phi_R,\quad\Phi\xi^{-1}=\phi_D,\quad
       \Phi\lambda=\phi_{R_0},\quad\Phi\lambda^{-1}=\phi_{D_0},
       \qquad R=E_{-45000},\ D_0=E_{81}
\]
continue to determine the full finite characters, since \(2n+1\equiv1\bmod6\). Moving back from unitary normalization, the two high factors are
\(L_K(\phi_C^{\,2n+1}(\chi_{p^*}\circ N),\,n+1)\), \(C=D,R_0\), and the respective low factors are \(L(R,1),L(D_0,1)\). Both low values are fixed and nonzero. The same-representation Waldspurger ratios thus cancel the Petersson and adjoint factors, the entire \(p\)-test and the archimedean factor at this very weight \(n\). The residual old normalized local integrals are fixed nonzero constants. The relative conversion of the two high primitive values to \(H_{C^{(p^*)}}(n)\) uses the very same \(n!\), the same power of \(2\pi/\sqrt3\), the same \(p\) in \(f_C'=pf_C\) and the same square root of \(p^*\) in \(\Omega_{C'}=\Omega_C/\sqrt{p^*}\). Their other conductor and period ratios are powers of fixed nonzero algebraic numbers supported at finitely many primes. This is a relative cancellation, including when \(n!\) itself has arbitrarily large valuation.

The proof of the normalizer phase in the cited note now applies at **each \(n_r\)**. Its constant depends only on the two compact old tests: \(j\) and their local characters are fixed, and the common \(p\)- and archimedean factors cancel before any valuation is taken. With the same arithmetic normalization let \(R_{p,n}=P_{\xi,n}/P_{\lambda,n}\) whenever the reference is nonzero. Thus
\[
  2v_p R_{p,n}=v_p H_{D^{(p^*)}}(n)-v_p H_{R_0^{(p^*)}}(n).      \tag{2}
\]
Here and below a zero numerator has valuation \(+\infty\). This compares the two physical conjugate valuations at the split prime by means of the normalizer, and does not identify two distinct coefficient places by fiat.

For the ordinary Katz comparison put \(w_C=\widehat{\phi_C/\bar\phi_C}\), \(\vartheta_C=\operatorname{Teich}(w_C)\), \(u=w_C^{p-1}(\gamma)\) for the primitive anticyclotomic generator, \(v_p(u-1)=1\). The two curves have the same \(u\). At weight \(n\) use the specialization
\[
 T_n=u^{n/(p-1)}-1,\qquad
 \psi_{C,n}=\phi_C(\phi_C/\bar\phi_C)^n\vartheta_C^{-n}.
\]
The finite factor \(\vartheta_C^{-n}\) equals \(\chi_{p^*}\circ N\): on the two split residue fields \(\omega_{\mathfrak q}^{-n}\omega_{\bar{\mathfrak q}}^n\) gives the quadratic norm character, and its old factors are trivial because \(12\mid n\). Hence
\(L_K(\psi_{C,n}^{-1},0)=L_K(\bar\phi_C^{\,2n+1}(\chi_{p^*}\circ N),n+1)\); conjugation of ideals gives the high value above. Both \(p\)-components are primitive of conductor one, so neither deleted Euler factor is present. In [Bannai–Kobayashi, Definition 3.9 and Theorem 3.11](https://arxiv.org/pdf/math/0610163), the factor at the chosen \(\mathfrak q\) is the de-ramified character value divided by \(p\), times a Gauss sum for the quadratic unit character. The first factor has valuation \(n\): its numerator has valuation \(n+1\) by the Hecke type. The second has valuation \(m/(p-1)=1/2\) with any of the fixed unit choices of additive generator. Thus \(v_p(\tau_{\psi_{C,n}})=n+1/2\) for **both** curves. The \(n!\) and the algebraic and ordinary relative periods in their ratio have the same costs just computed (the ordinary CM periods are units). The rank-zero reference Katz series is an integral unit by [the split ordinary calculation](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md). In particular its primitive high value is nonzero at every \(n_r\), so also \(P_{\lambda,n_r}\ne0\). Altogether
\[
                       2v_p R_{p,n_r}=v_p A_{D,p}(T_{n_r}) .        \tag{3}
\]
All the cancellation in (3) precedes passage to the limit.

## One analytic definite-quaternionic germ for the tower

We explain a construction on a sufficiently small neighborhood. It suffices even if integral control over the entire weight disk is not used. Let \(g=1+p\) in the connected weight coordinate, with \(X_n=g^n-1\); replacing \(g\) by any topological generator changes its tangent by a unit. Remove the finite Dirichlet determinant twist \(\omega_{\rm cyc}^{h}\) from the arithmetic representation belonging to \(\Pi_n\). The result is the theta induction of
\[
                         \Phi\,\langle\widehat\Phi\rangle^{\,n}.
\]
Indeed \(\omega_\Phi^n(\omega_\Phi/\omega_{\bar\Phi})^{-h}
(\omega_\Phi\omega_{\bar\Phi})^{-h}=\omega_\Phi^{\,n-2h}=1\).
The split places of \(K\) at \(p\) have respectively one trivial and one possibly nontrivial tame unit character in this induction. This is the ordinary one-prime CM Hida family through the ordinary stabilization of \(D'\). Explicitly one can construct its \(q\)-coefficients by summing \(\Phi(\mathfrak a)[\langle\widehat\Phi(\mathfrak a)\rangle]\) over ideals of the given norm prime to the old conductor and the chosen ordinary omitted prime at \(p\). These bounded coefficients specialize to the ordinary theta series, with the remaining \(p\)-root a unit. At \(n=0\) this is the ordinary stabilization of the weight-two form. Its residual representation is irreducible for large \(p\): the two inducing residual characters have different inertia at the two split places over \(p\), and are interchanged by conjugation. The refinement is ordinary and regular at weight two.

For the required local existence of the quaternionic Hida eigenvector one may use [Dall'Ava–Horawa, §§3.4–4.3, Proposition 3.10, Lemma 3.14, Theorem 4.23, Proposition 4.26, Theorem 4.27 and Corollary 4.28](https://people.maths.ox.ac.uk/horawa/Triple_product.pdf). Here the only division prime is the odd prime \(5\), of classical conductor exponent two. The local induction at \(5\) is the depth-zero regular type from the unramified quadratic extension: its residue character has nontrivial order-three restriction to the norm-one group. A twist through the norm is trivial on that group and cannot lower its conductor. Thus the type is twist-minimal, and its central character is unramified at \(5\); at the other old primes take the exact split newvector level. The arithmetic level has a factor \(5^2\) at the sole division prime \(5\), the special-order case of their construction. Their local normalizer separates the two-dimensional newspace into two lines. Choose one sign through the actual weight-two point. Proposition 4.26 realizes the ordinary eigenfamily by functions on the quaternionic tower, and Theorem 4.27 and Corollary 4.28 give a single generator after shrinking the affinoid about that classical point, with the indicated classical specializations. Equivalently Theorem 4.23 gives the signed lift of the given CM eigenfamily. The arithmetic weight on this CM branch is the connected parameter above. We use a local neighborhood containing the original ordinary weight-two point; no assertion of global integral freeness for their special-order newvector module is needed. The authors explicitly separate these two claims following their Proposition 5.1.

Here are details on evaluation and the tame operations on that generator. At \(2,3,5\) take the two finite old combinations of translates starting from the same local newvectors as in the normalizer proof. At \(5\) any chosen nonzero signed vector suffices: its translates span the irreducible local constituent, and the compact toric tests are obtained from it in the common finite old model. At \(2,3\) apply the corresponding fixed old operations on the split side; lowering the tame compact to a common subgroup is harmless for evaluating these translates. In arithmetic normalization a translate \(b\) supported at the old primes has the extra relative norm factor \(q_b^{n/2}\), where \(q_b=\prod_{\ell\mid30}\ell^{v_\ell({\rm Nrd}(b_\ell))}\); this is the difference between the degree-\(n\) arithmetic and unitary central normalization relative to weight two. Removing the finite determinant twist contributes \(\omega(q_b)^{-h}\). Therefore the factor at \(n_r\) is exactly \(\langle q_b\rangle^{n/2}\); in reciprocal translation conventions both powers are inverted. Multiply the arithmetic translate by the inverse of this analytic factor when using a sum of translates with different norms. Analyticity follows by the group-algebra character of the principal unit \(\langle q_b\rangle^{1/2}\). Under the additional fourth-power splitting condition all old finite determinant phases are one even separately, and the fixed choice of the local signed line corresponds to the same unitary old vector throughout. In particular these two old combinations have the same relative normalization at all \(n_r\) as in (2). This compensation tends to one at the base.

In the finite CM torus sum choose the split \(p\)-frame once so that the extreme algebraic covector is the one in the Hida evaluation formula. The integral CM idempotents of \(\mathcal O_{K,p}\simeq\mathbf Z_p\oplus\mathbf Z_p\) give such a basis in \({\rm GL}_2(\mathbf Z_p)\). Choose the ordinary CM type matching the retained root; conjugating the entire construction switches both types and both labels together. In the one-prime newvector model the split unit torus with this orientation has trivial first diagonal unit character after the simultaneous determinant untwist. Its other diagonal unit action cancels the remaining central character. Thus the global compact-unit sum can use representatives supported only at the bad old places: \(K\) has class number one, all other local unit subgroups act with matching characters, and \(\mathcal O_K^\times\) has order six. The tame characters on these representatives are fixed, including the ratios of finite Haar volumes. The compact-unit sum is the full adelic toric evaluation in this frame, not a restriction to one old mark. At \(p\), replacing the supported common test by the undepleted one-prime newvector multiplies both periods by the same nonzero factor. In the unitary split Kirillov integral its radial series is geometric; the normalized nonnegative-valuation term has modulus \(p^{-1/2}\) per step and the character is unitary. At the base the ordinary stabilization factor was computed separately in the normalizer comparison. These choices yield the same ratio \(R_{p,n}\).

For each fixed adelic representative \(b\), specialization of the scalar-valued Hida evaluation is the extreme algebraic coordinate \(\langle f_n(b),X_1^n\rangle_n\), with \(X_1\) the fixed basis covector, as in [Hsieh, Theorem 4.2(2)](https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf) and the explicit specialization in Dall'Ava–Horawa Corollary 4.28. A common frame determinant or Haar scalar cancels between the two periods. Taking the two finite old sums of these analytic evaluations, including the preceding norm compensation, gives analytic functions \(P_\lambda(X),P_\xi(X)\). The spherical weight-two reference is nonzero; its ordinary specialization (5) of the normalizer comparison is \((1-\alpha^{-1})P_\lambda^{\rm sph}(0)\ne0\). The numerator at zero is zero by the primitive weight-two factor containing \(L(D,1)=0\). Multiplying the common eigenfamily by a nonzero analytic generator factor has no effect on its ratio. Shrink the disk further if necessary; the quotient
\[
                 \mathcal R_p(X)=P_\xi(X)/P_\lambda(X)
\]
is analytic there and equals the algebraic toric ratio at all \(X_{n_r}\) in this neighborhood. This is an actual analytic germ, not a conclusion from reductions of arbitrarily chosen eigenvectors in distinct weights. There is also a direct integral construction at this exact old level. Equations (1), (7) and (8) in [the integral family of the two original split toric periods](../notes/2026-12-08-an-integral-ordinary-family-for-the-two-original-split-toric-periods.md) give a unique \(R(X)\in\mathcal O[[X]]\), with a unit reference and these actual ratios at every \(n_r\), via the full ordinary lattice and successive integral projections. Its analytic germ agrees with the one above by equality on the tail. Alternatively this construction alone, together with (3), proves (1) and dispenses with the affinoid construction.

## Taking the order at the original prime

The entire sequence \(X_{n_r}\) converges to zero, so its tail lies in every neighborhood used above. Both \(v_p(X_{n_r})\) and \(v_p(T_{n_r})\) are \(r+1\) by the choice of the two generators and \(p\nmid m\). The Katz function is nonzero and has a finite order \(d_p\ge s_p\) by the split ordinary comparison. In particular (3) is finite for all sufficiently large \(r\); thus \(\mathcal R_p\) is not identically zero. Write \(b_p=v_p([T^{d_p}]A_{D,p})\) and \(c_p=v_p([X^{j_p}]\mathcal R_p)\), \(j_p=\operatorname{ord}_0\mathcal R_p\). Convergence on the disk implies
\[
             (r+1)d_p+b_p
                     =2\big((r+1)j_p+c_p\big)\qquad(r\gg_p0).
\]
The parenthesized leading terms are unique in valuation for large \(r\), regardless of how small the initial disk is. Comparing the slopes proves (1); the constant terms also give \(b_p=2c_p\) in the stated relative normalizations, where both coordinates have tangent of valuation one on the tower. If \(\mathcal R_p'(0)\ne0\), the usual Selmer corank is at most two and the two independent rational points make it exactly two. The usual Kummer sequence then gives finiteness of the whole primary group. An infinite primary group requires the analytic identity \(\mathcal R_p'(0)=0\); a derivative of positive finite valuation is already enough to contradict it. No part of this argument proves nonvanishing of the derivative at infinitely many distinct primes.
