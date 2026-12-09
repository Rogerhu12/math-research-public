# R57 Supplement 244 — Two simple anticyclotomic Selmer factors and the residual module at the augmentation

Let \(d=137\) or \(219\), \(E=E_d\), \(K=\mathbf Q(i)\). Let \(p\) be a sufficiently large rational prime split in \(K\), of good reduction for \(E\), and select one factor \(\mathfrak p=(\pi)\) of \(p\). Write \(\mathfrak p^*=\bar{\mathfrak p}\). Put \(D_\infty/K\) equal to the anticyclotomic \(\mathbf Z_p\)-extension. For a subfield \(L\) use the usual Selmer group \(S_\pi(L)=\operatorname{Sel}_{\pi^\infty}(E/L)\) with all the local Kummer conditions. At infinite level use the direct limit under restriction. Write \(Y_\pi(L)=S_\pi(L)^\vee\) for its Pontryagin dual. Set \(\Gamma=\operatorname{Gal}(D_\infty/K)\), \(\Lambda=\mathbf Z_p[[\Gamma]]\), \(T=\gamma-1\) for a topological generator, and \(R=\widehat{\Lambda_{(T)}}=\mathbf Q_p[[T]]\). The module studied below is
\[
                  X=R\otimes_\Lambda Y_\pi(D_\infty).
\]
In particular, finite primary groups and Iwasawa zeros away from the augmentation are removed in this definition.

Write \(V_\pi A=T_\pi A\otimes_{\mathbf Z_p}\mathbf Q_p\) for a discrete \(\pi\)-primary group \(A\). At ground level set
\[
 \mathcal S_\pi=V_\pi S_\pi(K),\quad W_\pi=E(K)\otimes_{\mathcal O_K}K_{\mathfrak p},
 \quad A_\pi=V_\pi\Sha(E/K)[\pi^\infty].
\]
Here and below the notation for \(A_\pi\) means \(V_\pi(\Sha(E/K)[\pi^\infty])\). For a finite-dimensional \(\mathbf Q_p\)-space write \(V^*=\operatorname{Hom}_{\mathbf Q_p}(V,\mathbf Q_p)\). Fix the generator \(\pi\) when identifying the rational Tate module of the coefficient \(\mathbf Q_p/\mathbf Z_p\) with \(\mathbf Q_p\); all ensuing comparison maps use the same identification. There is a surjection
\[
 q:X\longrightarrow X/TX \ \simeq\ \mathcal S_\pi^*
                    \longrightarrow W_\pi^*.                         \tag{1}
\]
The right arrow restricts a linear functional. Write \(C=\ker q\). For each of the two curves one has
\[
 \begin{split}
 &q(X[T])=W_\pi^*,\qquad
             X\simeq (R/TR)^2\oplus C,\\
 &C/TC\simeq A_\pi^*,\qquad
 \dim_{\mathbf Q_p}A_\pi=\operatorname{corank}_{\mathbf Z_p}
                       \Sha(E/\mathbf Q)[p^\infty].                   \tag{2}
 \end{split}
\]
These assertions have no finiteness hypothesis on either Tate–Shafarevich group. In particular the two summands of length one lift the entire Mordell–Weil dual in (1). The residual module has precisely \(\dim A_\pi\) cyclic elementary divisors, counted with multiplicity. Their lengths need not be one.

## Usual control and the ground quotient

Let \(F_\infty/K\) be the compositum of the two independent \(\mathbf Z_p\)-extensions in the CM division tower. It is the field denoted by \(K_\infty\) in Agboola–Howard. Put \(\mathcal G=\operatorname{Gal}(F_\infty/K)\) and \(H=\operatorname{Gal}(F_\infty/D_\infty)\). Finite prime-to-\(p\) torsion characters in division fields are removed on passing to this tower. In Perrin-Riou's notation use the pro-\(p\) component, or, equivalently, take invariants of the finite prime-to-\(p\) part by its integral averaging idempotent. The coefficient module here is the actual \(E[\pi^\infty]\) at every level. In particular there is no further arithmetic-character twist at the trivial character of \(\Gamma\).

