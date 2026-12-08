# R1386 — 两条原分裂环面周期的整普通族与固定次数 Hecke 提取

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-an-integral-ordinary-family-for-the-two-original-split-toric-periods.md)。以下保留全部证明正文。

# An integral ordinary family for the two original split toric periods

Put \(K=\mathbf Q(\sqrt{-3})\), \(B=(-3,-5)_{\mathbf Q}\), \(C:y^2=x^3-200\), \(D:y^2=x^3-648\), and \(\Phi=\phi_C\). Use the full old toric characters \(\xi,\lambda\), the common local tests, the CM embedding \(K\subset B\) and the conventions of [the split central-value comparison](../notes/2026-12-08-the-weighted-ordinary-isogeny-trace-and-one-quadratic-central-value-at-both-types-of-prime.md) and [the normalizer and ordinary reference calculation](../notes/2026-12-08-the-normalizer-phase-of-the-two-original-split-toric-periods-and-the-ordinary-reference.md). Take sufficiently large \(p\equiv1\bmod24\) splitting completely in the fixed old ray fields and in the splitting field of \(C[2]\). These conditions describe a positive-density set. Fix the prime \(\mathfrak q\mid p\) of the original ordinary calculation and a compatible coefficient embedding. Write \(m=(p-1)/2\), \(h=m/2\), \(n_r=mp^r\) and \(X_n=(1+p)^n-1\). The period indices in this paper include every \(r\ge0\) at each fixed \(p\).

There is a unique \(R(X)\in\mathcal O[[X]]\), over the integers of a finite extension of \(\mathbf Q_p\), such that
\[
 R(0)=0,\qquad R(X_{n_r})=P_{\xi,n_r}/P_{\lambda,n_r}\quad(r\ge0).
 \tag{1}
\]
The two periods on the right are in one simultaneous old normalization. The weight \(n_r+2\) form before ordinary untwisting is the transfer of \(\operatorname{AI}(\Phi_u^{n_r+1}\sigma)\), where \(\Phi_u=\Phi/N^{1/2}\) and \(\sigma=\operatorname{Teich}(\widehat\Phi/\widehat{\bar\Phi})^{-h}\). The toric characters are \(\Phi_u^{n_r}\sigma\xi^{-1}\) and \(\Phi_u^{n_r}\sigma\lambda\), with the same extreme at infinity in both evaluations. The reference is a unit in the simultaneous integral model below. In particular (1) is a statement about the original quotient even if neither global form is specified by a preassigned integral Jacquet–Langlands isomorphism. We obtain its first derivative modulo \(p\) by a bounded number of Hecke operations, given explicitly in (8). The good Hecke primes and the number of \(U_p\) iterations for that formula can be fixed independently of \(p\).

## The one-prime form and its split local test

