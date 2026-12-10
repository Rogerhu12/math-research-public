# R1671 — Full Kummer independence of the ordinary wild orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-full-kummer-independence-of-the-ordinary-wild-orbit-after-the-forced-theta-translation.md)。以下保留全部证明正文。

# Full Kummer independence of the ordinary wild orbit after the forced theta translation

Fix \(q=\pi a>19\), an ordinary split prime outside the old exceptional set for the coefficient-225 section, and \(s\ge2\). Set \(D=q^{s-1}\), \(d=(q-1)/6\), \(L=K(E_1[a^s])^{\mu_6}\), and let \(P\) be the pure wild degree-\(D\) subfield of \(L/K\). Its complementary tame group is \(\Delta=\operatorname{Gal}(L/P)\), of order \(d\). Write \(Y=B_0/b_0\) for the original cyclic primitive normalized by the original mass \(b_0\), and \(G\) for the chosen full generator. Suppose \(Y\) is integral at \(a\). If the two actual tangents vanish, this holds at every sufficiently deep layer. Form
\[
      T=Y-\frac1{G^6-1},\qquad W=N_{L/P}T,\qquad A=N_{P/K}W.
\]
The translation is the forced constant of the original section quotient at the opposite connected origin. The [calculation with the actual coefficients \(35,-1300\)](../notes/2026-12-10-a-uniformizer-from-the-actual-ordinary-cyclic-primitive-and-its-exact-auxiliary-power-residues.md) gives \(v_L(T)=1\) in the integral valuation at \(a\). Both norm steps are over totally ramified fields with residue degree one. Thus \(v_P(W)=1\) and \(v_a(A)=1\) in the respective integral valuations. The tame norm retains every member of the stated group and uses no arbitrary choice of a root.

## The whole wild orbit

Let \(\Gamma=\operatorname{Gal}(P/K)\), a cyclic \(q\)-group of order \(D\). In every finite abelian extension \(M/K\) containing \(P\), the \(D\) elements
\[
                            W_\gamma=\gamma W,\qquad \gamma\in\Gamma,
\]
are linearly independent in \(M^\times/M^{\times q}\) over \(\mathbf F_q\).

Indeed \(T^q-A\) is irreducible over \(K\) by the valuation one. The field of a root has degree \(q\) and is not Galois: a normal such field would contain \(\mu_q\), of degree \(q-1\) over \(K\). Consequently \(A\) remains a nonpower in every abelian extension of \(K\). Send the group-ring generator of \(\mathbf F_q[\Gamma]\) to \([W]\). The kernel is an ideal, since the Galois action on its image is induced by \(\Gamma\); different extensions of an automorphism to \(M\) agree on all orbit entries in \(P\). Writing the group ring as \(\mathbf F_q[t]/(t^D)\) for \(t=\sigma-1\), any nonzero ideal contains
\[
                 t^{D-1}=\sum_{j=0}^{D-1}\sigma^j .
\]
Its image is precisely \([A]\ne0\). This proves independence, including when \(M\) already contains any specified level of roots of unity.

For \(M\) containing \(\mu_{q^k}\), the same list generates a copy of \((\mathbf Z/q^k)^D\) in \(M^\times/M^{\times q^k}\). Reduce a relation modulo \(q\); all exponents are divisible by \(q\). After dividing exponents by \(q\), the possible root of unity in the resulting relation is a \(q^{k-1}\)-th power in \(M\), since \(M\) contains \(\mu_{q^k}\). Induction finishes the assertion. Kummer theory now realizes every \(q^k\)-power-residue character vector on this particular complete wild orbit.

## Both CM lines at once

Put bars for the complex conjugate fields and entries. For every sufficiently large \(s\) where \(Y\) is integral at \(a\), the two lists \(W_\gamma,\overline{W}_\gamma\) are jointly independent over \(\mathbf F_q\) in \(M^\times/M^{\times q}\) for every finite abelian \(M/K\) containing \(P\bar P\).

