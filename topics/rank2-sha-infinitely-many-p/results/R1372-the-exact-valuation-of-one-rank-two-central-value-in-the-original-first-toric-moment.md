# R1372 — 原首环面矩与单一秩二高中心值的精确估值

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-exact-valuation-of-one-rank-two-central-value-in-the-original-first-toric-moment.md)。以下保留全部证明正文。

# An exact valuation for the original first toric moment from one critical value of the rank-two curve

Put \(K=\mathbf Q(\sqrt{-3})\), \(E_d:y^2=x^3+d\), and
\[
 D=E_{-648},\quad C=E_{-200},\quad R=E_{-45000},\quad
 D_0=E_{81},\quad R_0=E_{5625}.
\]
For \(p\equiv 11,17\bmod24\) put \(n=p+1\) and \(m=2n+1\). Take a sufficiently large such \(p\), a fixed complex CM embedding, and a place above \(p\) of the compositum of the fixed coefficient fields. Write \(v(p)=1\), and \(v(0)=+\infty\). For \(V=D,R_0\) let \(\varphi_V\) be its primitive CM Hecke character of type \((1,0)\), \(f_V\) a generator of the primitive conductor, and \(\Omega_V\mathcal O_K\) the period lattice for \(dx/(2y)\). Define
\[
 H_{V,p}=6\,n!\left(\frac{2\pi}{\sqrt3}\right)^n
      \frac{(f_V/\Omega_V)^{2n+1}}{N(f_V)^n}
                         L_K(\varphi_V^{2n+1},n+1).                 \tag{1}
\]
This is the normalization of the [two-variable Eisenstein–Kronecker reduction](../notes/2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md). In particular \(H_{R_0,p}\) is a unit. Let \(M_1\) be the residue-field first moment for \(D\), with the full old character on the quaternionic \(5,\infty\) source, as in the [one-factor usual Selmer criterion](../notes/2026-12-08-one-generalized-weight-one-factor-in-the-usual-selmer-test-for-e-minus648.md). Let \(\tilde a_p^*\) be the characteristic-zero Petersson coefficient using the homogeneous shifts \(5b_0^n\) in the divided representative. Then
\[
 \begin{split}
  2v(\tilde a_p^*)+2&=v(H_{D,p}),\\
        M_1\ne0&\quad\Longleftrightarrow\quad v(H_{D,p})=2.         \tag{2}
 \end{split}
\]
The representative in (2) is specified because changing an integral divided form by a multiple of \(p\) preserves only its first residue. The native \(M_1\) in (2) is independent of this change. In particular \(v(H_{D,p})\) is even and at least two, with the same interpretation for a zero value. Both high critical values are nonzero for all sufficiently large study primes by the [auxiliary-prime nonvanishing theorem](../notes/2026-12-08-simultaneous-eventual-nonvanishing-of-the-two-moving-central-hecke-values-at-one-auxiliary-prime.md). If the usual \(\Sha(D/\mathbf Q)[p^\infty]\) is infinite then \(v(H_{D,p})\ge4\). This gives an individual sufficient condition for its finiteness. The frequency of the value \(2\) in these progressions remains undetermined.

## The same rational eigenline in both toric integrals

Let \(\Pi_n\) be the transfer to \(B_{5,\infty}^\times\) of \(F_n=\Theta(\varphi_C^{n+1})\). Use the two full finite toric characters \(\lambda,\xi\) with the two corresponding opposite extreme weights, as oriented in [(4)–(6) of the compact kernel](../notes/2026-12-08-the-compact-quaternion-kernel-and-the-nonzero-full-old-period-for-the-high-cm-representative.md). Denote the actual compactly normalized extreme evaluations by \(P_\lambda,P_\xi\). Conjugating a dual test in the kernel changes the full character and the chosen complex embedding at once.

