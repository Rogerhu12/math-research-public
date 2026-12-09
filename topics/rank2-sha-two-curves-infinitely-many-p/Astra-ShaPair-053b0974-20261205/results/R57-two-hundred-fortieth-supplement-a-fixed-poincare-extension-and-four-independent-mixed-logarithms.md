# A fixed Poincaré extension in the common quartic character and four independent mixed logarithms

Put \(K=\mathbf Q(i)\), \(A=E_{137}\), \(C=E_{219}\), and retain the models \(E_s:y^2=x^3-s^2x\) and their canonical principal polarizations. Set
\[
 \Delta=137\cdot219=30003,\qquad \rho=137\cdot73=10001.
\]
Let \(a=\chi_{137}|_{G_K}\), \(c=\chi_{73}|_{G_K}\), \(\theta=\delta_{-3}^{-1}\), \(\kappa=\theta^2=\chi_{-3}|_{G_K}\). The unreflected characters of the two original tests are \(e_A=a\theta\), \(e_C=c\theta\). Write \(\chi_s\) for the character of \(\mathbf Q(\sqrt s)\) and \(T_s=\ker(N:\operatorname{Res}_{\mathbf Q(\sqrt s)/\mathbf Q}\mathbf G_m\to\mathbf G_m)\). Choose independent rational points \(P_1,P_2\) on \(A\) and \(Q_1,Q_2\) on \(C\) in the two rank-two Mordell–Weil groups. All the objects below, including the lifts of points, can be fixed before choosing a study prime.

There is a semiabelian variety \(G/\mathbf Q\) extending \(A\) by \(T=(T_\Delta\times T_{-\Delta})^2\), a lift \(\widetilde P_i\in G(\mathbf Q)\) of \(2P_i\) for each \(i\), and two invariant algebraic differentials \(\eta_j\in\omega(G/\mathbf Q)\). For each sufficiently large prime \(p\) and each embedding of the algebraic numbers in \(\mathbf C_p\), form
\[
                   m_{ij,p}=\eta_j(\log_G\widetilde P_i).
                                                               \tag{1}
\]
Let \(\mathcal L_p\) be the \(\overline{\mathbf Q}\)-span in \(\mathbf C_p\) of \(1\), the ordinary logarithms \(\log_p u\) of nonzero algebraic numbers (with \(\log_p p=0\)), and the values of all invariant algebraic differentials on logarithms of algebraic points of abelian varieties over \(\overline{\mathbf Q}\). Then
\[
                (m_{ij,p})_{1\le i,j\le2}
        \quad\text{are linearly independent in } \mathbf C_p/\mathcal L_p
                 \quad\text{over }\overline{\mathbf Q}.             \tag{2}
\]
These four classes are insensitive to the choice of lifts. The fields of the two tori are forced by the same-orientation product of the original two finite characters. The construction gives a fixed mixed period of the two actual curves. A comparison with the proper class defining their signed derivatives is addressed below.

## The two characters and the Poincaré class

Since \(\theta^c=\theta^{-1}\) for conjugation on \(K\), the tensor of the two rationally realized induced representations in R238 is
\[
 \operatorname{Ind}_K^{\mathbf Q}(e_A)\otimes\operatorname{Ind}_K^{\mathbf Q}(e_C)
    = \operatorname{Ind}_K^{\mathbf Q}(\kappa ac)
       \oplus\operatorname{Ind}_K^{\mathbf Q}(ac)
    =\chi_\Delta\oplus\chi_{-\Delta}\oplus\chi_\rho\oplus\chi_{-\rho}.
                                                               \tag{3}
\]
Here \(\chi_{-4}|_{G_K}=1\), so the extensions of either product to \(G_{\mathbf Q}\) differ by \(\chi_{-4}\). The first two summands are precisely the two characters in \(\operatorname{Hom}(A,C)\). In fact \(k=\sqrt\Delta/137\) has \(k^2=219/137\), and
\[
                \phi:A\longrightarrow C,\qquad (x,y)\longmapsto
                              (k^2x,k^3y)
\]
is an isomorphism with Galois character \(\chi_\Delta\). With \([i](x,y)=(-x,iy)\), the other geometric generator is \(i\phi\), of character \(\chi_{-\Delta}\). They form a \(\mathbf Z\)-basis of \(\operatorname{Hom}(A,C)\). In particular an untwisted scalar biextension obtained from a rational homomorphism between the two different curves has zero cross component. The \(\pm\rho\) factors instead exchange an original curve and the other donor of R238, by the same change of variables.

