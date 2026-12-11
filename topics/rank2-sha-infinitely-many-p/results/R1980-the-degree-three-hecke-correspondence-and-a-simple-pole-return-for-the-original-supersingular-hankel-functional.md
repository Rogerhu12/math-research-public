# R1980 — A degree-three Hecke correspondence and a simple-pole return for the original supersingular Hankel functional

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-degree-three-hecke-correspondence-and-a-simple-pole-return-for-the-original-supersingular-hankel-functional.md)。以下保留全部证明正文。

# A degree-three Hecke correspondence and a simple-pole return for the original supersingular Hankel functional

Let \(p=12m+5+6\epsilon>11\) be inert in \(\mathbf Q(\sqrt{-3})\), with \(\epsilon=0,1\). Continue the notation of [the complete marked Lamé residues](../notes/2026-12-11-the-actual-marked-residues-on-the-commutator-elliptic-curve-and-their-return-at-the-ordinary-critical-points-of-a-fixed-lame-equation.md). Write \(A\) for the Hasse invariant, \(C=E_{p+1}\bmod p\), \(Q=E_4,\ R=E_6\), and \(E_1\) for the commutator elliptic curve covering \(X(1)\) with degree six. Its ordinary critical divisor is the simple zero divisor of \(\gamma=C/\eta^{2(p+1)}\). For the original full harmonic input \(M_c\) of weight \(p+3\), including its required division by \(p\), and any weight-two holomorphic cusp test \(\phi\) on the fixed old cover, put \(F=d^{-1}\operatorname{Tr}(M_c\phi^p)\), of weight \(3p+3\). All traces away from this displayed normalization will be unnormalized. Exclude primes dividing the fixed old denominators and cover degrees. Denote the marked functional \(e_b^tH^{-1}y\) by \(B(F)\), with the normalization of the linked proof.

## Two degeneracies and their normalization

On \(X_0(3)\) put \(G_1=G(\tau),\ G_2=G(3\tau)\) for a level-one form \(G\). Relative invariant differentials are normalized by these \(q\)-expansions. Then
\[
 A_1=A_2,\qquad C_1-3C_2=A\,g,\qquad
 g=E_2(\tau)-3E_2(3\tau)=-2\Big(\sum_{\alpha\in\mathcal O_K}q^{N\alpha}\Big)^2.          \tag{1}
\]
The first two identities follow by the \(q\)-expansion principle, since \(A(q)=1\) and \(C(q)=E_2(q)\) in characteristic \(p\). The logarithmic derivative of \(\Delta(\tau)/\Delta(3\tau)\) gives the weight-two modular form \(g\). The standard binary hexagonal theta series in (1) is weight one with character \(\chi_{-3}\); its square has trivial character, and \(\dim M_2(\Gamma_0(3))=1\). Its constant term fixes the stated scale.

The two ordinary critical divisors \(C_1=0,\ C_2=0\) are disjoint. Indeed the weight-two form \(g\) has a double zero in an elliptic parameter above the order-three orbifold point of \(X_0(3)\). This follows from its weight and the stabilizer there, and exhausts its valence \(2[\operatorname{SL}_2(\mathbf Z):\Gamma_0(3)]/12=2/3\). Neither cusp is a zero, by (1) and the Fricke transform. The same valence argument applies to its nonzero reduction away from 2,3. Thus \(g\) vanishes only above \(j=0\), which is supersingular here. At a supersingular point \(C_1=3C_2\) and both values are nonzero by the simple Hasse divisor. Each pulled-back ordinary divisor is reduced on a common neat cover, since prime-to-\(p\) isogenies induce étale maps on the open modular stacks. The cusp frames of \(A,C_1,3C_2\) are units at both cusps.

