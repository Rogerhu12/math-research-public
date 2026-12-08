# The fixed toric factor of every surviving ray frequency and the full wild specialization of the weight-two shell

Take the two ordered quaternionic rows \(W\) of [the characteristic-zero logarithmic projections](2026-12-08-the-full-signed-derivatives-as-characteristic-zero-finite-slope-projections-of-logarithmic-theta-products.md). Their finite base characters as *adelic* characters are respectively \(\Omega=\theta_{75}/\theta_{25}\) and \(\Omega=\theta_{75}/\theta_{-200}\). Thus \(\theta_{75}\Omega\) and \(\theta_{75}/\Omega\) are respectively the first and second true unitary CM characters of the chosen row. We specify below both the residue and ideal conventions. Every nonzero pair of characters in the complete old Fourier expansion has the same varying dihedral summand in its tensor product. The complementary summand has nonzero central Rankin value. In particular the reducible weight-one characters allowed by the general old-modulus Fourier inversion are absent in the original projected sum.

## Two commuting actions on each actual old stratum

Use \(K=\mathbf Q(\sqrt{-3})\), \(c\) its conjugation, \(B=K+jK\), \(b=x+jy\), and \(W(x,y)\) equal to the negative of the old quaternionic value \(f(\bar b_{\rm old})\) whenever \(Nb\) is an old unit, zero otherwise. The central \(p\)-scaling in the original definition drops out. In using the rational-linear projection of this table, enlarge the fixed coefficient field \(L\) to contain the physical table values and the finite old character values; take the projection to be \(L\)-linear on their finite-dimensional \(L\)-span together with the raw values and \(L\) itself. Such a projection fixing \(L\) exists by linear algebra. It preserves all physical rows and commutes with all finite character averages in this note. This choice avoids transferring a complex toric eigenrelation through a map linear only over \(\mathbf Q\). The argument that a zero complex period remains zero after projection will be sufficient.

