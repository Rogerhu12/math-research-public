# The exact singular coordinate of the original integrated orbit at a block prime

**Proved in the original two-block construction.** Let \(E=389\mathrm a1\), \(K=\mathbf Q(\sqrt{-7})\), and use the original oriented split-389 Heegner points. Use the generators and full ring fields in [the original integrated orbit](R1084-the-original-integrated-orbit-and-exact-mixed-point-lattice.md). Write \(n=p^m,\ G=\langle s,t\rangle\) of type \((n,n)\), \(L=K[R]\), and \(U=L^{\ker(\operatorname{Gal}(L/K)\longrightarrow G)}\). The image of each generator in \(R_0\) is \(s\) and in \(R_1\) is \(t\). Fix \(b\ge1\). At a prime \(q\mid R\) write \(M=q+1\), let \(u\) be its indicated image, and assume \(p^{b+m}\mid M,a_q\) and \(E[p^b]\) is rational over \(K_{(q)}\). These are original deep prescriptions. Use them at every mark for the global integrated descent. Good reduction at \(q\) identifies \(E[p^b]\) with the torsion of its special fibre. Throughout, Frobenius acts by raising coordinates to the size of the stated residue field.

## Shift of the true full circle

Work first over the integers with coefficient algebra \(\mathbf Z[G]\) and literal point coefficients. Put \([i]_u=\sum_{0\le h<i}u^h\) and \(N_u=\sum_{h=0}^{n-1}u^h\). Write \(\tau\) for the generator of the full \(M\)-element ring circle at \(q\), acting on points. For \(i=0,\ldots,M-1\), let
\[
 T_i=\sum_{g'}\left(\prod_{r\mid R/q}[i_r(g')]_{u_r}\right)
              \otimes g'\tau^i P_R .