The weight-six form \(h=Q^2/g\) is holomorphic on \(X_0(3)\), by the order-two zero just computed. Its trace satisfies
\[
 \operatorname{Tr}(1/g)=4R/Q^2.                                                          \tag{2}
\]
The product by \(Q^2\) is holomorphic of weight six on \(X(1)\), hence a multiple of \(R\). At infinity the identity coset of \(1/g\) has constant \(-1/2\); each of the three remaining cosets has constant \(3/2\), since \(g|_2S=E_2(\tau)-\tfrac13 E_2(\tau/3)\). This proves (2). For an explicit fixed numerator one has
\[
 h=\frac{547}{364}R(\tau)-\frac{729}{364}R(3\tau)
    +\frac{6804}{13}\eta(\tau)^6\eta(3\tau)^6.                                         \tag{3}
\]
The constant, \(q\), and \(q^2\) coefficients are \(-1/2,-234,-28134\) on both sides; the weight-six Sturm bound at level three is two. Equation (3) is optional; the definition \(Q^2/g\) works at the primes dividing its displayed denominators too.

## The derivative-free return

Define the complete level-one form of weight \(3p+9\)
\[
 J(F)=4RF+27\operatorname{Tr}\,[h(\tau)F(3\tau)] .
\]
Then the original functional has the exact ordinary simple-pole formula
\[
 \boxed{\displaystyle B(F)=-\frac1{24}
  \sum_{\gamma(T)=0\text{ on }E_1}\operatorname{Res}_T
     \frac{J(F)}{A^2 Q^2 C}\frac{dq}{q}.}                                               \tag{4}
\]
The sum has all \((p+1)/2\) actual points. At each of them \(A,Q\) are units. In particular (4) uses only values of its full marked numerator, and retains the genuine integral normalization inside \(M_c\).

To prove it, pull the supersingular simple-pole formula of the linked note to the degree-four Hecke correspondence and replace \(C_1^2\) by \(C_1\,3C_2\). The residues there agree by (1). The division by four in the overall factor \(1/24\) accounts for the added edges. Apply the residue theorem, changing the supersingular sum with its negative sign to the positive sum on \(C_1=0\) and \(C_2=0\). There are no cusp residues, since \(F\) is cuspidal. To carry this argument on schemes, pull to the common cover for the commutator markings at both ends of the isogeny, and if needed a fixed auxiliary neat level stable under the Fricke involution. Divide traces by the auxiliary degrees. Equivalently, do the trace first on the smooth modular stacks and pull back to \(E_1\); the sum of residues on \(E_1\) multiplies the coarse stack sum by six with its elliptic stabilizers accounted for.

The normalized Fricke transform on weight \(k\) carries \(G_1\) to \(3^{k/2}G_2\). Put \(\chi=(3/p)\). In characteristic \(p\) the multipliers are \(\chi\) on \(A\), \(\chi\) interchanging \(C_1,3C_2\), and \(27\chi\) taking \(F_1\) to \(F_2\). The complete weight-two differential thus takes \(F_1\) to \(27F_2\) above the same product denominator. Moving the second ordinary divisor to the first gives numerator \(F_1+27F_2\). At every simple zero of \(C_1\) replace \(3C_2\) by \(-Ag\) for this residue. Pushing the resulting simple-pole expression down the four edges gives (4), by (2) and \(h=Q^2/g\). The \(27\) comes from the weight of the original complete trace. Omitting it changes the correspondence.

## Which tests give a cohomological vanishing

The residue identity used here holds for every holomorphic weight-two cusp test \(\phi\) on the old curve: \(M_c\phi^p\) is holomorphic at all noncuspidal points and its trace is cuspidal. In particular the semilinear functionals of \(\phi\) obtained from the supersingular and ordinary divisors, with their signs in (4), agree on the whole space. Over a perfect coefficient field, taking their \(p\)-th roots therefore yields the same Serre-dual class in \(H^1(\mathcal O)\). For the actual Selmer implication one has vanishing on \(\ker(\operatorname{Cartier}:H^0(\Omega)\to H^0(\Omega))\), as in [the original weight-\(p+3\) pairing](../notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md). Its annihilator is \(\mathrm{im}\,F\) on \(H^1(\mathcal O)\) by Cartier–Frobenius adjunction. Thus the two geometric descriptions, including the derivative-free one, give a common class in that image under the bad-prime hypothesis. A further argument on its ordinary component or on the original scalar would be required to conclude more.