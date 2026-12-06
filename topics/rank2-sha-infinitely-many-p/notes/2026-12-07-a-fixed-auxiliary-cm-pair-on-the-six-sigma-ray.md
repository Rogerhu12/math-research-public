# A fixed auxiliary CM pair with square-free common level on the six-sigma ray

Date: 2026-12-07 (Asia/Taipei).

Let \(K=\mathbf Q(\sqrt{-3})\). Write \(\psi_j\) for the analytic Hecke character of \(E^{(j)}:y^2=x^3+17^j\), and \(\eta=\psi_1/\psi_2=\psi_2/\psi_3\). Thus \(\eta^c=\eta^{-1}\), where \(c\) is complex conjugation, and \(\eta\) has conductor \(17\mathcal O_K\). Keep the weight-two form \(f=f_{289}=\theta(\psi_2)\). We construct a single pair of weight-one forms, fixed before the study prime \(p\), with the following property. On a positive-density subset of the completely split ray in the six-sigma calculation, Hsieh's ordinary triple product on the equal-weight diagonal has vanishing order exactly \(\operatorname{ord}_0G_S\). Its two moving Katz characters are precisely those of \(E_{17}\) and \(E_{4913}\). Its primitive levels have common gcd \(3\).

[R295, especially (4)–(7)](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md) · [R306, characters and signs](../results/R306-jzero-three-sextic-original-local-data-and-full-weight-squares.md) · [R308, the rank-zero central values](../results/R308-jzero-rank-zero-reference-full-pcore-and-central-masses.md) · [the original six-sigma integral](2026-12-07-six-sigma-factors-and-the-original-exceptional-cones.md) · [the original equal-weight labels](2026-12-07-a-standard-equal-weight-cm-triple-and-the-remaining-rank-two-class.md)

## One choice of auxiliary character

Fix a rational prime \(\ell\ge5\) split in \(K\), away from \(2,3,17\). Let \(K^-_{\ell,\infty}/K\) be the anticyclotomic \(\mathbf Z_\ell\)-extension. Its finite characters are ring-class characters of \(\ell\)-power conductor and are trivial on rational idèles. The complex root numbers of \(\psi_1,\psi_3\) are both \(+1\), by R294–R295 and R306–R308. For each of these Hecke characters the central values of its finite-character twists in this tower are nonzero outside a finite set of characters. This is the split-prime, sign-\(+1\) nonvanishing theorem used in Castella's Proposition 6.1.1. Equivalently, Greenberg's nonzero restriction of the auxiliary \(\ell\)-adic Katz measure to this anticyclotomic branch, Weierstrass preparation in one variable, and the interpolation formula give the same finite-exception assertion. The split-prime twists have the same root number. Apply the theorem separately to \(\psi_1\) and \(\psi_3\). Squaring and inversion permute the finite characters of this pro-odd-cyclic group. Hence we may fix a nontrivial character \(\xi\), with \(\phi=\xi^2\), such that simultaneously
\[
                 L(\psi_1\phi,1)\ne0,\qquad
                 L(\psi_3\phi^{-1},1)\ne0.
\]
In particular \(\xi\) and \(\phi\) have the same kernel. This use of the nonvanishing theorem takes place before \(p\) is chosen.