We record why there is only one possible valuation on the relative period \(P_\xi/P_\lambda\). Over \(K\) use \(z\mapsto\operatorname{diag}(z,\bar z)\), \(j\mapsto J=\left(\begin{smallmatrix}0&-5\\1&0\end{smallmatrix}\right)\), in \(B=K+Kj,\ j^2=-5\). The coefficient representation \(\operatorname{Sym}^n\det^{-n/2}\) and both torus-fixed projective lines have \(K\)-models. The eigenvalues of \(F_n\) are rational, being conjugate traces of algebraic integers in \(K\). The minimal compact model at \(2,3\) is the rational newvector type; at \(5\) the selected character of \(\mathbf F_{25}^\times\) is the residual inducing character of the rational CM character, with values in \(\mu_6\). The good Hecke equations and these old compact type equations therefore cut out their unique joint line over \(K\). Choose a \(K\)-generator \(G\) primitive at the unique prime of \(K\) above \(p\). To transport it to the two old vectors one can apply their fixed local toric projectors to translates of the minimal vector. Compact unit averaging and the ramified uniformizer component at \(3\) have coefficients in \(K\): compact images are finite on the chosen chart, all old character values on the compact torus belong to \(\mu_6\), and the norm-\(3\) correction in unitary weight is the rational sign \((-1)^{n/2}\). If a chosen translate has zero projection one uses a nonzero one: local irreducibility says its translates span, and the relevant line has multiplicity one. The [integral vector calculation, (3)–(5)](../notes/2026-12-08-the-integral-quaternionic-test-vectors-and-the-two-original-toric-periods.md) identifies these transports of each prescribed nonzero old vector up to its original fixed scalar and an invertible sign. In particular this choice of a \(K\)-model does not replace its toric line or introduce a varying period scalar. Archimedean extreme coefficient extraction in the fixed splitting is over \(K\); replacing it by evaluation in a primitive integral torus eigenbasis changes it by a \(p\)-unit. The determinant twist removes a common homothety in any splitting. Over \(K_p\) the two splittings of the maximal order are conjugate by an integral invertible matrix up to homothety.

In this model the class-number-one toric integral reduces to a finite average over compact units and the extreme coefficient at infinity. The finite character on units is fixed; changes of principal representative use the complete infinite character, as well as the finite one at the ramified uniformizer. With fixed rational volume, all finite normalizations can consequently be taken over \(K\), and \(P_\xi/P_\lambda\in K\). The complex unit-vector convention in an extreme line changes its algebraic version only by a power of \(5^{1/2}\): the two weights have degree \(n\), with \(n\) even, and in the above basis the relative metric is diagonal with entries powers of \(5\). Any fixed old normalization in a larger field is also a unit at every sufficiently large place, together with its complex conjugate. Thus after either change the following identity of valuations holds:
\[
         v\left((P_\xi/P_\lambda)\overline{(P_\xi/P_\lambda)}\right)
                                =2v(P_\xi/P_\lambda).               \tag{3}
\]
Indeed conjugation preserves the unique prime of \(K\) over the inert \(p\). The same argument applies to each period when a primitive \(K\)-generator is used.

For the actual Hermitian contraction on \(\Pi_n\), complex conjugation on the polynomial factor is \(P\mapsto\rho_n(J)\bar P\). It squares to one since the center is trivial. Up to an overall sign the corresponding monomial norms are \(5^{\pm(i-n/2)}/\binom ni\). Haar integration at infinity converting a coefficient of a unit extreme vector to the definite finite-chart Gram divides by \(n+1\), by Schur orthogonality. The finite Haar ratios between the fixed compact levels are fixed rational numbers, up to the same Tamagawa factor in both vectors. On the primitive generators the actual algebraic Grams are \(p\)-units: in a rational \(p\)-splitting the residual vector equals \((X^pY-XY^p)\bar f_j\), and so does its dual with the dual old function. Outside indices \(1,p\) both coefficients are divisible by \(p\), and \(\binom{p+1}i\) loses at most one \(p\). The two remaining pairings contribute \(2/(p+1)\) times the old dual Gram, a fixed nonzero unit up to finite exclusion. This is the [Hermitian assertion following (7)](../notes/2026-12-08-the-integral-quaternionic-test-vectors-and-the-two-original-toric-periods.md); it also gives
\[
                          v(P_\lambda)=0,\qquad v(P_\xi)\ge1.       \tag{4}
\]
Every norm below uses a vector and its true dual, including at a nonreal old character.

## Dividing the two global Waldspurger formulae

