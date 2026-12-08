# Continuous radial-flux observations for the complete material inverse

**Proved observation identity and regularity statement.** At the R607 field use the original compact type-fixed material operator and its complete R608 realization. A radial flux at an arbitrary material time is an explicitly bounded field observation on H1, plus explicit source and scalar-column integrals. No point evaluation of an arbitrary H1 derivative is used. Together with the true finite projected equation, these observations recover the radial first and second derivatives of an actual finite-angular solution.

The identity preserves all continuous radial functions. It is a means of measuring the remaining strong response; no sufficiently small numerical eight-jet bound, full exterior-angular inverse or nonlinear solution is asserted here.

## The actual coefficient matrices

Let P be orthogonal projection in normalized physical angle onto the frequencies 3j, |j|<=354. Work in the whole real trigonometric space first, then restrict to the even field parity and corresponding odd angular flux. In particular angular differentiation commutes with P. Write
\[
 A=-C W^{-3/2},\quad E=M W^{-3/2},\quad
 D=-W^{-3/2}(X-\chi F/C),\quad
 V=-w^2(2K W^{-3/2}+3F W^{-5/2}).
\]
These are the actual [physical columns](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md), with X and C the two unit Hessian entries. On an interior interval the scalar equation reads
\[
 \int(Ah_\tau+Eh_\theta)\phi_\tau+
      (Eh_\tau+Dh_\theta)\phi_\theta+Vh\phi
   =\int f_P\phi_\tau+f_A\phi_\theta+f_V\phi.                \tag{1}
\]
Angular integrations use dtheta/(2pi). The equation is tested against all radial H1 functions with compact interior support and angular values in ran P. The two actual polar maps, gauges and finite parameter rows determine the global R608 solution and are never discarded in using (1).

Parameters may be included on the left as their original three weak densities, or moved to the right as
\[
 f_\bullet^{\rm eff}=f_\bullet-\sum_\nu c_\nu b_{\nu,\bullet}.
\]
The c coordinates here are 16 eta, kappa and, when the original control is included, xi. Use the full physical columns, including the held-field part of the xi column. Their polar/mean effects remain in the global inverse and their complete coefficients remain in this effective source.

On the real material annulus the matrix
\[
 A_P(\tau)=P A(\tau,\cdot)P\big|_{\operatorname{ran}P}
\]
is positive. A safe common lower bound is A_P > .0123 I. Indeed the physical-column proof gives |W|<7.278 and -C>.242 on the output support. The [compact cutoff](2026-12-08-e68bc6c3-R594-compact-output.md) is one throughout both turning circles and the negative band. Its complement is in the two positive pieces, where [R614](../results/R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md) gives -C>.4723 after the actual field changes. Thus A>.242/7.278^(3/2)>.0123. The last strict inequality follows by squaring its positive rational sides. Restricting multiplication by a positive function to this finite subspace preserves its lower bound. Local, sharper bounds can be used independently on each time interval.

## Exact bounded observation of the flux

Define the projected effective radial and angular fluxes
\[
 p=P(Ah_\tau+Eh_\theta-f_P),\qquad
 q=P(Eh_\tau+Dh_\theta-f_A).
\]
Equation (1) gives, in distributions with values in ran P,
\[
 p_\tau=-\partial_\theta q+P(Vh-f_V).                     \tag{2}
\]
If h belongs to H1 and the three source densities belong to L2, with angular derivatives of f_A in L2, the right side belongs to L2. For finite angular P it is enough that P f_A is L2: its angular derivative is bounded on this finite-dimensional space. Coefficients are bounded. Consequently p belongs to H1 in time and has an actual continuous time trace. This is a statement about the solution flux; the derivative trace of a generic H1 function does not follow.

