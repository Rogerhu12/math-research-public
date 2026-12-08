# The divided difference of the two original theta sections and its ordinary distribution

Use the fixed curve \(E:y^2=x^3+1\), the invariant differential \(\omega=dx/(2y)=dz\), and the Weierstrass sigma function for its period lattice \(\Lambda\). Put \(d=72\). On the smaller common frame take the two sections
\[
 g_i(z)=\sigma(z)^d P_i(x(z)^3),\qquad r=g_1/g_0.
\]
The polynomials, including the common old normalizations and the physical pullback by \([2]\), are specified in [the complete polynomial comparison and its six-kernel supplement](2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md). In these coordinates \(g_0(0)=1\), \(g_1(z)=7z^6+O(z^{12})\). The simpler formula for the normalized individual factors is in [the six-kernel supplement](2026-12-08-the-six-cm-kernels-of-the-complete-rank-two-section-and-the-norm-of-the-physical-cell-ratios.md). All valuations and ordinary measures below are for sufficiently large primes in the stated ray. A fixed nonzero normalization on either row rescales the corresponding conclusion.

## A fixed section on the product

Every pole of \(r\) is simple. Indeed the zeros of \(g_0\) are the preimages under \([2]\) of the distinct primitive four-torsion zeros of \(G\) and its six zeros in \(E[3]\setminus E[\sqrt{-3}]\). These two sets are disjoint and all preimages are simple in characteristic zero. Cancellation with \(g_1\) can remove poles. Let \(\mathcal B\) be the remaining poles, all of them nonzero old torsion points. Write \(a_T=\operatorname{res}_{T}(r\omega)\). They belong to one fixed number field and \(\sum_{T\in\mathcal B}a_T=0\).

For \(T\in\mathcal B\) choose a complex logarithm with the same notation. Put
\[
 K_T(z,w)=
 \frac{\sigma(z+w-T)\sigma(-T)}
      {\sigma(z-T)\sigma(w-T)} .
\]
Changing the lift of \(T\) cancels by the sigma transformation rule. As a function of the two *displayed* arguments this is a section of the Poincaré line: translation of \(z\) by a period \(\lambda\) gives the multiplier \(\exp(\eta(\lambda)w)\), and the analogous multiplier for \(w\) is \(\exp(\eta(\lambda)z)\). In the present equianharmonic normalization \(\eta(\lambda)=\bar\lambda/A\) with \(A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}\). On either axis \(K_T=1\). Its first \(w\)-derivative on the axis is \(\zeta(z-T)-\zeta(-T)\).

To sum all marks with their actual residues, fix generic \(z,w\) and regard \(t\mapsto K_t(z,w)\) as an elliptic function. Its two poles are \(z,w\), with residues \(+\sigma(z)\sigma(w)/\sigma(w-z)\) and its negative, respectively. Applying the residue theorem to \(r(t)K_t(z,w)\,dt\) and continuing the resulting identity gives
\[
 \sum_T a_T K_T(z,w)=\big(r(w)-r(z)\big)
                       \frac{\sigma(z)\sigma(w)}{\sigma(w-z)} .
\]
Thus the following section keeps both original rows:
\[
 H(z,w)=g_0(z)g_0(w)\sum_T a_T K_T(z,w)
  =\frac{\sigma(z)\sigma(w)}{\sigma(w-z)}
       \big(g_0(z)g_1(w)-g_1(z)g_0(w)\big).                 \tag{1}
\]
The simple polar factor on the diagonal cancels with the alternating numerator. All poles of the individual translated terms cancel there or against the factors \(g_0\) at the fixed old marks. The resulting section is symmetric. Its polarization has matrix \(\left(\begin{smallmatrix}d&1\\1&d\end{smallmatrix}\right)\). The sign on simultaneous lattice translates is the one furnished by the Poincaré prime form; it need not be trivial on the full product lattice. Its evaluations and normal derivatives include
\[
 H(z,0)=H(0,w)=0,\qquad H_w(z,0)=g_1(z),\quad H_z(0,w)=g_1(w),
 \quad H(z,z)=\sigma(z)^2(g_0g_1'-g_1g_0')(z).
                                                               \tag{2}
\]
The principal parts at the poles, the exterior difference of the two sections and the cubical prime form give the construction over the fixed algebraic model. For the local arithmetic assertions it suffices that (1) is a characteristic-zero power series in the fixed de Rham chart with algebraic coefficients; the sigma differential equations verify this directly.

