# Calibration of the original Hamilton columns outside a thin set of study primes

Let the two rows \(d=A,B\) denote \(137,219\) and put \(a=\chi_{137}\circ N,\ b=\chi_{-219}\circ N,\ \eta=\chi_{-3}\circ N\) on the old Gaussian torus \(H\) of R176. Use the actual good Hecke projection
\[
 Z_{d,s,t}=a_1(P_t X_{d,t,s}),\qquad
 X_{d,t,s}=\sum_{x=X+Yj\in\mathcal O}w_d(xs)(X\bar Y)^t q^{Nx}.
\]
When \(s=\bar c\) the second column here is the original R176 column, including its old zeros. The row at 1 and the determinant studied here are
\[
 A_{d,t}=Z_{d,1,t},\qquad
 D_{t,c}=A_{A,t} Z_{B,\bar c,t}-A_{B,t}Z_{A,\bar c,t}.
\]
The \(Z\)'s are unscaled Gaussian numbers. The unshifted entries \(A_{d,t}\), the specified right Fourier means, and the conjugation-stable average \(D_t^\Sigma\) below are rational; a fixed shifted column or a single fixed \(D_{t,c}\) need not be rational. The original algebraic integer in R176 (6) is the common nonzero multiplier \(Y_t^2\) times this \(D_{t,c}\).

There is a fixed admissible primary residue \(c_*\), \(a(c_*)=b(c_*)=-1\), and a fixed integer \(D>0\) such that
\[
 A_{A,t}A_{B,t} D_{t,c_*}\ne0\qquad(D\mid t,\ t\ \text{sufficiently large}).
 \tag{1}
\]
The integer \(D\) can be chosen with \(v_2(D)=2,\ \gcd(D,3\cdot73\cdot137)=1\). Consequently there is a positive-density set of original study primes with label \(c_*\) on which (1) already holds at \(t=p-1\), and at every \(t=(p-1)p^j,\ j\ge0\), once \(p\) is sufficiently large. There is also a single fixed explicitly weighted sum of all the allowed determinants, independent of the study residue, nonzero on this progression. The proof uses a *fixed auxiliary calibration prime* different in role from the varying study prime whose usual Selmer group is tested.