Take a fixed interval I=[a,b], an integrable real function psi with integral one and psi in L2(I), and t in I. Put
\[
 \Psi(s)=\int_a^s\psi(r)\,dr,\qquad
 k_t(s)=\Psi(s)-{\bf1}_{s>t}.
\]
The fundamental theorem for this H1 vector p gives
\[
 p(t)=\int_I\psi(s)p(s)\,ds+\int_I k_t(s)p_\tau(s)\,ds.    \tag{3}
\]
For t in the interior, k has zero endpoint values and distributional derivative psi-delta_t. At a or b use the one-sided continuous limit of (3); a boundary value of k need not be set to zero by hand.

For any real trigonometric zeta in ran P, integrate the angular derivative in (2). The resulting exact identity is
\[
 \langle p(t),\zeta\rangle=Y_{t,\psi,\zeta}(h)
                         -R_{t,\psi,\zeta}(f),            \tag{4}
\]
where the field observation has the three weak densities
\[
 \begin{split}
 Y_P&=\psi A\zeta+k_t E\zeta_\theta,\\
 Y_A&=\psi E\zeta+k_t D\zeta_\theta,\\
 Y_V&=k_t V\zeta,
 \end{split}                                             \tag{5}
\]
and
\[
 R(f)=\int_I\{\psi f_P\zeta+
                   k_t(f_A\zeta_\theta+f_V\zeta)\}.        \tag{6}
\]
The angular projections of (5) can be taken before evaluation, since h and its derivatives have finite angular support. Both Fourier signs, all retained intermediate interactions and the mean are present. There is no assumption that multiplication by A,E,D preserves the angular subspace.

Each density in (5) is in L2; hence Y is a bounded functional on the full continuous material H1 space. Its finite jump at t is admissible. No radial derivative of k or of a model radius is required in pricing this H1 observation. In (6) use the actual effective source with all scalar coordinates; alternatively add the three explicit scalar observations R(b_nu)c_nu to Y before applying a product-space bound.

For psi=1/(b-a), the functions in (5) are especially simple. Writing l=b-a,
\[
 \|\psi\|_2^2=1/l,\qquad
 \|k_t\|_2^2=((t-a)^3+(b-t)^3)/(3l^2),\qquad
 \int_I\psi k_t=(t-(a+b)/2)/l.                            \tag{7}
\]
All interval intersections and these three quadratic moments are exact rational functions of the chosen time endpoints. Retaining the cross term in (7), or retaining the actual signed density (5), is allowed. Replacing them by independent absolute bounds is only an optional upper estimate.

## Use of the two-sided source comparison

The [complete phase-system proof](../results/R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md) gives the common-weight diagonal bound for two field covectors. For a trial a in the R608 product space let e=f-Ba, with its two actual scalar/gauge coordinates e_c. If Y has zero scalar coordinates, write Gamma_Y and Gamma_e for the square roots of the complete common quadratic costs, including the continuous derivative complement. Then
\[
 |Y(B^{-1}f)-Y(a)|
 \le \Gamma_Y\Gamma_e+
     K_0\|e_c\|\,\|Y\|_{(H^1)^*},\qquad K_0=4094536292.  \tag{8}
\]
If the observation has scalar coordinates, keep all four scalar port terms of the same proof. In particular an explicit metric-column contribution in (6) is not silently assigned zero cost. The R618 identity can instead use separate certified bounds for the actual scalar coordinates.

For a representation by a retained P6 part and its continuous complement, the ordinary observation cost in (8) may be bounded by 2.533 E_Y+Z_Y. Its common cost must use its actual installed weights and full complement, not just a matrix center. Formula (5) supplies an explicit covector for this computation. A transposed trial q can improve the measurement further by
\[
 Y(B^{-1}f)=Y(a)+e(q)+(Y-B^*q)(B^{-1}e).
\]
Both reference application errors and both complementary terms then belong to the last residual pair. This formula changes the measured observation without recomputing the original field or changing the equation.

For the original-control response h=h_f-xi h_g, use the corresponding two signed source pairs or the safe combined cost Gamma_f+|xi|Gamma_g. The same actual trial and scalar-port conventions must be used in (4)--(8). The small five reference responses alone are not substituted for the true R608 inverse response.

