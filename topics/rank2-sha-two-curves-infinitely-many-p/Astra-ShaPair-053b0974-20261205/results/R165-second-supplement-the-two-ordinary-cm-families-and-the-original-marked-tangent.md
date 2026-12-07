# The derivative of two ordinary CM theta families at the original marked point

Keep R165's \(K,\delta,h,\ell,d,\eta_\delta,u\), its two Riemann theta coordinates \(Z_1,Z_2\), \(\tau_d=i/(4d)\), and the exact prefactor \(K_d=4\kappa_d/\sqrt{2h}\). Here \(b=1/(2\sqrt2 i)\). The differential and the Igusa frame at the canonical lift \(x_d\) are those of R165: the degree-\(4d\) quotient pulls \(\omega_0\) back to \(dz\), and \(\omega_{\rm can}=\Omega_p^{-1}\omega_0\). This last equality uses R43's single ordinary isomorphism \(\iota\), transported by the quotient.

For any nonnegative multiple \(m\) of 4, form the two primitive classical theta series
\[
 H_{-,m}(\tau)=\sum_{\mathfrak a=(z)}\eta_\delta(\mathfrak a)\bar z^m q^{N\mathfrak a},
 \qquad H_{+,m}(\tau)=\sum_{\mathfrak a=(z)}\eta_\delta(\mathfrak a)z^m q^{N\mathfrak a}.
\]
Sum over nonzero integral ideals prime to \(\delta\). The fourth-power condition makes each summand independent of the Gaussian generator. Either harmonic theta lift is holomorphic of weight \(m+1\): the minus series is equivalently the usual \(z^m\)-theta construction for \(\eta_{\bar\delta}\) by conjugating every ideal. At \(m=0\) the two Fourier series are equal.

Write \(V_j f(\tau)=f(j\tau)\), \({\cal S}f(\tau)=f(\tau+u/\ell)\). Let \(X_m=\eta_\delta(1+i)(1+i)^m V_2\); replacing \(1+i\) to the power \(m\) by \(1-i\) gives the same value. The complete old operators used on both branches are
\[
 {\cal B}_{137,m}=1-2X_m+2X_m^2,\qquad
 {\cal B}_{219,m}=(-1+2X_m^2)(-1+3\eta_\delta(3)3^m V_9)/2 .
\]
Define \(F_{\pm,m}=K_d{\cal S}{\cal B}_{d,m}H_{\pm,m}\). The extra powers follow either by weighting each actual Gaussian representation by \(\bar z^m\) or \(z^m\) in R165(3), or by removing the local Euler factors at 2 and 3 in these harmonic theta series. The translation is applied after both degeneracies.

**Pure CM jets.** For all these \(m\), including \(m=0\),
\[
 F_{-,m}(E_0,\omega_0)=b^{-1}2^m P_d^{(m)}(0),\qquad
 F_{+,m}(E_0,\omega_0)=0 .                                      \tag{1}
\]
Indeed \(\partial_{Z_1}=(\partial_x-i\partial_y)/(2\Omega)\) and \(\partial_{Z_2}=(\partial_x+i\partial_y)/(2\Omega)\) on the R165 anti-plane. Their Fourier multipliers are \(\pi i(r-is)/\Omega\) and \(\pi i(r+is)/\Omega\), respectively. At the origin every positive pure derivative of the Gaussian correction \(\exp(\pi d Z_1Z_2/\Omega^2)\) vanishes. The underlying section is \(P_d(Z_1)P_h(\delta Z_2)\), with \(P_h(0)=1\) and \(P_d(0)=0\). Its pure \(Z_1\) jet is \(P_d^{(m)}(0)\), whereas its pure \(Z_2\) jet is zero. Formula (1) follows after insertion of \(\theta_0^{-2}(\pi i/\Omega)^m\) and conversion to a weight-\(m+1\) algebraic value by \((2\pi i/\Omega)^{m+1}\). This computation uses the pure directions; the radial derivative in R164 multiplies a Fourier coefficient by a power of \(r^2+s^2\).

