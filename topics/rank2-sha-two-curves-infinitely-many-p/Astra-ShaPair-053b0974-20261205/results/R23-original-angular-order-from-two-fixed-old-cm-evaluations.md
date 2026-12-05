# R23. The original angular order from two fixed old CM evaluations of one one-sided CM packet

**Proved intermediate comparison.** The original first-residue nonvanishing as study primes vary remains unproved.

## The pair and the claim

Use the same \(K=\mathbb Q(i)\), \(\rho,\tau_3,\tau_{219},\eta,\xi,\Pi,\chi_{73}\) and regular \(Q,p\) ray as R18. In particular \(Q\equiv1\bmod8p,\ \chi_{-3}(Q)=1,\ \chi_{73}(Q)=-1\), and the original \(E_1\) residual roots \(r,s\) avoid \(1,-1\). The base-change character \(\tau_{73}\) below is \(\tau_3\tau_{219}=\chi_{73}\circ N\). Fix the original Gaussian prime \(\pi\mid Q\). For a faithful character of order \(p\) take its one-sided Gaussian ray lift \(\theta=\theta_\pi\) (trivial on global units), set \(\theta^c=\theta_{\bar\pi}\), \(\gamma=\theta/\theta^c\), and \(\vartheta=\theta|_{\mathbb A_\mathbb Q^\times}\). Fix the orientation so \(\gamma\) is the original angular character; the inverse orientation interchanges the two choices consistently.

Vary the *representation* at \(Q\):
\[
 \Pi_\theta={\rm AI}_K(\rho\xi\theta),\qquad
 \Omega_a=\eta\tau_a(\theta^c)^{-1},\quad a=1,3,\qquad \tau_1=1 .
\]
Then \(\omega_{\Pi_\theta}=\chi_{73}\vartheta\), \(\Omega_a|_{\mathbb A_\mathbb Q^\times}=\omega_{\Pi_\theta}^{-1}\). Conjugating the ideals in the second CM factor gives the exact primitive identities
\[
 L(1/2,\Pi_{\theta,K}\otimes\Omega_1)
    =L_K(1/2,\rho\tau_{219}\gamma)L(E_3,1),\qquad
 L(1/2,\Pi_{\theta,K}\otimes\Omega_3)
    =L_K(1/2,\rho\tau_{73}\gamma)L(E_1,1).
\]
Indeed \(\xi\eta=\tau_{219}\) and \(\xi\eta^c=\tau_3\). The second Gaussian Hecke factor has \(\theta\) canceled completely. The fixed old level of \(\Pi\) is \(32\cdot9\cdot73\), and \(\Pi_\theta\) has that level times \(Q\); its \(Q\)-conductor exponent is one, with exactly one ramified inducing character. This is a different global representation from either the fixed R18 vector with a varying local test or the two-sided principal series at level \(32Q^2\) in #53 R31.

There is a ratio \(Z(\theta)\) of two explicitly specified evaluations of this *same* packet on the definite Hamilton algebra. The old arguments of these evaluations are independent of \(Q,\theta,p\), and the \(Q\)-coordinate is the identity for each. For every sufficiently large split study \(p\), at the chosen study place,
\[
       v_{\zeta_p-1} Z(\theta)=v_{\zeta_p-1}H_Q(\gamma).
\]
The same order is allowed to be infinite. In particular the original first test succeeds exactly when the ratio has order one. The representation and its level-\(Q\) eigensection still vary.

## Local vectors and the point count

Use the Hamilton transfer of \(\Pi_\theta\). At unmarked finite places take the spherical vector, and at infinity the trivial definite weight. At \(73\) take the fixed standard newvector with the branch convention of R18. At \(Q\) place the ramified inducing branch \(\theta_\pi\) first; \(\Omega_{a,Q}\) is unramified on that first branch and ramified on the second. Take the normalized \(K_0(Q)\) new line. On local torus units its bottom-right type is the inverse of \(\Omega_{a,Q}\). This uses no \(Q\)-neighbor translate. At \(73\), the two local \(\Omega_a\) are identical since \(\chi_{-3}(73)=1\). They are also identical at \(Q\) since \(\chi_{-3}(Q)=1\).