To see the extra point needed for this assertion, \(P/K\) is unramified at \(\pi\), and its Frobenius there is nontrivial for every sufficiently deep layer. In the CM division representation on the \(a\)-line the Frobenius scalar at the good ordinary \(\pi\) is a generator of the Frobenius ideal \((\pi)\), up to a fixed root of unity and the reciprocal if geometric convention is used. Its principal unit part at \(a\) is nontrivial: if a power of that scalar were exactly one in \(K_a\), it would be one in \(K\), contradicting its norm. Its image in the pure wild quotient consequently has order divisible by \(q\) for all sufficiently large \(s\). The residue degrees at \(\pi\) in this abelian extension are then all divisible by \(q\), so
\[
        v_\pi(A)\equiv0\bmod q,\qquad v_a(A)=1 .
\]
This uses the ideal norm formula for \(A=N_{P/K}W\) and remains valid for fractional ideals. The valuation vectors of \(A,\bar A\) at \(a,\pi\) are therefore independent modulo \(q\). Every nontrivial combination modulo \(q\) has some valuation prime to \(q\); the preceding non-Galois root argument shows it remains a nonpower after any abelian enlargement.

The fields \(P,\bar P\) have intersection \(K\), since the first is totally ramified at \(a\) and the second is unramified there. Regard the direct sum of the two regular modules as a module for \(\Gamma\times\bar\Gamma\), with each factor acting on its own summand. Every nonzero submodule contains a nonzero invariant: the augmentation ideal in the group algebra of this finite \(q\)-group over \(\mathbf F_q\) is nilpotent. The invariant space of the direct sum is spanned by the two orbit sums, which map to the independent classes \([A],[\bar A]\). Thus the kernel is zero. The argument modulo \(q^k\) is the same as for one line.

## The unshifted direction quotient

There is also a calculation requiring no horizontal choice of the lift of \(G^6\) in an affine subtraction. The exact ratio
\[
     U=\frac{B_1}{B_0}=\frac{Y+1}{Y}
\]
has residue \(G^6\) at \(a\), of order \(d\). The primitive cyclotomic factor \(\Phi_d(U)\) has integral valuation one in \(L\): the expansion of \(Y-y_0\), \(y_0=(G^6-1)^{-1}\), has valuation one, the derivative of \(1+1/Y\) at this unit is nonzero, and the corresponding root of \(\Phi_d\) in the residue field is simple. Replacing \(G\) by another integer representative of the same generator leaves \(U\) and this factor unchanged.

More directly put \(B^\circ_r=C_a(Q_r)Y_r\), where \(Q_r\) is the corresponding opposite-division point. Its scalar ratio with \(B_r\) is independent of \(r\). Both \(C_a(Q_0)\) and \(B^\circ_0\) are uniformizers in the integral normalization of \(L\) over \(a\). Hence \(W_B=N_{L/P}B^\circ_0\) has a regular Kummer orbit by the same proof. The unshifted tame norm \(V=N_{L/P}U\) equals \(\sigma W_B/W_B\) for the induced generator \(\sigma\) of \(\Gamma\). Its Kummer orbit is consequently the image of \(\sigma-1\) on the regular module. At exponent \(q^k\) this gives exactly \(D-1\) independent coordinates, with the sole relation that the product of all the coordinates is one. Indeed on \((\mathbf Z/q^k)[\Gamma]\) the kernel of multiplication by \(\sigma-1\) consists of the constant vectors. In the Frobenius prescription this means every vector of \(D\) roots of unity with product one is realizable.

For the integer lifts \(j=0,\ldots,D-1\) the oriented weighted product is exactly
\[
          \prod_j(\sigma^j V)^j
                     =W_B^D/N_{P/K}W_B.
\]
Its surviving norm class includes the genuine primitive mass contribution. If \(V_C\) denotes the same direction quotient built from \(C_a(Q_r)\) alone, the normalized weighted product for \(V/V_C\), modulo \(q^k\)-th powers with \(k\le s-1\), is exactly \(N_{L/K}(Y)^{-1}\). In particular a regular orbit for \(W_B\) by itself says nothing about the primitivity of this last normalized norm class.

