# R1 — A common original quadratic form at every finite collection of tame axes; mixed-only witnesses

**Proved intermediate result.** Fix a sufficiently large ordinary study prime \(p\) and either of the two actual curves \(E=E_{137},E_{219}\). This result concerns the original period-normalized cyclotomic Mazur–Tate elements and usual Selmer conditions. It supplies a common scalar for arbitrary finite auxiliary sets, rather than an auxiliary-dependent scalar for each pair. Its density statements are for fixed study \(p\); it does not show that infinitely many \(p\) succeed.

Put \(k=\mathbf F_p\), \(V=\operatorname{Sel}_p(E/\mathbf Q)\), \(t=\dim_k V\ge2\). Choose the fixed cup primitives and ramification set \(S\) of [#52 R36](../../Astra-ShaPair-94578025-20261204/results/R36-prime-cyclic-auxiliary-and-the-actual-second-usual-selmer-layer.md), for both curves simultaneously. Enlarge \(S\) by the old bad primes and \(p\). Define \(\mathcal A_p\) to be the good inert auxiliary primes \(q\equiv1\bmod p\) outside \(S\) for which every rational prime in \(S\) is a \(p\)-th power modulo \(q\). Omit the finitely many ramified primes of the fixed cochain quotient. This progression with Kummer splitting has positive natural density by R36's base-field construction. Fix a nonzero additive character \(\chi_q:(\mathbf Z/q)^\times\to k\) for each \(q\) (and use one Artin convention throughout). The generator of the degree-\(p\) cyclotomic quotient is chosen so that its \(\chi_q\)-value is one. For each \(q\) let \(B_q\) be the symmetric Morgan–Smith obstruction form on \(V\) for \(E[p]\otimes k[\epsilon]/\epsilon^2\), with Galois action \(1+\epsilon\chi_q\), using the usual finite local Kummer conditions of R36 and the fixed identification \((1/p)\mathbf Z/\mathbf Z\simeq k\). Fix the same basis of \(V\) at every auxiliary.

For a finite nonempty set \(F\subset\mathcal A_p\) put \(m_F=\prod_{q\in F}q\), \(A_F=\mathbf Z_p[(C_p)^F]\), and \(T_q=g_q-1\). Let \(\theta_F^{(2)}\) denote the actual degree-two homogeneous part of the original \(\Theta_{E,m_F}\) modulo \((p,I^3)\), in the independent square and mixed monomials. Then:

* If \(t>2\), all \(\theta_F^{(2)}\) vanish.
* If \(t=2\), there is one \(\lambda=\lambda_{p,E}\in k^\times\), independent of \(F\), for which
\[
 (-2)^{1-|F|}\theta_F^{(2)}=\lambda\det\left(\sum_{q\in F}T_q B_q\right).
 \tag{1}
\]
The same form and the same scalar work even if every individual auxiliary in \(F\) has zero quadratic coefficient.
* In the latter case, there are genuine pairs \(q,r\) with both original single-auxiliary quadratic coefficients zero but the original mixed coefficient at \(qr\) nonzero. For a fixed \(q\in\mathcal A_p\) with \(\operatorname{rank}B_q=1\), the relative density of \(r\in\mathcal A_p\) for which the mixed coefficient is nonzero is \(1-1/p\). The relative density for which the mixed coefficient is nonzero **and** the original quadratic coefficient at \(r\) is zero is \((p-1)/p^2\). With both curves having \(t=2\), one can fix a single \(q\) with both obstruction forms of rank one, and the joint mixed-only event at \(r\) has relative density \(((p-1)/p^2)^2\). These assertions are not derived from independent conjectural modular-symbol weights.

## 1. The genuine multi-auxiliary matrix and its common linearization

Use the compact ordinary Selmer complex of [#84 R3, §2](../../Astra-ShaPair-93e06dda-20261205/results/R3-optimal-original-augmentation-coefficients-at-a-fixed-ordinary-prime.md) over \(A_F\), for the coefficient module \(T_p E\otimes A_F\). At \(p\) use the formal line, at old bad places and primes in \(F\) use zero (the local complexes are acyclic), and elsewhere use unramified conditions. All these are the actual usual Kummer conditions: at \(q\in F\), Frobenius on \(E[p]\) has trace zero and determinant one, hence neither it nor its dual has invariants; after a \(p\)-extension the invariants still vanish by the fixed-vector lemma for a finite \(p\)-group. At the old bad places the same conclusion holds outside the fixed local torsion exclusions in R3. At \(p\) the auxiliary extensions are unramified, and the nonanomalous ordinary CM formal-line comparison of R3 works at every finite level. These arguments do not require any restriction on cross-residues between the members of \(F\).

The perfectness, derived base change and minimalization in R3 §2, extended to the product of cyclic groups in [#85 R7, The actual two-prime determinant](../../Astra-ShaPair-053b0974-20261205/results/R7-offdiagonal-residue-and-zero-actual-mixed-coefficients.md), apply verbatim to any finite \(F\). Indeed the global/full-local/formal-line input modules are finite free over \(A_F\); the perfect cochain amplitudes are \([0,2]\), the Selmer cone has amplitude \([0,3]\), and the finite-type free-resolution truncation argument for arbitrary coefficient quotients does not depend on the number of factors. Reduction at the residual augmentation has cohomology \(V,V^*\) in degrees 1,2 with no other cohomology. At each added auxiliary the unramified complex is acyclic as well, since Frobenius minus one is invertible. The localization triangle identifies these residual cohomology spaces canonically with the fixed ground spaces; choose the same residual bases, with \(V^*\) dual to \(V\), for every \(F\). Minimalization gives
\[
 D_F:A_F^t\longrightarrow A_F^t,\qquad
 H^2(C_F)=\operatorname{Sel}_{p^\infty}(E/M_F)^\vee,
\]
where \(M_F\) is the compositum of the actual degree-\(p\) subfields. Over \(k\), the linear part of this matrix is \(\sum_{q\in F}T_q L_q\). For \(q\in F\) the map \(L_q:V\to V^*\) is intrinsic, since the coefficient specialization \(T_q\mapsto\epsilon\), all other \(T_r\mapsto0\), gives the same connecting homomorphism in the self-dual residual Selmer sequence. More generally if \(\chi=\sum_{q\in F}u_q\chi_q\), then \(T_q\mapsto u_q\epsilon\) gives the actual dual-number coefficient module for \(\chi\), and its connecting map is \(\sum_q u_q L_q\). This proves linearity with the fixed ground bases, rather than comparing arbitrary matrix presentations across fields.

## 2. A common comparison of the connecting map with the actual symmetric obstruction

We verify linearity of the Morgan–Smith form on this particular thin auxiliary family. The old local characters all vanish by the definition of \(\mathcal A_p\); at the listed good auxiliaries all local cohomology vanishes. For each \(q\) choose a local embedding for which the fixed global cocycles \(x_i\) vanish on its decomposition group: in the finite residual/cochain quotient, the conjugation changing \(x(g)\) by \((1-g)w\) is onto since \(g-1\) is invertible and the joint coordinates are onto over the base field, as proved in [#84 R7, Uniformity](../../Astra-ShaPair-93e06dda-20261205/results/R7-distribution-of-original-unit-classes-on-all-inert-auxiliaries.md). The cocycles are unramified there, so making \(x_i(g)=0\) makes the local restriction identically zero. Local embeddings can be chosen separately at distinct primes; the global cup invariants are independent of those choices.

For the character \(\chi=\sum u_q\chi_q\), the R36 §4 global lift \(x_i+0\epsilon\) has differential \(\chi\cup x_i\), and the correction is \(-\chi\cup b_{ij}\), where \(d b_{ij}=x_i\cup x_j\). At old places the local lift is the constant one and the correction zero. At each \(q\in F\) take the zero local lift. At all remaining finite primes the terms are unramified and have zero invariant. Hence the obstruction is exactly
\[
 B_\chi(x_i,x_j)=\sum_{q\in F}\operatorname{inv}_q(\chi\cup b_{ij})
               =\sum_{q\in F}u_q B_q(x_i,x_j).
 \tag{2}
\]
The cross-character \(\chi_r\), \(r\ne q\), is unramified at \(q\), as is \(b_{ij}\); their cup has zero invariant, proving the last equality without assuming mutual auxiliary splitting. These forms are the Morgan–Smith Definition 3.2 pairings: Proposition 3.5 gives their left radical as the image of the middle usual Selmer group. If the character is nonzero it cuts out an actual cyclic degree-\(p\) extension; its trace kernel gives the same exact finite coefficient sequence of R36/R7, with the formal-line and all local comparisons just checked. If \(\chi=0\) the split sequence gives zero. In both cases the coefficient exact sequence of the Selmer complexes identifies this image with \(\ker(\sum u_qL_q)\). The image of the connecting map is the annihilator of the same radical by finite Poitou–Tate duality, exactly as in R3 §3: the middle coefficient pairing uses \(\bar\epsilon=-\epsilon\), the dual map to the inclusion is reduction up to sign, and the formal-line and unramified local conditions are orthogonal complements. Thus for every finite combination,
\[
 \ker L_\chi=\operatorname{rad}B_\chi,\qquad
 \operatorname{im}L_\chi=(\operatorname{rad}B_\chi)^\perp.
 \tag{3}
\]
This is sufficient to compare matrices without asserting an unproved numerical equality between two cup conventions.

Now take \(t=2\). The surjectivity of all symmetric cochain corrections in R36, and the uniform distribution of actual obstruction matrices conditional on the old Kummer splitting in #84 R7, imply that \(B_q\) for \(q\in\mathcal A_p\) span \(\operatorname{Sym}_2(k)\): choose three distinct auxiliaries with rank-one forms on the lines generated by \((1,0),(0,1),(1,1)\). Any generator changes only the nonzero scalar on its line. Define a linear map \(\mathscr L:\operatorname{Sym}_2(k)\to\operatorname{Mat}_2(k)\) by taking any finite linear combination of the actual \(B_q\) to the same combination of \(L_q\). It is well-defined because \(B_\chi=0\) implies \(L_\chi=0\) by (3). For every rank-one symmetric \(B\), (3) forces \(\mathscr L(B)\) to be a nonzero scalar multiple of \(B\): both maps have the same one-dimensional kernel and the same one-dimensional image. Write \(e_1,e_2\) for the coordinate vectors and \(B_\pm=(e_1\pm e_2)(e_1\pm e_2)^t\). The relation
\[
 B_++B_-=2(e_1e_1^t+e_2e_2^t)
\]
forces the four corresponding nonzero scalars to be equal (compare the off-diagonal entry first, then both diagonal entries, and use \(p\ne2\)). The three forms \(e_1e_1^t,e_2e_2^t,B_+\) are a basis. Consequently \(\mathscr L=c\cdot\mathrm{id}\) for one \(c\in k^\times\), and every genuine \(L_q=cB_q\). This proof does not need any additional conjecture on the usual \(p\)-adic height.

## 3. Recovering the common scalar in the analytic element from one genuine anchor

The auxiliary-field analytic containment from [#85 R2, Finite integral theorem and Integral induction](../../Astra-ShaPair-053b0974-20261205/results/R2-original-squarefree-fitting.md) applies over \(A_F\) before passage to its ground quotient. At all auxiliary primes the usual and imprimitive conditions coincide by the local acyclicity proved in §1; the ordinary CM comparison and quadratic descent are R3 §1. Thus the actual \(J_{m_F}\) lies in \((\det D_F)\) over the faithfully flat unramified period coefficient extension. The exact integral interpolation in #85 R2 gives \(J_{m_F}=G_{m_F}^{-1}\Theta_{E,m_F}\) plus terms containing at least one norm \(N_q\). For order-\(p\) quotients, each \(N_q\bmod p=T_q^{p-1}\), hence these terms vanish modulo \(I^3\) for \(p\ge5\). The Gauss factor is a unit. This yields, modulo \((p,I^3)\), the actual containment of \(\Theta_{E,m_F}\) in the determinant ideal. Faithful flatness descends it to the original coefficient ring. Since the group-ring relations start in degree \(p\) after reduction, there are no relations among the quadratic monomials. For \(t>2\) the determinant has degree at least three, proving the first assertion. For \(t=2\) its quadratic part is \(c^2\det(\sum T_qB_q)\). Thus for each finite \(F\) some \(\lambda_F\in k\) gives \(\theta_F^{(2)}=\lambda_F\det(\sum T_qB_q)\).

Choose one auxiliary \(q_0\in\mathcal A_p\) with \(\det B_{q_0}\ne0\), possible by R36/R7. Since \(t=2\), the actual original single-auxiliary coefficient \(a_{q_0}=[T_{q_0}^2]\Theta_{E,q_0}\) is nonzero by the two-way **unit** comparison of #84 R7, not an assumed analytic unit. Define \(\lambda=a_{q_0}/\det B_{q_0}\in k^\times\).

For every finite \(F\) containing \(q_0\), project the true element to the \(q_0\) group. The good-prime modular-symbol norm law of #85 R2 is
\[
 \operatorname{pr}_{b}^{bq}\Theta_{E,bq}
 =(a_q(E)-[q]-[q]^{-1})\Theta_{E,b}.
\]
Every \(q\in\mathcal A_p\) is inert, so \(a_q(E)=0\); the multiplier has augmentation \(-2\). In degree two the multiplication therefore scales the remaining quadratic part by \(-2\), since the lower element has no degree zero or one part (as just proved by the determinant containment). Repeated projection proves
\[
 \lambda_F\det B_{q_0}=(-2)^{|F|-1}a_{q_0},\qquad
 \lambda_F=(-2)^{|F|-1}\lambda .
\]
If \(F\) does not contain \(q_0\), apply this equality to \(F\cup\{q_0\}\) and project to \(F\). The same norm law divides out one factor \(-2\), and dropping \(T_{q_0}\) on the determinant gives precisely (1), including when every coefficient on either side vanishes. No assumption on the multiplier at a family with all zero diagonal terms is needed.

## 4. Genuine mixed-only witnesses and exact densities

Write \(b_{qr}=[T_qT_r]\Theta_{E,qr}\) and \(a_q=[T_q^2]\Theta_{E,q}\), in the stated conventions. The quadratic form identity gives
\[
 a_q=\lambda\det B_q,\qquad
 (-2)^{-1}b_{qr}=\lambda\,\mathcal P(B_q,B_r),\quad
 \mathcal P(A,B)=\det(A+B)-\det A-\det B .
 \tag{4}
\]
For a fixed nonzero rank-one \(B_q\), \(\mathcal P(B_q,-)\) is a nonzero linear functional on \(\operatorname{Sym}_2(k)\). By #84 R7's uniformity proof conditional on the old radical fields, the actual forms \(B_r\) for \(r\in\mathcal A_p\) are uniform for rank and zero events of such homogeneous tests. More precisely the fixed-base Frobenius fibers have full symmetric translations in the zero-\(x\) fiber, with all conjugate \(x\)-fibers bijective. Changing the prime over \(r\) rescales the chosen nonzero \(\chi_r\), which rescales \(B_r\); hence the events here are independent of that choice and the fiber count applies to the rational primes themselves. The same proof gives joint uniformity of the two colors. Thus the mixed nonzero event has relative density \(1-1/p\).

For the mixed-only event, \(B_r=0\) always fails. A nonzero rank-one symmetric \(B_r\) is \(s vv^t\) for \(s\in k^\times\) and a representative \(v\) of a line in \(k^2\). Each of the \(p+1\) lines contributes \(p-1\) such matrices, hence \(p^2-1\) in total. For \(B_q=t uu^t\), the polar form equals \(st\det(u,v)^2\) (take the determinant of \((u,v)\operatorname{diag}(t,s)(u,v)^t\)). Thus exactly the \(p\) lines different from the line of \(u\) contribute, for \(p(p-1)\) matrices out of \(p^3\). This is \((p-1)/p^2\). The second auxiliary is required to differ from \(q\), which removes one prime and does not alter density. When both curves have \(t=2\), select a single genuine \(q\) for which both symmetric forms have rank one by joint uniformity. The joint density of the two mixed-only conditions is the product just asserted. These are genuine usual-primary witnesses, because they are the original coefficients on the full cyclotomic product, not external Kummer readings.

For two independently varying primes in \(\mathcal A_p\), the limiting relative proportion of pairs having both diagonal coefficients zero but mixed nonzero (one color with \(t=2\)) is
\[
 \frac{p^2-1}{p^3}\frac{p-1}{p^2}
 =\frac{(p^2-1)(p-1)}{p^5}.
\]
One may interpret this as rectangular double prime counts, because the events depend only on the finitely many projective rank-one types of each prime, each with its individual Chebotarev density; excluding equal primes has negligible density. No uniformity as \(p\) grows is used.

## 5. New testable constraints on actual original coefficients

Let \(q_1,\dots,q_n\in\mathcal A_p\) be distinct. Form the symmetric \(n\times n\) matrix \(H\) of the quadratic form of (1), using diagonal entries \(a_{q_i}\) and off-diagonal entries \(-b_{q_iq_j}/4\) (a polynomial mixed coefficient is twice the symmetric matrix entry). Formula (4) expresses \(H\) as the pullback, multiplied by \(\lambda\), of the nondegenerate three-dimensional quadratic space \(\operatorname{Sym}_2(k)\) with quadratic form \(\det\). Consequently every \(4\times4\) minor of \(H\) vanishes. If three rank-one forms have distinct projective directions, their principal minor is nonzero: its diagonal is zero, all three off-diagonal entries are nonzero, and its determinant is twice their product. Thus rank three is achieved on genuine original mixed-only families by Chebotarev. In particular the determinant rank bound cannot be improved to two.

For four such rank-one auxiliaries with pairwise distinct directions, the actual original mixed coefficients obey the square cross-ratio constraint
\[
 \frac{b_{q_1q_2}b_{q_3q_4}}{b_{q_1q_3}b_{q_2q_4}}\in k^{\times2}.
\]
Indeed (4) gives a common scalar times \(s_i s_j\det(u_i,u_j)^2\); the scalars cancel exactly in the displayed ratio. This is a statement on the genuine original modular-symbol weights; arbitrary independent row values are not compatible with it.

## Scope and remaining gap

The previously registered #85 R7 is a simultaneous **zero** mixed coefficient construction, even with nonzero external CM residue. #85 R2 supplies the original Fitting and mixed coordinate, and #84 R7 supplies single-axis densities. Here the new result is the common homogeneous polynomial for all finite sets, its calibration on one actual auxiliary, and mixed-only density and rank constraints. We have not used the new CM off-diagonal norm values to identify any of the matrices. All assertions are restricted to sufficiently large ordinary study primes and the indicated genuine inert family. The interesting case \(t=2\) is equivalent to the zero usual primary group by Kummer; this input is known for individual primes but not for infinitely many. If \(t>2\) the quadratic forms all vanish even though the higher obstruction matrices can be nonzero. Neither the common scalar nor the new mixed-only families establish the infinite study-prime quantifier. The two completion standards remain open.
