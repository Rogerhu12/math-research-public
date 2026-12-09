# A shifted square-index Kummer theorem and its full Hecke matrix on the CM Jacobian

Retain the two *unreflected* rows of R199, the per-ideal Gaussian lift \(U_\lambda(n)\), the positive rational real-weight lift \(V_\lambda(n)\) of R224, and the two signed CM divisors \(V_\tau\) on \(J_l=\mathrm{Pic}^0(X_l)\) of R227. Thus \(J\) without a subscript denotes only the selected discrete logarithm \(\mathbf F_l^\times\to\mathbf Z/p^e\). The base field \(F_*\) and old level of the curves \(X_l\) are fixed before selecting any primes.

If \(k_1,\dots,k_d\) are distinct positive squares prime to the old bad set, then on square indices \(n=m^2\) with \(m\) squarefree and prime to all \(k_j\) and any further finite set, every nonzero \(\mathbf F_p\)-combination of the \(2d\) valuation columns
\[
             n\longmapsto U_\lambda(k_j n),\qquad \lambda=a,c,        \tag{1}
\]
has infinite rank in \(K^\times/K^{\times p}\) for every sufficiently large study prime \(p\nmid\prod k_j\). In fact the threshold for the two physical old rows is the fixed minor bound from R216 and \(p>3\): the list of shifts may be chosen after \(p\), provided every shift and every nonzero leading coefficient used is a unit where required. The width \(d\) is arbitrary but finite in each application. One can also include nonsquare shifts with strictly smaller size than the largest shift of nonzero weight, provided that largest shift is a square unit at every old place as in the proof. We use this last variant only when the larger, disjointly supported fixed old relations guarantee a square leader in every nonzero combination.

**Separating the complete shells.** Put \(D_0=\mathbf Q(i,\sqrt3)\) and \(T=\mathbf Q(\sqrt3)\); write \(\iota\) for conjugation over \(T\). Given coefficients \(c_{\lambda,j}\), select the largest \(k=k_j\) with \((c_{a,j},c_{c,j})\ne(0,0)\). By the two-row old minor of R216 choose an old quaternion class \(b_0\) simultaneously square in the old determinant classes, a \(D_0\)-unit at the old places, and having \(c_{a,j}F_a^+(b_0)+c_{c,j}F_c^+(b_0)\ne0\bmod p\). The signs here are those of the original weights on a norm \(1\bmod4\) shell.

In R211's fresh oriented rational prime construction prescribe additionally, at \(r^h\parallel k\),
\[
      N_{D_0/T} b \equiv k+\sqrt3\pmod{r^{h+1}\mathcal O_T}.
\]
This is an invertible target at every prime over \(r\), since \(r\nmid6\). The algebra \(D_0/T\) there is split or unramified quadratic; its norm is surjective on local units, also for finite unit quotients. One proof is the residue norm surjection followed by the residue trace surjection on each principal-unit layer. At other primes dividing any smaller shift require \(b\) to be a local unit with trace coordinate prime to that rational prime, for example use a rational unit. At \(p\) take \(b\equiv\sqrt{k}\bmod p\) when \(p\nmid k\). Impose arbitrary fixed prime avoidance and agreement with \(b_0\) at the old modulus as in R211. All conditions are finite, and the oriented ray class construction of R211 gives a large rational prime \(L\) split completely in \(D_0\) with a prime generator \(b\) satisfying them. Multiplication by a fixed power of the unit used to balance the two real norms preserves the **entire** enlarged congruence. Enlarging its fixed exponent only changes the implied constant below. Write
\[
 N_{D_0/T} b=k n+z\sqrt3,\qquad (k n)^2-3z^2=L,\qquad k n\ll_{M,k}\sqrt L .
\]
Then \(n\) is a positive integer coprime to every shift and to the prescribed good levels. At \(r\mid k\) its unit residue follows from the prescribed precision \(r^{h+1}\), while \(z\equiv1\bmod r\). We have \(n\equiv1\bmod p\). Since \(k\) is an odd square and the old trace coordinate \(kn\) is square in all the required old unit classes, so is \(n\), including \(n\equiv1\bmod8\). One can impose \(n\) prime to any additional specified list before the prime selection.

