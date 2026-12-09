# R630. A full two-temporal-sign spectral buffer for the physical R607 negative wave

At the [explicit R607 lock](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), take the **original unsheared** optical equation on the entire negative band. Its coefficient is the sum \(U=U_{\rm reg}+U_3\), including the actual third radial derivative in every occurrence of the potential. Use both temporal signs, both angular signs, the two zero-frequency columns and the original positive Wronskian diagonal \(D_j=W_j\). In the coefficient space of the free cosecant solutions let \(U(T,0)\) denote the full interaction propagator. Let \(V_P(T,0)\) be the Galerkin propagator retaining \(|j|\ge1024\) between insertions, extended by the identity below 1024. With \(E=1_{\{|j|\ge J\}}\) and the two actual root changes between Frobenius and Jost coefficients,
\[
 \left\|\Gamma_ND^{1/2}E(U-V_P)ED^{1/2}\Gamma_S\right\|
 \le 134000000\left\{10^{19}\big[100(1+J)+4000000\sqrt{1+J}\big]e^{-.000135J}\right\}^2.                  \tag{1}
\]
For \(J\ge600000\) the right side is **less than .0000060**, and for \(J\ge700000\) it is **less than \(1.31\,10^{-17}\)**. A separate estimate using only the original .00028 one-foot domain is obtained by replacing .000135 with .000065. It gives less than \(10^{-42}\) at \(J=2^{21}\). Every intervening return to the omitted 1024 magnitudes is included in the difference. Both time orientations satisfy the estimate. The endpoints here are the two independent wave coefficients at each actual turn. The positive polar graphs, their complementary ports, the finite matching Schur form and the nonlinear equation remain separate parts of the problem.

## The real generators and both crossings

Put \(\Sigma=\operatorname{diag}(\rho)\), and set \(G=i\Sigma D^{-1/2} M D^{-1/2}\), using the sign of the coefficient equation (reversing both signs gives the same bounds). The parent \(M\) is the full Hermitian height form on a material slice, with multiplier \(\ell U\) and the exact reference columns before division by \(\sqrt{W_j}\). Thus \(G^*=-\Sigma G\Sigma\), and \(U(t,s)^*=\Sigma U(s,t)\Sigma\). The leaf flux calculation and the zero mode are in the [physical-time Jost shear proof](../notes/2026-12-09-e68bc6c3-R617-material-slice-jost-shear.md). Only its original variables are used here. In particular there are no artificial cutoff atoms.

For one temporal sign the real regular parent estimate 11561 bounds the positive majorant formed with the absolute multiplier. The two different temporal signs obey the same bound on each cross term by Cauchy–Schwarz in this positive form, hence the full allowance is \(2(11561)\). See the [complete one-sign evolution](../notes/2026-12-09-e68bc6c3-R617-complete-unitary-history-and-spectral-buffers.md) for its height estimate. In the notation \(q=-w^2K=z^2,\ h=t_{\rm quintic}-s_{\rm P6},\ a_0=-v_\tau/(Ww^2),\ R=r_++r_-\), one has
\[
 U_3=\frac{a_0h_{\tau\tau\tau}}{q r_+r_-},\qquad
 \ell=\frac{2zr_+r_-}{R}.
\]
Here \(W\) without an angular index is the scalar geometry coefficient. The [signed variation](../notes/2026-12-08-e68bc6c3-R617-explicit-optical-impulse.md) puts the sum of the three contributions to \(\int\sup|h_{\tau\tau\tau}|\) below .4700. On the two true .00002 cores use \(|h_{\tau\tau\tau}|<1\) from the actual regular root jets and \(q\ge2.1964t\) in inward distance. On the complement of the two .00002 cores the signed-variation proof gives \(1/z<152\). Use those two complete .00002 cores for the integral, including their root-position allowances. Consequently \(\int z^{-1}\sup|h_{\tau\tau\tau}|<72\). There are finitely many \(C^2\) seams; their third derivative defines an integrable density. The complete real full-height evaluation, without \(D^{-1/2}\), has norm at most \(2(3.025)\) by the four groups of the leaf proof. With \(|a_0|<2.82,\ r_\pm>.7369748\), we have
\[
 \int\|M\|<23122+4(3.025)^2(2.82)72/.7369748<34000 .
\]
Thus \(D_0>.63,\ D_j\ge6|j|\), \(L=1024,\ P=1-Q=1_{\{|j|\ge L\}}\) give
\[
 m_0=\int\|G\|<54000,\quad m_P=\int\|PGP\|<5.54,\quad
 k_1=\int\|PGQ\|<547.                                      \tag{2}
\]