There is a distinction between (1) and a deformation that balances two marks before taking the sum. For distinct \(T,S\) in \(\mathcal B\) move the two simple zeros oppositely and normalize at \(z=0\). The factor multiplying \(g_0(z)\) is
\[
 Q_{TS}=
 \frac{\sigma(z-T+w)\sigma(z-S-w)\sigma(-T)\sigma(-S)}
      {\sigma(z-T)\sigma(z-S)\sigma(-T+w)\sigma(-S-w)} .
\]
This is an elliptic function in each variable. As a function of \(z\) it belongs to the two-dimensional space with simple poles allowed only at \(T,S\). Put
\[
 A_{TS}(z)=\zeta(z-T)-\zeta(z-S)-\zeta(-T)+\zeta(-S).
\]
Since \(Q_{TS}(0,w)=1\), comparing the residue at \(T\) gives exactly
\[
 Q_{TS}=1+A_{TS}(z) B_{TS}(w),\qquad
 B_{TS}(w)=\frac{\sigma(w)\sigma(T-S-w)\sigma(-T)\sigma(-S)}
                  {\sigma(T-S)\sigma(-T+w)\sigma(-S-w)} .
\]
Here \(B_{TS}(0)=0,\ B_{TS}'(0)=1\). This separates the two variables in the balanced construction; the cross term in the polarization of (1) survives summing the individual one-mark sections.

## The original first mixed moment

At a good ordinary split \(p\), take the original formal group map \(\beta:\widehat{\mathbf G}_m\to\widehat E\) with \(\beta^*\omega=\Omega_*dT/(1+T)\). Thus its logarithm coordinate is \(z=\Omega_*\log(1+T)\) as a germ. In formulas with two variables use the same map on both. The genuine physical rows in [the opposite-division Fourier identity](2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md) are \(g_i([2]\beta(T))\) with their fixed old calibrations. Write \(\mu_i\) for the corresponding bounded measures in the calibrations above.

The integral ordinary sigma in this frame is the Mazur–Tate sigma: the ordinary unit-root complement agrees with the reduced CM splitting, whose holomorphic correction vanishes by the order-three automorphism. Its Néron-normalized series has unit linear coefficient in the formal parameter. Equivalently this is the normalization already used to construct \(\mu_i\). For an explicit local proof that (1) gives a bounded two-variable Amice transform, substitute \(z=[2]\beta(X),\ w=[2]\beta(Y)\). The formal substitution \(\sigma(w-z)\) factors as \(Y-X\) times a unit of the completed integral power series ring, since \(w-z\) is the formal elliptic difference, \([2]\) is invertible and the Néron differential frame is a unit. The numerator difference in (1) is integral and vanishes identically modulo \(Y-X\). Division therefore stays integral. The two factors \(\sigma(z),\sigma(w)\) are integral. Fixed scalar denominators are excluded once. Denote the resulting bounded measure on \(\mathbf Z_p^2\) by \(\nu\). Symmetry and (2) give identities of bounded one-variable measures and their moments:
\[
   \int_{\mathbf Z_p}d_y\nu(x,y)=0,\qquad
   \int_{\mathbf Z_p}y\,d_y\nu(x,y)=2\Omega_*\,d\mu_1(x).
\]
In particular for \(\ell(x)=\log_p\langle x\rangle\) on units,
\[
  \int_{\mathbf Z_p^\times}\ell(x)d\mu_1(x)
     =\frac{1}{2\Omega_*}
       \int_{\mathbf Z_p^\times\times\mathbf Z_p}
                          \ell(x)y\,d\nu(x,y).                    \tag{3}
\]
Both the indicator on \(x\) and the unrestricted \(y\)-variable matter. Interchanging \(x\) and \(y\) gives the same number by symmetry.

## The full two-axis distribution in an explicit common ray

We first supply the ordinary scalar for any even one-dimensional degree \(m>0\). Take \(\pi,\bar\pi\equiv1\bmod 6m\), \(a=\pi^k,\ \bar a=\bar\pi^k,\ N=p^k\). The connected place is \((\pi)\). For the even degree-\(m\) line with trivial semicharacter and reduced multipliers, the Heisenberg trace
\(\sum_{v\in E[a]}T_v^{mN}s(\bar a z)=c_m s(a z)\)
has the same scalar for all sections. The proof in the opposite-division Fourier identity up through its norm calculation works for \(m\) even: the old Heisenberg commutant is scalar, the opposite cyclic characters are orthogonal, and \(|c_m|^2=N\). Testing with \(S_T^m\) for a nonzero half period \(T\), the coprime-power rigidification of the complete torsion sum gives \(c_m\in K\). Its valuation at \((\pi)\) is at least \(k\) by the integral zero additive cell; its individual terms outside 2 are integral by the fixed half-period intersection formula. The inert prime 2 is harmless in the norm. Thus \(c_m/a\in\mu_6\).

Two auxiliary sections determine the phase when \(3\nmid m\). The invariant section \(x(z)^{m/2}\sigma(z)^m\) has value one at zero, with all zeros at nonzero three-division. At places over 2 its reduced algebraic values on \(E[a]\) are integral. In detail the normalized multiplication function of \([N]\) for this section is one at \(O\); after potentially good reduction its old zeros are disjoint from \(O\) and from the nonzero prime-to-2 points of \(E[a]\). Evaluating the multiplication function at \(O\) fixes its vertical correction to zero and evaluating at the torsion points gives the assertion by taking the \(N^2\)-th powers. The six-element nonzero orbits have equal reduced values, so \(c_m\equiv1\bmod2\). This leaves only the signs in \(c_m/a\). At places over 3 the half-period test \(S_T^m\) is integral by the same argument with the prime-to-3 old half-period. Cubing the summands gives exactly the summands of \(S_T^{3m}\) in the new trace, including the cubed metric factor. Hence \(c_m^3\equiv c_{3m}\bmod3\). At degree \(3m\) the test \((-y\sigma^3)^m\) has value one, is invariant under all six units and has its zeros at the nonzero two-division points. The same orbit argument at 3 gives \(c_{3m}\equiv1\bmod3\). We used \(\pi\equiv1\bmod6m\) for the Heisenberg commutant through degree \(3m\). Consequently the remaining sign is plus and \(c_m=a\).

For (1) take the further fixed ray enforcing the foregoing congruences for \(m_+=2(d+1)=146,\ m_-=2(d-1)=142\), as well as the original level. The isogeny \(J(u,v)=(u+v,u-v)\) pulls the polarization to the product of these even degrees. Its pulled-back semicharacter is trivial: the cross sign is \((-1)^{\langle\lambda+\eta,\lambda-\eta\rangle}=1\), using the integral lattice alternating pairing. The kernel of \(J\) has order four, prime to \(p\); thus both connected and opposite \(p^k\)-subgroups are carried bijectively to themselves. The proved trace for \(m_+\) and \(m_-\) applies to every finite sum of exterior sections, and therefore to \(J^*H\). Pullback commutes with the reduced translations when the corresponding polarizations are used. Period phases may equivalently be handled by using even lifts of all odd-primary torsion points, which make the semicharacter trivial on each chosen isotropic component. Injectivity of pullback gives the full two-axis scalar \(a^2\) for \(H\). Equivalently one may first perform the following disk identity on the separated \(J\)-coordinates, where it is the product of the two one-variable identities, then make the invertible \(\mathbf Z_p\)-linear change of both Amice variables. The simultaneous \([2]\) of the physical frame likewise preserves the scalar disk and commutes with its dilation.

With \(\lambda_k=(\pi/\bar\pi)^k\), the integral identity is
\[
 \left.\nu\right|_{p^k\mathbf Z_p\times p^k\mathbf Z_p}
    =\bar\pi^{-2k}[(x,y)\mapsto(\lambda_k x,\lambda_k y)]_*\nu.   \tag{4}
\]
This states a simultaneous disk restriction. At a one-axis translate, differentiating a Poincaré factor in the \(w\)-direction would multiply the value \(H(z+v,0)\), which vanishes identically for every \(v\). Any \(w\)-linear shear of the first coordinate similarly multiplies \(H_z(z+v,0)=0\). Thus restriction of the first normal derivative to a first-axis Fourier trace gives the trace of \(g_1\) itself. This also follows immediately by first applying the identity of marginal measures preceding (3).

Finally interpret \(\ell\) on a single shell by removing the power of \(p\) from its argument. For each \(k\), the coefficient of \(k\log_p(\pi/\bar\pi)\) obtained by differentiating the scalar dilation on the image of \(\mathbf Z_p^\times\times\mathbf Z_p\) in (4) is proportional to
\[
 \int_{\mathbf Z_p^\times\times\mathbf Z_p}y\,d\nu
       =2\Omega_*\,\mu_1(\mathbf Z_p^\times)=0.
\]
The last equality uses the original one-axis Euler identity and \(g_1(0)=0\). This computation avoids integration of an unbounded weight at the origin. The nonzero logarithm furnished by the norm of an individual elliptic-unit product has a different mass: that norm gives \(\prod_{0\ne Q\in E[\bar a]}\rho(Q)=\bar a^{144}\) by comparing the leading terms at \(O\); dividing successive layers gives \(\bar\pi^{144}\) at every primitive layer. Formula (3) retains the original reference and logarithm of the multiplicative label. The divided difference and its exact distribution leave its nonvanishing at infinitely many ordinary study primes open.