**The permitted old residues.** Write \(\lambda_{d,s}\) for the rational old autocorrelation of R187, with \(\lambda_{d,1}=1\). In the notation of [R189](https://github.com/Rogerhu12/math-research-public/commit/d6eecbcd454296c7efa96c5585b58625d0cd2033), it equals
\(\langle \tau_d(s)\xi_d,\xi_d\rangle/\|\xi_d\|^2\), where \(\xi_d=W_{d,0}^*1\). Indeed this is the finite-group Schur orthogonality identity for the R187 autocorrelation. It is real, and inversion does not change its value. Every finite right Fourier component of \(\lambda_d\) is \(\|e_\chi\xi_d\|^2/\|\xi_d\|^2\) when \(\chi\) is quadratic. The corresponding right Fourier test on \(Z_{d,s,t}\) inserts \(e_\chi\xi_d\) in the second factor of R189 (4).

Fix any prescribed two signs for \(a,b\), and average over the full corresponding sign coset with *probability* measure. The matrix formed by applying the right tests \(1,\eta\) to the two rows is exactly diagonal. Its entries on the diagonal are the full-group means with the specified right tests. This holds for \(\lambda_{d,s}\) and for \(Z_{d,s,t}\); in the former case both diagonal entries are positive, and in the latter case R189 makes both nonzero for all large \(4\mid t\). To verify the restriction, expand the indicator by \(1,a,b,ab\). At 3, \(\tau_A\) is spherical, while \(\tau_B\) is the finite Steinberg representation restricted to the nonsplit four-element torus, the regular representation minus the trivial line. The character \(\eta\) here is its nontrivial quadratic character. At 73, \(\tau_A\) is spherical, and at 137, \(\tau_B\) is spherical. In row \(A\), contributions with \(b\) in the first test are killed at 3 or 73. The \(a\)-component is zero because \(e_a\xi_A=0\): the \(a\)-toric functional on \(\Pi_0\) has central product \(L(E_{137},1)^2=0\), and the compact torus realizes that very functional by Gaussian class number one. On the \(\eta\)-test, the terms without \(b\) are killed at 3 and those with \(b\) at 73. In row \(B\) every \(a\)-term is killed at 137. For the first test its untwisted term is killed at 3, and \(e_b\xi_B=0\) by \(L(E_{219},1)=0\). For the \(\eta\)-test the \(b\)-term is trivial at 3, so only \(\eta\) survives. This accounts also for old nonunit zeros. The two surviving Fourier coefficients of \(\lambda_d\) are positive by the actual local and global restrictions in R187. Using the full \(H\) probability instead of probability conditional on the signs divides every entry of these restricted averages by four.

In particular, on
\(C=\{c\in H:a(c)=b(c)=-1\}\),
\[
 \mathop{\rm Av}_{c\in C}\lambda_{A,\bar c}>0,\qquad
 \mathop{\rm Av}_{c\in C}\lambda_{B,\bar c}=0.                 \tag{2}
\]
We may select \(c_*\in C\) with \(\lambda_{B,\bar c_*}\ne\lambda_{A,\bar c_*}\). This selection involves only the fixed weight-two finite table, before any calibration or study prime. For a deterministic choice, order the fixed physical residue representatives and select the first difference; the finite autocorrelations in R187 compute this selection over \(\mathbb Q\). As in R176, quotienting by the simultaneous \(i\) does not change the averages: \(\xi_d\) is fixed by the global Hurwitz units. Multiplication by a Gaussian unit selects the primary representative at 2, and conjugating permutes the sign coset and inverts it projectively. Hence the selected label is an actual attainable primary prime residue.

**Replacing only the left vector to calibrate the right.** Use the simultaneous old compact \(\widetilde G\), its representation \(\tau_d\), and \(W_{d,t}\) of R189. The physical word \(xs\) in the source needs its right label in precisely this order. For the following auxiliary computation replace \(v_*^d\) in its matrix coefficient by \(u_d=\xi_d/\|\xi_d\|^2\). The resulting fixed weight is
\[
 w_d^0(x)=|H|\langle\tau_d(x^{-1})u_d,\xi_d\rangle
\]
at old units and zero on all the original old nonunits. It is rational: at units it is \(|H|\) times the autocorrelation of the fixed rational old function with its translate, by Schur orthogonality on \(\widetilde G\) and inversion. The latter group's odd dyadic coset is evaluated using the weight-two left \(\delta=1+i\) invariance. The rational values have only fixed denominators. Both \(\xi_d\) and \(u_d\) are \(\widetilde\Gamma\)-invariant by covariance at weight two. Denote the projected harmonics of \(w_d^0(xs)\) by \(Z^0_{d,s,t}\).

For arbitrary \(s\), with the same two unit vectors \(H_t,D_t\) of R189, put \(R_{d,s,t}=\langle H_t,W_{d,t}\tau_d(s)\xi_d\rangle\). The entire Schur calculation of R189 gives
\[
 Z_{d,s,t}=k_{d,t}\langle W_{d,t}v_*^d,D_t\rangle R_{d,s,t},\qquad
 Z^0_{d,s,t}=k_{d,t}\langle W_{d,t}u_d,D_t\rangle R_{d,s,t},
 \quad k_{d,t}={24|H|\over \dim\tau_d\sqrt{\binom{2t}t}}.       \tag{3}
\]
The translated matrix coefficient has inverse \(s^{-1}x^{-1}\), giving \(\tau_d(s)\xi_d\) on the right. The middle and extreme archimedean lines, the packet projector and both old local models are identical in the two products. This makes the right factor *literally common* on each row. At weight zero \(\|\xi_d\|^2=\dim\tau_d\), since the inclusion of \(\tau_d\) is isometric in the probability norm and the target of \(W_{d,0}\) is one-dimensional. Inserting \(W_{d,0}u_d=1\) gives
\[
                     Z^0_{d,s,0}=24|H|\lambda_{d,s}.             \tag{4}
\]
At all sufficiently large \(4\mid t\), R189 proves \(\langle W_{d,t}v_*^d,D_t\rangle\ne0\) for the *original* left vector. What remains is to test the two right factors at their true marked arguments, a condition not implied just by nonvanishing of their Fourier projections at high weights.

**A common algebraic interpolation for every calibration weight.** We spell out why the auxiliary rows have the same denominator and why their values at the ordinary origin are arithmetic. Take the finite collection consisting of \(w_d^0(xs)\) for both rows and all \(s\in H\), retaining the old nonunit support throughout. These are genuine finite congruence functions on the four coordinates of the Hurwitz order. Their rational projective-central invariance is the same as for the original functions. Their two-degree harmonic theta sums therefore have the same weight, on one common level supported on \(S\) after increasing the old exponents if necessary. Use the undeformed Gaussian newform and its full \(S\)-depletion as in R176. For *any* of these weights, the unfolding against the cusp newform and the ratio with the common full depleted norm give R176 (4). Both the numerator and the test are supported on indices prime to \(S\); the first-coefficient functional on the oldpacket is obtained by pairing against that same depletion. Increasing the level has no effect on the ratio. At \(t=0\) a possible Eisenstein summand of the input causes no convergence difficulty in the integral against the cusp form, exactly as in the weight-two unfolding in R185. Thus \(g_t\), including \(g_0\) and the depletion constant \(C_S\), is unchanged by the finite test replacement.

More explicitly, form the full R176 residue on \(Nz=N x\) with finite function \(w_d^0(xs)\overline{\varepsilon_1(z)}\) and ball denominator \(z-uX-v\bar Y\). The Hamilton isometry to the Hermitian tube, passage to fixed finite discriminant cosets, coherent positive-line theta expansion, and positive Fourier minor in R178/R182 apply linearly to every such fixed finite function. They require no nonzero toric period of the chosen input. If several coherent norm classes occur, keep them all. The line norms are fixed positive rationals \(d'_j\), the list finite, and all the finite Schwartz functions and algebraic scalar coefficients are chosen once for this collection. The real Gaussian \(d'\) in the fourth-order Taylor computation is not changed when a study prime changes. This gives R182 (3) with one common square-lattice dilation \(H_0\) and one common \(\kappa_*=4i k_0^2/H_0^4\):
\[
  g_t Z^0_{d,s,t}=\sum_{j\in I_{d,s}}u_j
       (\kappa_*d_j'^2)^t D^{(t,2t,t)}T_j(0).
 \tag{5}
\]
Here \(u_j\) contains the actual four theta constants, the physical local Schwartz coefficient, the full tube residue normalization and \(g_0/(C_S G(0))\); \(u_j\) is algebraic as in R182. The tensor \(T_j\) is a section of the three fixed rigidified symmetric lines in that computation, and \(D\) denotes Néron differentiation in their reduced frame. The R182 derivation by the associated Laguerre polynomial, and its finite constant term, hold at \(t=0\) too. Thus the *unrestricted* center of (5) is exactly \(g_0\,24|H|\lambda_{d,s}\). In particular the fixed \(g_0\ne0\) has not been replaced by a free period. These arguments only need the existential fixed finite rational line norms and algebraic expansions. They do not require that the calibration input occupy the single coherent norm of the physical left \(m_d\).

Let \(L/K\) be a fixed number field containing all coefficients, all sections in algebraic frames, all their origin values, \(g_0,\kappa_*\), and the finitely many line operators in R182 (6). Outside a fixed finite set all the \(u_j,\kappa_*^{\pm1},(d_j')^{\pm1}\) and these fixed algebraic quantities are integral as applicable. Moreover the reduced germs of the finite sections are uniformly integral at all good ordinary places. Indeed in each of the finitely many fixed line spaces use a normalized fixed section which is a unit at the origin, its integral reduced germ by Bannai–Kobayashi, and the fixed algebraic ratios of the remaining sections to it on one common arithmetic neighborhood. Base change and the ordinary Igusa isomorphism have unit differential \(\Omega_{E,p}\). Tensoring the finite lists therefore gives uniformly bounded integral Amice measures \(d\mu_{T_j}\) for (5), after omitting only a fixed finite set. All tables may be simultaneously enlarged without dependence on \(t\) or \(p\).

Take a sufficiently large admissible split prime with \(\pi\) inducing the study place and \(\alpha=\bar\pi\). On the unit part define
\[
 R_{d,s}^{[p]}(z)=\sum_{j\in I_{d,s}}u_j
       \int_{(\mathbb Z_p^\times)^3}
       \langle \kappa_*d_j'^2 x_1 x_2^2 x_3\rangle^z\,d\mu_{T_j}.
\]
At \(z=0\), (6)–(8) of R182 give an exact characteristic-zero expression
\[
 R_{d,s}^{[p]}(0)=P_{d,s,\mathfrak t}(\bar\pi^{-1}),\qquad
 P_{d,s,\mathfrak t}(U)=\sum_j u_j\,
   {\rm ev}_0\!\left(\bigotimes_{i=1}^3 (1-U M_{\mathfrak t,j,i})T_j\right).
 \tag{6}
\]
The index \(\mathfrak t\) is one of a fixed finite list of simultaneous old theta-group tables. Each \(M\) includes the actual Heisenberg phases in R182 (6). Those tables have finitely many scalars because the true \(Q_\pi\) at each slot is \(\bar\pi^{-1} M\), including a choice in the finite Gaussian unit group. In particular (6) loses no unbounded phase, and its denominator is a unit at \(\pi\), not at the conjugate study place. The coefficients lie in \(L\), independent of \(p\) within the table. The constant term, for *every* table, is
\[
                      P_{d,s,\mathfrak t}(0)=24|H|g_0\lambda_{d,s}.           \tag{7}
\]

For every positive \(p-1\mid t\), put \(h=1+v_p(t)\). Since \([d'_j],[x_i]\) are Teichmüller lifts from \(\mathbb F_p^\times\), all the triples have the same remaining Teichmüller scalar \([\kappa_*]^t\). The \(d'_j\) are rational, including when distinct norms actually occur. On the complement of the three unit factors, a positive exponent is at least \(t\), giving valuation at least \(t\) after the fixed exclusions. Integrality of the measures on the unit set gives \(R^{[p]}_{d,s}(t)\equiv R^{[p]}_{d,s}(0)\pmod{p^h}\), because \(\langle u\rangle^t\equiv1\bmod p^h\) in the unramified coefficient field. Combining this with (5) gives the simultaneous formula
\[
       U_{p,t} Z^0_{d,s,t}
          \equiv P_{d,s,\mathfrak t}(\bar\pi^{-1})\pmod{p^h},
 \qquad U_{p,t}=[\kappa_*]^{-t}\Omega_{E,p}^{4t}g_t\in\mathcal O^\times.
 \tag{8}
\]
Here \(t\ge h\). The unit assertion for \(g_t\) is exactly R179, concerning the denominator alone and hence valid for *every* replacement of the numerator. Its fixed \(g_0\) is a unit outside finitely many primes. No convergence or rationality of \(\Omega_{E,p}^{4t}\) as \(p\) or \(t\) varies is needed. Before reducing, this scalar is common to both calibration rows, their averages, and each of their columns. In particular the valuation in the selected completion \(K_\pi\) of a determinant of two such rows is the valuation obtained using (8) twice.

**Removing denominators at the varying study prime.** Apply (8) to both columns \(1,\bar c_*\), to the two prescribed right Fourier means \(B^0_{d,t}=|H|^{-1}\sum_s\eta_d(s)Z^0_{d,s,t}\), and to the determinant of the two rows. Write
\(w_c=\lambda_{B,\bar c}-\lambda_{A,\bar c}\) and put
\[
 D_t^\Sigma=\mathop{\rm Av}_{c\in C} w_c D_{t,c};
\]
use a superscript \(0\) for its calibration version. These are combinations with fixed rational coefficients; omit the finite primes dividing the old denominators. More precisely, the R176 conjugation identity is \(\overline{Z_{d,s,t}}=Z_{d,\bar s,t}\), and it also holds for the calibration weights by their Hurwitz-unit invariance. The coset \(C\) is stable under conjugation, and \(w_c=w_{\bar c}\) by the real autocorrelation and inversion symmetry. Thus \(D_t^\Sigma\) and its calibration version are rational, although an individual shifted entry or determinant is only asserted to lie in \(K\). Formula (8) also holds for the determinants with common unit \(U_{p,t}^2\) and the determinants of their respective polynomials on the right, and for their averages. In the finite table \(\mathfrak t\), all the relevant polynomials for the first columns and the prescribed right means have degree \(\le3\), and the ones for the determinants have degree \(\le6\). Their constants are, respectively,
\[
  C_0,\qquad C_0\widehat\lambda_d(\eta_d),\qquad
  C_0^2 w_{c_*},\qquad C_0^2\mathop{\rm Av}_{c\in C} w_c^2,\qquad
  C_0=24|H|g_0.
\]
All these constants are nonzero by (2) and R187. No individual entry at \(\bar c_*\) has been assumed to have nonzero constant. The assertions concern the two first entries, the two means and the indicated determinants.

We give both the density bound and the bound at the exceptional primes. Let \(\mathcal P\) be this finite family of polynomials over the fixed \(L\), for *all* the possible finite tables, enlarged to a common Galois field if necessary. The family has a finite denominator. For \(P\in\mathcal P\) of degree \(r\), let \(Q_P(T)\) be the product over all embeddings of \(L\) of the coefficientwise conjugates of \(m T^r P(1/T)\), where \(m>0\) is a fixed integer clearing the coefficients. Thus \(Q_P\in\mathbb Z[T]\) and is nonzero; the variable is held fixed while conjugating coefficients. Take \(Q=\prod_P Q_P\). Outside a fixed finite set, if \(P(1/\bar\pi)\) fails to be a unit at a place above the selected \(\pi\), reducing and using \(\bar\pi=2a_0-\pi\), \(a_0=\Re\pi\in\mathbb Z\), gives
\[
                               p\mid Q(2a_0).                          \tag{9}
\]
The argument works for all embeddings of the fixed coefficients by passage to the full product. The inverse \(\bar\pi^{-1}\) exists at this place.

For \(X/2<p\le X\), one has \(|a_0|\le\sqrt X\) and \(|Q(2a_0)|\ll (1+X)^{\deg Q/2}\). Each nonzero such integer has only \(O_Q(1)\) distinct prime factors above \(X/2\); count by its logarithm. Each of the finitely many integral \(a_0\) for which \(Q(2a_0)=0\) produces only \(O(\sqrt X)\) candidates \(p=a_0^2+b_0^2\) by the possible integer \(b_0\). Summing these estimates first over the \(a_0\), then over dyadic intervals, gives \(O(\sqrt X)\) exceptional rational primes up to \(X\), including both orientations. This is an upper bound on a concrete exceptional set for the calibration, not an estimate for the primes at which the usual primary group is infinite.

For completeness even a possible bad reduction in (9) has bounded cost as a characteristic-zero number. Since \(P(0)\ne0\), \(P(1/\bar\pi)\ne0\) for every sufficiently large split prime in the fixed complex embedding, uniformly in \(\mathcal P\). The absolute norm of the nonzero algebraic integer \(m\bar\pi^rP(1/\bar\pi)\) is \(O(p^{r[L:\mathbb Q]/2})\): in every complex embedding the argument of the polynomial has absolute size \(p^{-1/2}\), and the finite list of coefficients is fixed. Outside the fixed denominators this gives, uniformly at all the study places, \(0\le v_p(P(1/\bar\pi))\le K_0\) for a fixed integer \(K_0\). Here \(v_p(p)=1\), and all otherwise ramified rational primes may be excluded. A congruence (8) of precision \(h>K_0\) therefore preserves this valuation exactly, even at a prime counted by (9).

At every sufficiently large study prime *outside* the \(O(\sqrt X)\) exceptional set, (8) gives, for every positive multiple \(t\) of \(p-1\),
\[
 Z^0_{A,1,t},\ Z^0_{B,1,t},\ B^0_{A,t},\ B^0_{B,t},\
              D^0_{t,c_*},\ (D_t^\Sigma)^0\quad\text{all \(p\)-units}.      \tag{10}
\]
Only the two first columns and the means are entries of the matrix; \(D^0_{t,c_*}\) itself is its unit determinant. At every sufficiently large study prime including the excluded ones, all quantities in (10) are nonzero and have valuations bounded by \(K_0\) whenever \(h>K_0\).

By (3), the first calibration entry being nonzero shows that both its left factor and its unshifted right factor are nonzero. R189 makes the original left factor nonzero at every sufficiently large \(4\mid t\). Thus on each row the same nonzero scalar converts every calibration entry into the original entry, including the entire right Fourier mean. For the determinant this scalar is the product of the two row scalars. We obtain on the complement of (9), at *every* positive \(p-1\mid t\) once \(p\) is large,
\[
 \begin{gathered}
 A_{d,t}\ne0,\qquad D_{t,c_*}D_t^\Sigma\ne0,\\
 v_p(A_{d,t})=v_p(B_{d,t}),\\
 v_\pi(D_{t,c_*})=v_p(D_t^\Sigma)=v_p(A_{A,t})+v_p(A_{B,t}).            \tag{11}
 \end{gathered}
\]
Here \(B_{d,t}\) is R189's specified rational \(\mathscr A_{d,t}(\eta_d)\). The valuation comparison is exact, also when its right side exceeds the R187 truncation depth. At the exceptional study primes the same nonzero assertions hold whenever \(h>K_0\), and the equalities of valuations in (11) have errors bounded in absolute value by \(3K_0\), by subtracting the calibration valuations in (3). Neither (10) nor (11) specifies the order of the original left toric scalar as \(t\to0\) \(p\)-adically.

We finally verify the fixed progression in (1) and the labels. Choose one sufficiently large auxiliary prime \(l\), outside (9), with \(l\equiv5\bmod8,\ l\equiv2\bmod3\), \((l/137)=-1\), and \((l/73)=+1,\ l\not\equiv1\bmod73\). These coprime congruences can be met with \(l\not\equiv1\bmod137\). They give \(a((\pi_l))=b((\pi_l))=-1\) and splitness in \(K\). Dirichlet's theorem supplies positive density, which the \(O(\sqrt X)\) exclusions do not exhaust. Apply (10) and (3) with this single \(l\), and let \(D=l-1\). This proves (1) and the same assertion for \(D_t^\Sigma\); only the high-weight Greenberg threshold remains. To realize \(p-1\) as a multiple of \(D\) and preserve \(c_*\), impose the true primary Gaussian congruence for \(c_*\) at all old places and the residue \(1\) modulo the odd part of \(D\). The latter is coprime to all old places. The CRT and the prime ideal theorem in the resulting fixed Gaussian ray class give positive density of degree-one prime ideals. Their rational norm is \(1\) modulo the odd part of \(D\), and any split norm already gives the required residue \(1\bmod4\). Choosing the embedding associated with the selected prime ideal maintains the original rather than the conjugate label. The passage from prime ideals to rational primes costs at most a factor two. In fact for the same \(c_*\) the within-ray complement of (9) already gives (11) at \(t=p-1\) without imposing this auxiliary progression.

R176 gives the entries a common projective height bound \(2t\log t+O(t)\) over the fixed Gaussian field. The fixed determinant over that field and its rational conjugation-stable average have height at most \(4t\log t+O(t)\). If both original usual primary groups are infinite at a study prime, R187 (1) gives valuation at least \(3h\) on every entry of both rows for \(p-1\mid t\). Thus *each* determinant above, including the fixed averaged determinant, has valuation at least \(6h\) after omitting fixed denominators. Equations (1) and (11) prove that these divisibilities can concern the nonzero rational numerator of \(D_t^\Sigma\), and calculate the selected Gaussian right-column cost at almost all study primes. They do not give an upper bound on the two true left valuations which would force either original second moment to be nonzero.


## Independent review and scope

Root and global read the complete proof and checked the four-character restricted averages, the actual reference vector and the common right factor. Root corrected the fixed shifted column and determinant to lie in the Gaussian field; rationality is used only for the unshifted rows, specified Fourier means and conjugation-stable average, with its proof given above. The reference expansion keeps all coherent line norms, the same denominator and the full ordinary unit truncation. The fixed coefficient-norm polynomial controls a calibration exceptional set of O(sqrt(X)) primes, and the selected local valuation at all remaining large primes has bounded exceptional cost. Neither this count nor the exact right-column comparison is a count or a nonvanishing theorem for the two original left second moments.
