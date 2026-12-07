# R165 — One marked weight-one CM cusp form for each original unary Mellin series

Let \(d=137,219\), \((h,\ell)=(1,137),(3,73)\), \(d=h\ell\). Put \(C_d(z)=P_h(\bar\delta z)\), where \(P_1=U\), \(P_3=U(z)U((1+i)z)\) and \(\delta=11-4i,3-8i\), respectively. On the square torus with the real period \(\Omega\), choose \(S=\Omega/\delta\) in \(I=E[\delta]\). R136/R139 calibrate the full actual section as
\[
 P_d=\kappa_d\sum_{j\bmod\ell}(j|\ell)\mathcal T_{jS} C_d .
\tag{1}
\]
Here \(\kappa_d=P_d^{(4)}(0)/D_z^4(\sum_j(j|\ell)\mathcal T_{jS} C_d)(0)\), and the known values are \(P_d^{(4)}(0)=32640,-23040\), \(\kappa_d^2=-1/\delta,-4/\delta\). In (1) the fourth derivative is that of the entire section; it equals the corresponding derivative of its ratio to the origin-normalized \(B_0=P_h(\delta z)\), because the ratio vanishes to order four.

Let \(i_\ell=37,46\) be the image of \(i\) modulo \(\delta\). Define the quadratic Hecke character \(\eta_\delta((z))=(z\bmod\delta|\ell)\) on ideals prime to \(\delta\), extended by zero on other integral ideals. Every Gaussian unit is a square modulo \(\delta\), so this is well-defined, primitive of conductor \((\delta)\), and of infinity type zero. Its conjugate has conductor \((\bar\delta)\); hence they are distinct. The classical primitive Hecke theta series
\[
 G_\delta(\tau)=\sum_{0\ne\mathfrak a\subset\mathbf Z[i]}
          \eta_\delta(\mathfrak a)e^{2\pi i N\mathfrak a\,\tau}
\]
is a holomorphic cuspidal eigenform of weight one, level \(4\ell\) and nebentypus \(\chi_{-4}\chi_\ell\), corresponding to \({\rm Ind}_{G_K}^{G_{\bf Q}}\eta_\delta\). In particular this normalization counts the conjugate prime over \(\ell\) in the sum. We use the classical theta-series theorem for a primitive imaginary quadratic Hecke character and the conductor-discriminant formula; the weight, level and character normalization are recalled in [Stubley, J. Théor. Nombres Bordeaux 35 (2023), §2.3](https://www.numdam.org/item/10.5802/jtnb.1242.pdf). Cuspidality follows from η_δ≠η_δ^c, as in the imaginary-quadratic induction recalled in [Betina–Dimitrov, J. Théor. Nombres Bordeaux 33 (2021), p. 707](https://www.numdam.org/item/10.5802/jtnb.1176.pdf).

With \(V_jf(\tau)=f(j\tau)\), put
\[
 {\cal B}_{137}=1-2V_2+2V_4,\qquad
 {\cal B}_{219}=(-1+2V_4)(-1+3V_9)/2 .
\]
Let \(u=-(4i_\ell h)^{-1}\bmod\ell\), represented by \(112,16\). Define the fixed cusp form on a common lowered congruence subgroup by
\[
 {\cal G}_d(\tau)=\frac{4\kappa_d}{\sqrt{2h}}\,
          ({\cal B}_dG_\delta)(\tau+u/\ell).
\tag{2}
\]
Thus the phase multiplies the coefficient of the *final* index \(n\) by \(e^{2\pi i u n/\ell}\). The two Euler polynomials are taken before this translation. They retain the complete ternary mark. Rational translation and degeneracies keep the same cuspidal automorphic representation. For example one may evaluate on the common principal group obtained by intersecting the \(\Gamma_1(4\ell j)\) conjugates by the indicated rational translations, for the finite list of degeneracies \(j\).

**The Fourier identity.** In the global analytic coordinates \(Z_1,Z_2\), use the exact product \(P_d(Z_1)C_d^c(Z_2)=P_d(Z_1)P_h(\delta Z_2)\); superscript \(c\) conjugates coefficients. On \((Z_1,Z_2)=(\Omega w,\Omega\bar w)\) the metrized function is
\[
 e^{-\pi d|w|^2}\,P_d(\Omega w)\overline{C_d(\Omega w)}.
\]
Expand it in the unit torus characters \(e^{2\pi i(rx+sy)}\), \(w=x+iy\), with coefficient \(\theta_0^{-2}c(r,s)e^{-\pi(r^2+s^2)/(2d)}\). Then
\[
                 {\cal G}_d(\tau)=\sum_{r,s}c(r,s)q^{r^2+s^2} .
\tag{3}
\]
Here \(\theta_0=\theta_3(i)\). To prove the formula, use the R164 Eisenstein supplement's two-point Gaussian integration, bilinear in the two section coordinates. The Weyl expectation is now \(\sum v_P(j)\overline{W(r,-s)v_C(j)}\), times the dyadic sign of that supplement and the same metric constant. The physical displacement has real and imaginary numerators \((x',y')=(-s,r)\). In the split \(\ell\)-model set \(a=x'+i_\ell y'\), \(b=(x'-i_\ell y')/(2i_\ell h)\); the midpoint lift is \(W(a,b)v(j)=e^{2\pi i b(j-2^{-1}a)/\ell}v(j-a)\). This conversion preserves the localized commutator and inversion. Thus it identifies the actual geometric odd lifts, since a remaining scalar character with both odd and quadratic order is trivial.

The marked kernel \(I\) is the \(b=0\) translation axis and the dual kernel is \(a=0\). The reference \(C_d\) is fixed by the latter's canonical translations, hence its split vector is concentrated at \(j=0\). The \(a\)-coordinate of \(S\) is \(h\bar\delta\bmod\delta\), because \(dS/\Omega=h\bar\delta\). Its Legendre symbol is \(+1\) in both cases: its residue is \(22\bmod137\) or \(18\bmod73\), both squares. Therefore (1) gives \(v_P(j)=\kappa_d\chi(j)v_C(0)\) in this factor, with exactly the same vector at every other primary factor. The cross expectation, relative to the squared norm of \(C_d\), is \(\kappa_d\chi(a)e^{-2\pi i ab/(2\ell)}\), with \(ab/2\) calculated in \(\mathbf F_\ell\). Since \(\chi(i_\ell)=1\), its first factor is the actual \(\chi(r+i_\ell s)\); the phase is \(e_\ell(u(r^2+s^2))\). For \(\ell\mid r+i_\ell s\) the cross expectation is zero, including the zero vector. The characteristic at 2 still has signs \(+,-,+\) for norm valuations \(0,1,\ge2\) at \(d=137\), and \(-,-,+\) for \(d=219\). At 3 for \(d=219\) the odd vector occurs in both factors, by (1) and R139; its normalized expectation is \(-1/2\) at nonzero vectors and 1 at zero. The actual reference scale is \(\theta_0^2\|C_d\|^2=1/\sqrt{2h}\), by Haar pullback and the [R164 absolute-means calculation](R164-second-supplement-absolute-means-and-the-original-serre-tate-measure.md).

Sum over \(r+is\) of a fixed norm. Passing to ideals contributes exactly four equal terms. The ramified 2 Euler factor before the signs has local series \(1/(1-\eta_\delta(1+i)X)\), with \(\eta_\delta(1+i)=+1,-1\) in the respective rows. The norm signs give \(1-2X+2X^2\) in the first case and \(-1+2X^2\) in the second, after clearing this respective Euler factor. In the second row the inert 3 factor is \(1/(1-\eta_\delta(3)X^2)\) with \(\eta_\delta(3)=+1\); the old ternary signs multiply it by \((-1+3X^2)/2\). This proves (2)–(3), retaining the Weyl sign, the reference scalar and the two old axes.

**The original ordinary measure on the CM formal disk.** Put \(\tau_d=i/(4d)\), \(E_0=\mathbf C/\Omega(\mathbf Z+\tau_d\mathbf Z)\); let \(\phi:E_1\to E_0\) be the lattice quotient of degree \(4d\), with \(\phi^*\omega_0=dz\). Use precisely the marked cusp-theoretic level from (2). Set \(b=1/(2\sqrt2 i)\). Radial differentiation of (3) on the real plane, followed by removal of the same Gaussian factor as in R164, gives
\[
 (\mathcal D^m{\cal G}_d)(E_0,\omega_0)
 = b^{-1}4^m P_d^{(m)}(0)\delta^m P_h^{(m)}(0), \qquad m\ge0 .
\tag{4}
\]
Indeed the Gaussian radial differentiation has scalar \(-\pi^2/\Omega^2\) per derivative for the unit-period Fourier basis; undoing the factor \(e^{-\pi d Z_1 Z_2/\Omega^2}\) contributes the weight-one correction \(-1/(4\pi\Im\tau_d)\). Passing from the analytic weight \(1+2m\) to the de Rham frame gives exactly (4), using \(\theta_0^4=2(\Omega/\pi)^2\). This is a value on a single marked CM curve.

For a sufficiently large split ordinary study prime and its original embedding \(K\to\mathbf Q_p\), take R43's one common isomorphism \(\iota:\widehat{\mathbf G}_m\to\widehat E_1\), \(z_E\iota=\Omega_p\log(1+t)\). On \(E_0\) take the Igusa frame \(\phi\iota\); it is integral since \(p\nmid4d\). The invariant differential at that Igusa point equals \(\Omega_p^{-1}\omega_0\), by pullback to \(\widehat{\mathbf G}_m\). Choose the canonical Serre–Tate parameter using this trivialization and its polarization-dual, so the Katz operator \(\Theta\) acts on its expansion as \((1+t)\partial_t\). R164's ordinary CM comparison and (4) give the moments of the full bounded Serre–Tate measure \(\nu_d\) of \({\cal G}_d\) as
\[
 \int n^m d\nu_d(n)=b^{-1}\Omega_p(4\delta)^m
              \left(\int x^m d\mu_d\right)\left(\int y^m d\mu_h\right).
\]
Thus as measures on \(\mathbf Z_p\),
\[
 \nu_d=b^{-1}\Omega_p[4\delta]_*(\mu_d *_\times\mu_h),\qquad
 \mathcal M_{\nu_d}(T)=b^{-1}\Omega_p(1+T)^{\ell_p(4\delta)}
                           M_d(T)M_h(T).
\tag{5}
\]
Here \(*_\times\) is multiplicative pushforward, and in the second formula all measures are restricted to units and projected to the principal group, with \(\ell_p(x)=\log\langle x\rangle/\log(1+p)\). Equal moments imply equal integrals of all binomial polynomials and hence equality of bounded measures by Mahler's theorem. The second formula also describes the actual \(p\)-depletion; extraction of unit moments is the \(q\)-expansion operation \(1-VU\) in the ordinary Katz tower. By R132/R134, \(M_h(0)=1-\epsilon_h/\bar\pi\), where \(\epsilon_1=1,\epsilon_3=(p/3)\). This is a \(p\)-unit at the sufficiently large split primes in question because the Frobenius trace of \(E_h\) is nonanomalous (full rational 2-torsion and the Hasse bound). In particular (5) has exactly the augmentation order of the original \(M_d\), and its first coefficient differs from \(M'_d(0)\) by the displayed fixed-prime unit. This includes all principal wild characters, without assuming nonvanishing of the first coefficient.

