# R1081：固定E137的原BDP测度与前三系数

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

使用[同一固定E137](R1081-cm137-double-inert-integral-second-division.md)，研究p惰于系数CM域Q(i)、分裂于Heegner域Q(√−7)。本节补真正原signed Heegner系统到原BDP平方根的阶数桥；只用Euler-system方向的包含，未引用有平方自由假设的主猜想等号。**原三个矩无穷非零仍未证明。**

Put \(E=E_{137}\), where \(E_d:y^2=x^3-d^2x\), \(K=\mathbf Q(i)\) and \(k=\mathbf Q(\sqrt{-7})\). Use the anticyclotomic extension of \(k\). The coefficient curve and the elliptic curve at the moduli point on the Igusa tower have different CM fields. Write \(\mathscr B_p\) for the Bertolini–Darmon–Prasanna **square root**, \(J\) for the augmentation ideal of its anticyclotomic group ring, and \(s_\pm\) for the rational usual Selmer dimensions over \(k\) in the two eigenspaces for complex conjugation. The following assertion concerns every prime \(p\ge5\) with \(p\nmid 2\cdot7\cdot137\), inert in \(K\) and split in \(k\):
$$
 \operatorname{ord}_J\mathscr B_p(E/k)\ \ge\ \max(s_+,s_-)-1. \tag{A}
$$
In particular, infinite usual \(\Sha(E/\mathbf Q)[p^\infty]\) would force all three Taylor coefficients of orders \(0,1,2\) of this particular square root to vanish.

## The fixed curves and fields

The conductor of \(E\) is \(32\cdot137^2\). The prime 2 splits in \(k\), and \(137\equiv4\bmod7\) splits by quadratic reciprocity. Thus the classical Heegner hypothesis holds with \(N^-=1\), including the full powers of 2 and 137. The ring of integers of \(k\) has class number one and units \(\{\pm1\}\). These research primes have positive density by elementary quadratic reciprocity and Dirichlet. The construction uses \(a_p(E)=0\).

Here is a direct rank certificate. The three numbers \(x,x-137,x+137\) for the first point are \(-(56/5)^2,-(81/5)^2,(17/5)^2\); for the second they are \(137(1173/1036)^2,(6439/1036)^2,137(1565/1036)^2\). Their products are squares, so either choice of signs of the resulting \(y\)'s defines rational points. The Kummer coordinates \((x,x-137)\) of the two points are \((-1,-1),(137,1)\). The four 2-torsion coordinates are \((1,1),(-1,-137),(137,2),(-137,-274)\); the four products of the two displayed classes represent four distinct cosets. The two-torsion images and the displayed two further cosets give a subspace of dimension four in \(E(\mathbf Q)/2E(\mathbf Q)\). As \(E(\mathbf Q)[2]\) has dimension two, the elementary structure formula gives rank at least two without needing a separate torsion classification.

The character eigenspace \(s_+\) equals the usual \(p\)-Selmer corank of \(E/\mathbf Q\); \(s_-\) is that of \(E_{959}=E^{(-7)}\). Restriction and corestriction for the quadratic extension give the decomposition, or one can use the idempotents \((1\pm c)/2\) directly, since \(p\) is odd. For (A) and its consequence, no rank assumption about the twist is necessary. For the positive curve the root number is \(+1\) by the standard congruent-number root number formula for \(137\equiv1\bmod8\). By \(p\)-parity \(s_+\) is even. If its full usual \(p\)-primary Sha is infinite it has positive corank, by cofiniteness. The elementary descent above then gives \(s_+\ge4\).

## The one direction of the signed Heegner-point bound

