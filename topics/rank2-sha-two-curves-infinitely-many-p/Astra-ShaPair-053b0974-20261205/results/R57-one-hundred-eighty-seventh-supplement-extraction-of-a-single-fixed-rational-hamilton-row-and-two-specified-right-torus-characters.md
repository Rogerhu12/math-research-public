# Extraction of a single fixed rational Hamilton row and two specified right torus characters

Write \(d=137,219\), \(v=v_d\) for the actual rational test in \(\Pi=\mathrm{JL}(E_1)\), \(m=m_d\) for the *left* Gaussian character of R176, and \(H\) for the complete finite old integral projective torus used there. Enlarge the old principal kernel once, simultaneously for the two vectors. All level choices and finite scalar denominators below are independent of the sufficiently large study \(p\). Use \(\pi,\bar\pi,\alpha=\bar\pi,\beta=\pi,\ell=\log(1+p),c=\pi\bmod M\) and the R176 study conditions. For \(t>0,\ p-1\mid t\), write \(h=1+v_p(t)\) and \(Z_{s,t}=a_1(P_t X_{d,t,s})\). Here \(P_t\) is the actual varying weight-\(2t+2\) old-packet projector. Define
\[
    C(s)=\bar c\bar s,\quad
    \lambda_s=\frac{\sum_{g\in G}v(s^{-1}g)\overline{v(g)}}
                      {\sum_{g\in G}|v(g)|^2},\quad
    \mathscr A_{d,t}(\eta)=|H|^{-1}\sum_{s\in H}\eta(s)Z_{s,t}.
\]
The finite unit group \(G\) is specified below. Rational central factors are discarded in \(H\), so \(C^2=1\). The quantities \(\lambda_s\) are fixed rational numbers, \(|\lambda_s|\le1,\ \lambda_1=1\).

For \(s\in H\) the separate quotient \(Z_{s,t}/(t\ell)^2\) is integral, and the following congruences are on the entire finite old table:
\[
 \frac{Z_{s,t}}{(t\ell)^2}\equiv
 \frac{\alpha\lambda_s-\lambda_{Cs}}{\alpha^2-1}
             \frac{\alpha Z_{1,t}+Z_{\bar c,t}}{(t\ell)^2}
                                        \pmod{p^h}.                     \tag{1}
\]
This is a congruence after the two integral shell differences and the ordinary packet projection. It asserts no same-characteristic-zero multiple between varying-weight projections at \(s\) and at 1. In particular \(A_{d,t}=Z_{1,t}\) is the fixed *rational* sequence of R176, independent of the study residue \(c\), and
\[
 \mathcal M_d=
  -\frac{(\alpha-\beta)(\alpha^2-1)}{24\alpha^2(\alpha-\lambda_{\bar c})}
            \lim_{j\to\infty}
              \frac{A_{d,(p-1)p^j}}{((p-1)p^j\ell)^2}.                 \tag{2}
\]
Here \(\mathcal M_d\) is the actual R176 second moment with its raw Hurwitz multiplicity 24. Its nonvanishing at a study prime implies finiteness of the usual primary group of the original curve at that prime. For every \(s,t\) as above, \(\mathcal M_d=0\) implies \(v_p(Z_{s,t})\ge3h\). For the fixed positive reference characters
\[
 \eta_A=1,\qquad \eta_B=\chi_{-3}\circ N_{K/\mathbb Q},\qquad K=\mathbb Q(i),
\]
the constants \(\widehat\lambda_d(\eta)=|H|^{-1}\sum_s\eta(s)\lambda_s\) are positive rational numbers, and
\[
 \mathcal M_d=
   -\frac{(\alpha-\beta)(\alpha+\eta_d(c))}
                 {24\alpha^2\widehat\lambda_d(\eta_d)}
      \lim_{j\to\infty}
         \frac{\mathscr A_{d,(p-1)p^j}(\eta_d)}{((p-1)p^j\ell)^2}.     \tag{3}
\]
The specified right characters come from the rank-zero curves \(E_1,E_3\); the original left character \(m_d\) occurs throughout the numerator. The unscaled rational sequences \(A_{d,t},\mathscr A_{d,t}(\eta_d)\) and all \(\lambda_s\) depend only on the two fixed Hamilton tests. This removes a moving root and a moving old label from the numerator of R176. The depth-\(h\) congruences in (1), together with R176, give
\[
 \min\{v_p(A_{d,t})-2h,h\}
 =\min\{v_p(\mathscr A_{d,t}(\eta_d))-2h,h\}
 =\min\{v_p(\mathcal M_d),h\}.                                       \tag{4}
\]
As usual \(v_p(0)=+\infty\). There is presently no general nonvanishing conclusion for the limits in (2) or (3).