The natural map
\[
              Y_\pi(F_\infty)_H\longrightarrow Y_\pi(D_\infty)        \tag{3}
\]
is an isomorphism after localizing at \(T\). One proof is the usual-group part of Agboola–Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, Proposition 2.4.12, pp.1030–1031, exchanging the two primes in their starred notation as needed. Here are the directions and the local issue in this assertion. For \(S\) containing the primes dividing \(p\) and the conductor and the archimedean places, inflation–restriction identifies the global \(H^1(G_{K,S}/D_\infty,E[\pi^\infty])\) with the \(H\)-invariants at \(F_\infty\); the notation means cohomology of \(\operatorname{Gal}(K_S/D_\infty)\). In fact \(E[\pi^\infty](F_\infty)=0\), since the residual ordinary inertia character at \(\mathfrak p\) already has nontrivial prime-to-\(p\) image. At the bad places away from \(p\) their Lemma 2.4.11 gives injectivity of the semilocal restriction needed for the relaxed group. To impose the usual condition, their exact sequence (1.6) restores the semilocal map at the prime opposite the coefficient prime. Its restriction has finite kernel by their Lemma 2.4.10. Thus restriction on the usual discrete groups is injective with finite cokernel. Its Pontryagin dual is the surjection (3) with finite kernel. This last direction also follows directly by reading the proof of the proposition. In Perrin-Riou V, just after Corollary 3, the natural identification is recorded on the nonexceptional lines. The anticyclotomic line differs from both one-sided division towers, since conjugation fixes the former and interchanges the latter.