References for the nonvanishing input are R. Greenberg, *On the critical values of Hecke \(L\)-functions for imaginary quadratic fields*, Invent. Math. 79 (1985), and D. Rohrlich, *On \(L\)-functions of elliptic curves and anticyclotomic towers*, Invent. Math. 75 (1984). The one-variable analytic argument, including its finite-zero step, is given in [Bertolini–Darmon–Prasanna, proof of Lemma 3.29](https://msp.org/pjm/2012/260-2/pjm-v260-n2-s.pdf#page=36). See also the application to split ring-class towers in [Castella, Proposition 6.1.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf).

Set
\[
          \lambda_0=\psi_2,\qquad \lambda_1=\xi,\qquad
          \lambda_2=\eta^{-1}\xi^{-1},\qquad
          g=\theta(\lambda_1),\quad h=\theta(\lambda_2).
\]
Their two inductions are cuspidal: \(\lambda_1^{1-c}=\phi\) and \(\lambda_2^{1-c}=\eta^{-2}\phi^{-1}\) are nontrivial. Both weight-one nebentypes are \(\chi_{K/\mathbf Q}\), so their product is trivial. We use analytic Hecke characters in the table, taking their duals throughout for Castella's Galois convention.

| Character in the triple | Analytic label | Diagonal variable |
| --- | --- | --- |
| \(\lambda_0\lambda_1\lambda_2\) | \(\psi_3\) | \(W_1\), inverted |
| \(\lambda_0\lambda_1^c\lambda_2^c\) | \(\psi_1\) | \(W_1\), direct |
| \(\lambda_0\lambda_1\lambda_2^c\) | \(\psi_1\phi\) | \(W_2=0\), inverted |
| \(\lambda_0\lambda_1^c\lambda_2\) | \(\psi_3\phi^{-1}\) | \(W_2=0\), direct |

Each row follows by multiplication, using \(\xi^c=\xi^{-1}\). In particular, changing the pair preserves the two nonconstant functions themselves at the level of their Hecke labels.

## A positive-density common set of study primes

Let \(F/\mathbf Q\) be the normal closure of the six-sigma ray class field of modulus \(68\cdot34\sqrt{-3}\) over \(K\). It is unramified outside \(2,3,17\), contains \(K\), and contains the field cut out by \(\eta\). Let \(H/K\) be the cyclic field cut out by \(\xi\). It is Galois over \(\mathbf Q\), with conjugation acting by inversion. The extension \(H/K\) is unramified away from \(\ell\). Thus \(H\cap F\) is abelian and everywhere unramified over \(K\), and is \(K\) since \(h_K=1\). In \(\operatorname{Gal}(FH/K)\) take the identity on \(F\) and an element on which \(\phi\ne1\) on \(H\). Its rational conjugacy class supplies a positive-density set of rational primes by Chebotarev. Remove \(p\le7\), \(p=13,17,\ell\) and the finitely many excluded denominators. For either prime \(\mathfrak p\mid p\), we then have
\[
                \eta(\mathfrak p)=1,\qquad \phi(\mathfrak p)\ne1.
\]
This last inequality persists modulo \(p\), since the value has \(\ell\)-power order. Both unary forms are consequently residually distinguished at \(p\), by the displayed \(\lambda_i^{1-c}\). The weight-two CM representation is residually absolutely irreducible and \(p\)-distinguished for these good split \(p\): its two inducing residual characters have different inertia restrictions at a prime above \(p\), one cyclotomic and the other unramified, and are exchanged by \(c\). In contrast, the previously used two finite characters both have quotient \(\eta^2\) under \(1-c\), which is trivial on this ray.

## The hypotheses at the tame places

If \(\operatorname{cond}(\xi)=\ell^n\mathcal O_K\), the primitive levels are
\[
  N_f=2^2 3^2 17^2,\qquad N_g=3\ell^{2n},\qquad
  N_h=3\cdot17^2\ell^{2n}.
\]
Here we used the conductor formula for induction and the disjoint conductor supports of \(\eta,\xi\). Their gcd is \(3\). The Hida families are the primitive CM branches associated to these characters. The Hsieh square-free common-level hypothesis therefore applies directly.

For completeness, the finite local signs of the critically twisted triple are as follows, using unitary normalization. At \(2\) and \(17\) the inert rational ideal is principal rational, so its value under the unramified \(\xi\) is \(1\). At \(3\) the ramified prime has square a principal rational ideal and \(\xi\) has odd order, giving the same conclusion. The character \(\eta\) is trivial at \(2\) and is unramified of order at most two at \(3\), by the sextic local computation in R306. Thus at \(2,3\) the local triple is, up to permutation of the unary factors, exactly the one treated by the standard equal-weight calculation. Its shifted principal-series tests are nonzero at both places (Hsieh, Propositions 6.3 and 6.12). The split trilinear functional gives local sign \(+1\).

At \(17\), \(g\) is locally \(1\oplus\chi_{\mathrm{ur}}\) with \(\chi_{\mathrm{ur}}\) the unramified quadratic character. Put \(W=V_f^{\mathrm{unit}}\otimes V_h\) at \(17\). This representation is self-dual and has trivial determinant. On inertia the two inducing characters of \(f\) have exponents \(\pm2\) in the order-six character, and those of \(h\) have exponents \(\pm1\). All four exponents \(\pm2\pm1\) are nonzero modulo six. Thus \(W\) is tame without inertia invariants, with Artin conductor \(4\). The identities for self-dual epsilon factors and unramified quadratic twist give
\[
  \epsilon_{17}(W\oplus W\otimes\chi_{\mathrm{ur}})
   =\epsilon_{17}(W)^2(-1)^4=\det W(-1)=1 .
\]
At \(\ell\) all three local inductions are principal series because \(\ell\) splits. The eight unitary characters in their tensor product pair with their inverses. Every character in these pairs takes the value \(1\) at \(-1\): the weight-two and \(\eta\) factors are unramified, and the ramified factor from \(\xi\) has odd order. The inverse-pair epsilon identity gives sign \(+1\). Away from these places the tame data are unramified. Tame local signs are constant on the ordinary branches as in Castella (2.4). This verifies the sign and level conditions of Hsieh as stated in Castella's Theorem 2.2.1. In particular the new calculation does not use the exception in the proof of Proposition 3.3.1 that dispenses with the square-free hypothesis for principal-series ramification.

## Equality of vanishing orders

Use the centered anticyclotomic coordinate \(W=W_1\) on the equal-weight diagonal. Write \(\mathcal T_p(W)\) for the \(f\)-dominant ordinary triple-product function in the preceding normalization. Castella's Proposition 3.3.1 gives, up to an invertible constant after inverting \(p\),
\[
 \mathcal T_p(W)^2 \doteq
 \mathcal L^-_{p,\psi_3}(W)^\iota\,\mathcal L^-_{p,\psi_1}(W)\,
 \mathcal L^-_{p,\psi_1\phi}(0)\,\mathcal L^-_{p,\psi_3\phi^{-1}}(0).
\]
The superscript \(\iota\) substitutes the inverse group element. The last two values are nonzero by the choice of \(\xi\) and Katz interpolation. The first factor has nonzero constant by R308: \(L(E^{(3)},1)/\Omega_{\infty,3}=3\). The ordinary Euler terms at these central characters are nonzero: at \(p\) the unit-root parameter has complex absolute value \(\sqrt p\), unchanged by a finite-order twist. If a common tame level removes an additional good Euler factor at \(q\), its central value is also nonzero, since the relevant Hecke parameters have absolute value \(\sqrt{N\mathfrak q}\) at a prime ideal \(\mathfrak q\mid q\). Such factors do not change the vanishing order.

The remaining Katz branch is R295 (4). Here is the coordinate identification. Its weight-\(m\) interpolating character is \(\psi_1(\psi_1/\bar\psi_1)^m\), R295 (16)–(17), for \(m\equiv0\bmod (p-1)\). Remove the Teichmüller part of the ratio to obtain the principal anticyclotomic character. On principal local units at \(\mathfrak p\) it is the identity or its inverse according to the reciprocity convention: \(\psi_1\) has local CM weight one there and \(\bar\psi_1\) has weight zero. Thus it gives a nonzero parameter on the one-dimensional anticyclotomic \(\mathbf Z_p\)-quotient. Changing its topological generator or reversing the Artin convention makes a change \(1+T=(1+W)^a\) with \(a\ne0\), locally invertible over a characteristic-zero coefficient field. The dense weights in R295 identify the same Katz branch in these coordinates; its nonzero period unit and the factor \((1+T)^{-a_{34,p}}\) in R295 (4) preserve the order. Taking orders of the square gives
\[
                 \operatorname{ord}_{W=0}\mathcal T_p
                        =\operatorname{ord}_{T=0}G_S.
\]
In particular, a simple zero of this new analytic triple implies finiteness of the entire usual \(\Sha(E_{17}/\mathbf Q)[p^\infty]\) by R295 (6). A nonzero reduction of the generic double-unit integral in the six-sigma note also implies this simple zero by its equation (7). Neither statement requires identifying an old quaternion selector with a test vector for the new triple.

The analytic equality compares vanishing orders at each eligible prime. A nonzero specialization of a global generalized Kato class is a separate arithmetic statement. The new pair generally does not satisfy the quadratic-twist relation of the old adjoint example. In particular no adjoint Stark comparison for the old pair has been transferred to the new class. Neither such a specialization nor nonvanishing of \(\mathcal T_p'(0)\) for infinitely many primes has been established here. The fixed curve has rank two by R294, and the horizontal finiteness problem remains open in this note.

[Castella, §§2.1–3.3 and 6.1–6.3](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf) · [Hsieh, *Hida families and \(p\)-adic triple product \(L\)-functions*](https://arxiv.org/abs/1705.02717)

The *American Journal of Mathematics* lists Castella's *Generalised Kato classes on CM elliptic curves of rank 2* as accepted on February 1, 2026. The author's publication list links the February 13 text containing the factorization in Proposition 3.3.1. [Journal acceptance record](https://www.press.jhu.edu/journals/american-journal-mathematics) · [Author's publication list](https://web.math.ucsb.edu/~castella/)

## The fixed class and the whole usual primary group

Use the same \(\xi\), the same eligible primes, and the level-\(\mathrm{lcm}(N_f,N_g,N_h)\) test vectors supplied by Hsieh. Let \(\kappa_{\xi,p}\) denote the specialization at the centered weight-one pair of the \(E_{17}\) component of the diagonal class. More precisely, use the Hsieh-vector projection of the Bertolini–Seveso–Venerucci class in Castella (5.1), the **second** moving summand in Proposition 4.3.2 on the equal-weight diagonal, and then reduction modulo its centered parameter, as in Definition 6.1.2. We allow the finite coefficient extension containing the values of the characters. At each eligible \(p\) we have
\[
 \kappa_{\xi,p}\ne0
 \quad\Longleftrightarrow\quad
 \dim_{\mathbf Q_p}\mathrm{Sel}(\mathbf Q,V_pE_{17})=2
 \quad\Longleftrightarrow\quad
 \#\Sha(E_{17}/\mathbf Q)[p^\infty]<\infty.                       \tag{*}
\]
The proof recalls the specialization argument because the two ring-class characters here need not have conductors supported at distinct split primes, as in the selection of characters in Castella §6.1.

Put \(\phi_1=\lambda_1^{1-c}=\xi^2\) and \(\phi_2=\lambda_2^{1-c}=\eta^{-2}\xi^{-2}\). Then \(\psi_1\lambda_1^{-c}\lambda_2^{-c}=\psi_2=\lambda_0\), exactly the twist in (6.1) with target character \(\psi_E=\psi_1\). The three auxiliary characters \(\psi_E\phi_1,\psi_E\phi_2,\psi_E\phi_1\phi_2\) are respectively \(\psi_1\xi^2,\psi_3\xi^{-2},\psi_3\). All have nonzero central values by the fixed choice above and R308. Their root numbers are \(+1\), and the target has root number \(+1\) and zero central value by R294–R295. All four are self-dual in the CM normalization of Castella §3.3: the finite twisting characters are anticyclotomic and trivial on rational idèles, and \(\psi_j\bar\psi_j=\mathrm N\). The conductors are prime to \(p\), \(p\) is split and good ordinary, and \(h_K=1\). The Hsieh sign and level conditions, the central-character condition (3.6), and all three residual distinctions in (4.2) were verified above. The two conditions in Theorem 5.2.1 are precisely the three residual distinctions and the four positive signs. This checks the hypotheses on the actual triple used for the diagonal-cycle main conjecture and its reciprocity law.

Here are the reductions in the proof of Castella's Theorem 6.3.1. Its Proposition 6.1.1 supplies the three auxiliary nonzero values and the local distinctions in the family selected there. For the triple here these inputs have just been obtained independently. We specify where each is used.

1. The projection and specialization of the balanced class give an element of the reversed Selmer group for \(T_{\psi_E}\). Since \(L(E_{17},1)=0\), the value of the target Katz branch is zero at the center. The factorization and the reciprocity law of Theorem 5.1.1 give zero dual exponential of the specialized class. As in Lemma 6.1.3, this yields the **usual** Selmer condition for \(\kappa_{\xi,p}\) under the CM induction isomorphism. The square-free common-level and sign checks above permit the Hsieh test vectors used by the reciprocity law.

2. Write \(S\) for the centered diagonal parameter and \(\Lambda=\mathcal O[[S]]\) for the one-variable coefficient ring. In the notation of the proof of Theorem 6.3.1 let \(M\) be the compact reversed Selmer group for \(T_{\psi_E}\otimes\Psi_S^{c-1}\), \(X\) the dual reversed group for \(A_{\psi_E^c}\otimes\Psi_S^{1-c}\), and \(k\in M\) the projected big class. The decompositions of Proposition 4.3.2 and Corollary 4.3.4 give the same two moving and two frozen constituents displayed above. The CM main conjecture of Theorem 4.1.3 applies to each because its sign is \(+1\). On the diagonal, the two nonzero frozen values remove those two constituents after specializing and inverting \(p\). The other moving auxiliary branch has nonzero constant, so it is also a unit at \((S)\). Thus the diagonal comparison in (6.3)–(6.7) applies: Proposition 5.1.2 and the explicit reciprocity law compare the balanced characteristic ideals, and the three known central values dispose of all auxiliary factors at \((S)\). In particular \(M,X\) have rank one over \(\Lambda\), and (6.7), localized at \((S)\) and after any required coefficient extension, gives
   \[
   \operatorname{char}(X_{\rm tors})_{(S)}
             =\operatorname{char}(M/\Lambda k)_{(S)}^{\,2}.
   \]
   These comparisons use no disjointness of the supports of \(\phi_1,\phi_2\) once the signs, residual distinctions, interpolation and three central values are in place.

3. Only support at \((S)\) is needed. Over the discrete valuation ring there, \(M_{(S)}\) is free of rank one: it has rank one as above and no \(S\)-torsion, by the cohomology exact sequence and \(H^0(K,T_{\psi_E})=0\). Therefore \(k\) is nonzero modulo \(S\) in the rationalized specialization of \(M\) exactly when \((M/\Lambda k)_{(S)}=0\). The characteristic-ideal identity makes this equivalent to \((X_{\rm tors})_{(S)}=0\). Since \(X\) has rank one, the latter condition is equivalent to \(X/SX\) having dimension one after extending to the coefficient field. The discrete control map in Proposition 6.2.1, as used in (6.6), identifies that dimension with the rank of the target reversed group \(\mathrm{Sel}_{0,\emptyset}(K,T_{\psi_E})\), using complex conjugation to identify the two CM components. The compact specialization injection takes \(k\bmod S\) to \(\kappa_{\xi,p}\). This gives (6.8) for the fixed triple here. The argument uses only the presence or absence of a height-one divisor; it does not require its multiplicity to equal a dimension of coinvariants.

4. The usual restriction \(\mathrm{Sel}(\mathbf Q,V_pE_{17})\to E_{17}(\mathbf Q_p)^{\wedge}\otimes\mathbf Q_p\) is nonzero. For example, the point \(P=(-2,3)\) has infinite order by R294. It remains nontorsion in \(E_{17}(\mathbf Q_p)\); some nonzero multiple belongs to an open formal subgroup on which the local logarithm is injective. Hence its Kummer class has nonzero rationalized local image. Lemma 6.2.2 consequently makes the rank of the reversed group the dimension of the usual Selmer group minus one. This gives the first equivalence of (*). The second follows from the ordinary Kummer exact sequence, the exact Mordell–Weil rank two, and finite generation of the dual of the usual \(p\)-primary Selmer group.

Thus \(G_S'(0)\ne0\) also implies \(\kappa_{\xi,p}\ne0\) by R295 and (*). Formula (*) gives a pointwise criterion for the clean Hsieh-vector **class**. Neither the converse implication from that class to \(G_S'(0)\ne0\) nor its nonvanishing for infinitely many eligible primes is proved here.

[Castella, Proposition 4.3.2, Theorems 5.1.1 and 5.2.1, and the proof of Theorem 6.3.1](https://arxiv.org/pdf/2204.09608)