**The weight-two compression.** At 2 take a sufficiently deep normal principal open subgroup of the maximal order, stable also under conjugation by \(1+i\). At the old odd primes take normal principal kernels in the maximal compacts, and quotient by the rational centers. Let \(G\) be the product of these finite compact unit groups and \(\Gamma\) the image of the global Hurwitz units. Hamilton class number one identifies this definite space with functions on \(\Gamma\backslash G\), using spherical invariance away from the old primes and the trivial weight at infinity. Write \(P\) for the weight-two good Hecke idempotent onto the \(E_1\) packet on this space. It is orthogonal for normalized counting measure and commutes with all right old-unit operations and with right dyadic \(1+i\). For \(s\in H\) form
\[
       v_s(g)=|\Gamma|^{-1}\sum_{\gamma\in\Gamma} v(s^{-1}\gamma g).
\]
This is an honest definite function. The linear map \(v\mapsto v_s\) commutes with right \(G\) and also with right multiplication by \(1+i\) at 2 in the automorphic model. In detail, set \(\delta=1+i\) simultaneously in the rational quaternion group, and let \(q_2\) be the idele equal to \(\delta\) at 2 and 1 at the other places. At a compact representative \(g\), right \(q_2\) acts by replacing its old tuple by \((\delta^{-1}g_\ell(q_2)_\ell)_{\ell\in S}\), which again consists of units up to center. Outside \(S\) the remaining \(\delta^{-1}\) is a unit, and the weight at infinity is trivial. Since \(\delta\Gamma\delta^{-1}=\Gamma\) and \(s\) commutes with \(\delta\) in each old factor, the averaging formula commutes with this action. At 2 the units and \(1+i\) generate the whole projective division group.

The \(G\)-type generated by the odd components of \(v\) is an exterior tensor of trivial and finite Steinberg types, as specified in R176. Each occurs once in the corresponding unramified representation: its level-one-principal invariants are the permutation representation on \(\mathbf P^1(\mathbf F_l)\), equal in characteristic zero to \(1\oplus\mathrm{St}(\mathbf F_l)\). At spherical places only the trivial type is taken. For the dyadic factor take the entire irreducible local representation of the projective division group. Strong multiplicity one for the definite transfer and its one-dimensional spherical lines at the remaining places give multiplicity one for this full type in the image of \(P\). Thus \(P v_s=\lambda_s v\) by Schur, since its assignment on the type is an intertwiner into that one copy. The inner product with \(v\) gives exactly the displayed formula, as \(v\) is left \(\Gamma\)-invariant and \(Pv=v\). This proves \(\lambda_s\in\mathbb Q\) and its bound by Cauchy--Schwarz. The rank-one assertion here concerns weight two only.

**Why the compression can be used for the complete higher-precision shell.** Begin with the R172/R176 divided differences of the three harmonic powers in *each* of the two actual column charts. Insert \(w_d(xs)\) instead of \(w_d(x)\) in the complete norm-\(p^rn\) sum, with \(r=h+1\). Before separating charts a primitive right ideal gives a unique unit slope when its image is a unit line. Its centered digit \(j_r(u)\) and hence its squared digit depend only on the ideal, not on its generator. For an imprimitive generator \(x=p^a y,\ y\) primitive, the squared-digit multiplicity over admissible slope lifts is also constant on generators. For \(a<r\) it is \(p^a j_{r-a}(u_0)^2\bmod p^{r-1}\); for \(a\ge r\) it vanishes modulo the same modulus, by summing all squared digits. This is the explicit lift formula of R172 and the same proof applies because the shifted old weight is independent of the choice of a slope above \(u_0\). Every right ideal has its full set of 24 Hurwitz generators. One can therefore replace its old weight *in this complete sum* by
\[
   \frac1{24}\sum_{\gamma\in\mathcal O_H^\times} w_d(x\gamma s)
             =|H| v_s((x_\ell^{-1})_{\ell\in S}).
\]
On old nonunits both sides are understood to have the same zero support. At units this follows by R176's right \(m_d\)-eigenvector formula \(w_d(x)=|H|v(x^{-1})\). Right \(m_d\)-covariance is preserved by \(v\mapsto v_s\), so the expression is also the actual full \(m_d\)-weighted old torus sum of \(v_s\) at this generator. One must not insert this replacement in just one polynomial chart of a characteristic-zero series.