Write \(\omega_{\mathrm{cyc}}\) for the finite Teichmüller cyclotomic character, in the ideal convention \(\ell\mapsto\omega(\ell)\) at \(\ell\ne p\); \(\omega\) is the Teichmüller lift on \(\mathbf Z_p^\times\). At the chosen coefficient place
\[
 \operatorname{Teich}(\widehat\Phi/\widehat{\bar\Phi})
  =\operatorname{Teich}(\widehat\Phi)^2/
       (\omega_{\mathrm{cyc}}\circ N).
\]
For \(n=n_r\) one has \(n\equiv m\bmod 2(p-1)\): \(n-m=m(p^r-1)\) and \(m\) is even, divisible by \(12\). Thus
\[
 \Pi_{n,\mathrm{arith}}=
   \Pi'_{n,\mathrm{arith}}\otimes(\omega_{\mathrm{cyc}}^{n/2}\circ\det),
 \quad \Pi'_{n,\mathrm{arith}}=
  \operatorname{AI}\big(\Phi^{n+1}\operatorname{Teich}(\widehat\Phi)^{-n}\big).
 \tag{2}
\]
Here finite characters are transported to algebraic Hecke characters, while the \(p\)-adic avatar in the inducing family is \(\widehat\Phi\langle\widehat\Phi\rangle^n\). The form \(\Pi'_n\) has exactly one ramified inducing character at \(p\), of quadratic unit character, and one unramified inducing character at \(\bar{\mathfrak q}\) with arithmetic eigenvalue \(\alpha_n\in\mathcal O^\times\). These assertions follow from the two CM slots of the avatar; the unramified ideal \(\bar{\mathfrak q}\) evaluates \(\Phi(\bar{\mathfrak q})\) times a principal unit to the \(n\)-th power. In particular \(\alpha_n\equiv\alpha\bmod p\), where \(\alpha=\Phi(\bar{\mathfrak q})\) is the ordinary weight-two root and \(\beta=p/\alpha\). All good arithmetic Hecke traces reduce to those of \(\Phi\), by the same congruence on both summands of the induced representation.

In the split eigenbasis let \(a(t)=\operatorname{diag}(t,1)\). Removing the determinant twist in (2) cancels the unit part of the common original toric test on this first slot. One may check signs on ideles by writing the finite character as \(\omega_{\mathrm{cyc}}(\operatorname{nrd} g)=\omega(N_p(g))^{-1}\), where \(N_p(g)=|\operatorname{nrd} g|_{\mathbf A_f}\operatorname{nrd}(g_p)\). Its value on the finite \(\ell\)-uniformizer is \(\omega(\ell)\). For the untwisted calculation the original supported Kirillov test becomes precisely \(\mathbf1_{\mathbf Z_p^\times}\). The ordinary local newvector normalized at 1 has \(W^\circ(a(p^s u))=(\alpha_n/p^{1+n/2})^s\) for \(s\ge0,\ u\in\mathbf Z_p^\times\), and zero for negative \(s\). This is the geometric series for a generic principal series with one unramified character, in unitary Whittaker normalization. Equivalently the arithmetic \(p\)-power Fourier coefficients are \(\alpha_n^s\). The \(p\)-depletion of the arithmetic newform is exactly \((1-\alpha_n V_p)f\), where \(V_p f(q)=f(q^p)\); on returning to its unitary Kirillov normalization this cuts off every shell \(s\ge1\) and preserves the value at 1. The local toric Mellin integral of the undepleted \(W^\circ\) is nonzero as well: the unramified series has complex ratio of absolute value \(p^{-1/2}\) times the value of a unitary character. Both original characters agree on the *whole* local torus because the old Frobenius is trivial. Local uniqueness therefore permits simultaneous use of the undepleted newvector, without introducing a relative scalar in \(P_\xi/P_\lambda\). At weight two use the ordinary stabilization \(f_\alpha=f-\alpha^{-1}r(a(p^{-1}))f\) of the spherical form \(f\), in the arithmetic normalization of the common fixed old minimal vector. Its reference period is \((1-\alpha^{-1})P^{\rm sph}_{\lambda,0}\), a unit at all the chosen sufficiently large primes, and its \(\xi\)-period is zero. Both identities and the full spherical normalization are in the normalizer calculation above. In fact complete splitting in \(C[2]\) gives even \(a_p\), and Hasse gives \(a_p\not\equiv \pm 1\bmod p\) for large \(p\).

## Ordinary evaluation on the entire definite lattice

Identify \(B_p=M_2(\mathbf Q_p)\) integrally with the two \(K_p\) eigenlines in the order \((\mathfrak q,\bar{\mathfrak q})\). This is possible at the stated split primes since the integral CM torus is split étale. Use the fixed minimal compact newvector type of \(C\): \(K_0(2^6),K_0(3^3)\), one specified regular residue character of \(\mathcal R_5^\times/(1+\mathfrak P_5)\), and spherical level at other primes away from \(p\). All full old period vectors are obtained from this one via their fixed linear combinations of right translates, including their nonunit translates. These are the types and the common arithmetic old normalization of [the complete quaternionic lattice calculation](../notes/2026-12-08-the-integral-quaternionic-test-vectors-and-the-two-original-toric-periods.md). At \(p\) take the upper Iwahori \(I=K_0(p)\).

Write \(\rho_n(g)P(X,Y)=P((X,Y)g)\) on the homogeneous polynomial lattice of degree \(n\). Use left \(B^\times(\mathbf Q)\)-invariant \(p\)-adic adelic functions \(F\), with
\[
 F(xu)=\omega(d_u)^n\rho_n(u)^{-1}F(x),\qquad u\in I,
 \tag{3}
\]
and the usual fixed old type away from \(p\). These are the arithmetic forms for \(\Pi'_n\). More explicitly, from a unitary algebraic function \(\varphi\) for \(\Pi_n\), of left coefficient action \(\rho_n\det^{-n/2}\), the conversion is
\[
 F(g)=|\operatorname{nrd}g|_{\mathbf A_f}^{-n/2}
       \rho_n(g_p)^{-1}\omega(N_p(g))^{n/2}\varphi(g).
 \tag{4}
\]
The norm and left coefficient factors cancel for rational quaternions. The compact twisting factor and the central character of \(\Pi'_n\) give (3); at \(n=0\) this is the scalar space. The arithmetic good Hecke action is the unweighted sum away from \(p\) on \(F\); undoing (4) gives the expected arithmetic normalization and the inverse determinant twist on eigenvalues. At \(p\) it is \(U F(x)=\sum_{i\bmod p}\rho_n(g_i)F(xg_i)\) with \(g_i=\left(\begin{smallmatrix}p&i\\0&1\end{smallmatrix}\right)\). These representatives have lower-right entry 1.

The evaluation \(e(P)=P(0,1)\) maps the entire reduced lattice to the scalar space of the same \(I\)-level and old type. Indeed (3) reduces correctly since \(e(\rho_n(u)P)=d_u^n e(P)\bmod p\). The map is onto: choose lifts at the finitely many definite class representatives and average over their finite stabilizers with the old character. One may use compact representatives and the maximal order of class number one and units \(\mu_6\) in the quoted lattice calculation. Only rational quaternions stabilizing the chosen compact class representatives need be averaged. Both the function lattices and their reductions are therefore computed by these finite integrally split invariants. Use the coefficient ring unramified at \(p\): the fixed old coefficients allow this after finite exclusion; all varying Teichmüller values occurring in (3) and the chosen unit roots already lie in \(\mathbf Z_p\) or the indicated fixed unramified coefficient field.

Evaluation commutes with the good Hecke operators in this adelic model. For \(U\) one has
\[
 (\rho_n(g_i)P)(X,Y)=P(pX,iX+Y)
                \equiv e(P)(iX+Y)^n\bmod p.
 \tag{5}
\]
Consequently \(e\) intertwines \(U\) with the scalar operator and its kernel is killed by one application of \(U\). In particular it is an isomorphism on the two full ordinary reductions. This last assertion concerns the complete finite definite modules with the indicated old type. It does not use an integral identification between a classical eigenform and its Jacquet–Langlands transfer. At infinity, contraction against \(e\) selects the required extreme: on \(\rho_n\det^{-n/2}(t)\) evaluating at the second eigenline multiplies by \((\bar t/t)^{n/2}\). The scalar automorphic realization has the inverse coefficient action at infinity, while \(\Phi_{u,\infty}^n(t)=(t/\bar t)^{-n/2}\). Their product in the toric integral is one. Both old toric tests in this quotient use this same extreme.

## A projector of bounded Hecke length

Use the whole scalar definite module at the minimal old compact type and full \(I\)-level. The part old at \(p\) comes from the fixed weight-two tame module. Choose a polynomial \(P\) in finitely many fixed good \(T_\ell\) equal to one on the eigensystem of \(C\) and zero on all other fixed tame eigensystems. For each distinct system, select a prime separating it from \(C\) by strong multiplicity one and use the normalized linear difference in that \(T_\ell\); take the product. The good primes, old algebraic eigenvalues and denominator primes are fixed independently of \(p\). Exclude the finitely many bad denominator primes and the chosen good Hecke primes themselves. In characteristic zero the contribution of \(C\) has multiplicity one at the minimal old type: its two classical local newvector lines and the selected one of the two residue lines at the division prime 5 have dimension one. The old module is semisimple in characteristic zero for these good operators.

At the remaining place \(p\), the same scalar space consists of spherical old constituents and new constituents of conductor \(p\). For the latter, Casselman's local newvector classification with unramified trivial central character gives an unramified twist of Steinberg with \(U^2=1\) in weight two. In detail a principal series of conductor exponent one has exactly one ramified inducing character, inconsistent with unramified central character; supercuspidals have conductor exponent at least two. The Steinberg twist's square is the local central character and its arithmetic weight-two \(U\)-eigenvalue squares to one. Norm characters on the definite algebra cannot have the regular \(5\)-type. For the old constituent \(C\), the two eigenvalues are \(\alpha,\beta\). Therefore
\[
 E_0=P(T_\ell)\frac{(U^2-1)(U-\beta)}
                         {(\alpha^2-1)(\alpha-\beta)}
 \tag{6}
\]
is exactly the projector onto the ordinary old \(C\)-line on the full scalar space. All coefficients in (6) are integral at \(p\), since \(\alpha\equiv a_p\not\equiv0,\pm1\bmod p\). Hence (6) is an idempotent on the definite lattice itself. Its image contains \(f_\alpha\), which is primitive by the unit reference period. This argument uses all \(p\)-new eigensystems at once and never divides by their individual congruences.

In weight \(n=n_r\), let \(E=(U/\alpha)\,E_0\), now interpreting the same polynomial and the same scalars on the weight-\(n\) operators. Use this expression also on weight zero; there it is still the projector (6). Modulo \(p\), if \(e(x)\) belongs to the kernel of the scalar projector, then \(e(E_0x)=0\), so \(UE_0x=0\) by (5). For \(e(x)\) in the target line, \(e(E x)=e(x)\). These two assertions and surjectivity show that \(E\bmod p\) is a rank-one idempotent on the full high module. In particular the extra \(U/\alpha\) handles a possible component in \(\ker(e)\) after applying the weight-\(n\) polynomial (6).

Hensel factorization of the characteristic polynomial, with distinct residual factors \(t^b\) and \(t-1\), splits the integral module into complementary stable direct summands. The unit summand has rank one; on the other summand \(E\) maps integrally into \(p\) times that very summand, because the reduced operator is already idempotent. The transfer of \(\Pi'_n\) belongs to the unit line. It has the exact old compact types, the \(K_1(p)\)-newvector with (3) and the residual arithmetic good and \(U\)-eigenvalues already checked in (2). Its characteristic-zero \(E\)-eigenvalue is
\[
 \tau_n=\frac{\alpha_n}{\alpha}\,
 P(a_{\ell,n})\frac{(\alpha_n^2-1)(\alpha_n-\beta)}
                         {(\alpha^2-1)(\alpha-\beta)}
 \equiv1\bmod p .
\]
It is unnecessary for \(\tau_n\) to be exactly one. This argument both bounds the *entire* nearby definite summand and selects the actual CM transfer. All calculations so far take place in one finite coefficient DVR for the chosen \(p\), including the finitely many old eigenvalues needed by \(P\).

## Both old tests as integral functionals

Choose the two finite sums of fixed old right translates that carry the original common minimal old vector to the two actual test vectors: write their coefficients as \(d_{j,a}\), their translates as \(g_{j,a}\), and \(j=\lambda,\xi\). In the unitary model the old representations, including the full action of the uniformizer at the ramified torus at 3, are those of \(C\) by the comparison leading to (2). Indeed on the rational uniformizers at the inert old places the normalized CM powers are trivial, on the ramified uniformizer \(\sqrt{-3}\) the extra sign is \((-1)^{n/2}=1\), and the local old units have unchanged characters. The fixed coefficients may be made integral by excluding finitely many primes. Put \(r_{j,a}=|\operatorname{nrd} g_{j,a}|_{\mathbf A_f}^{-1}\in\mathbf Q_{>0}\), a unit at \(p\). For a unit torus representative \(t\), chosen with component 1 at \(p\), (4) reads
\[
 e(F(tg_{j,a}))=\langle r_{j,a}\rangle^{n/2}
                        e(\varphi(tg_{j,a})).
 \tag{7}
\]
For \(n=0\) the factor is one. At positive weights its inverse has to be retained in the finite toric sum, including for translates of nonzero old valuation. Unit weights and the \(5\)-type remain present in both rows.

More explicitly, by class number one pass from finite ideles modulo \(K^\times\) to compact units; the infinity weight cancels under the indicated extreme contraction. At \(p\) the right translate of the one-prime newvector by any diagonal unit is its central-character factor on the second entry alone. Undoing the common determinant twist gives exactly the inverse of the finite unit character of the torus, so the integrand is invariant there; use mass one and set \(t_p=1\). Away from \(2,3,5,p\) all unit factors are trivial. The old tests and their characters are smooth of fixed level. Consequently the other \(t\)'s form a fixed finite sum, with their exact old weights and unit stabilizers, independent of \(r\). This procedure is valid for every test input in the Iwahori module: condition (3) supplies the newvector's right torus transformation, and (4) followed by the inverse extreme factor restores the scalar-automorphic convention. Denote by \(L_{j,n}\) the finite sum of \(e(F(tg_{j,a}))\) multiplied by \(d_{j,a}\langle r_{j,a}\rangle^{-n/2}\), the actual old character and the finite Haar factors. This choice retains both full toric lines on the same lattice. In particular \(L_{j,n}\bmod p\) on arbitrary inputs is just application of the weight-two old functional to \(e(F)\bmod p\).

Choose the class representatives once at this \(p\), independently of \(n\). Lift \(f_\alpha\) initially by assigning \(Y^n f_\alpha(x)\) at each representative, averaging over its stabilizer with the exact transformation (3), then extending by (3) and left invariance. Call this integral lift \(G_n^\circ\). Its reduced evaluation is \(\bar f_\alpha\) and \(G_0^\circ=f_\alpha\) exactly. Its projection onto the high unit line is therefore primitive. For \(k\ge1\) the contribution from the complementary summand of \(E^kG_n^\circ\) is in \(p^k\) times the integral module. The reference evaluates to a unit: its reduction is the previously proved ordinary base reference. Both old evaluations on the unit summand have the same overall eigenline scale, and the factor \(\tau_n^k\) also cancels. Thus
\[
 \frac{P_{\xi,n}}{P_{\lambda,n}}\equiv
 \frac{L_{\xi,n}(E^kG_n^\circ)}{L_{\lambda,n}(E^kG_n^\circ)}
 \pmod {p^k}\qquad(n=n_r).
 \tag{8}
\]
This gives a finite \(k=2\) calculation of the first potentially nonzero residue on the positive-rank side. Translation of the reference between the supported and undepleted local Kirillov tests cancels for the ratio; the two periods in the right side use the same undepleted frame.

## Interpolation without shrinking the weight disk

For each fixed \(k,p\) the numerator and denominator in the right side of (8) are evaluations of two power series \(B_{j,k}(X)\in\mathcal O[[X]]\), in the coordinate \(X_n=(1+p)^n-1\). The same series specialize at \(n=0\) to the exact weight-two evaluations on \(f_\alpha\). Here one can construct the power series directly, which avoids drawing an integral conclusion from a rational comparison on an unspecified affinoid.

Expand the fixed polynomial \(E^k\) into its finite list of good and \(p\)-neighbor operations. In each term rewrite the visited adelic class at the chosen representatives \(x'\) as \(\gamma x' u\). The rational \(\gamma\) drops out of the left-invariant arithmetic function. The local recharting \(u_p\) belongs to \(I\), contributing \(\rho_n(u_p^{-1})\omega(d_{u_p})^n\). The same description applies to the initial stabilizer average. The old parts contribute only their fixed level characters, and each good Hecke representative can have \(p\)-component 1. At \(p\) the additional factors are \(\rho_n(g_i)\) from \(U\). In particular the *arithmetic* \(U\) in (5) has no varying power of \(p\) in front. All matrices in the product belong to the semigroup with \(c\in p\mathbf Z_p\), \(d\in\mathbf Z_p^\times\), other entries integral; that semigroup is closed under multiplication. If their product is \(M\), then \(e(\rho_n(M)Y^n)=d_M^n\), and its Teichmüller factor is the product of those of the lower-right matrix entries. Each \(g_i\) has \(d=1\); each \(u_p^{-1}\) contributes the inverse Teichmüller factor of \(u_p\). Hence the combined product, including the character in (3), is \(\langle d_M\rangle^n\). This cancellation holds also at \(n=0\), before any integration in the weight variable.

For \(b\in\mathbf Z_p^\times\) replace \(\langle b\rangle^n\) by \((1+X)^{\log_p\langle b\rangle/\log_p(1+p)}\). All its binomial coefficients are integral, as the exponent belongs to \(\mathbf Z_p\). Use the same rule with exponent multiplied by \(-1/2\) for the norm factor in (7). The values of \(f_\alpha\), the fixed Hecke scalars of (6), the old character values and all the fixed denominators lie in one finite unramified coefficient field for this \(p\). No complex or \(p\)-adic period enters the construction. Finite addition gives the promised two \(B_{j,k}\). In particular, as an exact evaluation,
\[
 B_{\lambda,k}(0)=(1-\alpha^{-1})P_{\lambda,0}^{\rm sph}
 \in\mathcal O^\times,\qquad B_{\xi,k}(0)=0 .
\]
Consequently \(R_k=B_{\xi,k}/B_{\lambda,k}\) belongs to \(\mathcal O[[X]]\). The coefficientwise compactness of this ring over a finite \(p\)-adic field gives a convergent subsequence of the \(R_k\) as \(k\longrightarrow\infty\). Its coefficientwise limit \(R\) is integral. Evaluation at any fixed point in \(p\mathcal O\) is continuous for this topology, by the uniform integral bound on the coefficients of the tails. Applying (8) at every \(n_r\) gives (1) for this single limit. Those distinct points tend to 0; their values uniquely determine a bounded power series by the analytic identity theorem. Thus one obtains the entire integral comparison, without asserting that an arbitrary scalar-valued comparison on a small affinoid is a unit on the full weight disk.

For the first residual derivative, since \(v_p(X_m)=1\), (8) with \(k=2\) at this one \(n=m\) gives
\[
 R'(0)\equiv R_2'(0)
 \equiv \frac{L_{\xi,m}(E^2G_m^\circ)}
 {X_m L_{\lambda,m}(E^2 G_m^\circ)}\pmod p .
 \tag{9}
\]
In particular a unit in (9) gives \(v_p(P_{\xi,m}/P_{\lambda,m})=1\), and hence finiteness of the entire usual \(p\)-primary group of \(D\) by the normalizer phase and the original Selmer comparison. No variable search for Hecke operators is needed for this computation. Their *degrees of correspondence* at \(p\) still grow with \(p\), and the arithmetic residue in (9) has not been proved nonzero for infinitely many \(p\).