## Recovery of the two radial derivatives

At every time where f_P has a continuous representative,
\[
 h_\tau=A_P^{-1}\{p+P f_P-P(Eh_\theta)\}.                 \tag{9}
\]
Thus the measured flux and the separately measured angular derivative recover h_tau in the finite angular space. The inverse in (9) is the full positive matrix A_P; replacing it by pointwise multiplication by 1/A would in general be wrong. One can use the .0123 bound, interval matrix inversion, or source-specific positive quadratic forms.

For the second derivative suppose A_tau,E_tau,D_theta and V are continuous, f_P is C1 in time, and the required angular source derivatives are continuous. Differentiating (9) and using (2) gives
\[
 \begin{split}
 A_P h_{\tau\tau}={}&-\partial_\theta P(Eh_\tau+Dh_\theta-f_A)
             +P(Vh-f_V)+P(f_{P,\tau})\\
            &-P(A_\tau h_\tau)
             -P(E_\tau h_\theta+E h_{\tau\theta}).         \tag{10}
 \end{split}
\]
The right side uses h,h_theta,h_thetatheta, h_tau,h_tautheta and the stated true source derivatives. It does not differentiate D in time and does not use any uncontrolled third pure radial derivative of the base field. Since A_P remains positive, (10) gives the actual h_tautau.

These regularity hypotheses hold for the R607 coefficient realization on each original piece and across its C2 joins: C_tau uses v_tauthetatheta and v_tautau, M_tau uses v_tautautheta, and all further angular derivatives are provided by the actual angular-analytic C2 field. The required coefficients therefore agree at the joins. The real physical Gauss source can be represented with zero radial-test density, apart from its explicit parameter columns; those columns have the required radial derivative. For a chosen C2 trial, its residual radial-test density has the same regularity. Hence the finite-angular actual solution has a C2 annular representative. This assertion does not by itself match it to full polar solutions in every exterior angular order.

Finally put u=(log w)_tau. The physical Hessian components of the scalar field change are exactly
\[
 H_{ss}=(h_{\tau\tau}-u h_\tau)/w^2,\quad
 H_{s\theta}=(h_{\tau\theta}-u h_\theta)/w^2,\quad
 H_{\theta\theta}=(h_{\theta\theta}+u h_\tau)/w^2.
\]
Together with h, h_tau/w, h_theta/w, h_tau/w^2 and h_theta/w^2 these are the eight physical slots. Use the actual local w,u bounds, including the small polar-cut radii. Add the independent metric and held-field changes when measuring the complete geometric response. Equations (4)--(10) provide a continuous radial route to those slots; numerical costs for the full response and the whole nonlinear neighborhood remain to be supplied.

## Radial Hessian from the Codazzi identities