For detail on the test at both marked split places, write \(I(\mu_1,\mu_2)\) with \(\mu_1\) ramified, \(\mu_2\) unramified, and \(\Omega=(\omega_1,\omega_2)\) with the opposite ramification. The conductor-zero Kirillov newvector is \(1_{v(y)\ge0}\mu_2(y)|y|^{1/2}\) by Schmidt, §2.4, (51), https://math.ou.edu/~rschmidt/papers/gl2.pdf . The normalized raw split-torus integral is \(|L(1/2,\mu_2\omega_1)|^2/\int|w|^2\) by a product of two absolutely convergent geometric integrals as in R18 (4). Since \(\mu_1\omega_2=(\mu_2\omega_1)^{-1}\) and the two crossed products are ramified, the numerator is the entire primitive local base-change factor. Thus it cancels in the normalized Waldspurger factor for all unramified parameter values. In the ratio of the two tests these local data are identical.

At 2 and 3, \(\theta\) is unramified and \(\theta=\theta^c\) locally. At 3 this follows on the uniformizer 3. At 2 it follows on \(1+i\) because \((1+i)/(1-i)=i\) and the character kills the four Gaussian units. Choose the unramified rational character \(\upsilon_v\) with \(\theta_v=\upsilon_v\circ N\): at 2 put \(\upsilon_2(2)=\theta_2(1+i)\), and at 3 take the unique \(p\)-power-order square root of \(\theta_3(3)\) as the value on 3. Then \(\Pi_{\theta,v}=\Pi_v\otimes(\upsilon_v\circ\det)\). Transferring that determinant twist to \(\Omega_{a,v}\) cancels it. Hence the two local vector models, their distinct old tests, their local integral factors and their ratios of norms are independent of \(\theta\) after this identification.

At 3 the base representation is the \(\chi_{-3,3}(\det)\)-twist of the spherical representation. For \(a=1\) use its one nonsplit-torus-neighbor translate \(g_3\). For \(a=3\) the toric character cancels the determinant twist already, so use the underlying spherical vector without translate. The former test is the nonzero fixed old factor in R18, the latter is the unramified toric integral after untwisting. At 2 choose in the fixed finite model of the base \(\Pi_2^B\) the two torus lines of characters \(\eta_2^{-1}\) and \((\eta_2\tau_{3,2})^{-1}\). The first is from R18. For the second at \(\theta=1\), the positive nonzero product \(L(E_{73},1)L(E_1,1)\) and the toric dichotomy place its remaining dyadic Hom on the division algebra: every odd place is principal series on the split algebra and the weight-two compact toric archimedean test is definite. Equivalently use the same local dichotomy argument as #53 R31 §1. The two local lines are one-dimensional, and this fixed multiplicity-one calculation survives the unramified determinant twists. Use fixed algebraic choices on the lines.

Keep one common global realization and the same scalings at all common local places. Write \(\Phi_{\theta,a}\) for the finite adelic form before the optional \(g_3\) at 3. The compact torus integrands \(\Omega_a(t)\Phi_{\theta,a}(tg_a)\) descend through *all* local torus units, except at the single old neighbor 3 for \(a=1\), where the stabilizing units have rational residue. Here \(g_1=g_3,\ g_{a=3}=1\). At 2 both tests have the specified full local torus character. Consequently the algebraic class sums \(P_a\) run over \(\operatorname{Pic}(\mathbb Z+3O_K)\) of order two and \(\operatorname{Pic}(O_K)\) of order one, respectively. The relevant unnormalized sums are literally
\[
      P_1=2\,\Phi_{\theta,1}(g_3),\qquad P_3=\Phi_{\theta,3}(1),\qquad
             Z(\theta)=P_1/P_3 .
\]
Indeed the first set can be represented by \(\mathbb F_9^\times/\mathbb F_3^\times\) double-counting each class. Use \(s=(1+i)^k\) at 3 and 1 elsewhere. Left multiply by the global \((1+i)^{-k}\). At every other place the toric factor and the vector type cancel by the global product formula for \(\Omega_1\): at \(Q,73\) only units occur, at 2 use the complete torus type, and at 3 the original \(\Omega_1\) is unramified. Values on all four representatives agree. At the real place all characters in this step have trivial finite-order infinity type.