For \(j=\lambda,\xi\) let \(u_j\) be the pure tensor on the indicated test line in the same automorphic representation, and \(\chi_j\) its full character. Take the dual tensor by complex conjugation in the unitary realization. With compatible global Haar measures [Cai–Shu–Tian, §2, equation (2-1), pp. 2542–2543](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf) gives the product of the two dual toric evaluations divided by the Petersson Gram. The right side is \(L(1/2,\Pi_n,\chi_j)\) divided by the same adjoint \(L\)-value and multiplied by a fixed global factor and the product of normalized local toric integrals. Taking the \(\xi\)-equation divided by the \(\lambda\)-equation cancels the entire adjoint, the Tamagawa factor and any global scaling of the embedding of \(\Pi_n\). The remaining ratio of the two quaternionic Petersson Grams is just the ratio of the algebraic definite-chart Grams computed above, with a unit from the two extreme-line conventions. This follows by integrating each archimedean matrix coefficient over the compact real group, which gives the same \(1/(n+1)\) in both. One does not divide a quaternionic Gram by an independently normalized classical modular Petersson norm.

At every finite place away from \(2,3,5\), including \(p\), both local vectors are the new spherical vectors and both characters are unramified. In the normalized local integral of (2-1) the spherical values cancel in the quotient (with the standard unramified measures each is one). In particular the two primitive \(p\)-Euler factors stay in the two global finite \(L\)-functions. At each of \(2,3,5\), the local quotient has values in a *fixed finite set* of nonzero algebraic numbers. Here is a direct check of finiteness and nonvanishing. Each \(K_v^\times/\mathbf Q_v^\times\) is compact; the chosen vectors are full torus eigenvectors in the local definite or transferred representation. The matrix-coefficient integral divided by its norm is its Haar volume, by the matching eigencharacter including the uniformizer component. On the old inducing character the factor \(\varphi_{C,u}^n\) is trivial at \(2,5\) and at \(3\) is the unramified sign just computed. The restrictions to the torus in the two high characters differ from the old ones by the matching sign. Hence only finitely many unitary parameters can enter the normalizing finite \(L\)-factors at these three places. Their evaluations are finite and nonzero by the tempered unitary CM parameters and the indicated positive \(s\). This pays any primitive factors retained at a bad place. Clearing this one finite set of numbers and their inverses costs no \(p\) at large study primes. At infinity both toric lines are extreme monomials of the same representation, the two archimedean characters have the same absolute weight, and the normalized torus integrals agree. The local degree-four archimedean \(L\)-factors in the two equations are identical (the same low and high weights), so the resulting ratio uses the finite Hecke \(L\)-values with no gamma factor left.

With the ideal labeling fixed above this proves
\[
 v\left((P_\xi/P_\lambda)\overline{(P_\xi/P_\lambda)}\right)
  =v\left(\frac{L(R,1)L_K(\varphi_D^m,n+1)}
                 {L(D_0,1)L_K(\varphi_{R_0}^m,n+1)}\right).       \tag{5}
\]
The argument of the valuation on the right is algebraic. Indeed \(6 f_V L(V,1)/\Omega_V\) is algebraic for each low twist, and both indicated low values are fixed and nonzero. Also all four Néron periods involved have fixed algebraic ratios: a change of sextic twist is \((x,y)\mapsto(c^2 x,c^3y)\), \(c^6=d'/d\), so \(\Omega_{E_{d'}}/\Omega_{E_d}=c^{-1}\) up to a sixth root of unity in a common oriented CM period basis. Thus the low ratio in (5) has valuation zero outside a fixed finite set of primes. In (1) the same \(n!\) and real factor occur for both curves. Their exact quotient gives
\[
 \frac{H_{D,p}}{H_{R_0,p}}
 =
 \left(\frac{f_D\Omega_{R_0}}{f_{R_0}\Omega_D}\right)^m
 \left(\frac{N(f_{R_0})}{N(f_D)}\right)^n
 \frac{L_K(\varphi_D^m,n+1)}{L_K(\varphi_{R_0}^m,n+1)}.
\]
All powers preceding the quotient are powers of fixed units at every sufficiently large study prime. This verifies algebraicity in (5) and, using (3), gives
\[
                  2v(P_\xi/P_\lambda)=v(H_{D,p}/H_{R_0,p}).       \tag{6}
\]
In particular no isolated factorial or varying adjoint value has been assumed to be a unit.

