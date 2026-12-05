# R21. The complete Hecke identity for the original split-auxiliary four-square word

**Proved intermediate result.** This calculation starts with the fixed Gaussian vector \(\Phi\) of [R18](R18-fixed-gaussian-definite-form-and-original-first-toric-residue.md), commit 6ed084aa550d550e4d4b085a58504620cf679650, before taking a rational trace. Its full four-square word and normalization are those of [the supplement](R18-supplement-the-same-first-residue-as-a-four-square-product.md), commits 42b4d19b885ebd777d579959e9d1cb456b27f86e and a110e8940998dd94c7f04529bf6fd145ec53d6b9. The eigenvalues below are those of \(\Pi=\mathrm{AI}_K(\rho\xi)\) in weight-two arithmetic normalization. The auxiliary is the same \(Q\equiv1\bmod8\), with the same marking in \(G'=\mathbb F_Q^\times/\mu_4\) as in the four-square supplement. The calculation gives an equality of integral group-ring coefficients, hence also of their first moments. The two rows of the rank-one matrix at \(Q\) must both be accounted for.

## Norm shells and the Hecke sum

For every positive integer \(k\), let \(\mathcal P_k\) be the integral quaternions
\[
 b_0=A+Bj,\quad A=x+iy,\quad B=z+iw,\quad
 N(b_0)=k,\quad x\equiv1\bmod4,\quad y,z,w\in2\mathbb Z.
\]
Quaternion conjugation is written \(b_0^*\), and a bar on \(A,B\) denotes Gaussian conjugation. This primary congruence condition is closed under quaternion multiplication and conjugation. Dividing an integral quaternion of this type by a rational divisor congruent to one modulo four preserves the type if the quotient is integral in the Lipschitz order. For \(b_0\in\mathcal P_k\), \((k,2\cdot3\cdot73)=1\), set
\[
 \Psi(b_0)=\Phi(x(b_0)),\qquad
 x(b_0)_v=(b_0/k)_v(g_3)_v\quad(v=2,3,73),\qquad x(b_0)_v=1\quad\hbox{otherwise}.
\]
These are exactly the old components in the supplement. In particular this is one fixed locally constant function on old unit residue domains. Extend by zero when the norm is not a unit at a marked prime.

Choose \(m\) coprime to \(2\cdot3\cdot73Q\). If \(m\equiv1\bmod4\), the elements of \(\mathcal P_m\) index all sublattices of index \(m\) at the primes dividing \(m\): use the images of \(d^*\) over the local maximal orders for \(d\in\mathcal P_m\). Distinct elements give different tuples of local lattices. Indeed, equal local lattices give \(d_2d_1^{-1}\in\mathcal H_\ell^\times\) at \(\ell\mid m\): from \(d_1^*U=d_2^*U\) follows \(d_2(d_1^*)=m u\) with \(u\) a unit (use \(d_2^*u'=d_1^*\)). At other primes it is already a unit, so it is a global Hurwitz unit. Half-integral units and the seven nonidentity Lipschitz units cannot preserve the primary normalization. Surjectivity also follows directly from the norm-Euclidean argument in the supplement, with no restriction that \(m\) be squarefree. Given the local column lattices \(L_\ell\subset\mathbb Z_\ell^2\) of index \(\ell^e\), let \(J_\ell\) consist of the matrices whose two columns lie in \(L_\ell\). This is a right ideal of the local maximal order of index \(\ell^{2e}\). Its intersection with the global Hurwitz order, imposing the full order at other primes, is a right ideal \(J\) of index \(m^2\). The supplement proves the norm-Euclidean division algorithm; conjugation gives its right-ideal version, so \(J=c\mathcal H\) is principal. The index of \(c\mathcal H\) is \(N(c)^2\), as multiplication by \(c\) on the four-dimensional real quaternion space scales volume by \(N(c)^2\). Hence \(N(c)=m\). The unit normalization of the supplement puts \(d=c^*\) uniquely in \(\mathcal P_m\): a half-integral representative can be made integral by a half-unit, and norm \(1\bmod4\) then has exactly one odd coordinate; the eight Lipschitz units select the prescribed first coordinate and sign. This proves the assertion, including central sublattices at square divisors.

Now for each \(b\in\mathcal P_Q^\circ\),
\[
       \sum_{d\in\mathcal P_m}\Psi(db)=(T_m\Phi)(x(b))=a_m(\Pi)\Psi(b).             \tag{1}
\]
Indeed the integral Brandt operator \(T_m\) sums over exactly the preceding sublattices, with right representatives \(d^*_\ell\) at \(\ell\mid m\) and identity elsewhere. Left multiply its summand by the rational \(d/m\). At those primes it removes \(d^*\); at \(2,3,73\) it turns \(x(b)_v\) into \(x(db)_v\), in that order. At all other finite places the extra components are spherical units; infinity has weight zero on the definite side. This also checks the possible nontrivial central character at the old primes. The all-index-\(m\) operator is the usual arithmetic \(T_m\): for a prime power the local sublattice correspondence satisfies \(T_\ell T_{\ell^e}=T_{\ell^{e+1}}+\ell[\ell]_{\rm cent}T_{\ell^{e-1}}\), including the single central sublattice for \(e+1=2\).

For every \(\beta\in\mathcal P_{mQ}\), its reduction at \(Q\) has rank one. For each nonaxis kernel \(D\) select the unique \(b_D\in\mathcal P_Q^\circ\) with kernel \(D\) from the supplement. There is a bijection
\[
 \{\beta\in\mathcal P_{mQ}:\ker\beta=D\}
 \ \longleftrightarrow\ \mathcal P_m,\qquad
 \beta\longmapsto d=\beta b_D^*/Q,\qquad d\longmapsto d b_D.                         \tag{2}
\]
The numerator in \(d\) vanishes modulo \(Q\) because \(\operatorname{im} b_D^*=\ker b_D=\ker\beta\). At this odd prime the Lipschitz and Hurwitz orders agree; hence its four integer coordinates are divisible by \(Q\). Division by \(Q\equiv1\bmod4\) retains primarity, and \(Nd=m\). Conversely \(d\) is invertible modulo \(Q\) and the product has the indicated kernel. Combining (1), (2) and the supplement gives
\[
 {\cal K}_Q(m):=\sum_{\substack{\beta\in\mathcal P_{mQ}\\\ker\beta\ {\rm nonaxis}}}
       \Psi(\beta)[\operatorname{slope}(\ker\beta)]
          = \tfrac12 a_m(\Pi) H_Q \qquad\left((m,2\cdot3\cdot73Q)=1\right).           \tag{3}
\]
For \(m\equiv3\bmod4\) the left side is empty; the CM coefficient on the right is zero since some Gaussian-inert prime occurs to odd exponent. The factor \(H_Q/2\) is integral by the full-word formula, and is obtained already at \(m=1\).

## The two actual kernel rows

Use the generator \(\pi\mid Q\) whose Gaussian coordinates meet the primary convention. For \(\beta=A+Bj\), if its first row \((A_\pi,B_\pi)\) is nonzero, it supplies a nonaxis kernel precisely when \(\pi\nmid AB\). Its label is \([-B/A\bmod\pi]\). If the first row vanishes, write \(\beta=\pi\delta\), \(\delta=A'+B'j\in\mathcal P_m\). Here division is by a Gaussian integer on the left; the inverse formula uses \(\bar\pi/Q\) and preserves the primary congruences. Its second row at \(Q\) is a nonzero scalar times \((-\bar B'_\pi,\bar A'_\pi)\), since \(\bar\pi\) is a local unit. Its nonaxis label is \([\bar A'/\bar B'\bmod\pi]\), provided \(\pi\nmid\bar A'\bar B'\). There is no further row case.

Introduce formal series with coefficients in \(\mathbb Z[i][G']\), writing \(X\) for the Fourier variable:
\[
 P_{\pi}(X)=\sum_{\substack{\beta=A+Bj\ {\rm primary}\\ \pi\nmid AB}}
  \Psi(\beta)[-B/A\bmod\pi]X^{N\beta},
\quad
 P^{\rm opp}_{\pi}(X)=
 \sum_{\substack{\delta=A'+B'j\ {\rm primary}\\\pi\nmid\bar A'\bar B'}}
  \Psi(\pi\delta)[\bar A'/\bar B'\bmod\pi]X^{N\delta}.
\]
With \(U_Q\sum c_kX^k=\sum c_{Qk}X^k\), (3) says precisely
\[
 [X^m]\big(U_Q P_{\pi}+P^{\rm opp}_{\pi}\big)
     =a_m(\Pi)H_Q/2,\qquad (m,2\cdot3\cdot73Q)=1.                                    \tag{4}
\]
Both left-hand terms use the *same* place \(\pi\). At \(m=1\) the complementary term vanishes since \(\delta=1\) has \(B'=0\). At general \(m\) it is required by the kernel-lattice bijection. No equality between either separate term and the right hand side is used. Equation (4) is on the indicated prime-to-level coefficients; equivalently it identifies the series after deleting all remaining Fourier indices. Evaluating a character or the additive group-log coefficient functional in (4) gives the exact series for \(H_Q(\gamma)\) or for \(m_{1,n}(H_Q)\), respectively. For the first moment one first uses \(\Phi\), and only afterwards takes the rational trace from the supplement; \(\operatorname{Tr}(z\Phi)\) itself has not been assumed to be a complex Hecke eigenvector.

Each term at character \(\gamma\) is a finite linear combination of products of weight-one Gaussian theta series with old dilations. Indeed the old word including the primary support is periodic on \(\mathbb Z[i]^2\). Split into a finite sum of pairs of old residue classes. In a fixed class \(A\bmod M\), extract the fixed Gaussian ideal gcd of \(A\) and \(M\), write \(A=d_A a\), and repeat for \(B=d_B b\). There remains a ray-unit class of \(a,b\) modulo corresponding smaller old moduli. Gaussian units leave norms and \(\gamma\bmod\pi\) unchanged; their orbits can be averaged before the finite multiplicative Fourier expansion. On each orbit class the two unary weight-one series are ray theta series with respective old characters and one-sided twists \(\gamma_\pi^{-1},\gamma_\pi\). There are the old dilations \(X\mapsto X^{Nd_A},X^{Nd_B}\) and the actual scalar \(\gamma_\pi(-d_B/d_A)\). For the opposite term the angular twists are exchanged at \(\bar\pi\), and the old residue function is evaluated at \(\pi\delta\); it is allowed to depend on the class of \(\pi\) modulo the fixed old modulus. When a ray class has an imprimitive local character its prescribed omission of nonunit inputs remains present. All these assertions are compatible with the elementary group-ring proof, which does not divide by any ray character-group order.

## Which fixed Artin component and which Hecke functional

For this paragraph use the complex weight \(\Psi\). In both series one may independently average the \(B\)-unit rotations \(B\mapsto i^kB\) since the angular labels kill \(\mu_4\). This average replaces the old vector at 3 by the genuine torus-unit projection \(\frac14\sum_{s\in\mathbb F_9^\times/\mathbb F_3^\times}\Pi_3(sg_3)v_3\). In fact conjugation by \((1+i)^k\) carries \(A+Bj\) to \(A+i^kBj\); left rational invariance removes that factor, the two torus-line multipliers at \(2,73\) cancel, and at 3 the four remaining translates are exactly the ones displayed. Simultaneous multiplication \((A,B)\mapsto(uA,uB)\) by a global Gaussian unit has no effect on the old value: left rational \(u^{-1}\) removes it and is spherical everywhere else. Hence the averaged word is invariant under the two unit rotations separately. One may drop the choice of primary \(A\)-orientation with the factor \(1/4\), keeping \(NA\) odd and \(B\in2\mathbb Z[i]\). This enlarged support is stable under all old torus units.

For each tuple of old Gaussian units \(t\), right multiplication by \(t\) on \(\beta\) sends \((A,B)\mapsto(At,B\bar t)\) and \(\beta/N\beta\mapsto(\beta/N\beta)t/Nt\). The averaged vector has torus-unit type \(\eta_v^{-1}\) at every marked place (trivial at 3). Thus the averaged old word transforms by
\[
             \Psi_{\rm av}(At,B\bar t)=\eta^c(t)\Psi_{\rm av}(A,B).                    \tag{5}
\]
This uses \(t/Nt=1/\bar t\). The same law applies to the opposite word, since \(t\) multiplies \(\pi\delta\) on the right. The old filters and gcd strata above are stable under this action. Expanding an old unit-stratum word in characters as \(\sum c_{\psi,\phi}\psi(a)\phi(b)\), (5) forces \(\psi\phi^c=\eta^c\) on the full old unit group, and hence for the corresponding primitive finite Hecke characters of \(K\) (class number one). Even when factors are old-depleted, this relation at the unramified primes is the asserted primitive-character statement.

At a one-sided character \(\gamma_\pi\), the tensor of the two weight-one Artin representations consequently has decomposition
\[
 {\rm AI}_K(\psi\gamma_\pi^{-1})\otimes{\rm AI}_K(\phi\gamma_\pi)
 ={\rm AI}_K(\psi\phi)\ \oplus\
    {\rm AI}_K(\eta^c\,\gamma_{\bar\pi}/\gamma_\pi).                                  \tag{6}
\]
The first summand is constant under the auxiliary twist. All dependence in the primitive tensor representation is in the second. The scalar old factors in the actual theta sums remain as stated above. At the identity the second summand is \(W={\rm AI}_K(\eta)\). Tensoring with the original weight-two target gives
\[
                V_\Pi\otimes W\simeq V(E_{219})\oplus V(E_3)
\]
in arithmetic normalization, by \(\xi\eta=\tau_{219}\), \(\xi\eta^c=\tau_3\). This explains why the occurrence of a finite-image \(W\) alone does not identify the completed coefficient (4) with a Stark-unit logarithm.

More explicitly \(W\) has dihedral splitting field \(L=K(\sqrt\lambda,\sqrt{\bar\lambda})\), where \(\lambda=-3\pm8i\) generates the chosen prime over 73 and is \(1\bmod4\). The quadratic extension \(K(\sqrt\lambda)/K\) is unramified above 2 (the polynomial of \((1+\sqrt\lambda)/2\) has unit discriminant there), ramifies at \((\lambda)\), and gives the specified residue symbol by Gaussian quadratic reciprocity or ray group uniqueness. The square classes of \(\lambda,\bar\lambda\) are independent by their distinct prime divisors. Conjugation exchanges them. The rotation subgroup of order four in \({\rm Gal}(L/\mathbb Q)\) has fixed field \(F=\mathbb Q(\sqrt{-73})\): the product of Gaussian conjugation with the sign flip of one radical fixes \(i\sqrt{73}\) and has order four. Thus \(W={\rm AI}_F(\theta)\) with \(\theta\) of order four. Its conductor \(4\cdot73=292=|D_F|\) gives conductor one for \(\theta\) by the conductor-discriminant formula for induction. The reduced primitive positive forms of discriminant \(-292\) are \((1,0,73),(2,2,37),(7,\pm4,11)\), and for \(-1168\) they are \((1,0,292),(4,0,73),(7,\pm6,43),(8,\pm4,37),(11,\pm8,28)\). In each list just the first two are ambiguous. Thus the two class groups are cyclic of orders four and eight. Extension of invertible ideals maps the conductor-two ring class group onto the maximal order class group. There is an order-eight character \(\varphi\) of the former with \(\varphi^2=\theta\) inflated. The fixed weight-one newform \(g={\rm AI}_F(\varphi)\) of level \(1168\) has
\[
                    {\rm Ad}^0(g)\simeq\chi_F\oplus W.
\]
The field \(L\) is the Hilbert class field of \(F\). Dirichlet's logarithmic representation gives \(\mathcal O_L^\times\otimes\mathbb Q\simeq\chi_{73}\oplus W\), since it is the real permutation representation on \({\rm Gal}(L/\mathbb Q)/\langle c\rangle\) minus constants and \(c\) is an archimedean conjugation. At the original \(Q\), which splits in \(K\) and is inert in \(F\), \(W({\rm Frob}_Q)\) has eigenvalues \(1,-1\). This provides an actual unit representation of the right residue degree in which one can formulate a comparison.

This construction of the level-\(1168\) form is not an application of Darmon–Harris–Rotger–Venkatesh's Theorem 1.2: its imaginary quadratic case assumes odd prime discriminant and an unramified inducing character. Here the discriminant is \(-292\) and \(\varphi\) has conductor two. Only their general Theorem 4.9 on the Shimura functional is used in the following separation.

There is also an exact obstruction to the simplest comparison. The coherent Shimura functional on cusp forms of level \(Q\) is killed by \(T_\ell-(\ell+1)\) for \(\ell\nmid Qp\); its higher-Eisenstein lift differs after applying this operator by a scalar multiple of the constant-term functional, which vanishes on cusp forms. See Darmon–Harris–Rotger–Venkatesh, §4.5, Theorem 4.9, https://web.mat.upc.edu/victor.rotger/docs/DHRV.pdf . On the completed target in (4), after prime-to-level Fourier depletion, \(T_7\) acts by \(a_7(\Pi)=0\), since 7 is Gaussian-inert and is outside the fixed old level and \(Q\). Thus for a study prime \(p>7\), **any transfer preserving \(T_7\)** from this target to cusp forms of level \(Q\) pairs to zero with that Shimura class: the pairing is killed by \(7+1=8\). The weight-one product contraction against this Shimura class is a different operation from the trace in (4). Moreover \(F_Q/\mathbb Q_Q\) is unramified quadratic and its tame anticyclotomic residue group has order \(Q+1\), prime to odd \(p\mid Q-1\); the varying term in (6) really is ramified in the split \(K_Q\) direction. Neither the common representation \(W\) nor a Hecke-equivariant pushforward supplies an identity between the two numerical functionals. No horizontal nonvanishing is proved here.
