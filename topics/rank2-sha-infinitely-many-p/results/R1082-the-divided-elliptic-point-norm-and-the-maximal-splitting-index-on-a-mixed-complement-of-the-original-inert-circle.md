# The divided elliptic point norm and the maximal splitting index on a mixed complement of the original inert circle

Fix the original short inert circle \(C/K\) of \(E=E_{137}\) at \(t\), with \(p\parallel t+1\). Put \(A=A_C\), \(O=\mathbf Z_p[\zeta_p]\), \(z=g^{1/2}-g^{-1/2}\). Write \(V=E[p]=A[z]\) with the original elliptic diagonal. Use the entire finite faithful group, the primitive faithful point \(T_C\) with residual \(y_C\), its strict positive hyperplane \(H\), and the finite pure regular compositum \(F\) of [the all-complements theorem](R1082-the-entire-original-faithful-group-capitulates-on-every-complement-of-the-same-fixed-inert-circle.md). The theorem uses the original integral Hall points, including 137 and the two 32 flags. No further mark or hypothesis on a Frobenius value is needed here. Set \(U=CF\), \(p^m=[F:K]\). Write \(g\) for the marked generator on \(C\) acting trivially on \(F\). Take **any** \(1\ne h\in\operatorname{Gal}(F/K)\) and \(D=U^{\langle gh\rangle}\), so \([D:K]=p^m\). All norms to \(K\) below are from this very \(D\).

**Finite corestriction.** For the ordinary elliptic finite Selmer,
\[
 \operatorname{cor}_{D/K}\operatorname{Sel}_p(E/D)\ \subset\ k y_C
       \quad\text{in }\operatorname{Sel}_p(E/K).
 \tag{1}
\]
Indeed the diagonal sends every class in this source to a usual class of \(A\) over \(D\). For a local elliptic point representative its image in \(H^1(A)\) is the point boundary for the norm \(E(U)\to E(D)\), as follows by taking the diagonal of a \(p\)-division point. At \(t\) the local decomposition group in \(U/K\) is exactly \(\langle g\rangle\), since all the regular labels split there. Its intersection with \(\langle gh\rangle\) is trivial, so the local norm over \(D\) is split. Outside \(t\) the norm is unramified at good places, hence onto on completed points (Lang on the connected special fibre; on the formal filtration the successive maps are residue traces). At the old exceptional places the original split or zero-\(p\)-target conditions persist for these regular labels, which are chosen unramified there; for a zero local mod-\(p\) target away from \(p\), absence of residual torsion persists under a Galois \(p\)-extension by nonzero fixed vectors. At a good place above \(p\) one uses the same unramified good reduction norm, also on the formal filtration. Thus the claimed map really has a usual source. The all-complements theorem gives zero full dual corestriction from \(D\). The centered geometric isomorphism \(A^\vee\simeq A\) carries this to zero full corestriction for \(A\), and the diagonal commutes with corestriction. An elliptic residual class whose diagonal WC class is zero belongs, in the actual \(A[z]\) coefficient, to \(A(K)_p/z\); its image is precisely \(k y_C\) since \(A(K)_p=O T_C\). This proves (1) without any choice of a donor lift modulo divisible groups.

Let \(\mathcal S_L\) denote the ordinary compact elliptic Selmer of \(E/L\), \(M_L=E(L)\otimes\mathbf Z_p\), and \(L_L=T_p\Sha(E/L)\) for \(L=K,D\). The compact Kummer sequence \(0\to M_L\to\mathcal S_L\to L_L\to0\) has a torsion-free quotient; the compact groups themselves are torsion-free since the study representation has no rational \(p\)-torsion over these abelian \(p\)-extensions. For any \(\tilde x\in\mathcal S_K\) write \(x\) for its reduction in the ordinary \(p\)-Selmer. Suppose, for \(1\le j\le m\), that evaluation at level \(j\) of its image in the Tate module \(L_K\) is a \(p^j\)-torsion usual class which capitulates on \(D\). Equivalently
\[
          \mathrm{res}_D\tilde x=\kappa(P_D)+p^j f
       \quad(P_D\in M_D,\ f\in\mathcal S_D).
\]
For this equivalence, evaluation of a Tate-module element at level \(j\) has kernel \(p^j L_D\), by shifting its coherent torsion sequence. Norming the identity gives \(\kappa(N_D P_D)\in p^j\mathcal S_K\). Saturation of \(M_K\) thus gives \(N_D P_D=p^j P_0\) with \(P_0\in M_K\). Cancel \(p^j\) integrally:
\[
                 \operatorname{cor}_{D/K}f
                   =p^{m-j}\tilde x-\kappa(P_0).
 \tag{2}
\]
Thus the reduction of the right side is an actual finite norm on the very same \(D\), and belongs to \(k y_C\) by (1). This applies to every choice of \(P_D,f\).

In particular, if \(j<m\) and \(y_C\) is not a base point Kummer, \(N_D P_D\in p^{j+1}M_K\). For \(j=m\), projection of (2) to elliptic WC gives
\[
       [x]_{\mathrm{WC}}\in k[y_C]_{\mathrm{WC}}.
 \tag{3}
\]
This last implication does not require nonpoint \(y_C\). Equivalently, for \(S_L^{\mathrm{div}}\) the maximal divisible \(p\)-primary ordinary elliptic group, the finite kernel \(T=\ker(S_K^{\mathrm{div}}\to S_D^{\mathrm{div}})\) satisfies
\[
                 p^{m-1}T\ \subset\ k[y_C]_{\mathrm{WC}} .
 \tag{4}
\]
Indeed transfer kills \(T\) by \(p^m\), and each \(\eta\in T\) is the \(p^m\)-component of a coherent element in \(L_K\) by divisibility. Lift to \(\mathcal S_K\) and use (3). Thus at most one elementary divisor of \(T\) has the full index \(p^m\), and none does if \([y_C]_{\mathrm{WC}}\) is zero or is outside \(S_K^{\mathrm{div}}[p]\). A violation would provide, by (2), a nonzero dual norm on this same complement, contradicting all-complements capitulation. No maximal-index capitulating original class outside this line is constructed here.