\]
Here \(g'\) traverses every original circle other than the \(q\)-circle, including its prime-to-\(p\) part. Then \(\mathcal F_R=\sum_i[i]_u T_i\). Denote by \(\mathcal F_{R/q}\) the same tensor with conductor \(R/q\), its own point, and no \(q\)-coefficient. Its group basis is still the fixed \(G\), even if the remaining labels happen to generate a proper subgroup. The full Heegner trace gives \(\sum_iT_i=a_q\mathcal F_{R/q}\). At index \(i\) the shifted weight in \(\tau^n\mathcal F_R\) is \([i-n\bmod M]_u\). For \(i\ge n\) this is \([i]_u-N_u\); for \(i<n\) it is \([i]_u-N_u+(M/n)N_u\). Consequently
\[
 (\tau^n-1)\mathcal F_R
   =-a_qN_u\mathcal F_{R/q}
          +(M/n)N_u\sum_{i=0}^{n-1}T_i.                       \tag{1}
\]
This identity predates all coefficient reductions. All maps preserve the given ordered 389 subgroup.

Take the coefficient of the identity element of \(G\), indicated by a subscript 1. Define the literal global points
\[
 W=(\mathcal F_R)_1,\quad
 B_q=(N_u\mathcal F_{R/q})_1\in E(K[R/q]),\quad
 D_i=(N_uT_i)_1\in E(L).
\]
For example, at \(q\in R_1\), the weights in \(B_q\) are \(i_j\) for each \(j\in R_1\setminus\{q\}\) and the coefficient of \(s^0\) in \(\prod_{j\in R_0}[i_j]_s\). Every old label is present. In particular \(B_q\) can be fixed before the last \(q\) is chosen, once the other marks, their generators, the quotient prescriptions there, and the choice of the new block are fixed. This assertion does not move a previously chosen \(R_0\)-prime past subsequently selected \(R_1\)-primes in the construction freezing the first-axis lattice.

## Descent, choice of local generators, and the Frobenius equation

Let \(F_q\) be the rational \(q\)-power endomorphism of \(\widetilde E/\mathbf F_q\). The \(K\)-prime of the inert rational \(q\) splits completely in \(K[R/q]\): it has rational generator \(q\), prime to the old conductor, whose class is trivial. The local full ring extension is totally ramified of degree \(M\), and its subextension in \(U\) has degree \(n\). All residue fields at the marks in question are \(\mathbf F_{q^2}\). Fix compatible primes and choose a generator of tame inertia at \(K_{(q)}\) mapping to \(\tau\). Its \(n\)-th power \(\gamma\) belongs to the decomposition subgroup over \(U\) and is a compatible tame generator there (with the unneeded prime-to-\(q\) components understood). Choose an arithmetic residue Frobenius \(\phi\) in the absolute local group of \(L\). Such a lift exists because the extension is totally ramified. Viewed from \(K_{(q)}\) it acts trivially on the whole \(q\)-circle and has residue action \(F_q^2\). This specifies the unramified-coordinate normalization.

The true congruence of the higher CM point is \(\widetilde{g'\tau^iP_R}=F_q\widetilde{g'P_{R/q}}\) at the same chosen prime. For \(i\) this uses total ramification. For an old \(g'\), apply the congruence at the inverse-translated prime and then transport by \(g'\). The residue-field isomorphism so obtained commutes with the rational \(q\)-power map. This is the original congruence of Howard, *The Heegner point Kolyvagin system*, Compositio Math. 140 (2004), (13) and Prop. 1.7.4; see also [the arbitrary old group-ring combination at one prime](R1084-exact-first-surviving-full-artin-coefficient-of-the-old-point.md). In particular \(\widetilde D_i=F_q\widetilde B_q\) for all \(i\).

Write \(w_b\in H^1(U,E[p^b])\) for the unique actual descent of the Kummer class of \(W\bmod p^b\). Globally \(E[p](L)=0\). For \(g\in G_U\), the invariance of \(W\bmod p^b\) and absence of this torsion make \((gW-W)/p^b\) a unique point of \(E(L)\). For any \(Q\) satisfying \(p^b Q=W\), the descent is given by the cocycle
\[
            g\longmapsto gQ-Q-(gW-W)/p^b .
\]
For \(\gamma\), (1) calculates the last quotient in the actual point group as
\[
 -(a_q/p^b)B_q + \bigl(M/(np^b)\bigr)\sum_{i=0}^{n-1}D_i .
\]
Both scalar coefficients here are integers. As \(\gamma\) belongs to inertia, the reduction of \(\gamma Q-Q\) is zero. We obtain the exact coordinate
\[
  \widetilde{w_b(\gamma)}
       =\bigl((a_q/p^b)-(M/p^b) F_q\bigr)\widetilde B_q
       =(F_q-a_q)\,\kappa_{\mathbf F_{q^2}}(\widetilde B_q)(F_q^2).
                                                               \tag{2}
\]
For the last equality choose \(Y\) on the geometric special fibre with \(p^bY=\widetilde B_q\). Its finite Kummer value is \((F_q^2-1)Y\), independent of \(Y\) because \(F_q^2\) fixes \(E[p^b]\). The exact endomorphism identity
\((F_q-a_q)(F_q^2-1)=a_q-(q+1)F_q\) follows from \(F_q^2-a_qF_q+q=0\). Applying it to \(Y\) proves (2), including the divisions. The two factors \(1/n\) and \(1/p^b\) in the integer calculation have not been inserted into a torsion group.

The coordinate at \(\phi\) is zero. Indeed all children \(T_i\) have the same reduction in the point tensor. For \(k=M/n\),
\[
 \sum_{i=0}^{M-1}[i]_u=k\sum_{i=0}^{n-1}[i]_u
                       +n\binom{k}{2}N_u .
\]
Since \(p\) is odd and \(p^b\mid k\), this belongs to \(p^b\mathbf Z[G]\). It follows that \(\widetilde W\in p^b\widetilde E(\mathbf F_{q^2})\). The formal kernel of good reduction is uniquely \(p\)-divisible at \(q\ne p\); lift a residue division point and correct in that kernel. Thus \(W\in p^b E(L_w)\). The restriction of \(w_b\) to \(L_w\) is zero, and its value at \(\phi\) is literally zero since the coefficient module is constant there. Formula (2) gives the entire remaining local coordinate. The argument applies to every one of the compatible primes. \(F_q-a_q\) is invertible on \(E[p^b]\) by the same Frobenius polynomial (its product with \(F_q\) is \(-q\)). Hence local nonvanishing is equivalent to \(\widetilde B_q\notin p^b\widetilde E(\mathbf F_{q^2})\).

## Actual ordered vanishing on the second block

For this last assertion choose the initial construction one coefficient stage deeper: require divisibility of both $q+1$ and $a_q$ by $p^{b+2m}$ and constancy of $E[p^{b+m}]$ at every mark, in addition to the larger finite point-comparison budgets already used in the one-sided theorem. The class $w_b$ in (2) is the coefficient reduction of that same $w_{b+m}$ and comes from the same full marked point.

In the previously constructed ordered field the [full Fourier calculation on the first axis](R1084-the-original-one-sided-integrated-axis-and-full-point-lattice.md) makes \(N_t w_{b+m}\) a point Kummer over \(C_0=U^{\langle t\rangle}\) after the stated finite auxiliary depth budgets. For \(q\in R_1\), every element of \(\langle t\rangle\) fixes each prime above \(q\) and acts trivially on its \(H^1(U_w,E[p^{b+m}])\): the coefficient module is constant and the tame commutator exponent \((q^2-1)/n\) is zero modulo \(p^{b+m}\) at the corresponding depth. Thus in the singular coordinates \(N_t w_{b+m}=n w_{b+m}\). Finite local Kummer has zero singular coordinate. Reduction from \(b+m\) to \(b\) now gives \(w_b(\gamma)=0\) at every such prime. Combined with (2), this proves that at all these primes the complete \(B_q\) reduces to a \(p^b\)-multiple. Its rational non-torsion or a calculation on a proper subset of the Artin labels cannot reverse this local conclusion.

At a prime in \(R_0\), formula (2) still holds. There is no first-axis freezing argument on the later \(C_1\) point lattice at that earlier prime. Whether any of these complete parents has nonzero reduction under its original simultaneous prescriptions is open. This is also why a fresh-prime test of a parent fixed earlier requires an independent argument matching the ordered construction and its local Kummer constraints.

Primary source for the exact original congruence and its Kummer normalization: [Howard, The Heegner point Kolyvagin system, §1.7, (13), Lemma 1.7.2 and Proposition 1.7.4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1BF8414258216C1575963BBDA814CB2F/S0010437X04000569a.pdf/the-heegner-point-kolyvagin-system.pdf).