Use the comparison \(G_0=PGP\), \(K=G-G_0=QG+GQ-QGQ\), \(V_0=V_PP+Q\), with \(V_P\) in this formula restricted to \(P\). In the reversed comparison expansion the full physical evolution is at the two outside legs:
\[
 U-V_0=\int U K U-\int_{s<t}U(T,t)K(t)V_0(t,s)K(s)U(s,0)\,ds\,dt .
\]
This is the two-sided Duhamel formula with the comparison and full propagator interchanged. It follows by substitution in either one-sided identity. Define
\[
 b_e(t)=\|D^{1/2}E U(t_e,t)G(t)Q\|,\qquad B=\max_{e=S,N}\int b_e(t)\,dt .
\]
The integral bounds hold for arbitrary measurable low vectors of unit norm at each injection time. Since \(EQ=0\), differentiating the second time argument gives \(\|D^{1/2}EU(t_e,t)Q\|\le B\). By the \(\Sigma\)-adjoint identity the other two legs have the same prices. Splitting the first integral with the three terms of \(K\) costs \((2+m_0)B^2\). For the double integral split \(KU=PGQ\,U+QG\,U\) at the right and the adjoint split at the left. The corresponding integrated leg bounds are \((1+k_1)B\). Keep \(\|V_0(t,s)\|\le e^{m_P}\) in the entire middle and enlarge the positive triangle integral to its containing rectangle. The two external Gamma matrices cost at most \(\sqrt3\) in total, so the entire price is at most
\[
 \sqrt3[2+m_0+e^{m_P}(1+k_1)^2]B^2<134000000 B^2.           \tag{3}
\]
These identities first act on finite external supports or bounded external diagonal weights. The uniform bounds below and density give the two-halfweight extension. No exponential similarity of the opposite-temporal, same-angular-sign crossing is assumed.

## The actual low pressure impulse

Write \(X=3\theta\), \(\chi_\theta=Q_{\rm geom}/\bar q\) for the varying curvature angle of period \(2\pi/3\), \(\bar q=\langle Q_{\rm geom}\rangle\), and \(x=(u_++u_-)/2,\ s=(u_+-u_-)/6=f(\tau,x)\). Normalize both angular measures to mass one. Then \(dx/d(3\chi)=\bar q R/2\), \(A_f=(1-9f_x^2)/\ell=2/(zR)\). With physical material height \(Y\), and curvature conormal density \(\Pi\), its material canonical principal coefficient is \(A_c=wW/\bar q\). The Liouville optical height on this leaf is \(y=\sqrt m\,Y,\ m=z/(wW)\). Indeed for a pure pressure jump the height and its angular derivative vanish, and the pulled-back optical flux for general first height and second pressure is multiplied by \((\bar qR/2)A_f A_c m=1\). This also gives the positive physical height normalization of the Frobenius trace at the root. The potential has no effect on this instantaneous pairing.

Let \(H_Q\) be the low unit free height including the two temporal columns \(a_{j,\rho}(s)e^{ij u_\sigma}/\sqrt{W_j}\), where \(\sigma=\rho\,\mathrm{sgn}(j)\), assigning zero to one angular group. The generator \(GQ\) is exactly the zero-height pressure impulse \(\delta p=\pm\ell U H_Q\) in the leaf variables. To see this, pair the pure pressure against every free column using the conserved leaf flux; this gives exactly the height-form matrix and the inverse symplectic matrix \(i\Sigma\). The complete free data give the leaf trace isomorphism in the interior. Transforming this impulse back to physical curvature gives
\[
 \delta Y=0,\qquad
 \delta\Pi=\pm\bar q\sqrt m\,[\,z r_+r_- U_{\rm reg}
                                + a_0h_{\tau\tau\tau}/z\,]H_Q .           \tag{4}
\]
For instance the optical conormal at zero height is \(A_f\sqrt m\,A_c\delta\Pi\), which reproduces (4) without a second change of measure. The two central traveling data are \((\delta\Pi\pm m\partial_\chi\delta Y)/\sqrt m\). Both factors of \(\sqrt m\) cancel before any central propagation. At a root the one-sided layer uses \(\delta\Pi\) itself. The two exceptional endpoint times have zero measure in the unsheared equation.

