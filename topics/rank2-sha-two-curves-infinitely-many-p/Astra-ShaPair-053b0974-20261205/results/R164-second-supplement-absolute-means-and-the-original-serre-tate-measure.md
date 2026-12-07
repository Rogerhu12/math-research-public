# R164, second supplement — Absolute means and the actual Serre–Tate measure

Session: Astra-ShaPair-053b0974-20261205. This fixes the absolute constants and the physical ordinary frame of the complete original middle form. It does not prove the required nonvanishing across study primes.

Registered inputs are [R164](R164-the-two-original-middle-coefficients-at-one-cm-theta-point.md), its [full Eisenstein decomposition](R164-supplement-the-full-dirichlet-eisenstein-decomposition-of-the-original-middle-jets.md), R43's original Jacobi measures, R87's exact annular masses, and the original old-isogeny calibrations R136/R139. The notation in each of the next two sections is local to that section; in particular the old-isogeny constants κ_d differ from the common constant κ.

## 1. Absolute means of the two original Eisenstein forms

In the Fourier convention of R164 the two constant coefficients are
\[
 b_{137}(0)=\frac{136}{\sqrt{274}},\qquad
 b_{219}(0)=-\frac{288}{\sqrt{438}},
\]
with positive real square roots. Write \(\theta_0=\theta_3(i)=\sum_{n\in\mathbf Z}e^{-\pi n^2}\) and \(\Omega>0\) for the period of R42. For a marked section of degree \(k\) on the square torus use
\[
 \|C\|_k^2=\int_0^1\!\int_0^1 e^{-\pi k|w|^2}|C(\Omega w)|^2\,dx\,dy,\qquad w=x+iy.
\]
R43's real signed tensor and the unit-period Fourier calculation give \(b_d(0)=e_d\theta_0^2\|P_d\|_d^2\).

Take \((\ell,h)=(137,1),(73,3)\), and write \(P_1=U\), \(P_3=U(z)U((1+i)z)\). R136 and R139 give, for their actual \(\delta\) of norm \(\ell\), \(I=E[\delta]\), \(C=P_h(\bar\delta z)\) and \(B=P_h(\delta z)\),
\[
 P_d=\kappa_d\sum_{s\in I}\chi(s)\mathcal T_sC,\qquad
 \mathcal T_s f(z)=B(z)f(z+s)/B(z+s).
\]
The \(\mathcal T_s\) are isometries for the displayed norm because the metrized norm of \(B\) is invariant under \(I\). The dual translations similarly act unitarily and fix \(C\). Their commutator is a perfect character pairing, so the \(\mathcal T_sC\) for distinct \(s\) have different characters under the dual group and are orthogonal. The old quadratic character is nonzero at precisely \(\ell-1\) arguments. The covering \([\bar\delta]\) preserves normalized Haar measure, and its pullback preserves the displayed pointwise metric since \(|\bar\delta|^2=\ell\). Thus
\[
 \|P_d\|_d^2=|\kappa_d|^2(\ell-1)\|P_h\|_h^2 .
\]
The actual fourth-derivative calibrations are \(\kappa_{137}^2=-1/\delta_{137}\) and \(\kappa_{219}^2=-4/\delta_{73}\). Taking complex absolute values gives respectively \(1/\sqrt{137}\) and \(4/\sqrt{73}\) for \(|\kappa_d|^2\).

The \(h=1\) expansion of R42 has its one theta coordinate \(1/\theta_0\). The one-dimensional Gaussian integration in R164's Eisenstein supplement therefore yields \(\theta_0^2\|U\|_1^2=1/\sqrt2\). For \(h=3\) the two half-characteristics are \(1/2\). In the normalized finite coordinates the vector is a multiple of \(v(j)=\chi_{-3}(j)\). Indeed the theta expansion indexed by \(j+3/2\) includes \((-1)^j\); reflection on the argument takes the summand \(j\) to \(-j-3\), introducing a minus sign. Global evenness of \(P_3\) makes the finite vector odd, a one-dimensional space. The multiplier is \(S^{-1}\) since \(P_3(0)=1\), where
\[
 S=\sum_{j\in\mathbf Z}\chi_{-3}(j)(-1)^j e^{-\pi(j+3/2)^2/3}
  =\sum_{n\in\mathbf Z}\chi_{12}(n)e^{-\pi n^2/12}=2\eta(i).
\]
For the second expression set \(n=2j+3\) and compare residues modulo 12. The last equality is Euler's pentagonal theorem for the usual Dedekind eta function. At \(i\), the positive theta constants satisfy \(\theta_2=\theta_4=2^{-1/4}\theta_0\) and \(2\eta^3=\theta_2\theta_3\theta_4\), so \(S=\sqrt2\,\theta_0\). The squared Euclidean norm of the finite coordinate vector is now \(2/S^2\). The same Gaussian integral gives \(\theta_0^2\|P_3\|_3^2=\theta_0^2(2/S^2)/\sqrt6=1/\sqrt6\). Substitution in the signed means proves the two stated constants.

## 2. The Serre–Tate measure of the fixed middle form on its original CM mark

Use the fixed modular form \(f=T_d^\circ\) of the Eisenstein decomposition, the point on \(E_0=\mathbf C/\Omega(\mathbf Z+i(4D)^{-1}\mathbf Z)\), and its original level and algebraic differential \(\omega_0\). Here \(D=137\cdot219,\ d=137,219,\ c=4D/d,\ \kappa=(2\sqrt2 i)^{-1}\). Fix an allowed ordinary split prime \(p=\pi\bar\pi\), with \(\pi\) the actual connected CM root. R43 constructed the bounded one-variable Jacobi measure \(\mu=\mu_{d,p}\); write \(e=e_d\) for its signed-square factor and \(\Omega_p\) for its formal period. If \(\iota:\widehat{\mathbf G}_m\to\widehat E_1\) is its defining trivialization, then \(z_E(\iota(T))=\Omega_p\log(1+T)\).