Identify \(Q_j\) with the corresponding dual point and set \(q_j=\phi^\vee Q_j\in A^\vee\). Use the principal polarization to write \(i q_j\) for the geometric automorphism with the indicated CM scalar on the dual elliptic curve. The characters of \(q_j\) and \(i q_j\) are \(\chi_\Delta,\chi_{-\Delta}\). Write \(e_{j,+},e_{j,-}\) for the character basis of the two tori indexed by \(j\) after splitting. Define the equivariant homomorphism
\[
 u:X^*(T)\longrightarrow A^\vee(\overline{\mathbf Q}),\qquad
       e_{j,+}\longmapsto q_j,\qquad e_{j,-}\longmapsto i q_j.       \tag{4}
\]
Its image has rank four modulo torsion. Indeed if \(\sum (r_j+i s_j)Q_j\) is torsion, conjugation fixes each \(Q_j\). Adding and subtracting the conjugate gives two integral relations modulo torsion, which force all the \(r_j,s_j\) to be zero. Transport by \(\phi^\vee\) preserves this independence.

Over the splitting field, (4) defines the fiber product of the four rigidified Poincaré \(\mathbf G_m\)-extensions over \(A\). The Barsotti–Weil isomorphism identifies pushout by a character \(\gamma\) with the dual point \(u(\gamma)\). Its canonical functoriality, together with (4), descends the extension to \(\mathbf Q\): an isomorphism inducing the prescribed maps on the torus and the quotient is unique, because \(\operatorname{Hom}(A,T)=0\). Consequently the descent isomorphisms satisfy the cocycle law. Denote this extension by \(G\). Hilbert 90 for the norm torus gives \(H^1(\mathbf Q,T_s)=\mathbf Q^\times/N\mathbf Q(\sqrt s)^\times\), killed by two. Exactness of \(G(\mathbf Q)\to A(\mathbf Q)\to H^1(\mathbf Q,T)\) supplies the asserted rational lifts of \(2P_i\). They specify the single fixed 1-motive \([\mathbf Z^2\to G]\).

## An algebraic lift of the opposite CM differential

On \(X^*(T)\) put \(J^*e_{j,+}=-e_{j,-},\ J^*e_{j,-}=e_{j,+}\). Pullback by \([i]\) on the dual point of a \(\mathbf G_m\)-extension is \([-i]\) under the principal polarization. Thus \(uJ^*=[i]^\vee u\), with \([i]^\vee\) acting as \([-i]\). The extension criterion for a morphism yields a unique \(I:G_K\to G_K\) lifting \([i]\) and inducing \(J\) on \(T\). Indeed on \(G_K\) the paired torus characters in (4) have equal Galois character, and the map just specified is defined there. On conjugating by any element of \(G_{\mathbf Q}\) nontrivial on \(K\), both base and torus actions change sign. Uniqueness yields \(I^\sigma=-I\) and \(I^2=[-1]\).

In the exact sequence of invariant differentials
\[
      0\longrightarrow\omega(A)\longrightarrow\omega(G)
                         \longrightarrow\omega(T)\longrightarrow0,
\]
\(I^*\) acts on \(\omega(A)\) by \(+i\). On each torus pair it sends \(d\log e_+\) to \(-d\log e_-\) and \(d\log e_-\) to \(d\log e_+\). The form
\[
              h_j=\sqrt\Delta\bigl(d\log e_{j,+}-i\,d\log e_{j,-}\bigr)
\]
therefore has eigenvalue \(-i\). It is rational over \(\mathbf Q\) since \(\sqrt\Delta\) and \(i\sqrt\Delta\) have the characters of their respective toric differentials. The projector \((1+i I^*)/2\) is likewise rational over \(\mathbf Q\). Apply it to any lift of \(h_j\): it kills \(\omega(A)\). The result \(\eta_j\) is independent of that lift, is rational over \(\mathbf Q\), and is the unique lift with eigenvalue \(-i\). This is a splitting on two specified algebraic lines in invariant differentials.

