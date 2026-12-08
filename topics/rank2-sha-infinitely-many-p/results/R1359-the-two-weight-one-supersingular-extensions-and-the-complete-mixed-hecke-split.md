# R1359 — 两个权一超奇异 Hecke 扩张与完整混合对应分拆

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-two-weight-one-supersingular-extensions-and-the-complete-mixed-hecke-split.md)。以下保留全部证明正文。

# The two weight-one supersingular Hecke extensions and the diagonal and off-diagonal parts of the native mixed test

Keep the curves \(R=E_{-45000},D=E_{-648},D'=E_{-200}\), the fixed tame projector \(e_R=\sum_d b_dT_d\), and all sufficiently large \(p\equiv11,17\bmod24\) of the [complete double Cartier calculation](../notes/2026-12-08-both-cartier-operations-recover-the-original-newform-and-its-supersingular-scalar.md). We work over the algebraic closure of the chosen residue field on the supersingular divisor \(S\) of its fixed fine tame modular curve \(X\). Put \(B_p=E_{p+1}/12\). This section of weight \(p+1\) is everywhere nonzero on \(S\), and on a prime-to-\(p\) degree-\(l\) isogeny correspondence its Hodge pullback satisfies \(\phi^*B_{p,y}=l B_{p,x}\) on \(S\).

For a normalized unary ray character \(C\) in the original two slots, write \(g_C=\Theta_{C,0}\) for the weight-one theta series and retain the prescribed tame Euler depletions. We use two weight-one sections on \(S\):
\[
                G_C=g_C|_S,\qquad \Psi_C=(\bar P_{C,p}/B_p)|_S ,
\]
where \(P_{C,p}=(\Theta_{C,p+1}-\Theta_{C^c,p+1})/p\) is the actual divided theta series with the same old data. All comparisons here are finite-field ones. We first distinguish these two sections for each sufficiently large \(p\). Then we describe which of their four products is tested, including both parts of a good double Hecke correspondence.

## A non-liftable Hecke extension at each sufficiently large prime

At a good split \(\ell=\mathfrak l\bar{\mathfrak l}\ne p\) choose \(\mathfrak l=(\pi)\), and abbreviate \(a_{\ell,C}=C(\mathfrak l)+C(\bar{\mathfrak l})\). In the Hodge fibers on \(S\) one has
\[
 (T_\ell^{[1]}-a_{\ell,C})G_C=0,\qquad
 (T_\ell^{[1]}-a_{\ell,C})\Psi_C=
     \frac{(C(\mathfrak l)-C(\bar{\mathfrak l}))
                  (\pi^{p+1}-\bar\pi^{p+1})}{p\ell}\,G_C.            \tag{1}
\]
The superscript is the weight in the integral Hecke normalization. Since \(6\mid p+1\), the expression does not depend on the choice of generator. To prove it, use the two characteristic-zero eigenforms defining \(P_{C,p}\); at a good prime their eigenvalues differ by the numerator in (1) before the factor \(p\ell\). Subtract and divide by \(p\) *before* reducing. Their common mod-\(p\) eigenvalue is \(\ell a_{\ell,C}\), and their common reduced form is \(\vartheta g_C\), since \(\pi^{p+1}\equiv N\pi\bmod p\) term by term (and conjugation reindexes the other series). At every supersingular point \(\vartheta g_C=B_p G_C\). On both sides use \(T_\ell^{[p+2]}(B_p\Psi_C)=\ell B_p T_\ell^{[1]}\Psi_C\), by the pullback rule for \(B_p\) on every subgroup in the correspondence. At a good inert \(\ell\) both split-sum eigenvalues and the off-diagonal term are zero by the good inert CM Euler factors.

Each actual normalized slot has \(C/C^c\ne1\). For the \(B\)-slot this character is \(q=\chi_{-8}\circ N_K\); for the \(A\)-slot its inverse is \(q\xi^2\), of order six. These are ramified finite characters with fixed old modulus supported on \(2,3,5\). For every sufficiently large \(p\) one may choose a good \(\ell\) so that the right side of (1) is nonzero. Indeed prescribe the generator \(\pi\) to have an old unit residue on which the two characters differ, and \(\pi\equiv1+p\sqrt{-3}\bmod p^2\) in \(\mathcal O_K\). The ray prime theorem in the combined modulus gives prime ideals with a generator in the specified residue; one can take residue degree one, since prime ideals of degree two have density zero among prime ideals of \(K\). In particular \(\ell\) splits in \(K\), and \((\pi^{p+1}-\bar\pi^{p+1})/p\equiv2\sqrt{-3}\bmod p\). The two distinct fixed old roots of unity remain distinct away from finitely many \(p\). Also \(G_C\ne0\): its normalized global weight-one form has nonzero first Fourier coefficient, and vanishing everywhere on \(S\) would imply divisibility by the Hasse invariant of weight \(p-1>1\). There is no global section of the resulting negative weight on the proper fine curve.

In particular \(\Psi_C\) is not the restriction of any global Katz form of weight one at this fixed level for all sufficiently large \(p\). Indeed restriction is injective in this weight by the same simple Hasse divisor argument. Outside finitely many primes the full fixed-level weight-one global space is the reduction of the characteristic-zero space: apply coherent cohomology and base change to the fixed proper tame model and its Hodge line, after discarding the finitely many torsion primes of its integral cohomology. On that space all good Hecke operators are simultaneously semisimple in characteristic zero. For cusp forms this is the usual decomposition into oldforms of primitive eigensystems. For the Eisenstein summand one uses the old translates of the ordinary Dirichlet Eisenstein eigenforms; equivalently one may first isolate the absolutely irreducible cuspidal Artin eigensystem by fixed good operators. Clearing the denominators and determinant of one simultaneous eigenbasis over a fixed number field gives semisimplicity of *every* good operator on the reductions outside a single finite set, even when \(\ell\) used in (1) varies with \(p\). A lift of \(\Psi_C\) would now give a length-two Jordan chain for the operator in (1), which is impossible. This proof establishes an actual nonzero quotient class in \(H^0(S,\omega)/H^0(X,\omega)\) separately for both slots. It has used no nonvanishing hypothesis for \(D,D'\).

## The four products in one fixed-weight correspondence

Use the old Fourier decomposition, shifts \(r_a,r_b\), old scalars and orbit factor \(1/6\) of the [crossed old vector](../notes/2026-12-08-the-crossed-old-vector-and-the-mixed-second-moment-of-the-two-rank-two-curves.md). In this section \(A,B\) denote its two *character labels*, not elliptic curves. With one weight-one section \(u_A\) assigned to each first slot and \(v_B\) to each second slot, let
\[
 \begin{split}
   {\cal B}_p(u,v)
       &=\sum_{x\in S}\frac{G_b(x)^p}{B_p(x)^2}
       \left(U_{12}^{[2]}\sum_d b_d T_d^{[2]}
              \sum_{\rm old}\! c_{\rm old}
                      (V_{r_a}u_A)(V_{r_b}v_B)\right)(x).
 \end{split}                                                         \tag{2}
\]
Here \(G_b\) is the genuine weight-two section of the modular parametrization \(b:X\to R\) and \(U_{12}=U_2^2U_3\). All operators in (2) are normalized Hodge pullbacks on the supersingular locus, which is stable under every one of these tame isogenies. The scalar \(c_{\rm old}\) includes the actual fixed multiplicities of the element/ideal Fourier convention. In particular (2) uses a single finite joint sum; we do not assert that its individual products have the same vanishings. The tensor in each summand of the outer evaluation has weight zero.

In the notation of the double Cartier calculation,
\[
 \begin{split}
 {\cal B}_p(G,G)&=0,\quad {\cal B}_p(\Psi,G)=0,\quad
                  {\cal B}_p(G,\Psi)=0,\\
 m_p&=-k_p^2\,\frac{c_fK_p}{d_b}\,{\cal B}_p(\Psi,\Psi).
 \end{split}                                                         \tag{3}
\]
Here \(k_p=-p/(2\log_p(\gamma/\bar\gamma))\) and \(K_p,c_f,d_b\) are exactly as in (6)–(8) of that calculation. They are nonzero modulo the study prime after the same fixed exclusions. Thus only the last of these four actual products gives the second moment.

For the last equality, on \(S\) one has \(V_r(B_p)=r^{-1}B_p\) in the Fourier-dilation normalization. Indeed the underlying isogeny has degree \(r\) and \(V_r\) has factor \(r^{-k}\) on weight \(k\); therefore the total factor on \(B_p\) is \(r^{-p}=r^{-1}\) modulo \(p\). In the mixed numerator of weight \(p^2+1\) this takes the full supersingular expression *before* the tame Hecke operators to \(-k_p^2 B_p^{p-1}\sum c_{\rm old}(V_{r_a}\Psi_A)(V_{r_b}\Psi_B)\). The power \(B_p^{p-1}\) is unchanged by every Hodge pullback of degree prime to \(p\), since \(l^{p-1}=1\) in the residue field. Thus precisely the *weight-two* tame operators in (2) survive, without the degree factors of the weight-\(2p+4\) presentation.

For the other three entries use actual primitive, first and crossed angular moments. In the notation \(u_p(a),u_p(b)\) for the two additive local coordinates, form, termwise in the normalized finite old expansion, the following three characteristic-\(p\) inputs of the same weight \(p^2+1\):
\[
 \begin{array}{ll}
 1 &: V_{r_a}\vartheta^{p-1}\bar g_A\; V_{r_b}\bar g_B,\\
 u_p(a)&: k_p V_{r_a}\vartheta^{p-2}\bar P_{A,p}\;V_{r_b}\bar g_B,\\
 u_p(b)&: k_p V_{r_a}\bar g_A\;V_{r_b}\vartheta^{p-2}\bar P_{B,p}.
 \end{array}                                                         \tag{4}
\]
Each includes \(c_{\rm old}\). At the index divisible by \(p^2\) the norm equation implies simultaneous primitivity or simultaneous divisibility at \(p\) for the two slots; the differentiated factor kills the latter. On the units \(n^{p-1}=1,\ n^{p-2}=1/n\), giving the indicated three complete sphere moments. The constant moment is zero on every actual sphere of the isolated numerator, by its zero basal period and the spherical Hecke recursion. The original first raw reading is zero modulo \(p\) at radius two, and at higher radius the forward-neighbor argument uses \(\sum_{i\in\mathbf F_p}i=0\) at the first boundary and a multiplicity \(p\) thereafter. The crossed first reading vanishes on every sphere by the actual crossed vector. Addition and subtraction give both single-coordinate first-moment vanishings. These arguments hold after any additional good \(T_j\) on the packet, as in the proof of the full Fourier identity; at indices divisible by an old prime the old support gives zero. For each of (4) the two-Cartier output on the proper curve is therefore zero. The double-pole and Serre-duality argument of the preceding note applies with this zero scalar.

At the supersingular locus \(\vartheta^{p-1}\) on weight one multiplies by \(-B_p^{p-1}\), since the factor is \((p-1)!=-1\). Similarly \(\vartheta^{p-2}\) on weight \(p+2\) multiplies by \(-B_p^{p-2}\). Commuting differentiation through the old dilations and again using \(V_rB_p=r^{-1}B_p\) gives the three factors \(-1,-k_p,-k_p\), all times \(B_p^{p-1}\) and the corresponding products of \(G,\Psi\) in (2). Equations (4)–(7) of the double Cartier calculation now give the first three equalities in (3).

## One good prime acting on both slots

Fix a good prime \(\ell\nmid30p\). For a pair of weight-one inputs in (2) split the two independently summed degree-\(\ell\) subgroups into equal and unequal subgroups at the common elliptic curve. This is done after the normalized old dilations, which commute with good \(T_\ell\). In the weight-one Hecke normalization each sum has the factor \(1/\ell\). The equal-kernel part of the product is thus \(T_\ell^{[2]}(u v)/\ell\) on the common curve: there are \(\ell+1\) subgroups, with the one common isogeny in both factors. The unequal part contains all \((\ell+1)\ell\) **ordered** pairs of distinct subgroups, with the same factor \(1/\ell^2\). These are genuinely different image pairs, and individual values there are not identified with an equal-kernel term.

The functional in (2) takes the full good diagonal operator \(T_\ell^{[2]}\) on the weight-two product to the scalar \(a_\ell(R)\). Indeed commute the good Hecke operator past the indicated fixed tame collection and reverse each degree-\(\ell\) isogeny by the dual. If \(\phi:x\to y\), pulling the scalar \(\phi^*w(y)\,G_b(x)^p/B_p(x)^2\) over to \(y\) multiplies the weight-two \(w\) by \(\ell^2\) and the two \(B_p\) factors by \(\ell^2\) in the denominator. The remaining sum with factor \(1/\ell\) is \((T_\ell^{[2]}G_b)^p/B_p^2=a_\ell(R)G_b^p/B_p^2\). The transport of level through dual isogeny introduces the usual diamond at \(\ell\), which fixes \(G_b\). On the fine-level curve one sums every geometric point; the dual map bijects the marked isogeny correspondences with this diamond included. This proof uses the full fixed \(R\)-differential, not an arbitrary supersingular eigenvector.

In the two slots write their base traces \(a_{\ell,h},a_{\ell,g}\) for the Artin inductions of \((\nu\xi)^{-1},\nu^{-1}\) respectively. The normalized \(A,B\) slots are their reciprocal Dirichlet twists by \(\kappa^{-1},\kappa\). In (1) both the diagonal and the upper-right Hecke coefficients carry these same respective factors \(\kappa(\ell)^{-1},\kappa(\ell)\). They cancel in each product before summing over the old terms. Thus (1) and the three lower vanishings in (3) give
\[
 \begin{split}
 {\cal B}_p(T_\ell\Psi,T_\ell\Psi)
             &=a_{\ell,h}a_{\ell,g}{\cal B}_p(\Psi,\Psi),\\
 {\cal B}_{p,=}(\Psi,\Psi)&=\frac{a_\ell(R)}{\ell}{\cal B}_p(\Psi,\Psi),\\
 {\cal B}_{p,\ne}(\Psi,\Psi)&=
    \left(a_{\ell,h}a_{\ell,g}-\frac{a_\ell(R)}{\ell}\right)
                       {\cal B}_p(\Psi,\Psi).                         \tag{5}
 \end{split}
\]
The last two denote the equal and unequal pieces of the first expression. For example, at seven the two K-CM Artin traces both vanish since \(q(7)=-1\) and \(15\equiv1\bmod7\). The original elliptic trace is \(a_7(R)=-5\): the reduction is \(y^2=x^3+3\), with thirteen points including infinity. Consequently the two contributions are \(-5/7\) and \(+5/7\) times the exact same native scalar before the common normalization of (3). This recovers the cancellation even if the individual off-diagonal Artin Hecke entries at seven happen to be units.

A nonzero value of the last entry of (3) still proves simultaneous finiteness of the two whole usual primary groups. Each individual weight-one extension is nontrivial for every sufficiently large indicated \(p\). Formula (5) shows exactly why a simultaneous unmarked good Hecke operation in these two slots, including its unequal fibers, does not turn that fact into a horizontal nonvanishing theorem for the mixed product.