Suppose a term of a lower shell \(k' n\) contributes to the \(L\)-valuation, with second real coordinate \(z'\). Then \(L\mid(k'n)^2-3z'^2\). Comparison with the displayed norm implies \(k z'\equiv\pm k'z\bmod L\). Both sides have absolute value \(O_{M,\{k_j\}}(\sqrt L)\); taking \(L\) sufficiently large makes this an exact equality of integers. Because \((k,z)=1\), it forces \(k\mid k'\), impossible for every smaller positive shift. In the leading full shell all and only \(z'=\pm z\) survive, with their two conjugate relative-ideal lifts and all twelve units accounted for by R211. Consequently its valuation on the ideal-normalized combined product is
\[
  v_{\mathfrak L\cap K}\prod_{\lambda,j'}U_\lambda(k_{j'}n)^{c_{\lambda,j'}}
        =\pm4(c_{a,j}F_a(b_0)+c_{c,j}F_c(b_0))\ne0\bmod p .         \tag{2}
\]
No conclusion about the reductions of individual factors on the moving diagonal has been used.

**Returning the variable index to a true square.** Pick a fixed probe \(\ell=5\bmod12,\ \ell=1\bmod p\) as in R216 sensing (2) and killing any original finite Kummer list, with \((n/\ell)=+1\). The study, old and probe square conditions on \(n\) are the same as in the registered square-subgroup proof. Form the finite probe Hecke functional
\[
              \sum_{\lambda,j} c_{\lambda,j}T_{k_j}\,C_{\lambda,\ell}.
\]
At any index \(n'\) coprime to the \(k_j\) its coefficient is exactly \(J_\ell(\prod_{\lambda,j}U_\lambda(k_j n')^{c_{\lambda,j}})\), by the good Hecke law with the original ideal normalization. If any smaller \(k_j\) is nonsquare, its occurrence only changes the fixed shifted test: the original unprojected compact table can be used at all indices, with the same 3-type, and initial and output indices \(n,n'\) lie in the positive old norm class. Alternatively for every square shift use the positive table of R216. Hecke translation at these good primes does not add any representation at the fixed old place 3. Thus at the nonzero composite coefficient \(n\) the R211 four-conjugation trace identity gives a word in the square subgroup of the finite joint Galois quotient. The R216 adjoint-square integral identity gives a new coefficient at an actual \(m^2\) still nonzero modulo \(p\); its distinct prime factors avoid all the shifts and all previously prescribed primes. If desired use the R224 three translated adjoint traces at each bad word so that \(a_{m^2}(f')\) is a \(p\)-unit as well. Exact characteristic-zero probe lifts and sufficiently deep finite quotients handle all Hecke denominators. The resulting per-ideal product escapes the whole specified Kummer span. As in R216, adding generators of any finite Gaussian localization and then the newly produced values proves the claimed infinite dimension in the valuation quotient, also outside any fixed finite support. The measuring prime \(\ell\) in this paragraph is a proof device for the **global** Gaussian numbers, not the prime \(l\) where their Heegner specialization is subsequently taken.

**A matrix of genuine correspondences that preserves the origin.** Fix a sufficiently large study prime \(p\), the fixed rational projector \(e_0\) of R227, and a positive integer \(t\). Work \(p\)-integrally, clearing the single fixed denominator \(M\) of \(e_0\) (or replacing all its appearances by \(Me_0\) and dividing the resulting formulas by their indicated \(p\)-units). Include the fixed scalar trace space containing every \(Z_l\) as well as the entire original vertex space when imposing old Hecke annihilation. Choose \(t\) disjoint finite sets of good square shifts \(k\) beyond the support of \(e_0\), prime to it and each other across sets and to \(p\). In each set take more indices than the common fixed integral matrix rank of the old Hecke action. Hence there is a nonzero exact integral relation \(A_i\) on its set, primitive over \(\mathbf Z\) after division by the gcd. Each has at least one coefficient nonzero modulo \(p\). Put \(P_i=e_0+A_i\). In all the following input-column constructions clear the denominator by using \(M^2P_i\); scaling by this fixed \(p\)-unit leaves the rank unchanged. Any nonzero linear combination, over both \(\lambda\) and \(i\), of the shifted maps \(U_\lambda[M^2P_i T_n]\) has a largest nonzero shift that is a square from these sets: multiplication by a nonzero coefficient pair cannot annihilate all primitive coefficients of an individual disjoint block, and every support point of \(e_0\) is smaller. Equations (1)–(2) therefore give infinite valuation rank for each such linear combination on the common unshifted square indices.