Write \(\Gamma=\operatorname{Gal}(k_\infty/k)\), \(\Lambda=\mathbf Z_p[[\Gamma]]\), \(T=T_p E\). Castella–Wan, *Perrin-Riou's main conjecture for elliptic curves at supersingular primes*, §§4.1, 6.1 and Appendix A, construct the actual classes \(z_\infty[S]^\pm\) on this curve by the conductor-\(Sp^n\) Heegner points and their signed norm relations. Their §6 assumes the generalized Heegner hypothesis and split \(p\). Theorem 6.2 gives the square root as the signed logarithm of \(\operatorname{loc}_{\mathfrak p}z_\infty^\pm\), multiplied by the Yager unit and the Artin sign. Theorem 2.3 and Corollary 6.4 give non-torsion provided \(E[p]\) remains absolutely irreducible over \(k\). For \(N^-=1\), the interpolation and finite-character logarithm formulae used here are the modular-curve formulae of Bertolini–Darmon–Prasanna and Castella–Hsieh. They allow all split prime powers in \(N\).

We spell out the replacement for the square-free-level sufficient hypothesis in the proof of Castella–Wan Theorem A.5; we do not invoke their equality of main conjectures. Over \(\mathbf Q\), the image on \(E[p]\) contains the nonsplit Cartan from inertia at a supersingular inert CM prime: the two tame inertia characters after scalar extension are the fundamental characters of niveau 2, \(\omega_2,\omega_2^p\). A Galois element outside \(K\) interchanges their eigenspaces since it conjugates the CM action. The quadratic field \(k\) is ramified at 7 and the torsion tower of \(E\) is unramified there, so these elements still occur over \(k\). This proves absolute irreducibility in Howard's hypothesis H.1.

For any height-one specialization \(\mathfrak P\ne(p)\), the specialized lattice is \(T\) tensored with the local integer ring and the specialized anticyclotomic character. Its residue is \(E[p]\) after scalar extension. Put \(F=k_\infty\mathbf Q(E[p^\infty])\), Galois over \(\mathbf Q\) and containing \(\mu_{p^\infty}\). There is a central element of \(\operatorname{Gal}(F/k)\) acting as \((-I,1)\) on the Tate module and the anticyclotomic tower: lift the residual scalar \(-I\) under the surjection to the torsion image and take the limit of the powers \(g^{p^{2n}}\); its matrix \(-I(1+pA)\) tends to \(-I\), and its pro-\(p\) anticyclotomic coordinate tends to 1. This element is central in the two component groups and hence in their common subgroup. Sah's lemma gives \(H^1(F/k,E[p])=0\). The absolute Galois group of \(F\) acts trivially on each specialized lattice. This verifies H.2 integrally for all these specializations.

The remaining hypotheses are the same ones used in the proof of Castella–Wan Theorem A.5. H.0 is freeness of rank two. For H.3 the local conditions on each discrete valuation ring are propagated from the rational local conditions. Congruence, propagation and self-orthogonality of the two identical signed local conditions at the conjugate split primes are as in Castella–Wan Lemma 6.5, Kim's local duality cited in their proof of Theorem A.5, and Howard's Lemma 2.1.1. They provide H.3 and H.4 with pairing \(e(P,cQ)\); the twists cancel since complex conjugation inverts \(\Gamma\). H.5 is the rational action on \(E[p]\) with one positive and one negative conjugation eigenline, and the stability of the propagated semilocal residual conditions for the same sign at the two places. The nonsplit primes dividing the level impose no condition in this example; at the bad split primes inertia has finite image of order prime to \(p\) for \(p>3\) and no trivial summand (potentially good additive reduction). In an unramified anticyclotomic twist its invariants remain zero. Inflation–restriction including the pro-\(p\) part of tame inertia gives \(H^1\) of inertia zero after taking invariants of this finite group, since that group fixes no \(T/p\) and acts trivially on the pro-\(p\) tame quotient. Equivalently the local Euler characteristic and absence of invariants of the representation and its Tate dual give zero local cohomology. One can instead retain the single uniform power \(p^d\) from Appendix A.2 at all bad primes.

