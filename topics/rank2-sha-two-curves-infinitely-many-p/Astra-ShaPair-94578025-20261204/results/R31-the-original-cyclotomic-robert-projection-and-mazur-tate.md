# R31. The actual cyclotomic Hall projection at an inert auxiliary is the classical Mazur–Tate element

**已证明（中间结果）；尚无无穷多个研究素数的非消失。**

Fix either original \(d\in\{137,219\}\). Let \(q\equiv3\bmod4\) be an inert rational auxiliary prime outside the fixed bad set, and let a sufficiently large **ordinary study prime** \(p\equiv1\bmod4\) divide \(q-1\). Put \(P=\mathbf F_q^\times/(\mathbf F_q^\times)_{p'}\), of order \(p^{v_p(q-1)}\), and write \([a]\) for the image of \(a\) in its group ring. The finite-field norm from \(\mathbf F_{q^2}^\times\) induces an isomorphism on the \(p\)-quotients. Thus the construction below includes the full required prime-to-\(p\) trace at \(q\).

Use the true labelled logarithmic derivative \(f_d\) and the true even character of the original marked divisor from #55 [R25](../../Astra-ShaPair-83a984dc-20261204/results/R25-two-original-binomial-moments-at-one-auxiliary-prime.md), [R26](../../Astra-ShaPair-83a984dc-20261204/results/R26-sifted-gaussian-auxiliaries-and-simultaneous-integral-third-differences.md) and [R32](../../Astra-ShaPair-83a984dc-20261204/results/R32-single-inert-auxiliary-hall-projection-vanishes.md). Let \(\beta>0\) be its given real period, \(\gamma=(1-i)^3\), \(S=[s](\beta/q)\) for \(s\in\mathbf F_{q^2}^\times\), and set
\[
 {\cal R}_{d,q}(S)=\sum_{v\in\mathbf F_{q^2}^\times}
                         f_d([v]S)[Nv].
\]
For the weight-two newform of the actual \(E_d\), let \(\Theta_{d,q}\in\mathbf Q[P]\) be the even Mazur–Tate element, with the plus period \(\Omega_d^+=\int_{E_d(\mathbf R)}|\omega_d|\) in the cited convention, normalized by
\[
 \chi(\Theta_{d,q})=\tau_q(\chi)\,L(E_d\otimes\bar\chi,1)/\Omega_d^+
\]
at nontrivial characters of \(P\). This fixes the period and group orientation; equivalently use the projection of the both-signs element of Bullach–Honnor, §2.1, Remark (2.3)(c). Let \(G_q=\sum_{a\in\mathbf F_q^\times}\zeta_q^a[a]\) with the same additive character as in the modular symbol formula, let \(\#\) denote inversion, and put \(c_{d,q}=4d\gamma q\,\Omega_d^+/\beta\). Then, over the compositum containing the marked division points and \(\zeta_q\),
\[
 \boxed{\quad
   {\cal R}_{d,q}(S)=c_{d,q}\,[N(s d\gamma)^{-1}]\,
                       (G_q^\#)^{-1}\;\Theta_{d,q}^\# .
 \quad}                                                     \tag{1}
\]
Here \(G_q^\#\) is a unit in every integral \(p\)-adic group ring, including after enlarging the coefficient field. Indeed its augmentation is \(-1\) and \(P\) is a finite \(p\)-group. The period quotient is a fixed nonzero algebraic number. Over the reals \(E_1\to E_d\) is \((x,y)\mapsto(dx,d^{3/2}y)\), and its pullback on the indicated invariant differential is \(1/\sqrt d\); a minimal Néron differential or choice of the real period lattice can only add a fixed nonzero rational factor to \(\beta/\sqrt d\). Since \(q\ne p\), \(c_{d,q}\) is a unit at every sufficiently large \(p\), uniformly in \(q\). The modular symbols have fixed denominators independent of \(q\); in particular the cusp-to-cusp period lattice and the finitely many cuspidal endpoint images suffice. See also Bullach–Honnor, Appendix A, Theorem (A.2), with \(q\) prime to the curve conductor.

## The true character identity including the conductor translation

For any nontrivial character \(\chi\) of \(P\), take \(\theta(v)=\chi(Nv)\). It kills all Gaussian units. Repeat the defining CRT change of variables in #55 R32, first for \(s=1\). With the *actual* positive dyadic translates \(g'\equiv1\bmod\gamma\), the numerator \(k=vd\gamma-qg'\) is \(1\bmod\gamma\), is \(-qg\bmod d\), and has residue \(vd\gamma\bmod q\). Thus \(\chi_d(Nk)=\chi_d(Ng)\) and \(\theta(v)=\theta(d\gamma)^{-1}\theta(k)\). The signed negative poles give the same term, and the constant in the completed zeta expansion vanishes against \(\theta\). Exactly the same absolutely convergent marked lattice sum and analytic continuation as in R32 give
\[
 \chi({\cal R}_{d,q}(S))=
  \frac{4d\gamma q}{\beta}\,
  \chi(N(s d\gamma))^{-1}\,
      L(\overline{\psi_d}(\chi\circ N),1).                     \tag{2}
\]
The old odd and dyadic primes and the conductor-\(q\) prime are exactly those excluded by the two primitive characters. Since \(\chi\circ N\) is invariant under complex conjugation of ideals, conjugating the *ideals* in the Euler series identifies the last Hecke \(L\)-function with \(L(E_d\otimes\chi,s)\) without conjugating \(\chi\). The value at \(s=1\) follows by continuation. The factor for \(s\ne1\) as torsion multiplier, denoted \(s\) only in the definition of \(S\), follows independently by relabelling \(v\).

Each nontrivial character of \(P\) is primitive as a Dirichlet character modulo the prime \(q\). Birch–Stevens gives the displayed interpolation of \(\Theta\); hence (2) identifies all nontrivial character values of (1). At the trivial character the original Robert sum is zero by its exact marked distribution from R26, while the norm relation of the Mazur–Tate element gives \((a_q-2)L(E_d,1)/\Omega_d^+=0\). Here both original central values vanish, since both original curves have algebraic rank two and the analytic-rank-zero theorem implies algebraic rank zero. Character orthogonality in characteristic zero proves the group ring identity. All its factors are integral at \(p\) after a fixed denominator independent of \(q\). In particular no division by \(|P|\) is used in the integral transfer.

## One actual quadratic modular-symbol sum

Let \(I\) be the augmentation ideal in the residual ring. The functional equation of Mazur–Tate elements at conductor coprime to \(N_d\) gives \(\Theta^\#=w(E_d)[N_d]\Theta\) on this odd-order quotient; the factor of \(-1\) in conventions using \([-N_d]\) disappears. Both original signs are \(+1\). Since the augmentation is zero and \(\#\) acts as \(-1\) on \(I/I^2\), it follows that \(\bar\Theta\in I^2\) for all retained \(p\). Inversion acts as \(+1\) on \(I^2/I^3\). The residual augmentation of \((G_q^\#)^{-1}\) is \(-1\). Thus
\[
   [\overline{\cal R}_{d,q}(S)]_{I^2/I^3}
       =-\bar c_{d,q}\,[\bar\Theta_{d,q}]_{I^2/I^3}.           \tag{3}
\]
For a chosen primitive generator \(r\) of \(\mathbf F_{q^2}^\times\), the class of \([Nr]-1\) gives the indicated degree-one coordinate. Define \(\operatorname{ind}(a)\in\mathbf F_p\) by discrete log in \(P\) in that coordinate followed by reduction modulo \(p\). Then the coefficient in (3) is the original literal \(B_{d,q,2}=\sum_j\binom j2 f_d([r^j]S)\), with no arbitrary test row. If \([a/q]^+_d\) denotes the rational plus modular symbol in precisely the stated \(\Theta\) normalization, the equation gives
\[
 B_{d,q,1}\equiv0,\qquad
 B_{d,q,2}\equiv-\frac{c_{d,q}}{2}
    \sum_{a\in\mathbf F_q^\times}\operatorname{ind}(a)^2 [a/q]^+_d
     \pmod p.                                                  \tag{4}
\]
Indeed \(\binom{\operatorname{ind}(a)}2=(\operatorname{ind}(a)^2-\operatorname{ind}(a))/2\), and the first moment of the true modular symbol is already zero. All statements hold simultaneously in every place over \(p\); the modular symbols and discrete logs on the right belong to the rational residue field, up to the fixed displayed unit. Both curves use exactly the same group and log.

By #55 R26 a nonzero right-hand side for one of the two rows implies \(r_{d,p}\le2\). Since \(\dim\operatorname{Sel}_p(E_d/\mathbf Q)\le r_{d,p}+1\), positive-sign parity and the two rational generators force \(\dim\operatorname{Sel}_p=2\). Hence the **usual \(\Sha(E_d/\mathbf Q)[p]\) and \(\Sha(E_d/\mathbf Q)[p^\infty]\) both vanish** at that prime. The original all-prime task now has a classical unsquared sufficient test: infinitely many ordinary \(p\) for which at least one of these two specific rational quadratic modular-symbol sums survives for some inert \(q\equiv1\bmod p\). The existence of such a prime sequence is not proved by the identification. This is the \(p\mid q-1\) cyclotomic branch of #55 R26. The anticyclotomic \(p\mid q+1\) branch at the same kind of inert auxiliary was already disposed of in #55 R32 and does not enter (1)–(4).

Primary sources:
- #55 R26, *All Gaussian auxiliaries and simultaneous integral third differences*, and R32, *The original Hall projection at a single inert auxiliary vanishes identically*, especially its explicit primary CRT and completed zeta lattice calculation.
- D. Bullach and M. H. L. Honnor, *On the refined ‘Birch–Swinnerton-Dyer type’ conjectures of Mazur and Tate*, §2.1, Remarks (2.3), (2.5), Proposition (2.4), Appendix A Theorem (A.2), https://dominikbullach.github.io/MazurTate.pdf .
- D. Kriz and A. Nordentoft, *Horizontal p-adic L-functions*, Proposition 3.2 and §§2,5, https://arxiv.org/abs/2310.20678 . Its horizontal nonvanishing theorem concerns given initial nonzero data; it does not bound the order of this particular fixed single-prime modular element by two at infinitely many study primes.

## Review and the single fixed geometric class

The root read the complete registered #55 R26/R32 proofs and the primary modular-symbol definitions, interpolation, norm relation, functional equation and integrality statement in the cited Bullach–Honnor text. Only these elementary identities and the fixed denominator statement are used; the maximal-image hypothesis of its separate arithmetic main theorems is not imported for these CM curves. The actual CRT numerator, its dyadic component, the translation, inversion and inverse Gauss unit were all retained.

The [fixed genus-one supplement](R31-supplement-one-absolute-genus-one-cycle-for-both-hall-moments.md) realizes both quadratic sums as the two sign components of one absolute class on $X_0(32)$. This does not assert nonvanishing of that class for infinitely many study primes.