Transport \(\iota\) through the original prime-to-\(p\) quotient \(E_1\to E_0\). The quotient pulls \(\omega_0\) back to \(dz_E\). Thus at the resulting Igusa point \(x_0\) we have \(\omega_{\mathrm{can}}=\Omega_p^{-1}\omega_0\). Use the Serre–Tate coordinate \(t\) attached to this point and its canonical principal polarization, with the canonical lift at \(t=1\). Let \(\nu_{f,x_0}\) be the bounded measure whose Amice transform is the \(t\)-expansion of \(f\) there. Then
\[
 \nu_{f,x_0}=\kappa^{-1}e\Omega_p\,( (x,y)\mapsto cxy)_*(\mu\otimes\mu).
 \tag{1}
\]
For every \(n\ge0\), its genuinely \(p\)-depleted algebraic CM derivative is
\[
 (\mathcal D^n f^{[p]})(E_0,\omega_0)
 =\left(1-\frac{(p/d)}{\bar\pi}
             \left(\frac{p}{\bar\pi^2}\right)^n\right)^2
    (\mathcal D^n f)(E_0,\omega_0).
 \tag{2}
\]
Here \(\mathcal D\) uses the CM splitting, \(f^{[p]}=(1-VU)f\), and the level structure is understood on both sides. The comparison includes the first two bad Euler primes of the fixed modular oldforms through the entire \(f\).

**Integral frame and all moments.** The \(t\)-expansion measure has moments \(\Theta^n f(x_0)\), where \(\Theta\) is the Katz operator. One can use [Castella–Hsieh, *Heegner cycles and \(p\)-adic \(L\)-functions*, Math. Ann. 370 (2018), §3.1, Lemma 3.1](https://web.math.ucsb.edu/~castella/HeegnerCycles-print.pdf) and the identity of the Katz operator with \(t\,d/dt\) in the normalized Serre–Tate coordinate. An exact reference for the invariant differential and the differential operator in \(q\)-expansions is [Bertolini–Darmon–Prasanna, Duke Math. J. 162 (2013), §1.3](https://www.math.mcgill.ca/~darmon/pub/Articles/Research/51.BDP1/duke-publishedversion.pdf). In R164's algebraic formula for \(T_d^\circ\), the weight of \(\mathcal D^n f\) is \(1+2n\). Evaluation at \(\omega_{\rm can}\) therefore gives
\[
 (\Theta^n f)(x_0)
 =\kappa^{-1}\Omega_p^{1+2n}c^n A_{d,n}.
\]
R43 gives \(A_{d,n}=e(P_d^{(n)}(0))^2\) and \(\int x^n\,d\mu=\Omega_p^nP_d^{(n)}(0)\), also at \(n=0\). These are precisely the moments of the right side of (1). Bounded measures on \(\mathbf Z_p\) are determined by their moments, since the ordinary monomials span the binomial polynomials over \(\mathbf Q_p\), and the latter span a dense subspace of the continuous functions. Thus (1) keeps the genuine measure, including its finite-character specializations.

**Depletion.** On this Serre–Tate measure, \(1-VU\) restricts to \(\mathbf Z_p^\times\). For a direct moment check use \(\Theta^{(p-1)p^s} f\longrightarrow f^{[p]}\). The \(q\)-expansions converge uniformly because every unit integer to the indicated power is \(1\bmod p^{s+1}\), and every multiple of \(p\) contributes zero in the limit. The integral \(q\)-expansion principle, also after applying any fixed \(\Theta^n\), gives the claimed indicator on moments at \(x_0\). Since \(c\) is a unit, (1) restricts to pairs of units in the original Jacobi measure.

The annular identity recalled in R87 is a relation between genuine residue masses. In the R43–R87 notation it says \(\bar\pi m_{pa,j+1}=(p/d)\,m_{\bar\pi^2a,j}\) for every \(a\bmod p^j\), using the unit image of \(\bar\pi\) at the study place. Passing from locally constant functions to powers gives
\[
 \int_{p\mathbf Z_p} x^n\,d\mu
   = \frac{(p/d)}{\bar\pi}
       \left(\frac{p}{\bar\pi^2}\right)^n
       \int_{\mathbf Z_p}x^n\,d\mu .
\]
Subtract this expression on each leg of (1), then return from the canonical to the algebraic differential. This proves (2), with no division by a possibly zero CM value.

For a continuous finite-order character \(\chi\) on \(\mathbf Z_p^\times\), and for \(\ell(x)=\log\langle x\rangle/\log(1+p)\), (1) gives the series identity
\[
 \int_{\mathbf Z_p^\times}\chi(z)(1+S)^{\ell(z)}d\nu_{f,x_0}(z)
 =\kappa^{-1}e\Omega_p\,\chi(c)(1+S)^{\ell(c)}
 \left(\int_{\mathbf Z_p^\times}\chi(x)(1+S)^{\ell(x)}d\mu(x)\right)^2.
\]
This is the multiplicative product of the two same-orientation Jacobi measures determined by the original middle coefficients. R43's toric autocorrelation uses the inverse orientation on one leg. At the principal character it gives the same order at \(S=0\). The measure identities place the full principal vanishing at this specified CM mark. They give no independent nonvanishing at a varying study prime.