For clarity about which Euler classes are detected, the derivative at a squarefree auxiliary conductor \(S\) is obtained from \(\sum_\sigma\sigma D_S z_\infty[S]^\pm\) by the actual restriction isomorphism of Appendix A.1 modulo \(I_S=(a_\ell,\ell+1:\ell\mid S)\), with \(I_S\) the sum of the individual ideals. Here the field \(k[S]\) is unramified outside \(7S\) and \(\mathbf Q(E[p^\infty])\) is unramified outside \(2\cdot137p\); the sets are disjoint. Their intersection is \(\mathbf Q\). Adjoining a pro-\(p\) extension of \(k[S]\) cannot create \(E[p]\)-invariants: a nonzero invariant subspace for a normal subgroup would be the whole absolutely irreducible representation and a finite \(p\)-group could not act on it irreducibly in dimension two. Appendix A.2 and A.3 give both signed local conditions and the finite–singular relation with the same \(p^d\) independent of \(S\). The coefficient at \(S=1\) is \(p^d z_\infty^\pm\). All powers of \(p\) in this paragraph are units at the augmentation prime of the rational Iwasawa algebra.

Howard's *The Heegner point Kolyvagin system*, hypotheses H.0–H.5, Theorems 1.6.1 and 2.2.10, now apply in the specialization argument of Castella–Wan, Appendix A.5. In particular one gets the inclusion **in the Euler-system direction** in \(\Lambda[1/p]\):
$$
 \operatorname{char}(X_{\rm tors}^\pm)\ \supset\
 \operatorname{char}\bigl(\mathrm{Sel}^\pm(k,\mathbb T)/
                   \Lambda z_\infty^\pm\bigr)^2.
$$
Indeed the two identical defect modules in Howard's theorem each have length at most the index of the first class. This is a use of the proof of Appendix A.5 with the preceding CM checks: its square-free assumption was used to infer surjectivity, a sufficient way of obtaining H.1 and H.2. No surjectivity of the CM image is asserted. The same specialization argument gives rank one on both signed sides. In particular there is no passage from a nonzero input at an arbitrary weight to an augmentation order without the characteristic-ideal argument and its uniform control.

The last sentence of Castella–Wan Theorem 6.8 explicitly permits the opposite ideal inclusions in both parts. Their exact sequences (6.12)–(6.14), signed logarithm and its localization cokernel give
$$
 \operatorname{char}_\Lambda(X^{\rm rel,str})\Lambda^{\rm ur}[1/p]
        \ \supset\ \big(\mathscr B_p^2\big)\Lambda^{\rm ur}[1/p].
$$
The two choices of relaxed prime are exchanged by conjugation, which preserves augmentation order. Castella–Hsu–Kundu–Lee–Liu, *Derived \(p\)-adic heights and the leading coefficient of the Bertolini–Darmon–Prasanna \(p\)-adic \(L\)-function*, Theorem 1.5(ii), prove that the left hand side has augmentation order at least \(2(\max(s_+,s_-)-1)\). Their hypothesis (h0) holds by the absolute irreducibility already checked. Their positive-rank localization hypothesis (h1) holds because the image of a rational non-torsion point in the local points modulo torsion is nonzero. Their supersingular main-conjecture **equality** in Theorem 1.6 has stronger level hypotheses and is unnecessary. This proves (A), including when the usual \(p\)-primary Sha has positive corank.

## The physical measure and its three coefficients

Take the unramified anticyclotomic Hecke character \(\psi\) of infinity type \((1,-1)\); on ideals given by a principal generator it is fixed by this infinity type, independently of its sign. Existence follows from the class number and units of \(k\). In the normalization of Castella–Hsieh, *Heegner cycles and \(p\)-adic \(L\)-functions*, Definitions 3.4, 3.7, formulas (3.4), (3.8) and Proposition 3.8, put \(f=f_{137}\). Write \(a\) for the canonical ordinary CM point with the split \(\mathfrak N\)-level and the chosen Igusa structure, \(t\) for its multiplicative Serre–Tate parameter, and \(\mu\) for the measure with Amice series \(\widehat f^\flat_a(t)=\widehat f^\flat(t^{1/\sqrt{-7}})\) in this normalization. Its Fourier expansion at the Tate cusp retains all terms of \(f\) prime to \(p\). The measure is supported on \(\mathbf Z_p^\times\). The Picard sum of Definition 3.7 has exactly one term \(a=1\).