At the opposite completion one can compute the entire pro-\(q\) local lattice of the same wild field \(P_a\). Its roots of unity of \(q\)-power order are trivial, since \(P_a/\mathbf Q_q\) has \(q\)-power degree. The group \(P_a^\times\widehat\otimes\mathbf Z_q\) is free of rank \(D+1\), by the valuation and the principal logarithm on sufficiently deep units. The \(D\) conjugates of \(W_B\), together with the base unit \(1+q\), give an integral basis. To see this modulo \(q\), the invariant space in the regular module plus a trivial summand maps to \(N W_B\) and \(1+q\). A nonzero product of these modulo \(q\) with nonzero first exponent has valuation prime to \(q\) in \(\mathbf Q_q\); if only the second exponent survives it is not a \(q\)-th power there by its first unit digit. In either case a \(q\)-th root would generate a non-Galois degree-\(q\) extension of \(\mathbf Q_q\), impossible inside the abelian \(P_a\). The invariant-space argument and then Nakayama prove the claim. A norm-one element in this decomposition has zero base exponent and the regular exponents sum to zero: first use the valuation of \(N W_B\), then the torsion-free base unit. Thus \(\{V_j\}_{0\le j<D-1}\) is an integral basis of the entire pro-\(q\) norm-one group. In particular its logarithms are a \(\mathbf Q_q\)-basis of the trace-zero subspace at this completion. The same exponent vector gives, at every finite completion with the branch \(\log_\ell(\ell)=0\), exactly \(D-1\) independent logarithms over \(\overline{\mathbf Q}\). Indeed if an integral monomial in them has logarithm zero, raising it to a suitable power gives a root of unity times a rational power of \(\ell\) with integer exponent. Taking its norm to \(K\) forces that exponent to vanish, since every \(V_j\) has norm one. Thus the sole rational relation is the norm relation. For Brumer's theorem raise each entry to a common power and multiply by an integer power of \(\ell\) to obtain local units; their logarithms differ only by the same nonzero scale. The theorem preserves their rational rank over the algebraic numbers. At each of these places, including the opposite study place, the weighted sum \(\sum_j j\log V_j\) is nonzero. It uses multiplicative direction ratios of \(B\); the original tangent was defined by additive masses. [Brumer, On the units of algebraic number fields](https://doi.org/10.1112/S0025579300003703).

## Frobenius prescriptions and their scope

For one line take \(M=P(\mu_{q^k})\), or add any fixed finite abelian old field. For both lines use a finite abelian \(M/K\) containing \(P\bar P\) and \(\mu_{q^k}\). If \(M\) does not already contain \(\mu_{q^{k+1}}\), one may also require \(v_q(\ell-1)=k\). Indeed the full Kummer field of the list over \(M\) is disjoint from the nontrivial degree-\(q\) extension \(M(\mu_{q^{k+1}})\). A common degree-\(q\) subextension would be obtained by adjoining a \(q\)-th root of a nontrivial orbit product, by independence and Kummer duality. This would make that product a \(q\)-th power in an abelian extension of \(K\), already excluded above. In the two-line case the conductor restriction on \(k\) is necessary because the combined ray can contain lower cyclotomic layers.

Choose Frobenius over \(M\) with the specified Kummer coordinates, together with a nonidentity cyclotomic coordinate when required. Extend it to a normal closure. Chebotarev over \(K\) and a choice of prolongation realize this data at a positive density of degree-one primes of \(K\), hence at ordinary rational primes \(\ell\) splitting in \(K\). The chosen oriented prime splits completely in \(M/K\); remove the finitely many nonunit or ramified places. Fixing the identification of the roots of unity in this residue field gives exactly the prescribed vector
\[
         \left(W_\gamma^{(\ell-1)/q^k}\bmod\lambda\right)_{\gamma\in\Gamma},
\]
and simultaneously the conjugate vector when using both lines. A conjugate choice of prolongation transports all labels together.

This is separation of every wild coordinate of one specified tame norm on the actual layer. The same result can hold when both original tangents vanish. In order for these independent residue coordinates to test that vanishing by reciprocity, an additional identification with the Euler-system or toric class of the original curve would be required.