Next restrict those indices, in their free \(\mathbf F_p\)-span, to the integral kernel of all fixed old actions. This is a finite-codimension restriction as in R224; \({\rm im}(\Psi)\) over the integers is a free abelian group, so the reductions of exact integral relations have finite codimension. Quotient the target valuation space by the span of any finite list, including the fixed Gaussian numbers \(U_\lambda[M^2P_i e_0]\). Infinite rank of every nonzero linear combination survives. Given finitely many maps \(A_1,\ldots,A_r\) with this property, there is a single argument on which their \(r\) values are independent in that quotient. Indeed for each of the finitely many nonzero coefficient lines in \(\mathbf F_p^r\) choose a finite input subspace on which that combination has rank at least \(r\). In the sum of all these finite subspaces, the fraction of arguments in the kernel of any such combination is at most \(p^{-r}\), and the total over the \((p^r-1)/(p-1)\) lines is less than one. Inductively enlarge the target quotient by the previously obtained span. This gives exact integral old relations \(R_1,\ldots,R_t\), on indices prime to all shifts, such that the entire \(2t^2\) valuation matrix of columns \(U_\lambda[M^2P_i R_j]\) is independent modulo \(p\), even modulo the fixed \(U_\lambda[M^2P_i e_0]\). All these inputs are fixed before \(l\) is chosen. Set \(Q_j=e_0+R_j\). Products of good Hecke operators are the true products in the Hecke algebra, including gcd corrections where two fixed \(e_0\) supports meet. The notation \(U_\lambda[H]\), \(V_\lambda[H]\) uses the Hecke expansion of \(H\) in the individual \(T_n\)'s, not a multiplicative extension ignoring such gcd's.