At ground level Perrin-Riou, *Arithmétique des courbes elliptiques et théorie d'Iwasawa*, II §1.7, Lemma 17, gives finite kernel and cokernel for restriction from \(S'_\pi(K)\) to \(S_\pi(F_\infty)^{\mathcal G}\). The prime on the domain matters. The comparison after II §1.5, Proposition 8 (p.35) gives equality \(S'_\pi(K)=S_\pi(K)\) when the groups of reductions above the selected prime have order prime to \(p\). Here the residue field is \(\mathbf F_p\). The rational 2-torsion gives \(4\mid \#\widetilde E(\mathbf F_p)\); Hasse's bound puts that positive integer strictly below \(2p\) for all sufficiently large \(p\), so it is prime to \(p\). Thus the domain for this control map is the usual one. All these restrictions commute with the two steps through \(D_\infty\). Applying Pontryagin duality and inverting \(p\) identifies \(X/TX\) with \(\mathbf Q_p\otimes Y_\pi(K)\), as in (1).

For completeness, if \(A\) is cofinitely generated and \(p\)-primary, the rationalization of its Pontryagin dual identifies with \((V_p A)^*\) by evaluation on the successive terms of a compatible division sequence. This follows on each copy of \(\mathbf Q_p/\mathbf Z_p\) and both sides kill finite direct summands. It applies to the ground Selmer group with the coefficient identification fixed above. The ground Kummer sequences give
\[
               0\longrightarrow W_\pi\longrightarrow\mathcal S_\pi
                            \longrightarrow A_\pi\longrightarrow0.   \tag{4}
\]
For example, pass to inverse limits of finite-level Kummer sequences; the finite groups in the first column satisfy the Mittag-Leffler condition, and finite torsion disappears after inverting \(p\). Equivalently, use the divisible Mordell–Weil subgroup of \(S_\pi(K)\). The rank of \(W_\pi\) is two by the original rank computation and conjugation as in R243. Restriction from \(\mathbf Q\) identifies \(\Sha(E/\mathbf Q)[p^\infty]\) with the invariant part of \(\Sha(E/K)[p^\infty]\): restriction and corestriction compose to 2, and the same relations at the places give the local condition. Conjugation exchanges the two prime components of the latter group. Projection of its invariant part onto the \(\pi\)-component is an isomorphism with inverse \(z\mapsto z+\bar z\). This gives the last equality in (2).

## The invariants that represent the Mordell–Weil height

We specify the lift through invariants; a lower bound on the order of a characteristic power series would not by itself give such a lift. Put \(Y=Y_\pi(F_\infty)\) and \(Y'=Y_{\pi^*}(F_\infty)\). Perrin-Riou V §2, diagrams (5)–(7), pp.103–104, constructs the full bilinear form on \(\check S_\pi(K)\times\check S_{\pi^*}(K)\). The compact ground modules \(\check S\) compare with the respective ground Tate modules up to finite groups. In this paragraph all the arrows are rationalized over \(\mathbf Q_p\).

In diagram (7) start at \(\check S_{\pi^*}(K)\). Go up to \(T_{\pi^*} S_{\pi^*}(K)\) and then to \(\operatorname{Hom}_{\mathbf Z_p}(U^*,\mathbf Z_p)\), where \(U^*\) is the image of \(Y'\) in the dual of the ground divisible subgroup. The latter image has finite index by ground control. An orientation of \(\mathcal G\) identifies this Hom with \(\operatorname{Ext}^2_{\mathbf Z_p[[\mathcal G]]}(U^*,\mathbf Z_p[[\mathcal G]])\). Let \(h\) generate \(H\). The boundary \(r_h\) of (5) sends this Ext group into the invariants of the specialized adjoint of \(Y'\). Its image there lifts by the inverse of (6) to \((Y_H)^\Gamma\), because (6) has finite kernel and cokernel. The final downward arrow on the right restricts the continuous functional to the ground divisible group and evaluates on its Tate module. Equivalently it is the canonical composition
\[
 (Y_H)^\Gamma\ \longrightarrow\ (Y_H)_\Gamma
          \ \xrightarrow{\ \operatorname{res}^{\vee}\ }\ Y_\pi(K)
                         \ \longrightarrow\ (T_\pi S_\pi(K))^*       \tag{5}
\]
after rationalization, with the last dual understood over \(\mathbf Q_p\). Concretely, a functional on \(S_\pi(F_\infty)\) is evaluated on the restrictions of the successive ground classes. Its value on these classes is unchanged upon taking \(H\)- and \(\Gamma\)-coinvariants of the dual because the input classes are fixed. The assignment agrees under (3) with evaluation after restriction from \(K\) to \(D_\infty\). This gives the two primary slots of the constructed ground pairing in their actual order.

Flatness of localization and completion identifies \((Y_H)^\Gamma\) after this base change with \(X[T]\): apply it to the kernel of multiplication by \(T\). The whole composite just described consequently factors as
\[
        \mathcal S_{\pi^*}\xrightarrow{\,j\,} X[T]
          \longrightarrow X/TX\simeq\mathcal S_\pi^* .                \tag{6}
\]
Here \(\mathcal S_{\pi^*}=V_{\pi^*}S_{\pi^*}(K)\). By V §2 Lemma 5 it is the height in the quotient direction generated by the oriented \(\tau(h)\). On algebraic points the comparison in V §4, and the conclusion of V §5, identify it with the analytic height attached to a nonzero character of \(\Gamma\), up to a nonzero normalization depending on the chosen generator. Every such character is proportional to \(\log_p(\kappa_{\mathfrak p}/\kappa_{\mathfrak p}^{c})\). Therefore restriction of the composite to \(W_{\pi^*}\) followed by restriction of its values to \(W_\pi\) gives the matrix of R243 (2), up to a single nonzero scalar and the fixed choices of bases. Explicitly in the rational-point bases the matrix is a nonzero scalar times \(M-M^{\rm t}\), whose off-diagonal entry is nonzero by R243. In particular
\[
                  q j|_{W_{\pi^*}}: W_{\pi^*}\xrightarrow{\sim} W_\pi^*.
                                                                       \tag{7}
\]

## Splitting and the remaining multiplicities

By Agboola–Howard Theorem 2.4.17(1), \(X\) has finite length over \(R\); the root number is \(+1\) for both original curves. The \(R\)-action on \(X[T]\) and \(W_\pi^*\) factors through the residue field. Hence \((j|_{W_{\pi^*}})(qj|_{W_{\pi^*}})^{-1}\) is an \(R\)-linear section of (1). In particular a section exists even if only its two invariant values on a basis are retained. This gives the direct sum in (2) with the intrinsically defined kernel \(C\). Reducing this split sequence modulo \(T\) identifies \(C/TC\) with the kernel of \(\mathcal S_\pi^*\to W_\pi^*\), which is \(A_\pi^*\) by (4). Over the discrete valuation ring \(R\) each cyclic elementary divisor has a one-dimensional reduction. It follows that \(C\) has exactly \(\dim A_\pi\) such divisors. A summand \(R/(T^a)\) of \(X\) contributes to the image of \(X[T]\to X/TX\) precisely for \(a=1\), giving a second way to see why the two factors in (2) are simple. In particular
\[
 C=0 \quad\Longleftrightarrow\quad \Sha(E/\mathbf Q)[p^\infty]
 \text{ is finite}.
\]
The localization has rational coefficients; \(C=0\) allows a nontrivial finite primary group. By the full characteristic-ideal identity and square calibration already used in R243, the order of the localized characteristic ideal of \(C\) is \(2\operatorname{ord}_T \Theta_{\lambda_d}-2\), with \(\Theta_{\lambda_d}\) in the ordinary R195 coordinate. This is a length, whereas \(\dim A_\pi\) counts elementary divisors. Nothing in the splitting bounds that number from above as the study prime varies.


## Source pins, comparison scope, and remaining task

The two Mordell–Weil simple factors use only R243, committed at
[0c69bb83dc00a3b9ff7a614f9f9d58070b2dbd0c](https://github.com/Rogerhu12/math-research-public/commit/0c69bb83dc00a3b9ff7a614f9f9d58070b2dbd0c), together with the actual usual Selmer control and the displayed height factorization. Root fully read the 12,262-byte contributor blob
\(\texttt{76ecb251bb67549900db967d7d3115438fae7b0a}\), and independently checked the following primary passages before publication.

- B. Perrin-Riou, *Arithmétique des courbes elliptiques et théorie d'Iwasawa*, Mémoires SMF (2) **17** (1984), [original scan](https://www.numdam.org/issue/MSMF_1984_2_17__1_0.pdf). The remark immediately after **Proposition 8**, II §1.5, p.35, compares the usual and primed groups; the raw draft's “Lemma 8” label was corrected. II §1.7, Lemma 17, pp.40–41, supplies the finite ground-control errors. V §2, diagrams (5)–(7), pp.103–104, and Lemma 5 give the invariants-to-coinvariants factorization used above. The comparison with the analytic height is in V §4 and V §5, pp.118–119, already pinned in R243.
- A. Agboola and B. Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, [author's paper](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf), Proposition 2.4.12 and its proof, and Theorem 2.4.17(1). For the usual discrete groups the direction needed is restriction, injective with finite cokernel; dualizing reverses it. The argument in that proof restores the opposite-prime condition after controlling the relaxed group. No result here requires the bad primes to be finitely decomposed in the anticyclotomic tower.
- The same-place positive Katz avatar and its augmentation square are those explicitly compared in R243 and R195. Neither a negative critical twist nor a modified local condition is substituted at the trivial character.

The nonanomalous check is elementary in the original model: for every good odd prime, all four rational 2-torsion points inject into the reduction. For \(p\ge7\), \(0<\#E(\mathbf F_p)<2p\) by Hasse, and divisibility by \(4\) excludes the only possible positive multiple \(p\). Thus the comparison with the usual group does not conceal an assumption on the order of \(\Sha\).

The kernel \(C\) is canonical once the actual augmentation map (1) and the stated coefficient identification are fixed; the choice of its complementary copy of \((R/T)^2\) is not asserted to be canonical. The integer
\[
 \operatorname{length}_R C
      =2\operatorname{ord}_T\Theta_{\lambda_d}-2
\]
does not equal \(\dim_{\mathbf Q_p} C/TC\) unless every residual elementary divisor has length one. In particular, the two simple Mordell–Weil factors do not imply that the whole original group is exhausted by algebraic points. Finite primary Sha is killed by rationalization and can be nonzero even when \(C=0\).

Both original targets remain open. To meet the first target this description still needs a proof that, for infinitely many distinct original ordinary study primes, at least one of the two actual kernels \(C_{137,p},C_{219,p}\) is zero. No such prime supply, and no new finite-primary computation, is claimed by this supplement.