## Actual complex domains for (4)

Two choices of the launch curvature strip suffice. For the narrower strip \(|\Im\chi|\le r=.000048\), use \(u_{\sigma,\chi}=3\bar q\,r_\sigma\) and the [R629](R629-the-complete-analytic-regular-parent-and-its-returning-history-buffer.md) bounds \(\bar q<1.191,\ |r_\sigma|<1.603\) up to the first exit from \(|\Im u_\sigma|\le.00028\). The product \(3(1.191)(1.603)r<.00028\) excludes that exit for either foot. The R629 closed time majorant therefore gives \(\int F<79600\), where \(F(\tau)\) bounds \(\max_\sigma |zr_{\rm opp}U_{\rm reg}|\) on this launch strip.

For the larger \(r=.000093\), the same scalar majorants of R629 §§4–5 apply as follows. Both physical characteristic speeds in curvature coordinates have angular derivative \(H-\langle H\rangle_Q\). From the [whole forced band](../notes/2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.md), one monotone passage costs the ordinate factor \(e^I,\ I<.267336\), and \(|\theta_\chi|<2.353704\) on \(|\Im\chi|\le.000759\). The labels of either foot at the launch point can be obtained by taking it to the north. If the point is first transported on an inward characteristic while evaluating a coefficient, following the other foot to the north costs at most two such passages. The complete normalized northern curvature ordinate stays below \(3r e^{2I}\). The actual northern inverse optical chart has \(\Re\psi_N'>.87959\) on \(|\Im u|\le.00056\). Thus
\[
  3r e^{2I}/.87959<.000542<.00056,\qquad
  2.353704\,r e^{2I}<.000374<.00114 .                       \tag{5}
\]
A degree-one lift with \(\Re\psi_N'>m\) maps its boundary above and below the horizontal lines at distance \(m\) times the strip radius. Continuation of its inverse from the real axis justifies (5) for both orientations. Every single or double material path entering the physical tables stays in the measured physical strip. The additional backward Jacobian in the core estimate needs only the physical \(H,H_\theta\) on that two-passage path.

R629(3) on this same northern strip, its signed \(\int H\) bound and harmonic argument bound on physical ordinate .00114 now imply (4) of R629 for both \(r_\pm\). In particular \(\Re r_\pm>.718,\ |r_\pm|<1.603,\ |\Im r_\pm|<.106\Re r_\pm\). Integrate \(ds=\pm z r_{\rm opp}\,d\tau\) on each characteristic from either true end as in R629(6); (5) covered the other foot at every required time. The same wedge for \(s\) follows. In each core the bare-pole estimate of R629 uses the physical tables, the just-proved lower density .718 and the mixed physical path. For the exact label pole its [secant bound (3)](../notes/2026-12-09-e68bc6c3-R627-complex-endpoint-jets-and-the-exact-label-pole.md) holds whenever both endpoints and their straight segment lie in .00056. This holds here, including coincident endpoints. Its price is again \(5(996000)\). The outer cosecant cost only needs the real action lower bound \(.718 A_e\). Thus the original five time-majorant integrals \(1.044085,10.693008,727.489304,.146083,15460.261262+63325.055917\) total below 79600 also on this larger curvature launch strip. This argument extends the **scalar** bound for (4). It does not extend the full matrix similarity from R629 to opposite signs.

The exact beta numerator and denominator estimates of R629(8)–(9) give \(|a_{j,\rho}|\le(2.4/.668)^{1/6}<1.24\), also at \(j=0\). For both strips \(|\Im u_\sigma|<.00056\). For every unit low input the squared sum of its inverse Wronskian factors is bounded by \(2/.63+(2/3)(1+\log1024)\), counting both Fourier signs and both temporal signs. Hence \(\sup|H_Q|<7\). The finite trigonometric polynomial \(h_{\tau\tau\tau}\) has physical degree at most 1062. A Laurent polynomial of degree \(n\) on the real circle costs at most \(e^{n|y|}\) times its real supremum at height \(y\), by the maximum modulus principle applied after removing the outside power, on each of the two half planes. At the launch ordinate \(2.353704 r\) this factor is \(<1.27\). On physical width .005 the actual \(|v_\tau|/w<1.531,\ w>.89,\ \Re W>.612\) give \(|a_0|<2.82\). Equation (4) therefore yields a single time majorant \(J_0(\tau)\) for the complex supremum of \(|\delta\Pi|/|\sqrt m|\) with
\[
 \int J_0<1.191(7)\,[1.603(79600)+2.82(1.27)72]<1200000 .   \tag{6}
\]
For each time separately this majorizes the norm over all low inputs; this order of maximum and integral is needed in (3).

## The two short physical layers and the observed root

Shorten each of the two full physical turning layers of the forced-band proof from \(d_0=.00014\) to \(d=.00001\). The measured positive constants \(A_c,D_c,V_c\) and \(B<1.010289\) in its layer formulas can be retained at their old upper values (here \(B\) is the local drift Jacobian bound). Keep \(\lambda_e=\sqrt{V_c/A_c}\) and replace \(\rho_e\) by \(\rho_e\sqrt{d/d_0}\) in the norm of \((\lambda_eY,\rho_eY_\chi,\Pi)\), transforming conormal as a density along the drift. The two radii losses are at most \((d/d_0)^{3/2}(.000056457,.000015512)\), since \(k_0\) is unchanged and \(k_1\) scales with \(\sqrt d\) in \(ed k_1/(.75-edk_0)\). The same factor 4 from the ordered Cauchy estimates applies to every substage. No coefficient needs complex continuation in material time.

In the center the Riemann variables and positive two-component comparison are exactly those of the forced-band proof. Its \(\int|(\log z)'|<7.695\) in the truncated center increases by at most \(\log14\) in its explicit upper bound: both endpoints of the two-half formula are estimated by \(z_{\rm in}\ge\sqrt{\mu_{\min}d}\) and the published half-variation bounds cover each whole half. All other positive integrals there are on the full band, except for the reciprocal square root in the very small Gauss term. Use the smaller \(z_c=\sqrt{2.1964d}\) by the measured core slopes and the outer clock. Thus the original exponent \(16.196147\) increases by at most \(\frac12\log14\) plus
\[
 \frac{3(2.353704)\sqrt{1.726}(1.726)^2(4.014875\,10^{-8})}
 {1.11\, (.612)^2\, (2.1964d)^{1/4}}<.00005.
\]
The central gain is less than \(e^{18}\) for arbitrary interchanges of the two directions. The source-layer to central-interface price is at most \(114.285(14)^{1/4}<222\), since both \(m_-^{-1/2}\) and \(m_+^{1/2}/\rho_e\) increase by that factor. The terminal layer price \(<4.972\) persists since both \(\rho_e/m_-^{1/2}\) and \(m_+^{1/2}\) decrease. The local zeroth-order \(\lambda_e>1/4\) follows directly from the positive majorants of the [original calculation](../notes/2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.mjs): \(q_0>.90,\ q_1>.91,\ 1.010\le w_u\le1.61,\ W_m=2.2,\ W_l\le.94\), and the reciprocal-density majorant \(1.976(1.000230)\). Thus \(A_c<4,\ V_c>.7\). These are inequalities between the chosen norm constants. At a collar launch \(|\sqrt m|<1.5\); converting its conormal to the straightened density costs at most 1.010289. Center injection and endpoint coordinate conversion are covered by factors 2 on each side. With an extra factor 4 for recovering the height, a time majorant \(T(t)\) of both root suprema \(|Y|,|\Pi|\), for unit low input at \(t\), satisfies
\[
 \int T(t)dt \le4(2)(2)(1200000)(222)e^{18}(5)(2)<10^{19}. \tag{7}
\]
This covers a source inside the observing layer by its direct bound 4. The full ordinate budget at the endpoint is
\[
 r e^{-.267336}-1.010289(.000056457+.000015512)14^{-3/2}.
\]
It exceeds \(1.531a/3\) for \((r,a)=(.000048,.000065)\) and \((.000093,.000135)\). The physical drift and central coefficient contours, including their local Jacobian allowance, lie inside the original domains. The true endpoint map \(3\chi=\psi_e(Z)\) has \(|\psi'_e|<1.531\) on both proposed label strips. Thus (7) holds on \(|\Im Z|\le a\).

For clarity the two root reads can be made **before** imposing a polar boundary condition. Put \(m_e=(\psi'_e)^{1/6}\sqrt{a_e\beta}\). In the original Wronskian-one Frobenius coefficients they are, up to inward orientation,
\[
 c_1=(2/3)^{1/3}R_*^{1/2}(m_eY),\quad
 c_2=(3/2)^{1/3}R_*^{-1/2}
          \{m_e^{-1}[\psi'_e\Pi-\psi'_e a_e\sigma Y]\}.
\]
This is [R530 (8),(13),(16)](R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md) with the actual [R607 independent trace conversion](../notes/2026-12-08-e68bc6c3-R607-optical-boundary-off-cone.md). The latter gives \(|m_e^{\pm1}|<3,\ |a_e|<2,\ |\sigma|<10000\) on a wider strip; the fast diagonal including its constant costs at most 4, and the slow diagonal at most \(3\sqrt{1+|j|}\). The change to Jost coordinates costs \(3^{1/4}\) and preserves each absolute angular order. The additional exterior factor in \(b_e\) is \(\sqrt{W_j}<\sqrt{6.012j}\) for \(j\ge355\). On both strip edges use normalized Parseval; splitting positive and negative Fourier output costs at most \(\sqrt2\). The products inside braces are evaluated before their diagonals. Bounding \(|\psi'_e|<1.531\), all factors are below
\[
 B\le 10^{19}\{100(1+J)+4000000\sqrt{1+J}\}e^{-aJ}.         \tag{8}
\]
Indeed the slow prefactor can be taken as \(\sqrt2\,3^{1/4}\sqrt{6.012}(3)(3)<100\), while the fast one is at most \(\sqrt2\,3^{1/4}\sqrt{6.012}(4)(3)(1.531)(1+2\cdot10000)<4000000\). The displayed polynomial-exponential envelopes decrease for \(|j|\ge600000\). The constants in (7)–(8) majorize the time integral of an operator norm, without a Fourier sum over the entire target or any invariant-strip assumption on intermediate Galerkin masks. Equations (3) and (8) give (1). [Exact-rational scalar checks](../notes/2026-12-09-e68bc6c3-R630-physical-two-temporal-buffer.mjs)

## Finite number of ordered insertions

Let \(V_{P,\le N}\) be the identity plus the first \(N\) ordered coefficient products in the original material clock on \(P\). At order \(n\ge1\) the two exterior \(D^{1/2}\) factors cancel the endpoint \(D^{-1/2}\)'s. Each of the remaining \(n-1\) diagonals has norm \(\|PD^{-1}P\|\le1/6144\). The simplex integral of the product of the time majorants supplies \(1/n!\). Thus, with \(c=34000/6144\), the additional error including the two Gamma changes is bounded by
\[
 1.733(6144)\frac{c^{N+1}}{(N+1)!}
                 \frac1{1-c/(N+2)} .
\]
It is less than \(1.694\,10^{-7}\) for \(N=30\), \(2.812\,10^{-12}\) for \(N=36\), and \(1.80\,10^{-17}\) for \(N=42\). Adding (1) bounds the actual full physical coefficient propagator against this finite sum of explicit ordered operators. Each retained product still uses the entire \(P\) angular space. The time and angular integrations and the finite matching inverse are separate tasks.

The scalar verifier is pinned at aff462ec705dbfaa04d25a95e98990311c19ee08. The true physical source, both analytic charts, short-layer orientation and the reverse Duhamel factorization were separately audited. The actual pull at 2026-12-09 07:34:38.722113595 UTC reached a68f402735410d7e8e4e714d1bd0d47c03f5f0f1 in [job 148128254547](https://github.com/Rogerhu12/math-research-public/actions/runs/48253150768/job/148128254547). Root and topic instruction blobs were b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.