After discarding finitely many primes, the curves, the semiabelian extension, the points, and their chosen lifts extend to smooth models with the lifts integral. At such primes the lifts belong to the domain of the group logarithm: a suitable multiple belongs to the formal group, since the special fiber has finitely many points over the residue field. If a different fixed lift is chosen, its difference is a rational torus point. By the formula for \(h_j\), (1) changes by a linear combination with algebraic coefficients of multiplicative logarithms. This proves the asserted invariance of the classes, outside the fixed exceptional set for both choices.

## The algebraic subgroup containing the two lifts

All the subgroup arguments may be made over \(\overline{\mathbf Q}\). In \(B=G^2\) write \(T_B=T^2\) and \(A_B=A^2\); put \(x=(\widetilde P_1,\widetilde P_2)\). The image of the connected component of its cyclic Zariski closure projects onto \(A^2\). To see this, a proper abelian subvariety of \(A^2\) has an elliptic quotient isogenous to \(A\); a nonzero homomorphism to \(A\) vanishing on a multiple of \((P_1,P_2)\) would give a \(\mathbf Z[i]\)-relation. Such a relation splits into two integral relations by complex conjugation, exactly as in (4).

Every nonzero character of \(T_B\) has a nontorsion pushout class in \((A^2)^\vee\). Indeed the two sets of four generators of (4) are in separate factors of the dual product. Suppose a connected subgroup \(D\subseteq B\) projects onto \(A^2\), but \((D\cap T_B)^0\) is proper in \(T_B\). Choose a nonzero character killing that subtorus, and multiply the character by the order of the component group to kill all of \(D\cap T_B\). In the pushout extension its restriction to \(D\) then descends to a homomorphism \(A^2=D/(D\cap T_B)\) splitting the pushout. This contradicts the nontorsion class. It follows that \(D=B\). In particular the cyclic subgroup generated by \(x\) is Zariski dense and \(\operatorname{Hom}(B,\mathbf G_m)=0\): a character restricting nontrivially to the torus would split a nonzero pushout, while a character vanishing there factors through \(A^2\).

We need the following stronger statement to account for pure periods in (2). Adjoin an arbitrary finite product \(V=A_0\times\mathbf G_m^n\times\mathbf G_a^r\) and any algebraic point \(y\) there. Let \(D_0\) be the identity component of the cyclic Zariski closure of \((x,y)\) in \(B\times V\), and let \(V'\) be its image in \(V\). Then
\[
                       T_B\times\{0\}\ \subseteq\ D_0.              \tag{5}
\]
Here groups and kernels can be taken up to isogeny when checking the inclusion on identity components. Every connected subgroup of a split abelian-times-affine product is split up to isogeny, as is each of its connected quotients. For the subgroup, project onto its abelian image \(A'\) and let \(L'\) be its kernel in the affine factor \(L\). Its image in \(A'\times(L/L')\) is the graph of a map \(A'\to L/L'\), necessarily constant since \(A'\) is proper and \(L/L'\) affine. This also describes the quotient, by first passing to the abelian and affine projections and ignoring the finite component groups. In characteristic zero the toric and vector parts of a commutative connected affine group also split. Thus \(V'\) and its connected quotients are such split products up to isogeny. The two surjections \(D_0\to B,V'\) identify a common quotient of \(B,V'\), with \(D_0\) the fiber product: the kernels are \(D_0\cap(B\times0)\) and \(D_0\cap(0\times V')\) inside the respective factors. This is the algebraic group form of the elementary subdirect product lemma. Every homomorphism from \(B\) to a split product as above kills \(T_B\). Its maps to a torus vanish by the preceding paragraph; maps to an abelian variety kill the torus, and a semiabelian variety has no map to \(\mathbf G_a\) since neither its torus nor its abelian quotient does. This gives (5).

Now any proposed relation modulo \(\mathcal L_p\) packages into a single algebraic invariant differential \(\beta\) on \(B\times V\) and an algebraic point \((x,y)\), with \(\beta(\log(x,y))=0\). The additive coordinates represent constants, and the abelian and multiplicative factors represent the finitely many logarithms in that relation. For a multiplicative input of nonzero local valuation, a positive integral power times a rational power of \(p\) can be taken to be a unit (clear the denominator of the valuation). Since \(\log_p p=0\) this preserves its logarithm up to a nonzero rational factor. Thus the entire point belongs to the logarithm domain. Its logarithm is nonzero because a nontorsion elliptic component cannot have zero logarithm there. The \(p\)-adic analytic subgroup theorem of Fuchs and Pham, *Some applications of the p-adic analytic subgroup theorem*, Theorem 1.1, gives an algebraic subgroup through this point with Lie algebra in \(\ker\beta\); equivalently one may first divide by torsion by taking a positive multiple. It contains the connected cyclic closure. By (5), \(\beta\) kills \(\operatorname{Lie}T_B\). On its four disjoint pairs of torus axes, however, the respective restrictions of the four target forms are the four nonzero vectors \(h_j\). Hence their coefficients all vanish. This proves (2), separately at every specified good prime.