**Horizontal old marked curve.** For the unshifted degeneracy the actual mark in the eigenform expression is
\[
 \tau'=\frac{4hu+i}{4h\ell}.
\]
Writing \(A=4hu\), the polynomial \((4h\ell)^2X^2-2A(4h\ell)X+(A^2+1)\) has content precisely \(\ell\): its last coefficient is a unit at the primes dividing \(4h\), while \(A\equiv i_\ell\not\equiv0\bmod\ell\). Its primitive discriminant is \(-4(4h)^2\). Thus \(\operatorname{End}(\mathbf C/(\mathbf Z+\tau'\mathbf Z))=\mathcal O_{4h}\). In the axes \((\delta,\bar\delta)\) its local lattice at \(\ell\) is \((\ell^{-1}\mathbf Z_\ell,\mathbf Z_\ell)\), since \(A+i\) is a unit in the first factor and divisible by \(\bar\delta\) in the second. The old point \(1/\ell\) lies on the \(\bar\delta\)-axis. In particular \(a+bi\) acts on this level mark through \(a-i_\ell b\). The degeneracies \(2^e 9^j\tau'\) (\(e=0,1,2\), \(j=0\) or \(j=1\) in row 219) keep this local direction. Their conductor at 2 is \(2^{2-e}\); at 3 in the 219 row it is 3 for both \(j=0,1\) (the local imaginary cyclic lattice has relative exponent \(-1\) or \(+1\)). There is no conductor elsewhere. Thus the respective ring-class numbers among these evaluations are \(2,1,1\) or \(8,4,2\).

The baseline toric Hecke character with this finite old orientation and the original elliptic factors, in arithmetic \(L\)-function convention, is \(\lambda_m=\psi_h^{2m+1}\operatorname{Nm}^{-m}\eta_{\bar\delta}^{-1}\) for \(4\mid m\), up to inverting the convention for the period functional. On the CM base change \(G_\delta\) has characters \(\eta_\delta,\eta_{\bar\delta}\); their products with \(\lambda_m\) are \(\psi_d^{2m+1}\operatorname{Nm}^{-m}\) and \(\psi_h^{2m+1}\operatorname{Nm}^{-m}\). This uses \(\eta_\delta\eta_{\bar\delta}=\chi_\ell\circ\operatorname{Nm}\), including its primitive conductor interpretation. At \(m=0\) the character has infinity type \((1,0)\) and the factors are the actual two elliptic characters. This character calculation identifies the representation and its candidate toric twist. Formulas (4)–(5) themselves use a marked CM point. A full toric period additionally requires the finite CM orbit sum and its local type, even when its ring-class orbit is small. No finite-character adjoint Stark formula supplies the original first derivative merely from (2).