## From the two evaluations to the actual linear moment

For precision we explain the normalization in this last step using the spectral kernel. On its \(\Pi_n\)-summand the complete old shell between the two full toric evaluations has matrix entry equal to a fixed nonzero multiple of
\(\int_{\mathcal S}|\langle\Pi'_o(x)v_\xi,v_\lambda\rangle|^2\,dx\).
This is formula (5) of the [compact kernel calculation](../notes/2026-12-08-the-compact-quaternion-kernel-and-the-nonzero-full-old-period-for-the-high-cm-representative.md). The shell includes the full norm-four dyadic datum and both primitive lines at \(3,5\). With unit vectors in the two global lines, a spectral contraction is its local matrix entry times evaluation of the left unit vector times dual evaluation of the right unit vector. This follows by inserting the two orthogonal line projectors in the kernel \( {\rm ev}\circ \Pi_n(h)\circ {\rm ev}^{\,*}\); components outside the projected lines give zero. In terms of \(u_\lambda,u_\xi\) the two evaluations therefore divide by their respective Hermitian lengths. The matrix entry for normalized vectors is unaffected by any common scale of the global inner product: the old unitary vectors have the fixed Gram just displayed and the archimedean unitary entry is \(1/(n+1)\). The good spherical vectors have unit normalized entry. With a common Tamagawa normalization its only conversion to the finite chart is a fixed volume and the Schur factor already considered. Thus, after taking the squared modulus of the equation for the spectral coefficient, both squared lengths in the denominator are the Gram factors in (4) up to these fixed volumes and powers of \(5\) and \(n+1\). All have valuation zero.

More explicitly the scalar outside that contraction consists of \(C_n=(5/3)(2\bar\delta/\sqrt5)^n\), \(\delta^2=-3\), the above complete old matrix entry, the archimedean Schur factor, and the good scalar \(\sum_{(d,30)=1} b'_d a_d(F_n)/(12d)\) of the fixed tame projector. They and their conjugates are \(p\)-units; the last scalar reduces to the prescribed nonzero residual eigenvalue. Terms with bad indices vanish in the original norm-shell expansion, and the primitive \(F_n\) itself already has trivial Euler factor at each of \(2,3,5\), so its trace to the exact level introduces no extra \(F_n\)-old direction. Calling the undivided coefficient of the surviving orientation \(a_{\rm surv}\), this gives
\[
                            v(a_{\rm surv})=v(P_\xi)+v(P_\lambda).  \tag{7}
\]
For example one may first prove (7) with \(2v\) on both sides, avoiding a choice of square root of either Gram. In the \(K\)-normalization the compact kernel and its \(F_n\)-coefficient are algebraic over \(K\) with \(K\)-rational representatives: the old joint kernel is the single \(\mu_6\)-valued-characters test on its fixed finite class chart in the \(K\)-model, up to a fixed normalization. Formula (3) of the compact-kernel calculation extracts the coefficient on a unique rational eigensystem by rational Hecke projectors. Taking a conjugate has the same valuation at an inert prime of \(K\). Extra fixed Haar constants, rational good operators, or an overall old coefficient in a fixed field and its conjugate are units after excluding finitely many primes. Equivalently one may use the bilinear contraction with the actual dual vector directly, replacing its normalized Hermitian length by its dual Gram; the \(K\)-structure then applies just to the two periods.

By the [two complete trilinear projections](../notes/2026-12-08-the-vanishing-trilinear-projection-and-the-two-remaining-critical-cm-powers.md), the other undivided orientation vanishes identically in characteristic zero, including all old translates. The divided coefficient therefore satisfies \(\tilde a_p^*=-a_{\rm surv}/p\), with the prescribed Haar normalization (or the same fixed unit on both sides). Finally the exact old weight-two comparison identifies the reduction of \(\tilde a_p^*\) with the native \(M_1\) up to a unit. Combining (4), (6), (7) and the reference unit from (1) proves (2). This calculation determines the exact required digit of one primitive central value on the rank-two curve. A proof of valuation two at infinitely many \(p\), or a stronger characteristic-zero criterion on the signed coefficient at the origin, is still required to settle the infinitude question.