**Ordinary families and the first derivative.** Embed \(K\) using the original split study place \((\pi)\); write \(\bar\pi\) for the unit conjugate. For \(y\in\mathbf Z_p^\times\), put \(\ell_p(y)=\log\langle y\rangle/\log(1+p)\). Take \(T_m=(1+p)^m-1\). Define the two normalized ordinary CM Hida families by
\[
 {\bf H}_-(T)=\sum_{(\mathfrak a,\delta\bar\pi)=1}\eta_\delta(\mathfrak a)
                   (1+T)^{\ell_p(\bar z)}q^{N\mathfrak a},\qquad
 {\bf H}_+(T)=\sum_{(\mathfrak a,\delta\pi)=1}\eta_\delta(\mathfrak a)
                   (1+T)^{\ell_p(z)}q^{N\mathfrak a},\quad \mathfrak a=(z).
\]
The maps on ideals are the ordinary CM ray characters: they are multiplicative, unaffected by Gaussian units, and factor at finite \(p\)-power precision through the indicated one-sided ray class group. This is the classical CM theta-family construction; on the arithmetic weights \(m\in(p-1)\mathbf Z_{\ge0}\) these are the ordinary stabilizations at the chosen CM place of the two displayed classical theta series. See Betina–Dimitrov, §3.6 for the families and §3.7, (3.10) for their weight-one difference, with the choice of generator and its logarithm made explicit. [Primary source](https://www.numdam.org/item/10.5802/jtnb.1176.pdf).

In \({\cal B}_{d,m}\) replace the powers of \(1+i\) and 3 by \((1+T)^{\ell_p(1+i)}\) and \((1+T)^{\ell_p(3)}\). Denote the resulting old operator by \({\cal B}_d(T)\). It has the same expression on both branches since \(\ell_p((1+i)/(1-i))=0\). Set
\[
 {\bf F}_\pm(T)= K_d{\cal S}{\cal B}_d(T){\bf H}_\pm(T).
\]
For \(m>0\) in the indicated weight branch the difference from \(F_{\pm,m}\) is
\[
 F_{\pm,m}-{\bf F}_\pm(T_m)
  =K_d\eta_\delta(\lambda_\pm)\pi^m\,{\cal S}{\cal B}_{d,m}V_pH_{\pm,m},
  \qquad \lambda_+=\pi,\quad\lambda_-=\bar\pi.                   \tag{2}
\]
Here \(\eta_\delta(\lambda_\pm)\) abbreviates the value on the principal ideal. The generators have been fixed conjugately; any extra Gaussian unit has \(m\)-th power one. Factoring the ideals divisible by the one omitted prime proves (2). Its coefficients are \(p^m\)-integral uniformly in \(m\) outside the fixed denominators. In particular \({\cal S}V_p\) supplies the phase \(e_\ell(upn)\) at index \(pn\). In the integral Katz \(q\)-expansion lattice (enlarging the fixed tame full level if necessary), (2) therefore has valuation at least \(m\) at the chosen Igusa point. The \(\Lambda\)-adic evaluations of the two bounded CM families at this ordinary point specialize continuously; this also follows by the \(q\)-expansion principle applied to congruent-weight specializations on the Igusa tower. These operations use a fixed tame level prime to \(p\). The factor \(V_p\) has its ordinary canonical-subgroup interpretation.

The identities of analytic functions in Iwasawa weight are
\[
 {\bf F}_-(T)(x_d)=b^{-1}\Omega_p(1+T)^{\ell_p(2)}M_d(T),\qquad
 {\bf F}_+(T)(x_d)=0 .                                            \tag{3}
\]
For an arithmetic \(k\in(p-1)\mathbf Z_{\ge0}\), take \(m_j=k+(p-1)p^j\). Both powers in (1) have integral ordinary evaluations after rescaling the differential. On the negative branch the result is \(b^{-1}\Omega_p2^{m_j}\int x^{m_j}\,d\mu_d\), using R43. The unit part converges to \(b^{-1}\Omega_p2^k\int_{\mathbf Z_p^\times}x^k d\mu_d\). The nonunit part and the ordinary stabilization error (2) tend to zero. On the positive branch the corresponding limit is zero. These arithmetic values have an accumulation point inside the weight disk, proving (3). No division by a reference Mellin value is needed.

Suppose \(\chi_\ell(p)=+1\), so \(\eta_\delta(\pi)=\eta_\delta(\bar\pi)\) and \({\bf H}_-(0)={\bf H}_+(0)\) as actual \(p\)-stabilized forms. The two unit-root eigenvalues at \(p\) are the same functions of \(T\) in this irregular case. At the tame primitive level let \(D_\delta={\bf H}'_-(0)-{\bf H}'_+(0)\). This is a weight-one overconvergent generalized eigenform: differentiating the Hecke relations for two ordinary families with the same specialization kills it by the square of the maximal Hecke ideal. Their weight-multiplier derivatives cancel, so it has weight one. The \(q\)- and \(q^p\)-coefficients are zero. In Betina–Dimitrov's normalization their CM tangent \(f_\Theta^\dagger\) is this form times the logarithm of their weight generator, with sign determined by which CM character is called \(\psi\). Set \(\psi=\eta_\delta\) for the family inserting \(z\) at ideals prime to \(\pi\); the conjugate family gives \({\bf H}_-\) after conjugating the ideals. This identification uses the defining difference (3.10), independent of hypotheses required for computing dimensions of the whole generalized eigenspace.

Since the weight-zero terms agree, the derivative of \({\cal B}_d(T)\) cancels from the difference. The actual marked tangent thus satisfies
\[
 K_d\big({\cal S}{\cal B}_d(0)D_\delta\big)(x_d)=b^{-1}\Omega_p M'_d(0). \tag{4}
\]
Equations (3)–(4) are statements about a value on the original CM Igusa disk. Ordinary \(U_p\) need not commute with the old additive translation on a fixed \(q\)-expansion; the right order in (4) is the displayed one. The base-level \(D_\delta\) is the generalized Hecke eigenform, and the value uses its stated finite-adelic translate.

For a split good rational prime \(r\ne p\), with Gaussian generator \(w\) above \(r\), the coefficient of the primitive \(D_\delta\) at \(r\) is
\[
   \big(\eta_\delta(w)-\eta_\delta(\bar w)\big)
               \ell_p(\bar w/w).
\]
In particular it vanishes when the two old characters at \(r\) agree. At \(r=5\), for both \(\ell=137,73\) their values are opposite since \((5|\ell)=-1\). Taking \(w=2+i\) gives a nonzero coefficient at all allowed \(p\ne5\): the quotient \(\bar w/w\) has nonzero finite divisor and cannot lie in the finite torsion kernel of \(\log_p\) on \(\mathbf Z_p^\times\). At this index the old degeneracies of positive power do not contribute, and the old operator's constant term and translation are nonzero. This explicitly tests the tangent form as distinguished from the radial Fermat-quotient operator, whose coefficients use \(\log\langle Nw\rangle\). The published Fourier coefficient calculation does not assert nonvanishing of the marked value (4). A horizontal theorem for (4), or independent control of the original Mellin derivative there, is still needed to rule out simultaneous vanishing at almost all study primes.