Let \(p=v_\tau,\ a=v_\theta,\ J=W^{-3/2},\ L=2K+3F/W\) and \(D_0=-JX\). The following computation uses the actual field \(v\) in the complete R618 response at R607. Set \(G=\chi JF/C\) on the support of the cutoff and set \(G=0\) off that support. Then \(D=D_0+G\) and \(V=-w^2JL\). In conformal time \(u=(\log w)_\tau\) and \(u_\tau=-w^2K\). The definitions of the Hessian entries give
\[
 C_\tau=M_\theta+u(X-C)-Kp,\qquad
 M_\tau=X_\theta-2uM+Ka .
\]
For example, \(M=(v_{\tau\theta}-u a)/w^2\), \(C=(v_{\theta\theta}+up)/w^2-1\), and \(X=(v_{\tau\tau}-up)/w^2-1\). Differentiating \(W=2v-(p^2+a^2)/w^2\) gives \(W_\tau=-2(pX+aM)\) and \(W_\theta=-2(pM+aC)\). Consequently
\[
 \begin{aligned}
 -J_\tau C+J_\theta M &=-3Jp(XC-M^2)/W,\\
 -J_\theta X+J_\tau M &=-3Ja(XC-M^2)/W .
 \end{aligned}
\]
Insert \(XC-M^2=KW+F\) and use \(A=-JC,\ E=JM\). In the first-order coefficients of (10) the two Codazzi terms cancel in the following combinations.
\[
 A_\tau+E_\theta=-J\{u(X-C)+Lp\},\qquad
 (D_0)_\theta+E_\tau=-J(2uM+La).
 \tag{11}
\]
In physical Hessian components this gives the following entire finite-angular identity:
\[
 \begin{aligned}
 A_P H_{ss}
   ={}&P\!\left[-2E H_{s\theta}-D_0 H_{\theta\theta}
          +JL\!\left(\frac{p h_\tau+a h_\theta}{w^2}-h\right)\right]\\
      &+\frac{P(f_{P,\tau}+\partial_\theta f_A-f_V)
           -\partial_\theta P(Gh_\theta)}{w^2}.
 \tag{12}
 \end{aligned}
\]
Indeed, \(w^2(AH_{ss}+2EH_{s\theta}+D_0 H_{\theta\theta})\) has first-order terms \(u(D_0-A)h_\tau-2uE h_\theta\), which cancel the two \(u\)-terms of (11) after substitution in (10). All source densities in (12) include the actual finite parameter coordinates from (1). Both polar terms continue to enter through the global solution. On element 2032 the cutoff equals one and the compact shell column vanishes. The formula also applies across the smooth transitions and at the one-sided traces of each annular piece.

On physical angular translates where the coefficients are analytic, (11) and (12) follow by continuation of these identities. The field cutoff has maximal physical frequency 1062. Hence the correction in (12) has \(L^2\) norm at most \(1062\|G\|_\infty\|h_\theta\|_2/w^2\). For the uniform norm Bernstein gives \(1062\|P\|_{\infty\to\infty}\|G\|_\infty\|h_\theta\|_\infty/w^2\), with \(\|P\|_{\infty\to\infty}\le1+\log709<8\) by integration of the Dirichlet kernel. These estimates extend to the boundary of any enclosed strip by continuity. A numerical estimate there also requires an inverse bound for the projected multiplier on that translate. This formulation prices \(F/C\) through its size on the actual support, and removes differentiations of \(M,X\), or \(F/C\) from the radial-Hessian price.

### Eight physical slots on the entire critical element