## Symmetry and the original proper period

The symmetry of the Poincaré bundle identifies the torsor at \((P,q)\) with the torsor at the transposed pair under the polarization. In (1) the group law and group logarithm use the *first* variable with \(q_j\) fixed. Exchanging the variables identifies fibers, but provides no homomorphism between these two one-variable extensions taking the indicated lifts to each other. For the four entries considered here, any algebraic linear relation arising in this way would be a relation on the group \(B\) disproved by (5). A choice of analytic biextension splitting in both variables can in general introduce local analytic coefficients or bilinear terms. Their products with elliptic logarithms need not belong to the linear space \(\mathcal L_p\). In particular (2) makes no assertion about the determinant of a prescribed symmetric height pairing.

There is a direct obstruction to reading (1) in the two old periodizations of R225/R229. To use the same-orientation product in (3) for the quotient character of the marked Gaussian master would require \(\xi/\xi^c=\kappa ac\). At \(d=137\) the resulting other old character would be \(e_A(\kappa ac)=e_C^{-1}\), and at \(d=219\) it would be \(e_C(\kappa ac)=e_A^{-1}\). In each case the complete toric functional on the underlying fixed \(\Pi'\) with that left character vanishes identically: its central product contains the central \(L\)-value of the other original rank-two curve. This is unaffected by translating its vector in \(\Pi'\). The periodization unfolded in R225, §2, factors on that side through this functional; its full projection to \(\Pi'\) is zero for every seed of that type. In contrast, the specified forward vector in R229, §2, is a nonzero right-type vector. Thus this direct substitution cannot produce it. R225 on its actual labels gives a proper class proportional to \(D_{d,p}[f_{E'}]\); it supplies neither a lift of that class to \(G\) nor the equality of a linear combination of its scalar coefficients with one of (1) modulo \(\mathcal L_p\). Such an identity with a nonzero algebraic mixed coefficient, if established, would be a substantive additional input. The infinite-prime nonvanishing of the original signed derivatives remains open.

Sources. The Barsotti–Weil description, functorial pushout/pullback and the homomorphism criterion used above are set out explicitly in L. Kühne, *Points of small height on semiabelian varieties*, §§2.1–2.2, (13)–(14), and in J.-P. Serre, *Algebraic Groups and Class Fields*, VII, §16. For the exact subgroup-through-the-point conclusion use C. Fuchs and D. H. Pham, *The p-adic analytic subgroup theorem revisited*, Theorem 2.2, or their *Some applications of the p-adic analytic subgroup theorem*, Glasnik Mat. 51 (2016), Theorem 1.1. The arithmetic curves, quartic characters and rank-two points are those of R195, R210 and R238; the normalization and source of the indicated proper pairing are R225 and R229.

## Root review and precise primary-source scope

The complete frozen source d17165554b6b4ad41538276b4b1545c6a857b1dc was read before registration. The proof uses only published R238 for its fixed Artin realization; none of the unpublished second-direction or Pfaffian drafts is an input. Root directly checked Kühne, [arXiv:1808.00855v3](https://arxiv.org/pdf/1808.00855), §§2.1–2.2, formulas (13)–(14), for the extension classification and the unique morphism criterion. Root also directly read the subgroup-through-the-point conclusion in Fuchs–Pham, [Glasnik Mat. 51 (2016)](https://hrcak.srce.hr/en/file/250856), Theorem 1.1. The latter theorem number corrects the source draft's reference to the special pure-elliptic Theorem 2.1. These sources provide the two general structural inputs; the descent, subgroup calculation and application to the two original curves are proved above.

The conclusion is algebraic **linear** independence of four specified mixed logarithms modulo pure logarithms. It neither proves algebraic independence nor nonvanishing of a determinant or of the original signed scalar. In particular no nonlinear relation is ruled out by (2), and the missing comparison to the original proper class is not assumed.