For a character \(\xi\) of the actual pro-\(p\) anticyclotomic tower, the physical twist \(\xi\) is reached in their measure at \(\rho=\widehat\psi^{-1}\xi\). On \(\mathbf Z_p^\times\) the complex local factor \(\psi_{\mathfrak p}\) is 1 while its \(p\)-adic avatar on \({\rm rec}_{\mathfrak p}x\) is \(x\). Consequently the physical measure in this normalization, up to a unit of the completed rational algebra at \(J\), is
$$
 \xi\ \longmapsto\
     \int_{\mathbf Z_p^\times} x^{-1}\xi({\rm rec}_{\mathfrak p}x)\,d\mu(x).
$$
The equality of its square with the original BDP normalization up to such a unit can also be checked in Proposition 3.8 by replacing the product \(\psi\phi\) by the physical character. The remaining factor \(\phi(\mathfrak N^{-1})\) is a fixed group-like unit times a nonzero constant; the common CM periods are those of the same elliptic curve at \(a\). One may equally use this chosen normalization as the definition of the square root. The reciprocity image of \(1+p\) generates the anticyclotomic group here by the split ring-class exact sequence and class number one; changing to its inverse preserves the three simultaneous zeros. Thus if the usual \(p\)-primary Sha is infinite,
$$
 \int_{\mathbf Z_p^\times}x^{-1}
 \binom{\log_p\langle x\rangle/\log_p(1+p)}{j}\,d\mu(x)=0,
 \qquad 0\le j\le 2. \tag{B}
$$
All \(p-1\) Teichmüller directions occur in this integral with the indicated \(x^{-1}\). The first equality is compatible with the vanishing of the logarithm of the ground-level Heegner point. The nonvanishing of the whole anticyclotomic function at other characters gives no upper bound on its order at \(J\). Showing a nonzero coefficient in (B) for infinitely many of the stated primes remains open here.

Primary sources: https://web.math.ucsb.edu/~castella/Perrin-Riou-print.pdf ; https://doi.org/10.1112/S0010437X04000569 ; https://web.math.ucsb.edu/~castella/APAW-print.pdf ; https://arxiv.org/pdf/1505.08165 .


## Root check of inclusion directions and physical normalizations

The root read Castella–Wan Theorem 6.8 and its proof (6.12)–(6.15). If \(I\) is the characteristic ideal of the quotient by the original signed Heegner class, \(C\) the localization cokernel ideal and \(M\) the signed torsion ideal, then
\[
 (\mathscr B_p)=IC,\qquad
 \operatorname{char}X^{\rm rel,str}=MC^2 .
\]
The genuine Kolyvagin-system bound is \(M\supset I^2\). Thus the conclusion used above is \(\operatorname{char}X^{\rm rel,str}\supset(\mathscr B_p^2)\), and the order of the square root is bounded **below**. This does not presume finiteness of the bottom usual Sha.

The root also read Howard's original [H.0–H.5 and Theorem 1.6.1](https://arxiv.org/pdf/1202.6340). Here the residual Cartan normalizer is absolutely irreducible and the actual central scalar \((-I,1)\) supplies the needed vanishing of \(H^1\) in H.2. Surjectivity onto \(GL_2\) is neither claimed nor used. Propagation and signed self-duality are the local conditions of the actual Castella–Wan classes, before height-one specialization.

In Castella–Hsu–Kundu–Lee–Liu Theorem 1.5(ii), the two ranks are those of the usual compact Selmer group, including possible Sha directions. A fixed rational nontorsion point verifies both local positive-image hypotheses. Their stronger Theorem 1.6 is not invoked.

The \(x^{-1}\) in (B) is the local avatar of the central character translation in the original Castella–Hsieh measure. All tame directions are retained. The fixed unit change \(t\mapsto t^{1/\sqrt{-7}}\), the original Néron/CM period and the prime-to-\(p\) Artin factor must be transported together; their effect on the three simultaneous zeros is invertible. The nonzero values at other characters do not settle those three zeros.