Put \(C=\prod_{v\mid M}\mathcal O_{K,v}^{\times}\); use probability Haar on it. Superscript \(c\) denotes precomposition by conjugation. Fix the two old gcd strata \(d,d'\) with \(x=da,\ y=d'a'\). In the Fourier inversion on the unit residues of \(a,a'\), write \(\chi_{\rm res},\chi'_{\rm res}\) for the two characters *multiplying* the terms of the expansion. Thus the projection to such a term uses their inverses as integration weights. Each is pulled back to \(C\) via its own residual stratum modulus. For a nonzero contribution after summing the individual unaries, both characters are trivial on global \(\mu_6\). By \(h_K=1\), they define ideal characters by
\[
 \chi((a))=\chi_{\rm res}(a_{\rm old}),\qquad
 \chi'((a))=\chi'_{\rm res}(a_{\rm old})
                       \quad \big((a,M)=1\big).                    \tag{1}
\]
For an adelic finite character such as \(\Omega\), denote by \(\Omega_{\rm id}\) its ideal character taking each good prime ideal to its local uniformizer value. The principal idele formula is then
\[
                 \Omega_{\rm id}((a))=\Omega_{\rm old}(a)^{-1}.
                                                                    \tag{2}
\]
It has no archimedean factor. Both \(\Omega\) and \(\Omega_{\rm id}\) are anticyclotomic and trivial on rational ideles or rational principal ideals prime to the respective conductor.

First use \(b\mapsto ub\) for \(u\in C\). Its two coordinates are \(ux,\bar u y\) and its conjugate is \(\bar b\bar u\). The actual right compact toric line of \(f\) has eigencharacter \(\Omega_{\rm old}^{-1}\). This is (4) of [the transfer to \(E_{75}\)](2026-12-08-the-mixed-signed-gross-period-in-the-true-quaternionic-transfer-of-the-rational-curve-with-coefficient-75.md), with the second row obtained from (1) of [the dyadic comparison](2026-12-08-the-two-original-signed-derivatives-on-a-single-dyadic-ball-in-the-transfer-of-the-curve-with-coefficient-75.md). It follows, including on the zero norm-supported strata, that
\[
      W(ux,\bar u y)=\Omega_{\rm old}(\bar u)^{-1}W(x,y).
\]
The action preserves both gcd strata. Hence every nonzero Fourier coefficient satisfies
\[
   \chi_{\rm res}(\chi'_{\rm res})^c=\Omega_{\rm old},\qquad
           \chi(\chi')^c=\Omega_{\rm id}^{-1},\qquad
           \Lambda:=\chi\chi'=\Omega_{\rm id}\,\chi/\chi^c.         \tag{3}
\]
The inverse in the middle equality comes from (2). In particular \(\Lambda\) is anticyclotomic. Equivalently, the adelic character corresponding to each ideal character in (1), with its good uniformizer values, has the *inverse* of its residue character on \(C\).

Next use \(b\mapsto bu\), whose coordinates are \(xu,yu\) and whose conjugate is \(\bar u\bar b\). For each fixed allowed \(b\), the simultaneous character projection containing the selected pair is
\[
 \begin{split}
 \int_C W(xu,yu)(\chi_{\rm res}\chi'_{\rm res})(u)^{-1}\,du
  = -{\rm pr}_L\int_{K^\times\backslash\mathbf A_K^\times/
                                 \mathbf A_{\mathbf Q}^\times}
                  f(t\,\bar b_{\rm old})\,\Lambda_{\rm ad}(t)^{-1}\,dt .
                                                               \tag{4}
 \end{split}
\]
Here \(\Lambda_{\rm ad}\) has ideal character \(\Lambda\), \(dt\) has mass one, and the integrand on the right uses the old idele which is \(\bar b_v\) at \(v\mid M\) and identity elsewhere. For a norm-nonunit stratum take the left side to be zero, without evaluating an invertible matrix at a prohibited point; only norm units are needed in (4). To verify (4), represent the global torus quotient using integral unit representatives at every finite place, which is possible because every ideal is principal. The archimedean torus acts trivially on \(f\) and on the finite character. The integral unit factors outside \(M\) fix the spherical vectors and the character, including at a good study prime. Ambiguities by rational unit ideles and global \(\mu_6\) act trivially on the whole integrand. Therefore integration on \(C\) pushes probability measure to the required integral. With \(t=\bar u\) on \(C\), the weight on the left becomes \((\chi_{\rm res}\chi'_{\rm res})(t)\), which is \(\Lambda_{\rm ad}(t)^{-1}\). This verifies the orientation. The factors \(\bar b_{\rm old}\) remain on the **right** of the embedded torus in this integral. In particular it is the global toric period of the actual automorphic translate \(R(\bar b_{\rm old})f\).

If a given double Fourier coefficient survives, its projection to this simultaneous character cannot vanish identically, since the two coordinate unit group averages commute. Thus for at least one \(b\) the right side of (4) is nonzero, which implies the corresponding complex toric period was nonzero before application of \({\rm pr}_L\). Waldspurger's formula for a vector in the fixed definite representation (pair the vector with its Hermitian dual) gives
\[
 L(1/2,\pi_{75,K}\otimes\Lambda_{\rm ad}^{-1})\ne0,\qquad
 L_K(1/2,\theta_{75}\Lambda_{\rm ad})\,
 L_K(1/2,\theta_{75}\Lambda_{\rm ad}^{-1})\ne0.                    \tag{5}
\]
For the second expression use \(\theta_{75}^c=\theta_{75}^{-1}\) in the unitary model and conjugate the other factor by the field automorphism. The unitary central point corresponds to \(1\) in elliptic-curve normalization. The implication only uses the direction from a nonzero period to the nonzero central value for the indicated translate; no assumed primitivity of its value enters. [Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger formulae*, §2, (2.1) and §1.3](https://arxiv.org/abs/1408.1733).

It follows that \(\Lambda\ne\Omega_{\rm id}^{\pm1}\). At these two characters, (5) would include the base curve of rank two (\(E_{225}\) or \(E_{-200}\)), whose central value is zero. This last vanishing also follows directly from the established two independent rational points and the rank-zero direction of the CM central-value theorem. By (3), if \(\chi=\chi^c\) then \(\Lambda=\Omega_{\rm id}\); if \(\chi'=(\chi')^c\) then \(\Lambda=\Omega_{\rm id}^{-1}\). Both cases are eliminated. Thus the products actually contributing in (6) of the preceding note have two cuspidal dihedral factors, and all their complementary Rankin central values in (5) are nonzero. This conclusion concerns every nonzero old coefficient; it does not require every frequency satisfying (3) and (5) to occur. It does not discard the possible cuspidal characters of projective Klein-four type.

## The full angular family in the open unit disk

At an inert study prime set \(\sigma(a)=\log_p(a/\bar a)/(2\log_p\gamma)\in\mathbf Z_p\) for \(a\in\mathcal O_{K,p}^\times\). Indeed both logarithms lie in the same trace-zero \(p\)-adic line, and \(\log_p\gamma\) generates the integral lattice \(p\mathcal O_{K,p}^{-}\). Put \(X=1+T\) and define a coefficientwise bounded series
\[
 {\cal B}_{p,W}(X;q)=
    \sum_{p\nmid x,y}W(x,y)\,X^{\sigma(x)-\sigma(y)}q^{Nx+Ny}.
                                                                    \tag{6}
\]
Here \(p\nmid x,y\) means that both are units, and \(X^\sigma\) uses integral binomial coefficients. Its \(T\)-derivative at zero is \(-{\cal A}_{p,W}/(2\log_p\gamma)\). Define the even-exponent cyclotomic product on the open disk by
\[
              D_p^+(X)=\prod_{j\ge1}\Phi_{p^{2j}}(X)/p.
\]
This product converges on every closed subdisk \(|T|\le r<1\): \(X^{p^n}-1\) tends to zero there with norm \(O_r(p^{-n})\) in absolute-value notation \(|p|=p^{-1}\), by the binomial theorem or the \(p\)-adic logarithm after finitely many initial powers. The normalized cyclotomic factors therefore tend uniformly to one. One then has the analytic shell identity
\[
 \lim_{m\to\infty}(-p)^{-m}U^{2m}{\cal B}_{p,W}(X;q)
      =-\frac{12}{p}\,D_p^+(X)\,{\cal N}_{ij}(T)\,f_{75}^{[M]}.    \tag{7}
\]
Convergence for each fixed q-coefficient is uniform on the indicated closed subdisks.

In fact on an ancestor of label \(\lambda\gamma^{-s}\) the exponent \(\sigma(x)-\sigma(y)\) is congruent to the balanced integer \(s\) modulo \(p^{2m-1}\). The difference between \(X^{\sigma(x)-\sigma(y)}\) and \(X^s\) has supremum norm at most \(\|X^{p^{2m-1}}-1\|_r\), since binomial coefficients of a \(p\)-adic integer are integral. After division by \(p^m\) this error tends uniformly to zero. The replacement permits the same twelve-generator sum, away-from-\(p\) Hecke sum and exact descendant recurrence as in (2) of the logarithmic projections. For \(a_{n_0}a_{p^a}\) at a coefficient \(p^a n_0\) prime to \(M\), the finite factor is now \(-12 p^{-m} Z_{ij,m}(X)\), with the original balanced Laurent lift, since \(W=-f\). Formula (7) of [the ordered signed distribution](2026-12-08-the-fixed-projective-hecke-table-and-the-integral-signed-first-derivative-of-the-opposite-periods.md) gives
\[
     Z_{ij,m}(X)-C_{m-1}(X){\cal N}_{ij}(T)
                  \in (X^{p^{2m-1}}-1)\mathcal O[[T]],\qquad
       C_{m-1}(X)=\prod_{j=1}^{m-1}\Phi_{p^{2j}}(X),
\]
after one fixed denominator if required. The norm of this error divided by \(p^m\) again tends to zero. This proves (7), including the factor \(p^{-1}\) from \(m-1\) normalized factors. At \(T=0\) the ordered mixed augmentation is zero and \(D_p^+(1)=1\). Differentiating the locally uniform identity recovers the factor \(+24\log_p\gamma/p\) in the characteristic-zero logarithmic formula.

Finally, in the ideal-character convention of (1), let \(\kappa_X((a))=X^{\sigma(a)}\) for \(a\) prime to \(pM\). This extends to the \(p\)-ray character on integral ideals prime to \(p\): the global units have zero logarithm and the field has class number one. On each coefficient of (6) the corresponding character pair is
\((\chi\kappa_X,\chi'\kappa_X^{-1})\). Mackey's tensor formula, valid also over any characteristic-zero coefficient ring in which these characters take values, gives
\[
 {\rm Ind}(\chi\kappa_X)\otimes{\rm Ind}(\chi'\kappa_X^{-1})
       \simeq {\rm Ind}(\Lambda)\ \oplus\
                    {\rm Ind}(\Omega_{\rm id}^{-1}\kappa_X^2).     \tag{8}
\]
Indeed the same-embedding product has its two twists cancel, while conjugation in the other constituent inverts \(\kappa_X\). At \(X=\xi(\gamma)\) of finite order, \(\kappa_X^2((a))=\xi(a/\bar a)\) (the Teichmüller part is ignored). This is the ideal value of the global character whose local \(p\)-unit value is \(\xi(\bar a/a)\). Thus the second summand of (8) is exactly the inverse, as an inducing character, of the physical period character \(\Omega(\xi^\natural)^{-1}\) in (5) of the transfer. Inducing either of these two conjugate characters yields the same two-dimensional representation. The two underlying CM factors receive opposite wild twists. The first summand instead stays fixed on the entire disk and satisfies (5). At finite \(X\) the factors in (6) are actual weight-one norm theta forms with the stipulated depletions, so their product is a classical weight-two form at finite, possibly enlarged \(p\)-level. In particular (7) specializes to the characteristic-zero limit of that finite-level form with all unramified prime-power coefficients; the limit can vanish, in particular at the positive even cyclotomic exponents.

For general \(X\), (6)–(8) are statements on completed coefficient series and their ray characters. The preceding note constructs the nearly overconvergent lift of their first derivative on its specified positive-density set. An eigencurve or a global reciprocity law for the entire varying anticyclotomic induction is not needed for (7). The nonzero central value of the constant summand in (8) leaves the first derivative of the *moving* summand undetermined. In particular it has not yet given infinitely many primes with nonzero physical \({\cal N}'_{ij}(0)\).