Write \(\mathcal S_j(v')\) for the actual weight-two finite squared-digit toric functional of R167/R176 at conductor \(p^j\), acting on a spherical-at-\(p\) definite vector \(v'\). For \(n\) prime to all old places the full subideal count now reads, up to the same precision,
\[
    48\,\mathcal S_r(T_n v_s),
\]
with the imprimitive subtraction \(48p\,{\bf1}_{p\mid n}\mathcal S_{r-1}(T_{n/p}v_s)\). Here the first factor is \(24\) generators times the twofold old Gaussian unit action. Thus one obtains R172 (4) with \(S_r f^S\) replaced by the weight-two series whose \(n\)th prime-to-\(S\) coefficient is \(\mathcal S_r(T_nv_s)\), and analogously at the subtracted \(p\)-term. Old-divisible coefficients are set to zero. To see that these are genuine tame weight-two series, decompose \(v_s\) under the fixed commuting good Hecke algebra of the definite space. For a cuspidal eigencomponent the coefficient series is its \(\mathcal S_r\)-value times the normalized primitive form’s full \(S\)-depletion; at all \(n\) outside \(S\) the eigenvalue of \(T_n\) is exactly \(a_n\), including the full \(p\)-power recurrence. Any one-dimensional norm-character component contributes the corresponding weight-two Eisenstein eigenseries with the same depletion, and can equally be removed at the start by a good Hecke polynomial separating it from \(E_1\). In weight two the undepleted level-one \(E_2\) expression is quasimodular; its prime-to-\(S\) depletion includes \(1-(1+l)V_l+lV_{l^2}=(1-V_l)(1-lV_l)\) for some fixed old \(l\), so it is modular too. The finite eigenbasis and all these depletions have fixed denominators. If a common level needs enlarging at the fixed old primes, use it on both sides. The actual \(X_{d,t,s}\) remain the same forms, and their old projection coefficient at an enlarged level is unchanged by the Rankin/Petersson ratio in R176 (4).

It remains essential that the other old column is \(C(s)\). Right division of a generator with zero first column by \(\pi\) produces \(y\) with old weight \(w_d(y\pi s)\); its second column scales by \(\bar\pi\). To read that harmonic middle in the first chart change variables to \(y j\). Since \(j\) is a global Hurwitz unit and \(j z=\bar z j\), the resulting old label is \(\bar\pi\bar s\), not \(\bar\pi s\). On every old stratum the two outside \(b=0,2t\) terms have zero projection to the actual \(f_t\) packet, by the original endpoint factors of R176/R172. Their left old covariance is unchanged since multiplication by \(s\) is on the right. A putative unary Eisenstein component would require right character \(m_d^{\pm1}\); the complete right character average is still zero after inserting \(s\), as \(s\) commutes with the averaging torus in \(w_d(x s s')\). Thus every endpoint removal is prior to any congruence and uses the original central zeros.

The coefficientwise congruence of the divided differences now has precision \(p^h\). Apply the same ordinary projector in the two weights as in R172 (7)–(8)/R176 (2): good Hecke operators commute with the coefficientwise congruence to this precision, including the factors \(l^{2t}\equiv1\bmod p^h\) in their old terms, and \(U_p\) is coefficient extraction in both weights. Products of \(1-(T_l-a_l)^{n!}\) and the corresponding ordinary-root operations retain the integral summand; the fixed other weight-two eigensystems are separated at good primes for all sufficiently large \(p\). The higher-weight summand is the entire CM old packet by the already proved ordinary dimension and absence of a \(p\)-new weight-two root \(=\pm1\). On the weight-two right side this keeps precisely \(P v_s=\lambda_s v\); the subtracted Euler term has the same scalar. The two ordinary old reads \(a_1(e f_1)=\alpha/(\alpha-\beta)\) and \(a_1(e V_p f_1)=1/(\alpha-\beta)\) are unchanged by the replacement. On the high-weight side the two factors \(\bar\pi^{2t}\), \(\alpha_t=\alpha\bar\pi^{2t}\) and the old-refinement denominator \(\alpha_t-\beta_t\) are exactly those of R176. Each multiplies the corresponding middle term equally for all \(s\). Reinstating the omitted nonunits costs at least \(p^t\) before the division by \((t\ell)^2\), with \(t\ge3h\) in the stated range. Therefore the calculation yielding R176 (2), applied at \(s\) and at 1, gives
\[
 \frac{\alpha Z_{s,t}+Z_{Cs,t}}{(t\ell)^2}\in\mathcal O_{K,\pi},\qquad
 \frac{\alpha Z_{s,t}+Z_{Cs,t}}{(t\ell)^2}
 \equiv\lambda_s\,\frac{\alpha Z_{1,t}+Z_{\bar c,t}}{(t\ell)^2}
 \pmod{p^h}.                                                             \tag{5}
\]
No analytic variation of a new, unspecified higher-weight intertwiner enters this comparison. Applying \(\alpha-C\) to the finite vector and using \(C^2=1\) proves (1). Indeed \(\alpha\) and \(\alpha^2-1\) are units at \(\pi\) for sufficiently large \(p\): \(\alpha\equiv 2\operatorname{Re}\pi\pmod{\pi}\), and this nonzero even integer has absolute value \(<p-1\). Also \(\alpha-\lambda_{\bar c}\) is a unit there. With a common fixed denominator \(D\), divisibility would imply \(p\mid D(2\operatorname{Re}\pi-\lambda_{\bar c})\). Its absolute value is \(<p\) for large \(p\), and it is nonzero since \(|\lambda_{\bar c}|\le1\) and \(|2\operatorname{Re}\pi|\ge2\). Inserting R176 (2) and its depth-\(h\) integral comparison gives (2) and the assertion about the single fixed rational sequence in (4).

**Two nonzero finite Fourier weights.** For every quadratic character \(\eta\) of \(H\), multiplying (1) by \(\eta(s)\) and averaging replaces its coefficient \((\alpha\lambda_s-\lambda_{Cs})/(\alpha^2-1)\) by \(\widehat\lambda_d(\eta)/(\alpha+\eta(c))\). Indeed \(\eta(\bar s)=\eta(s)\), since \(s\bar s\) is rational central. On functions on the *full* group \(G\), let \(e_\eta^L\) be the orthogonal projector of the left finite torus \(H\) to \(\eta\). Then
\[
 \widehat\lambda_d(\eta)=
    \frac{\langle e_\eta^L v,v\rangle_{\operatorname{Fun}(G)}}{\|v\|^2}
    =\frac{\|e_\eta^L v\|^2}{\|v\|^2}.
\]
The projection here need not preserve left \(\Gamma\)-invariance; the identity is in the full counting space. Its nonvanishing asks whether some \(g\in G\) has \(\sum_{s\in H}\eta(s)v(sg)\ne0\). These finite sums are exactly the old \(\eta\)-toric periods of the right translates \(R(g)v\), up to fixed nonzero volumes. To check the full similitude classes, use \(h(K)=1\): each torus idele can be made a unit idele by a principal Gaussian factor. Global units contribute the same finite multiplicity, the representation is trivial at infinity and spherical away from the old primes. Local unramified character values at uniformizers are retained by this global identification.

For \(A\) use the trivial character. The full toric functional factors on this fixed packet and is nonzero since its central product is \(L(E_1,1)^2\ne0\), with the Gaussian embedding and quaternion algebra of R176. Known nonzero local tests are the R176 dyadic plus test, and the spherical tests at odd places. For \(B\) use \(\eta=\chi_{-3}\circ N\) globally. Its actual Gaussian period on the same Hamilton transfer has the rank-zero base-change product \(L(E_3,1)^2\ne0\); the \(\chi_{-4}\) self-twist identifies the two rational extensions. At 2 its value on \(1+i\) is \(\chi_{-3}(2)=-1\), precisely the original \(B\) line. At 3 it is the nontrivial Legendre-of-norm unit character on \(\mathbb F_9^\times/\mathbb F_3^\times\), exactly the compact finite Steinberg test of \(B\). The Gaussian torus at 3 is the compact unramified nonsplit torus; its action is regular on the four flags, so this test has nonzero integral. At every remaining odd prime where the character and the base representation are unramified use the spherical local integral. Its value is nonzero; equivalently normalize the unramified toric functional by the spherical value, as in R176. These assertions also give the compatible local branching at all places for the global Waldspurger criterion.

At the one split old place \(l=137\) for \(A\), respectively \(l=73\) for \(B\), the *original* test lies instead in the finite Steinberg type of the unramified representation. We must exhibit a nonzero restriction there. Call \(\mathcal L\) the unramified local toric functional just normalized on the spherical vector \(v_0\). Apply it to the \(l+1\) first neighbors of \(v_0\). A horizontal split-torus neighbor has value \(\eta(\mathfrak l)^{\pm1}\mathcal L(v_0)\), and their total spherical mean is \(a_l(E_1)\mathcal L(v_0)/(l+1)\) in the weight-two normalization. In detail if using the unitary spherical convolution normalization, the Hecke sum of raw unweighted neighbors is \(a_l(E_1)\) on the automorphic old representation, as in the weight-two Brandt operator. If the functional killed the finite Steinberg line's entire type, all values would be this mean; Hasse's bound \( |a_l(E_1)|\le2\sqrt l<l+1\) rules this out. The orbit of the actual nonzero local test under the old compact spans that finite irreducible type. Thus some old unit translate has nonzero toric evaluation. This proves nonzero restriction on each local factor of the original packet in both rows. Factoring the global toric functional (or using its product formula on the resulting pure tensor) proves \(e_{\eta_d}^L v_d\ne0\). A fixed rational rescaling of the original vector cancels from \(\widehat\lambda\). This proves \(\widehat\lambda_d(\eta_d)>0\), and (3)–(4) follow by averaging (1). In particular up to excluding finitely many primes these positive rational constants and both \(\alpha+\eta_d(c)\) are \(p\)-units. Equations (2) and (3) involve the original toric \(m_d\)-moment at \(p\); the rank-zero value was used only to prove positivity on a prescribed right old space.

**The full analytic identities at the origin.** Let \(N_s(z)\) be the integral function of R182/R185, and \(F_1(z)=\alpha N_1(z)+N_{\bar c}(z)\). The \(N_s(0)=0\) individually by R185. For the positive multiples of \(p-1\) entering (1), convert the full moments \(g_tZ_{s,t}\) to the unit Amice moments as in R182: multiply by the common \(\Omega_{E,p}^{4t}\), keep \(\kappa_*^t\) versus \(\langle\kappa_*\rangle^t\) in the common unit, and remove the nonunit cells with error of valuation at least \(t-O(1)\). On these ray weights \(g_t\) is a unit for all sufficiently large study \(p\) by R179. Taking \(t=(p-1)p^j\to0\), (1) gives
\[
 N'_s(0)=0,\qquad
 (\alpha^2-1)N_s''(0)
       =(\alpha\lambda_s-\lambda_{Cs})F_1''(0) .                         \tag{6}
\]
Indeed apply the uniform integral congruences first; the difference in the second identity has error of valuation \(3h-O(1)\) before division by \(t^2\). The same \(p\)-adic unit multiplies all the rows at each given \(t\), so no claim concerning the limit of \(\Omega_{E,p}^{4t}\) is necessary. Then analyticity yields the ordinary derivatives upon dividing by \(t\), and by \(t^2/2\) after the linear terms have vanished. This form of the identity includes \(F_1''(0)=0\). Thus in the bad case every old column vanishes through order two on the *same* unit-Mellin branch, including both of the prescribed right Fourier averages. The even-precision and odd-precision divisors in (4) are for the selected \(p\)-ordinary ray; no analogous claim is made for arbitrary tame embeddings or unrelated higher-weight projections.


## Independent review and scope

Root and global each read the entire proof and checked the complete imprimitive lift against R172, the finite-precision scalar against R176, and the original analytic realization against R182 and R185. The weight-two intertwiner and its fixed rational coefficients are used after the coefficientwise integral comparison; they are not asserted to be the higher-weight intertwiners. Every subtracted p-Euler term and every old zero-support stratum stays in that comparison. The specified positive Fourier constants are used only as units outside a fixed finite set. A proof that the nonzero rational sequences have the required p-adic valuations on infinitely many study primes is still needed; no nonzero finite weight is substituted for that statement.
