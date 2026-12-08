# R1393 — 原分裂导数首位及全值的三个有限四元数范数壳

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-three-finite-quaternion-norm-shells-for-the-first-digit-and-the-full-split-derivative.md)。以下保留全部证明正文。

# Three finite quaternion norm shells for the first digit and the full split derivative

Use the split prime, its original CM embedding, \(D=E_{-648}\), \(C=E_{-200}\), \(R(X)=\mathcal R_p(X)\), and the complete cross kernel of [the weight-two overconvergent comparison](../notes/2026-12-08-the-original-split-toric-derivative-on-one-weight-two-overconvergent-modular-form.md). Write \(x=(a+bj)/\delta\) in the same maximal order, \(\delta=\sqrt{-3}\), \(j^2=-5\). Let \(c_\times(x)\) be its fixed joint \(2,3,5\) coefficient on the primitive \((1,4)\)-shell at 2 and units at 3 and 5. The unit root of \(C\) is \(\alpha\), with \(\alpha\bmod p\ne\pm1\). We give a first-digit formula for the original derivative with **no infinite projector remaining**. A second formula gives its complete \(p\)-adic value as the limit of the same three logarithmic norm sums.

There are a fixed finite set \(\mathcal D\) of squarefree integers prime to \(30\) and fixed rational numbers \(c_d\) with the following properties, for sufficiently large primes in the stated splitting set. Put \(v=\bar b\) under the original embedding. For \(s\ge0\) set
\[
 L_s=\frac56\sum_{d\in\mathcal D}c_d
        \sum_{\substack{x\in\mathcal O_B,\ {\rm Nrd}(x)=4dp^s\\v\in\mathbf Z_p^\times}}
           c_\times(x)\,\frac{\log_p\langle v\rangle}{\log_p(1+p)} ,
 \qquad D_k=L_{k+4}-2L_{k+2}+L_k .                                \tag{1}
\]
The old shell and the single CM coordinate unit condition are both applied at all three indices, including \(k=0\). In the orientation of the preceding calculation there is a specified unit \(u_*\) such that
\[
 \begin{split}
 D_0 &\equiv u_* R'(0) \pmod p,\\
 \lim_{k\to\infty}\alpha^{-k}D_k&=u_* R'(0),\qquad
 v_p(D_k-\alpha^k u_*R'(0))\ge k-C_p .                            \tag{2}
 \end{split}
\]
The constant \(C_p\) is independent of \(k\). In the first line each logarithm divided by \(\log_p(1+p)\) can be replaced by \(- (v^{p-1}-1)/p\bmod p\). In particular a nonzero signed three-shell sum modulo \(p\) implies finiteness of the whole usual \(\Sha(D/\mathbf Q)[p^\infty]\). No nonvanishing for infinitely many \(p\) is asserted.

## Two disjoint tame Hecke polynomials

Use the fixed tame level \(N\) and trivial total diamond character of the norm kernel. Include the fixed minimal cusp packet of \(\Phi=\phi_C\) and each other primitive system with old vectors at that level, as well as the tame Eisenstein systems. For each unwanted system choose a good prime \(\ell\nmid30N\) where its eigenvalue differs from \(a_\ell(C)\), choosing all the primes distinct. Such primes exist outside every fixed finite set by strong multiplicity one; for an Eisenstein system use the reducible pair versus the cuspidal CM system, or their good Euler factors. The product of the operators
\[
        (T_\ell-a_\ell(f))/(a_\ell(C)-a_\ell(f))
\]
has value 1 on \(C\) and zero on every unwanted system. It acts by those values on the entire classical tame old multiplicities: all these good operators act scalarly on the copies of each newform. They do so as well for the tame classical Eisenstein eigensystems, using their good normalizations (the exceptional weight-two Eisenstein stabilizations have the usual Eisenstein good system). Average the *polynomial* over the finite Galois group of its coefficient field. Each conjugate still gives the same projector because \(C\) is rational and the set of unwanted packets is stable. This additive average is multiaffine in the same abstract \(T_\ell\)'s and has rational coefficients. It does not introduce a power of a previously used prime. Repeat the complete construction with a disjoint finite set of good primes. Denote the resulting rational polynomials by \(P_1,P_2\). Their denominators and all their primes are fixed and may be excluded from the study primes.

At all weights the product is the operator \(\sum_{d\in\mathcal D}c_d T_d\) with the **same rational coefficients**: different primes multiply by \(T_mT_n=T_{mn}\) for \((m,n)=1\), before specializing the weight. All \(d\) are squarefree. In particular for each \(s\ge0\),
\[
 [q^{p^s}]\,P_1P_2 F=\sum_{d}c_d[q^{dp^s}]F                      \tag{3}
\]
at every weight of this family. There is no central Hecke term, since \((d,p^s)=1\). Thus differentiating (3) gives no missing \(\log_p\ell\) term. If one squared a general choice of the same tame polynomial such terms would have to be retained.

Put \(Q_i(X)=P_i(T;X)(U^2-1)\), where \(U=U_p\) is the arithmetic \(q\)-expansion operator. Let \(S=S_\times\) be the entire analytic one-CM-coordinate source of the preceding note. On the complete \(\Phi\) ordinary summand \(Q_i(X)\) acts scalarly and \(Q_i(0)=\alpha^2-1\) there. For this proof we drop the factor \(U-\beta\) from the earlier \(Q\). Indeed \(Q_1(0)S(0)=0\) remains a **full classical-form equality**. At tame packets other than \(C\) it follows from \(P_1\), at truly \(p\)-new weight-two packets from \(U^2=1\), and at the whole \(C\)-packet, including its nonordinary stabilization, from the vanishing global \(\xi\)-toric functional at every \(p\)-power Fourier coefficient. The exceptional weight-two Eisenstein stabilization also has \(U=1\). These assertions are proved for the physical unit cutoff in the preceding comparison.

Define \(W=(Q_1S)'(0)\) and \(J_*=(Q_2Q_1S)'(0)=Q_2(0)W\). Both are fixed-weight-two overconvergent cusp forms. Expanding (3) and the two factors \(U^2-1\) before taking the derivative proves exactly \([q^{p^k}]J_*=D_k\) for every \(k\), with no truncation in the CM unit logarithm. By (11) in that comparison and the vanishing base, in its notation,
\[
 [q]\,e_{\Phi,\mathrm{ord}}J_*=u_*R'(0),\qquad
          u_*=(\alpha^2-1)^2 c B_=(0)\in\mathcal O^\times .       \tag{4}
\]
Here \(B_=(0)\) includes the true pivot factor (10) of that note, and \(c\) the fixed old Gram and simultaneous normalizer phase.

## Lifting the first divided coefficient at tame level

For this step alone take \(n=p-1\) and \(X_n=(1+p)^{p-1}-1\); \(X_n/p\equiv-1\bmod p\). We use \(S(X_n)\) solely as an input to the derivative of the analytic family. Equation (2) on the unramified interpolation sequence of the preceding note is not being applied at this exponent.

The coefficients of \(Q_1(X)S(X)\) are integral power series: at good \(\ell\) the weight term in the Hecke formula is \(\ell(1+X)^{\log_p\langle\ell\rangle/\log_p(1+p)}\), and \(U\) and the fixed denominators preserve integrality. Since the entire constant-term form vanishes, evaluating a coefficient at \(X_n\) and dividing by \(X_n\) gives its derivative modulo \(p\). Formula (6) of that note still holds with \(n=p-1\): on units the \(n\)-th Teichmüller power is 1, and all other \(n\)-th powers lie in \(p^n\mathcal O\). Thus \(Q_1(X_n)S(X_n)\) may be replaced modulo \(p^2\) by \(Q_1(X_n)\Theta_{\times,p-1}\). This harmonic theta has weight \(p+1\) and level prime to \(p\), with all three old depletions. The two occurrences of \(U\) in \(U^2\) may both be replaced on its \(q\)-expansion modulo \(p^2\) by the arithmetic tame-level \(T_p\). On any tame-level weight-\(p+1\) form \(F\),
\[
 T_pF=UF+p^p V_p\langle p\rangle F.
\]
Applying \(U\) does not lose any \(q\)-integrality, and \(T_pF\) is again tame-level. This proves the replacement for the square as well. Consequently
\[
 \widetilde W=\frac{1}{X_n}P_1(T;p+1)(T_p^2-1)\Theta_{\times,p-1}
                                                        \tag{5}
\]
is a weight-\(p+1\) tame cusp form with integral \(q\)-expansion, reducing precisely to \(W\) as \(q\)-expansions. The division by \(X_n\) costs one digit, already paid. The theta is cuspidal since the archimedean harmonic is nonconstant; alternatively every moving nontrivial-infinity-type unary factor is cuspidal.

Use a smooth proper fine modular curve \(X_1(N)\), enlarging the fixed tame level once if necessary. One \(q\)-expansion suffices to conclude that (5) is integral on the entire model: clear the least denominator, reduce, and use geometric irreducibility of the smooth special fiber and the \(q\)-expansion principle at the chosen cusp. If this were a nonzero vertical denominator the reduced section would vanish on its formal neighborhood and hence on the whole fiber. The same argument with the cuspidal line bundle preserves vanishing at every cusp. We may use a fixed extension for cusp parameters and a coefficient DVR with perfect residue field; exclude finitely many primes ramified in the old coefficients and normalization.

Let \(A\) be the mod-\(p\) Hasse invariant of weight \(p-1\), with \(q\)-expansion 1. Its zeros on the fine curve are simple and exactly the supersingular locus; see [Katz, *p-adic properties of modular schemes and modular forms*, §2](https://kundudeb.github.io/1973_Book_ModularFunctionsOfOneVariableI.pdf#page=72). The quotient of the reduction of (5) by \(A\), followed by Kodaira–Spencer, therefore gives a global weight-two differential \(\omega_W\), regular at every cusp and with at most simple poles at the supersingular points. Its Fourier expansion in \(dq/q\) is \(W\bmod p\). A division by \(A^2\), a second old row, or a higher supersingular principal part is not involved.

## The two Cartier operations on the actual residues

Work first over \(\overline{\mathbf F}_p\) and let \(\sigma\) be coefficient Frobenius, acting on the curve from its \(\mathbf F_p\) model. Write \(C_{\rm abs}\) for the usual inverse-semilinear Cartier operator on differentials. With a uniformizer \(z\) at a point, it keeps \(a_{pj+p-1}z^{pj+p-1}dz\) as \(a_{pj+p-1}^{1/p}z^jdz\). It preserves at most simple poles and has residue \(({\rm res}\,\omega)^{1/p}\) there. For a coefficient-linear \(q\)-expansion operator use \(\mathcal U=\sigma_* C_{\rm abs}\), where \(\sigma_*\) applies arithmetic Frobenius to the coefficients and transports each marked point as well. In particular
\[
 {\rm res}_P(\mathcal U\omega)={\rm res}_{\sigma^{-1}P}\omega,\qquad
 {\rm res}_P(\mathcal U^2\omega)={\rm res}_{\sigma^{-2}P}\omega.    \tag{6}
\]
At the rational cusp of \(X_0(N)\) its expansion is \(U\) exactly. Equivalently pull back to \(X_1(N)\): Frobenius changes the chosen Tate \(N\)-generator to its \(p\)-multiple and is thus a diamond operator on the Tate marking. The total diamond is trivial. This describes the same coefficient-linear action even when fixed old coefficients lie outside \(\mathbf F_p\).

For each supersingular elliptic curve there is an \(\mathbf F_{p^2}\) model with square Frobenius the scalar \([-p]\); equivalently use the canonical supersingular model with the opposite scalar and its quadratic twist. One may see existence by starting with one supersingular curve over \(\mathbf F_p\) of trace zero for \(p>3\), and descending a separable isogeny to the desired curve along its kernel: \([-p]\) preserves every subgroup of order prime to \(p\), so this kernel is defined over \(\mathbf F_{p^2}\), and the quotient has the same scalar Frobenius. Supersingular elliptic curves over the algebraic closure are connected by prime-to-\(p\) isogenies. See also [Serre, *Two letters on quaternions and modular forms (mod p)*, Remark (4)](https://doi.org/10.1007/BF02761043). On a tame individual point marking \(\sigma^2\) therefore sends \(P=(E,t)\) to \((E,-pt)\), up to isomorphism. On a cyclic subgroup marking it fixes the point. In (6), with the stated orientation, it is consequently the inverse permutation by the diamond \(\langle-p\rangle\). Residues of a differential invariant under all total diamonds are constant on that orbit; applying a diamond to a local parameter introduces no factor in a residue. Thus every residue of \((\mathcal U^2-1)\omega_W\) vanishes. Since its only possible poles were simple, this is a **proper holomorphic** differential on the fine curve.

On such a differential, \(P_2\) acts by the honest tame weight-two Hecke correspondence. The good operators on its \(q\)-expansion have the same factors \(\ell\) as on \(W\bmod p\); changing weight from \(p+1\) to 2 gives \(\ell^p\equiv\ell\bmod p\). Therefore the whole reduction of \(J_*\) is this proper holomorphic differential after the fixed \(P_2\) action. The cuspidal weight-two lattice at the fixed fine tame level reduces onto the holomorphic differentials of the special fiber, by smooth proper base change for the dualizing sheaf (or by Serre duality and the free \(H^1(\mathcal O)\)). The trivial diamond summand has the same property after excluding divisors of the fixed diamond group order. Thus \(P_2\) puts \(J_*\bmod p\) in precisely the reduction of the ordinary tame \(C\) old space. On it \(U=T_p\bmod p\) acts by \(a_p(C)\bmod p=\alpha\bmod p\ne0\), since the second term in \(T_p\) at weight two has factor \(p\). Congruent other tame packets cause no extra part: the finite rational prime separators have all their denominators inverted.

For specificity take an integral classical tame lift of this proper mod-\(p\) form and apply \(P_2\) at weight two to it. The result is a sum of tame \(C\) old copies, integrally, with the same reduction (the tame projector is idempotent). Its ordinary projection has the same reduction: \(f_\alpha=f-\beta V_pf\), \(\beta\in p\mathcal O\), and the spherical ordinary multiplier \(\alpha/(\alpha-\beta)\) reduces to 1. The residual projection on the original overconvergent \(J_*\) can be compared without assuming an integral de Rham projector. The difference of \(J_*\) and this integral lift has all coefficients in \(p\mathcal O\). The genuine ordinary projection, obtained by limits of \(U^{t!}\), preserves that property, and at scalar weight two (7) of the preceding note is an integral finite selector of the full ordinary \(C\) packet on its classical output. Taking first coefficients in (4) now gives the first line of (2). Finally \(\log_p\langle v\rangle/\log_p(1+p)\equiv(v^{p-1}-1)/(p(p-1))\bmod p\), giving the stated minus sign. The scalar \(u_*\) and the base vanishing were both determined before reduction.

## The limiting three-shell formula

In characteristic zero the absolute first digit alone does not remove the higher-slope part of \(J_*\). Its entire slope-\(<1\) part is nonetheless very simple. By [Coleman's classicality theorem for forms of sufficiently small slope](https://www.wstein.org/people/coleman/papers/classical_and_overconvergent_forms.pdf), the whole generalized slope-\(<1\) space in weight two is classical (in particular apply the control isomorphism, not just classicality of individual normalized eigenforms). The classical space contains the \(p\)-old packets from tame level and the genuinely \(p\)-new Steinberg packets. On the former \(P_2\) kills every packet other than \(C\); on the latter \(U^2-1\) is zero. The nonordinary stabilization of \(C\) has slope 1. It follows, since \(J_*=Q_2(0)W\), that the whole slope-\(<1\) component is exactly \(e_{\Phi,\mathrm{ord}}J_*\). On it \(U\) acts by the one scalar \(\alpha\) even on the full tame old multiplicity.

For clarity the uniform error in \(k\) follows from compactness on a fixed strict neighborhood at this \(p\). For the compact arithmetic \(U\), the slope-one generalized part is finite dimensional. On each Jordan block with \(v_p(\lambda)=1\), the coefficients \(\binom{k}{i}\lambda^{k-i}\) for the finitely many nilpotent powers have valuation at least \(k-i\). A fixed lattice change costs only a fixed constant. The complementary part of slope \(>1\) has spectral radius strictly below \(p^{-1}\), because the nonzero spectrum of a compact operator is discrete with finite multiplicities away from zero. Hence its operator powers have norm \(O_p(p^{-k})\) also, by the spectral radius formula. The fixed \(q^1\) functional is continuous. Applying it to \(U^kJ_*\) proves the second line of (2), since \([q]U^kJ_*=[q^{p^k}]J_*\) and the latter is given **exactly** by (1). This is a quantitative limit for each fixed prime, without an assertion that \(C_p=0\) or is independent of \(p\).

One may write (1) as a fixed finite linear combination of logarithms of actual elements of \(K^\times\). Clear the fixed rational denominators \(c_d\); group the finitely many values of the fixed locally constant function \(c_\times\) in an integral basis of a fixed coefficient lattice. In each resulting integer coordinate, multiplication of the unit \(\bar b\)'s to the indicated signed powers gives one algebraic product. It is a unit at the physical prime by the summation condition, even when \(\bar b\) has other prime divisors. This description retains every one of the norm-\(4dp^{k+2}\) terms with the coefficient \(-2\). Neither a single product in the limit nor its single first shell has been shown to be non-torsion in the required weighted combination.