For element \(I=[5.244888502563817,5.2457629375173]\), use the seven signed radial observations and both complete R608 exterior graphs at the R607 point. Write \(\ell=|I|\), \(E_0\) for the frozen signed Fourier polynomial at the centre row, \(r=p_{\rm flux}+\partial_\theta P(E_0 h)\), and \(g=P(f_P-Eh_\theta)-\partial_\theta P(E_0h)\). Define \(K_I=\ell^{-1}\int_I A_P(s)^{-1}ds\). The flux equation gives
\[
 r'=-\partial_\theta P((E-E_0)h_\tau+D h_\theta-f_A)+P(Vh-f_V),\qquad
 K_I A_P(t)h_\tau(t)=\frac{h(b)-h(a)}{\ell}
 -\frac1\ell\int_a^b A_P(s)^{-1}
 \left[g(s)-g(t)+\int_t^s r'(v)dv\right]ds .
\]
Here \(a,b\) in \(h(a),h(b)\) denote the endpoints of \(I\). The physical field has real \(A_P>.3273962\). The multiplier variations from their frozen polynomials satisfy \(d_A<.009505,\ d_E<.002036\). Thus \(\|K_I A_P(t)-I\|\le2d_A/\min A_P\). The true complementary and parameter columns are those of the common signed source comparison. The term involving \((E-E_0)h_\tau\) costs at most \(\ell\,1062\,d_E/(2\min A_P)\) times \(\sup_I\|h_\tau\|_2\). With the original unrounded variations the remaining two lower divisors exceed .9390512 for this first estimate and .9419386 for the angularly differentiated identity. In the differentiated identity, \(g\) is replaced by \(g_\theta-P(A_\theta h_\tau)\). The derivative of a projected multiplication error of norm \(d\) has norm at most \(2\cdot1062\,d\), by its commutator with the angular derivative on both parities.

The left endpoint is exactly the [matching circle](2026-12-08-e68bc6c3-R618-signed-angular-covariance-at-the-matching-circle.md). Its continuous complementary trace is zero. In the endpoint difference the two angle orders \(0,1\) there cost \(8.526424\,10^{-12},1.697671\,10^{-9}\); at the right endpoint use the whole-element bounds \(2.172776\,10^{-11},5.256119\,10^{-9}\). For the \(16\eta\) radial density the real derivative costs at most 200 times its physical .005-strip bound. The actual Gauss density costs \(\int_I |F|\,d\tau<4.410227\,10^{-12}\) and \(\sup_I|F|<3.462970\,10^{-7}\), including the R497 datum. Multiply by the true \(w^2J\), retain the frozen auxiliary and scaled metric densities, and use \(f_A=0\) on this interval. The averaged inequalities give
\[
 \sup_I\|h_\tau\|_2<5.21238\,10^{-8},\qquad
 \sup_I\|h_{\tau\theta}\|_2<3.41062\,10^{-5}.
\]
These are normalized angular norms at each physical time. The signed coefficient and gate data come from [the original radial recovery, job 147846338518, artifact 16223450587](https://github.com/Rogerhu12/math-research-public/actions/runs/48170352555/job/147846338518).

On this piece \(1/w<.912030,\ J<.7354,\ W>1.22,\ |K|<.454847,\ |E|<.128871,\ |D_0|<.370971\). In order, the six positive contributions to the right-hand \(L^2\) norm in (12), before division by \(\min A_P\), are bounded by
\[
 7.31234\,10^{-6},\quad 1.20663\,10^{-6},\quad
 5.12998\,10^{-8},\quad 4.79563\,10^{-9},\quad
 2.59413\,10^{-7},\quad 4.88614\,10^{-12}.
\]
The six entries correspond to \(H_{s\theta}\), \(H_{\theta\theta}\), the \(JL\) expression, the radial derivative of the metric flux, the value source, and the differentiated cutoff correction. Using the unrounded sums, the three physical Hessian \(L^2\) norms in order \(ss,s\theta,\theta\theta\) are below \(2.698402\,10^{-5},2.837074\,10^{-5},3.252603\,10^{-6}\).

Each slot is either even or odd and has angular frequencies \(3j\), \(0\le j\le354\). Cauchy–Schwarz in its physical Fourier mass gives the evaluation norm on \(|\Im\theta|\le b\) at most \(\sqrt{355+\sum_{j=1}^{354}\cosh(6jb)}\). This last step only evaluates the finite response. The projected inverse in (12) is used on the real circle. For the two scaled first radial derivatives one can also transport their direct real suprema by \(e^{1062b}\). The bounds below hold at every radial position of \(I\) and every angle on the stated strip.

| Physical width | \(\lvert H_{ss}\rvert\) | \(\lvert H_{s\theta}\rvert\) | \(\lvert H_{\theta\theta}\rvert\) | Maximum of all eight slots |
|---:|---:|---:|---:|---:|
| 0 | .000718505 | .000755430 | .00000327936 | .000755430 |
| .0009 | .000839905 | .000883068 | .00000445884 | .000883068 |
| .00225 | .00186773 | .00196372 | .0000132539 | .00196372 |
| .005 | .0224644 | .0236189 | .000193657 | .0236189 |

[Directed decimal evaluation of all eight components](r508_physical_material_integral/material_terminal_codazzi_critical_reprice.py) · [Original signed radial-flux consumer](r508_physical_material_integral/material_terminal_critical_radial_flux.py). The input archive SHA-256 is `a19e190229d01f1ebe0d98c1052dc29902e7f9e4e3d68bb08f295beac3f999b5`.