**Complete matrix on the same curve, with the absolute origin identified.** Add \(P_0=Q_0=e_0\). Put
\[
 X_{ij,\lambda}=U_\lambda[M^2P_iQ_j],\qquad
 Y_{ij,\lambda}=V_\lambda[M^2P_iQ_j],\qquad
 z^{00}_{\lambda,l}=[q^1]\,(e_0^2 Z_l).
\]
The rational and Gaussian numbers \(X,Y\) are fixed before the auxiliary prime is selected. Avoid their finitely many supports at \(l\). For every \(i,j\) define a genuine CM point class \(P^\tau_i=M P_i[V_\tau]\) and an integral harmonic cycle \(C_{\lambda,s,j}=M Q_j(1+sW)D_\lambda\). The latter has both boundaries zero because \(Q_j\) acts as \(e_0\) on the fixed vertex space. In particular \(P_i,Q_j\) as correspondences each act by **one** on \(f'\), prior to clearing \(M\). The Hecke action at all these fixed good indices is compatible with specialization and with the character-cycle pairing (its adjoint is the same operator, since the central action is trivial). Therefore for \(\tau=-s\) the actual matrix entry at the single curve \(X_l\) is
\[
 G^{\lambda,s}_{ij}:=
 J\!\left(C_{\lambda,s,j}\big({\rm red}(b_{-s}P^{-s}_i)\big)\right)
 =-4sM^2(d_{\lambda,l}+s z^{00}_{\lambda,l})
   +2s(a_l+2s)\big(JX_{ij,\lambda}+s\kappa_\lambda JY_{ij,\lambda}\big).
 \tag{3}
\]
The opposite Heegner sign has zero reading by the Frobenius sign of R227. To prove (3), transfer \(M P_i\) from the CM point to the harmonic cycle on the special torus, use R227 (7), and apply the two full R224 formulas to \(M^2P_iQ_j\). On the fixed scalar trace space \(P_iQ_j=e_0^2\) since \(A_i,R_j\) vanish on it. On the \(a_n\)-line the scalar is one. No \(l\)-new projector is substituted at the Fourier-coefficient step.

For every fixed sufficiently large \(p\) and every requested \(t\), on a positive-density set of \(l\) on the actual admissible old/CM ray of R227 the \(2t\) points
\[
     M P_i[V_\tau]\quad (1\le i\le t,\ \tau=\pm1)
\]
are independent modulo \(p\) in the torsion-free Mordell–Weil group of \(J_l(F_*)\). The same marked-divisor arithmetic for each of the two original rows detects independence. Here is the prime choice and the role of the full matrix. Form \(t\) column differences with column zero: for a fixed sign (3) gives
\[
   G_{ij}^{\lambda,s}-G_{i0}^{\lambda,s}=
    2s(a_l+2s)\Big(JU_\lambda[M^2P_iR_j]
                     +s\kappa_\lambda JV_\lambda[M^2P_iR_j]\Big).
 \tag{4}
\]
The scalar \(2s(a_l+2s)\) is a unit on the prescribed ray. Choose the pure residual Galois element \(g\) as in R227, including the full fixed 3-type component spectrum, so all component-group and generic-marker conditions hold. In its field, the fresh valuation minor for the \(2t^2\) norm-one elements of (4) persists outside the fixed bad places. It also persists after quotienting by all fixed \(U_\lambda[M^2P_i e_0]\) if these were included in the finite excluded span (the initial construction did so). Subtraction of the two conjugate-prime valuations eliminates the rational radicands. Extend \(g\) first to the rational-radical fields, determining the matrices of \(J V_\lambda[M^2P_iR_j]\); next prescribe the matrices of \(J U_\lambda[M^2P_iR_j]\) freely. A prescribed Kummer automorphism here refers only to its independent coordinates over the already chosen pure and rational-radical base, as in R227; the study primes are not varied in this argument. For a fixed matrix \(Y\) over \(\mathbf F_p\), a uniformly chosen \(t\)-square matrix \(X\) has singular \(X+Y\) with probability \(1-\prod_{k=1}^t(1-p^{-k})<1/(p-1)\), and the same bound holds for \(X-Y\). Thus for each \(\lambda\) separately choose \(X\) making both signs invertible, which covers either \(\kappa_\lambda=\pm1\). The independence of the two norm-one column systems allows both such choices simultaneously. Chebotarev then yields the claimed positive-density set. R227's \(p\)-unit \(b_\pm\), component-group avoidance and absence of any rational residual torsion on the original 3-type apply unchanged to these classes and to every linear combination. Testing (4) in the two opposite signs now proves the claimed \(2t\) independent classes.

On the designated unshifted entry one instead obtains the entirely explicit identity at each of those same \(l\),
\[
  8M^2 d_{\lambda,l}
   = \sum_{s=\pm1}(-s)\,G^{\lambda,s}_{00}
                   + 4 a_l J X_{00,\lambda}+8\kappa_\lambda J Y_{00,\lambda}.
 \tag{5}
\]
Only the last two fixed-radical corrections and the two indicated **particular** characters occur on this right-hand side. This formula uses no additional splitting condition for those four radicals on the prime set just chosen. The two signs cancel \(z^{00}\) and leave (5) for each original label. Formula (3) retains the old digit with unit coefficient in **every** raw cell; the invertible matrix (4), which proves the new Mordell–Weil assertion, explicitly subtracts that same term. Hence even full rank in both sign matrices after column subtraction is compatible with zero in (5). Testing an arbitrary one of the independent CM points or interchanging its moving reduction prime with a fixed Kummer probe would measure a different character. The positive-density and dimension statements here concern arbitrarily large but varying Shimura Jacobians; they do not provide the missing absolute same-prime value of either original Tate–Shafarevich group.

**The signed character which actually reads the digit.** One can keep the two original characters \(C_{\lambda,s}=Me_0(1+sW)D_\lambda\) throughout and keep both signed CM classes together. For a good integral Hecke correspondence \(H\), let \(a(H)\) be its actual \(f'\)-eigenvalue. Form the signed evaluation
\[
 {\cal A}_{\lambda,l}(H)=
   \sum_{s=\pm1}(-s)J\left(
    C_{\lambda,s}\big({\rm red}(b_{-s}M e_0H[V_{-s}])\big)\right).
\]
Thus both \(\lambda\)-coordinates test the **same pair** of Hecke-translated points and the same prime \(l\). With \(X_\lambda(H)=U_\lambda[M^2e_0^2 H]\) and \(Y_\lambda(H)=V_\lambda[M^2e_0^2 H]\), one has for every \(H\)
\[
 {\cal A}_{\lambda,l}(H)=
  8M^2 a(H)d_{\lambda,l}-4a_l J X_\lambda(H)-8\kappa_\lambda JY_\lambda(H).
 \tag{6}
\]
Apply R224 (1) for the actual Hecke expansion of \(M^2e_0^2H\). The two terms from the entire auxiliary trace \(Z_l\) cancel between the two signs, independently of \(H\)'s action on any other old form. The \(f'\)-eigenvalue is \(M^2a(H)\). This proves (6) and includes (5) at \(H=1\).

On a common positive-density subset from the theorem above, the map \(H\mapsto({\cal A}_{a,l}(H),{\cal A}_{c,l}(H))\) on **integral old annihilators** is surjective modulo \(p\), even when tested on two fixed annihilators selected before \(l\). This also proves surjectivity of that same pair of geometric characters on the actual subgroup of pairs of \(F_*\)-rational Heegner points generated by these two Hecke inputs, after multiplication by the indicated \(b_\tau\). Here are the two extra checks. In the Hecke expansion of \(M^2e_0^2\), if the maximal index of \(Me_0\) is \(k_0\) with coefficient \(c_0\), the maximal index is \(k_0^2\) with coefficient \(c_0^2\). It comes from the \(d=1\) term in \(T_{k_0}T_{k_0}\); every other pair and every proper common-divisor term gives a smaller index. Exclude the fixed divisors of \(c_0\). The square leader allows the separation theorem (1) for the two independent maps \(n\mapsto U_\lambda[M^2e_0^2T_n]\), whether or not the original maximal index \(k_0\) itself is a square. To combine them with the rank construction used in (4), choose the disjoint square supports of all \(A_i\) larger than \(k_0^2\), and use at least two \(R_j\)'s (adjoin two additional columns if necessary). After adding the two maps just displayed, every nonzero combination still has a largest square shift with nonzero coefficient pair: it is in an \(A_i\)-block or it is \(k_0^2\). The preceding finite-subspace argument therefore gives all the previously needed columns and the new four \(X_\lambda(R_j)\), \(j=1,2\), independent in the valuation quotient away from the old, study, and prescribed primes. One may include all the fixed \(X_\lambda(1)\) in the finite span divided out beforehand.

The common residual class used in R227 has \(a_l\ne0\bmod p\). Indeed \(l=5\bmod12\) gives \(\theta((\pi_l))^2=-1\); at \(l=1\bmod p\) the two \(E'\)-eigenvalues are \(\theta((\pi_l))z\) and \(-\theta((\pi_l))z^{-1}\), up to interchanging them, where \(z=\pi_l\bmod\mathfrak p\). The original generic condition is \(z\ne\pm1\). This discussion takes place in an unramified coefficient extension if necessary; \(a_l\) itself is rational integral. The residual class still avoids \(a_l=\pm2\) as before. After fixing a lift to the rational \(Y\)-radical field, the independent norm-one \(X\)-radicals have arbitrary simultaneous residues: the two opposite unramified Gaussian valuations eliminate rational columns as in R227. Choose them so that the \(2\)-by-\(2\) matrix with entries
\[
       -4a_l JX_\lambda(R_j)-8\kappa_\lambda JY_\lambda(R_j)
       \qquad(\lambda=a,c,\ j=1,2)
\]
is invertible. If either orientation factor \(\kappa_\lambda\) has not yet been fixed, a uniformly chosen matrix of \(JX\)'s makes any one of the four sign choices singular with probability \(<1/(p-1)\); for \(p>5\) it can avoid all four. This condition can be imposed in addition to (4), using the separately independent columns. The single Kummer character convention can be fixed by specifying a prime of the cyclotomic base over the chosen oriented prime; changing its generator scales all entries together. Chebotarev supplies the asserted prime set. The component-group calculation keeps every reduction inside the genuine special torus and is independent of this last choice.

In particular the possible **raw signed readings** of the points for \(H=1+xR_1+yR_2\), with the two distinguished torus characters unchanged and the old \(f'\)-eigenvalue always one, fill the entire two-dimensional residue space at each such \(l\), once each as \((x,y)\) runs modulo \(p\). Their corrected readings in (6) are all the single vector \(8M^2(d_{a,l},d_{c,l})\). This is the exact distinction between the geometric map on the Hecke span and its value at the identity correspondence. The split or inert study prime \(p\) is fixed throughout; the auxiliary \(l\) is the reduction prime in every row. No transfer in this argument determines the corrected vector at \(H=1\).

The script checks one arithmetic instance of the separation step: \(k=25,\ n=41,\ z=16,\ L=1049857\). Here the specified local norm modulo \(125\) is \(25+16\sqrt3\); the proof permits any unit coefficient of \(\sqrt3\) at the shift primes. Every lower shift \(1\le k'<25\) has no real coordinate contributing to \(L\). At the top shift the exact order lattice gives 48 generators and four signed Gaussian values \(\pm609\pm824i\), twelve times each. This checks the shell and right-unit multiplicities independently of the old congruence table or Chebotarev argument.


## Root review: the shifted columns and the unchanged absolute coordinate

The root read the complete actual package
420edaa0cb01a221bf209520995e9fc142302741
(24,768 bytes), including its full proof and script.
The square-subgroup and old-type arguments of
R211/R216/R224 and the actual Jacobian specialization
of R227 are retained in their registered scopes.

The fresh prime separates the largest active shift
from every lower shift. The prescribed norm modulo
\(r^{v_r(k)+1}\) for each \(r\mid k\) makes \(n\)
a unit and \(z\) prime to \(k\). The bounded real
coordinates then turn the congruence
\(kz'=\pm k'z\pmod L\) into equality over the
integers once \(L\) is large. That equality would
force \(k\mid k'\), which is impossible below the
chosen maximum. All complete unit orbits of the
top shell remain. This is not the assertion that
one summand of an unweighted shell is nonzero.

The resulting nonsquare variable is converted
to an actual square index using the registered
finite-probe square-subgroup argument. The probe
is distinct from the later reduction prime.
The fixed old local type is preserved under the
good Hecke translates, and prescribed finite
supports can be excluded throughout. This proves
infinite global Kummer rank, not a reading on
the study-prime diagonal.

The finite-codimension restriction to exact old
relations loses only a finite-dimensional image.
The union-of-kernels estimate then selects
simultaneously independent valuation columns.
The maximal term of \(e_0^2\) has square index
\(k_0^2\) and coefficient \(c_0^2\); proper gcd
terms are smaller. This check is needed for the
two fixed characters at the end of the proof.
Neither this maximal term nor the other products
are computed by dropping the actual Hecke gcd
terms.

Formula (3) transfers genuine correspondences
through the torus character pairing. Its unknown
\(Z_l\)-term is the fixed \(e_0^2\) trace, and the
old \(f'\)-eigenvalue is one before the explicit
factor \(M\). The column differences (4) remove
the unknown original \(d_{\lambda,l}\) as well
as that trace. The same fixed-field, component
group and torsion arguments from R227 justify
using those differences to test Mordell--Weil
independence on the actual curve.

The signed expression (6) keeps the two specified
original characters. Its auxiliary trace cancels
without replacing the character by a moving one.
Its two rational-radical corrections remain, and
the corrected value on \(1+xR_1+yR_2\) is always
\(8M^2(d_{a,l},d_{c,l})\). Surjectivity of the raw
signed readings on that Hecke span therefore
does not establish that this corrected vector
is nonzero. The positive-density statement varies
the auxiliary reduction prime \(l\) for a fixed
coefficient prime \(p\).

The finite example checks all lower real shells
and all 48 generators in its one arithmetic
instance. It does not check the old congruence
table or the prime-supply theorem. The already
recorded calculation is not rerun.