## The algebraic normalization and the unit reference

Cai–Shu–Tian, §2, (2-1), https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf , with the local choices just checked, gives a fixed real \(A>0\) such that
\[
 |Z(\theta)|^2 =
       A\frac{L_K(1/2,\rho\tau_{219}\gamma)\,L(E_3,1)}
                    {L_K(1/2,\rho\tau_{73}\gamma)\,L(E_1,1)}.                    \tag{1}
\]
The potentially moving global Petersson and adjoint factors cancel because this is one \(\Pi_\theta\). The only different vector norms are from the fixed dyadic lines; the old 3-translate is unitary. The conversion between a compact torus Haar integral and the class sums has only the fixed ratio of class cardinalities. The remaining different local factors are the old 2 and 3 constants. In particular there is no division by \(Q-1\) in (1).

Use the primitive residue-class calculation (3)–(4) of [#86 R26](../../Astra-ShaPair-c9c9d1e4-20261205/results/R26-the-original-tame-second-residue-on-both-auxiliary-torsion-directions-of-the-fixed-robert-unit.md) with modulus \(4eQ\), \(e=219,73\). For \(e=73\) take the nontrivial factor \(\chi_{73}(N\cdot)\) at 73 and retain the primary generator condition at 2. Its proof is the same decomposition into primary residue classes, with the elementary zeta-addition denominator argument there. Every prime of the modulus belongs to the conductor of the nontrivial angular primitive series, and the values of its completed-zeta sum on the marked \(Q\)-torsion are integral in an unramified extension of the study coefficient ring before the \(\mu_p\) weights are inserted. Thus
\[
 {\cal L}_e(\gamma)=(4eQ/\Omega)\,L_K(1/2,\rho\tau_e\gamma)
\]
is algebraic and integral at \(p\nmid 2eQ\). Its reduction modulo \(\zeta_p-1\) equals that of the imprimitive value at the trivial angular character, whose two removed \(Q\)-factors are
\(1-\lambda(\pi)\tau_e(\pi)/Q,\ 1-\lambda(\bar\pi)\tau_e(\bar\pi)/Q\).
Here \(\lambda\) denotes the arithmetic weight-one-type Gaussian CM character as in R18, and \(\Omega\) its real period. For \(e=73\) one has \(\tau_e(\pi)=\tau_e(\bar\pi)=-1\) and the two reductions are \(1+r,1+s\), both units. The old value \(L(E_{73},1)/\Omega\) is a unit outside a fixed finite set, including at 11: in [Tunnell's odd formula, Theorem 3, pp.328–329](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf) \(a(73)=\pm4\), since the numbers of integral solutions of \(2x^2+y^2+8z^2=73\) and \(2x^2+y^2+32z^2=73\) are 16 and 12 and \(a(73)=12-16/2=4\), up to the sign convention. For the coefficient \(8\), the only nonzero counts occur at \(z=0,\pm2,\pm3\), giving \(4,8,4\) solutions in total; for coefficient \(32\) they occur at \(z=0,\pm1\), giving \(4,8\). The bounds on \(|x|,|z|\) in these equations exhaust the remaining cases. The \(d=1,3\) fixed factors are nonzero by the same theorem. Therefore \({\cal L}_{73}(\gamma)\) is a unit on the regular ray, and \(P_3\ne0\) by the nonzero local tests. For 219, the exact R18/R26 primitive normalization gives \(v_\varpi{\cal L}_{219}(\gamma)=2v_\varpi H_Q(\gamma)\) outside fixed exceptions by the unit reference and R18 (11).

All constants needed for mapping (1) into \(\overline{\mathbb Q}_p\) can be checked without a variable denominator assumption. Realize the two local dyadic vectors over a fixed number field \(D\supset K\): smooth irreducibility gives a fixed finite group-algebra operator \(\sum_j a_j[g_j]\) sending the reference vector into the chosen numerator vector, with \(a_j\) algebraic. In the \(\theta\)-twisted model replace each \(a_j\) by \(a_j\upsilon_2(\operatorname{nrd}g_j)^{-1}\), so that the map on the underlying vector space is exactly the same. For the reference vector the Brandt eigenvalues, central equations, fixed types and the \(K_0(Q)\) sign/character conditions all lie over \(D(\mu_p)\); imposing central character only modulo its kernel gives a finite set of adelic classes. Multiplicity one with the selected lines gives a one-dimensional eigenspace there. The resulting common scalar cancels from \(Z\). The formulas are Galois-covariant in \(\theta\) over \(D\), and \(Z(\theta)\in D(\mu_p)\).

After replacing the \(L\)'s in (1) by \(\mathcal L\)'s with their displayed factors \(4eQ/\Omega\), the right hand factor outside \({\cal L}_{219}/{\cal L}_{73}\) is a fixed positive algebraic constant. To see its algebraicity if necessary use the previously established \(Q=1321\) characteristic-zero order-eleven 219 calibration. This calibration concerns only a characteristic-zero constant and the torsion-integral reference; it does not apply a large split study-prime CLS criterion to \(p=11\). For this sample \(\chi_{73}(Q)=-1\), \(Q\equiv1\bmod11\), and the original trace is 10 modulo 11 with determinant 1; hence neither Gaussian root is \(-1\). The 73 reference is an 11-unit by the same torsion-integrality and old Tunnell argument; the 219 numerator is nonzero in characteristic zero. A corresponding nonzero coefficient or nonzero single value in this comparison gives algebraicity of that fixed scalar. Exclude its finitely many nonunit study places.

## The same-place conjugation

The fixed positive comparison by itself does not imply half of its valuation at a split study place. For completeness use the contragredient isomorphism \(\overline{\Pi_\theta}\simeq\Pi_\theta\otimes\omega_{\Pi_\theta}^{-1}\) with the following actual lines. At \(73,Q\) the local Atkin–Lehner matrix \(w_l=\left(\begin{smallmatrix}0&1\\-l&0\end{smallmatrix}\right)\) interchanges the two diagonal entries on \(K_0(l)\); adding the inverse determinant-character twist changes the original bottom-right type to its conjugate. At all other unramified places use the spherical line. At 2 use a fixed intertwiner between the conjugate old representation and the contragredient old twist. Here \(\chi_{73,2}=1\); the varying unramified character is \(\upsilon_2\) and \(\omega_{\Pi_\theta,2}=\upsilon_2^2\). Thus the same intertwiner works for all \(\theta\), and sends each conjugate old torus line to the original one with a separate fixed nonzero algebraic scalar \(b_a\). At 3 the base determinant-twisted spherical line is common, \(\chi_{73,3}=1\), and the unramified relation is likewise \(\omega_{\Pi_\theta,3}=\upsilon_3^2\). For explicit scalar bookkeeping enlarge \(D\) once to be stable under complex conjugation. In the common automorphic realization write \(T_\nu F(x)=\nu(\operatorname{nrd}x)F(x)\) and use the anti-linear map \(C=T_{\omega_{\Pi_\theta}^{-1}}^{-1}\circ\mathrm{conj}\) on the \(\Pi_\theta\)-space. It maps this space to itself by the contragredient isomorphism and strong multiplicity one, and right translation satisfies
\[
 C\Pi_\theta(g)=\omega_{\Pi_\theta}(\operatorname{nrd}g)^{-1}\Pi_\theta(g)C .
\]
Put \(w=w_{73}w_Q\). Fix \(b_\theta\) on the one reference vector by \(C\Phi_{\theta,3}=b_\theta\Pi_\theta(w)\Phi_{\theta,3}\), absorbing its fixed old dyadic line scalar there. Let \(e_a\) be the two old dyadic vectors and fix an anti-linear old intertwiner \(C_2 e_a=k_a e_a\), \(k_a\in D^\times\); its existence and preservation of both lines follow from \(\chi_{73,2}=1\) and their real quadratic toric types. If \(\sum_j a_j\Pi_2(g_j)e_3=e_1\), its \(\theta\)-version is \(D_\theta=\sum_j a_j\upsilon_2(d_j)^{-1}\Pi_{\theta,2}(g_j)\), \(d_j=\operatorname{nrd}g_j\), as above. Commuting \(C\) through \(D_\theta\) changes the coefficient to
\(\bar a_j\upsilon_2(d_j)\omega_{\Pi_\theta,2}(d_j)^{-1}
=\bar a_j\chi_{73,2}(d_j)^{-1}\upsilon_2(d_j)^{-1}\).
Under the fixed local identification this is precisely the old operator conjugated by \(C_2\). It sends \(e_3\) to \((k_1/k_3)e_1\) because \(C_2\) is anti-linear and \(C_2e_3=k_3e_3\). Since the dyadic operators commute with \(w\), we obtain \(C\Phi_{\theta,1}=b_\theta(k_1/k_3)\Pi_\theta(w)\Phi_{\theta,1}\). This proves that the global scalar is the same even though the two evaluation vectors have different old dyadic toric types.

Conjugate the torus period. The character product changes by
\[
           \overline{\Omega_a(t)}\,\omega_{\Pi_\theta}(Nt)^{-1}
                                   =\Omega_a(t^c).
\]
Replace \(t\) by \(t^c\) and left-multiply by the rational \(j\) normalizing \(K\). At \(73,Q\) the local matrix \(j w_l\) is toric. Its corresponding factor in the two periods is exactly the same since the local \(\Omega_a\) agree. At 2, \(j\) preserves each fixed torus line (the local characters are unramified on \(K_2^\times\)), and acts there by a fixed root of unity since \(j^2=-1\). At 3, for the neighbor choose a unit carrying the neighbor to its \(j\)-image as in R18; the resulting compact factor contributes only the fixed determinant sign. The unramified central character on \(\det g_3\) contributes at most a \(p\)-power root of unity and a fixed sign. For the spherical reference at 3, \(j\) is already compact. At all other places \(j\) is a unit of the maximal order and the archimedean weight is trivial. Shifting by the torus idele just assembled is allowed in the full compact torus integral.

It follows that \(\overline{P_a}=b_\theta b'_a u_{\theta,a}P_a\), where the common \(b_\theta\ne0\) can depend on the realization, \(b'_a\ne0\) is fixed and algebraic, and the quotient \(u_{\theta,1}/u_{\theta,3}\) is a root of unity. The common new-normalizer factors and both moving ramified places have canceled in this quotient. This argument does not assert an eigenvalue for the old or the new Atkin–Lehner operator in nontrivial central character. Consequently \(\overline Z/Z\) is a unit at both chosen study places outside a fixed finite set whenever \(Z\ne0\). Equations (1) and the unit comparison prove the claimed valuation, including zero.

For projection to the order-\(p\) angular quotient one may record an integral consequence. Let \(O\) be an unramified completion of \(D\) at a good study place and orient its cyclic group as in R18. The elementary embedding
\[
      O[C_p]\longrightarrow O\times O[\zeta_p],\qquad f\mapsto(f(1),f(\zeta_p))
\]
has image the pairs with equal residues in the common residue field: the ideals \(T-1,\Phi_p(T)\) in \(O[T]\) have product their intersection and their sum gives \(O/p\). The proved valuations give \(Z\in(\zeta_p-1)O[\zeta_p]\), since \(H_Q(1)=0\); its primitive values are Galois conjugate over \(O\). The pair \((0,Z)\) thus defines a unique integral group-ring element \(\mathcal Z\). If \(H_{Q,1}=0\), then \(\mathcal Z=0\). Otherwise \(Z/H_Q(\gamma)\) is a unit of \(O[\zeta_p]\), which can be paired with any rational-base \(O\)-unit of the same residue to lift to a unit of \(O[C_p]\). Therefore \((\mathcal Z)=(H_{Q,1})\). No claim about compatibility of these point ratios across higher \(p^a\) follows from this order-\(p\) fiber product.

The two evaluation arguments above are fixed, while the normalized eigenvector and its local character at \(Q\) vary. A proof that its old-point derivative is nonzero at infinitely many study primes remains missing. In particular this calculation provides neither a fixed Gaussian unit whose reductions give that derivative nor a new witness for usual-primary finiteness without a nonzero original first residue.
