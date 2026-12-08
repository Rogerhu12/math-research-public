# R623. The first signed southern Dirichlet-to-conormal column above material mode 354

At the explicit R607 rotation lock, prescribe \(e_{355}\) on the true southern turn and solve the complete R614 positive-wing problem, including its original regular polar disk. In physical measure \(d\theta/(2\pi)\) use \(e_0=1,\ e_m=\sqrt2\cos(3m\theta)\) for \(m>0\). Positive material time is the outward normal. The three central readings of the actual Dirichlet-to-conormal map satisfy
\[
 -33.10928<\langle\Lambda_S e_{355},e_{354}\rangle<-32.87801,\qquad
 218.64255<\langle\Lambda_S e_{355},e_{355}\rangle<218.73809,\qquad
 -33.12655<\langle\Lambda_S e_{355},e_{356}\rangle<-32.96800 .
\]
Eleven of the seventeen tested entries have a strict sign. The complete outgoing physical conormal, including its mean and all higher orders, is enclosed by a stored Fourier polynomial and an \(H^{-1/3}\) error below \(6.481633\).

| Physical read \(m\) | Trial form center | Lower endpoint | Upper endpoint |
|---:|---:|---:|---:|
|347| .04602179|−.49201| .58405|
|348| .05979658|−.36747| .48707|
|349| .07512998|−.26497| .41523|
|350| .08451336|−.18704| .35607|
|351| .06195659|−.15560| .27952|
|352|−.14900542|−.32412| .02611|
|353|−.14405842|−.28583|−.00229|
|354|−32.99364493|−33.10928|−32.87801|
|355|218.73776285|218.64255|218.73809|
|356|−33.04727753|−33.12655|−32.96800|
|357|−.13495198|−.20190|−.06801|
|358|−.14151265|−.19904|−.08398|
|359| .06865771| .01822| .11909|
|360| .08943186| .04425| .13461|
|361| .07827538| .03692| .11963|
|362| .06139970| .02278| .10001|
|363| .04636015| .00967| .08305|

The first six intervals contain zero. Read the exact full polynomial as column eight (zero-based) of \(\mathtt{pressure}\), shape \(1100\times17\), in the final NPZ below. Entry \(m\) is the coefficient of \(e_m\); extend the array by zero after 1099. If a negative-interval computation takes a finite trace through mode \(K\), its \(L^2\) truncation error relative to that same finite projection is at most \(6.481633(1+9K^2)^{1/6}\). The full weak error remains available to pair against outgoing \(H^{1/3}\) tests. This supplies one boundary input of the two-ended finite matching problem. Its other independent columns and its complete inverse remain open.

## Ground-state form and joint trial identity

Put \(J=W^{-3/2}, b=-C,\ D=bJ,\ E=MJ,\ c=E/D,\ \ell=J[KW+(1-\chi)F]/b,\ V=-2w^2KJ-3w^2FJ/W\). For the actual fixed-type operator the annular part of the symmetric form is
\[
 a(h,v)=\int D(h_\tau+c h_\theta)(v_\tau+c v_\theta)+\ell h_\theta v_\theta+Vhv.
\]
Add the complete original polar form, including the mean. At this actual Cauchy interface the R614 raw and natural homogeneous polar rows agree. The compact fixed-type change in the annular angular slot and the nonzero Gauss residual in \(V\) are retained. The R614 Riccati margin exceeds .002753838. Its ground profile has \(|f'/f|<1.276\), and its original polar and interior seam contributions have the required nonnegative sign. Including the Robin term at the free turn gives
\[
 {\cal E}(v):=a(v,v)+1.719\|g\|_2^2\ge
 \int D|(\partial_\tau+c\partial_\theta)v-(f'/f)v|^2+
 \ell|v_\theta|^2+.00275D|v|^2,\qquad g=v(\tau_S).
\]
The incomplete-gradient weights at the moving turn are used in this inequality.

For \(n=347,\ldots,363\) let \(H_n\) be the saved dyadic trial. It is a degree-four polynomial on each of 128 material elements supported in the last \(1/16\) before 4.67141821484540 and has physical angular indices 319 through 391. It is zero on the preceding annulus and the entire polar disk. It equals \(e_n\) at the upper endpoint and is held constant to the actual R612 root in \((4.67141821484553,4.67141821484572)\). The resulting field belongs to the full energy space. Let \(U_n\) be the true complete harmonic extension, \(Z_n=H_n-U_n\). For every zero-turn field \(v\), \(a(Z_n,v)=a(H_n,v)\), so
\[
 \langle\Lambda_S e_n,e_m\rangle=a(H_n,H_m)-a(Z_n,Z_m).
\]
The last matrix is positive semidefinite. Verified full zero-turn residual norms \(r_n\) enclose its entries by \(r_nr_m\); diagonal upper bounds omit this nonnegative correction. There is no restriction on the angular or radial resolution of the error fields.

## Signed coefficients and physical conversion

Each original bank slab stores four time powers of the physical Fourier rows \(C_bJ_b,-M_bJ_b,X_bJ_b,2k_bJ_b\) through mode 708, where \(k_b=-u'_b=w_b^2K_b\). Fourier signs are reflected with an odd sine for row two. These are the original raw reference rows. Throughout the trial support \(\chi=1\) and the true complete angular principal coefficient is \(-J_A(M_A^2+K_AW_A)/C_A\). Its comparison to \(-J_b X_b\) includes the original determinant defect \(F_b\).

The R614 southern middle comparison gives \(dD<4.768332\,10^{-9},dM<5.196660\,10^{-11},dC<1.182016\,10^{-9},dW<1.914905\,10^{-10},|F_A|<.000278767\). Here \(W>.6443,b>.5506,J<1.936, |J_A/J_b-1|<4.459\,10^{-10}\). Use the R607 complete-form southern \(w>.996\) and the previously bounded \(|k_b|<15\), hence \(|K_b|<15.2\). The conformal law with \(|\delta\eta|<8.449\,10^{-13},|g|<1.235,|g''|/w^2<2499.092\) gives \(dK<2.15\,10^{-9}\). In the angular slot use
\[
 |X_b|J_b\left|\frac{J_A/C_A}{J_b/C_b}-1\right|+
 \frac{J_A}{b_A}(2|M_b|dM+dM^2+|K_b|dW+W_A dK+|F_b|).
\]
The original bounds are \(|X_b|<8.355, |M_b|<2.815, W_A<8.662, |F_b|<1.885\,10^{-9}\). The four complete real coefficient prices for \(D,E,A_{\theta\theta},V\) are respectively \(4.77\,10^{-9},2.54\,10^{-9},1.26\,10^{-7},.00749\).

For each row add its compression/model fee. The original per-slab \(\epsilon\) covers the time remainder on the 4096 angular grid, FFT arithmetic and discarded coefficients. On \(s=.07158\) in \(x=3\theta\) use the original analytic row suprema \(M=(157,12.3,36.3,130)\). Set \(T_0=2M e^{-709s}/(1-e^{-s})\), \(T_1=3T_0[709+e^{-s}/(1-e^{-s})]\). The degree-708 grid projector has Lebesgue bound 11. Allow alias and true tail to give \(11\epsilon+2T_0\); its derivative in physical \(\theta\) costs \(2124(11\epsilon+T_0)+T_1\). The exact geometric differences have analytic modulus \(<10^9\) on width .004 by the R608 actual and original strip boxes with their denominators. Three lines and Cauchy's estimate bound their first angular derivatives by \(ed\log(10^9/d)/.004\) when their real price is \(d\) above.

## The full pressure residual

Write \(P_b,Q_b,V_bH_n\) for the two original trial fluxes and original value slot. First use \(Y_\theta=Q_b,\ Y_\tau=\int_a^\tau(V_bH_n-\partial_\theta Q_b)\,ds\), starting at the lower trial endpoint. The model flux is zero on the earlier domain. On the final pad keep \(Y_\tau\) fixed and set the two other slots to zero. For every full test \(v\), integration by parts gives
\[
 a(H_n,v)-\langle Y_\tau(\tau_S),g\rangle=
 \int dP\,(\partial_\tau+c\partial_\theta)v+
 (dQ-cdP)v_\theta+dV\,v ,
\]
where the differences use the true three physical slots of the trial. The pressure is continuous across all radial faces. For zero-turn tests this bounds the Gram correction; for \(v=U_g\) it bounds the complete true conormal error.

The improved construction chooses a continuous pressure \(P^*_m\) in each nonzero physical Fourier mode through 1099. On each of the 128 elements it is a degree-six Lagrange polynomial, chosen from the signed reference pressure, averaging proposed values at interior faces and prescribing zero at the start of the support. These are literal dyadic trial data. Put \(S_m=(V_bH_n)_m+3m\,\mathrm{Im}(Q_b)_m\). Use the angular witness with imaginary part
\[
 \mathrm{Im}(Q_b)_m+\frac{\partial_\tau P^*_m-S_m}{3m}.
\]
Then \(\partial_\tau P^*+\partial_\theta Q^*=V_bH_n\). The mean uses its exact separate integrated value equation. Hold \(P^*\) constant on the true terminal pad. Both constructions satisfy the same full weak identity, including all original cut and polar tests.

On a panel away from the turn, the three prices are the \(L^2\) norms of the radial defect, angular defect after subtracting \(c\,dP\), and value defect after adding \((f'/f)dP\), with weights \(D^{-1},\ell^{-1},(.00275D)^{-1}\) in their respective squared norms. Bound \(D\) and \(c\) from the signed material sums with their actual errors. The model mean of \(2kJ\) bounds the true positive \(K\) after division by \(2(1.726)^2(1.936)\) and subtraction of \(2.15\,10^{-9}\). On the first .006, \(k/t>19.172777219\), hence \(K/t>6.4\), where \(t=\tau_S-\tau\). Dividing a positive \(K\) lower bound by 36.1 bounds \(\ell\).

Near the turn integrate the angular residual by parts in physical angle. Its differentiated term from the pressure is the undivided numerator above. Along physical drift, the ground identity yields
\[
 \|v(\tau)\|_2\le \exp\!\left(\frac12\int_\tau^{\tau_S}\|c_\theta\|_\infty+
 1.276 t\right)\left(\|g\|_2+\sqrt{t/.0215}\sqrt{{\cal E}(v)}\right).
\]
The exact terminal pad is shorter than \(4\,10^{-13}\); its coefficient, derivative and pressure fees are retained. The angularly equilibrated run considers twelve near widths between \(10^{-9}\) and .0058. The preceding exponential is below 1.06 throughout. Each launch may use the best certified width separately for its whole-curve and zero-trace bounds.

The original trial's 535 signed-bank overlaps, all trial faces and new cut distances are retained. The first calculation has 689 panels, the second 700. Nine-point Gauss integration is exact for all required squared polynomials: the integrated mean has degree at most eight, with other defects of degree at most seven. The source verifies all nine root and weight enclosures by rational Legendre recurrences. It converts the literal Lagrange knots with rational coefficients before floating evaluation, adds directed bounds for each shape, derivative and matrix product, and accumulates the integral's rounding radius between panels. The complete angular sums include each reflected nonzero frequency up to \(708+391=1099\) and a single mean.

For a general complete trace \(g\) straighten the drift to angular coordinate \(\phi\); each physical frequency \(n\) has the test extension \(g_n(1-t/d_n)_+\) with \(d_n=T/(1+n^2)^{1/3}\). Set \(J_T=\exp(\int_0^T\|c_\theta\|_\infty)\). Both the flow Jacobian and its reciprocal are bounded by \(J_T\), computed from signed cubics and \(c_\theta=(E_\theta-cD_\theta)/D\); include the terminal pad. On \(T\le.0059\) the R607 moment and root slope give \(k(t)/t<20.54+.006(694.040)\), so \(\ell(t)<10^5t\). If \(D\le D_T\), testing the variational minimizer with that extension gives
\[
 {\cal E}(U_g)\le
 \big[J_T(D_T/T+10^5 T^2/12+300T/3)+1.719\big]\|g\|_{H^{1/3}}^2.
\]
The \(1/12\) comes from integrating \(s(1-s)^2\); use \(|V|<300\). Eight different widths give a square-root price below 20.98694. The full zero-turn launch residual for 355 is below .308033, and the corresponding entire pressure error is below 6.481633 after adding the general-trace terms and arithmetic. This replaces the first pressure construction's valid bounds 30.061 and 630.881.

An independent positivity check follows from the measured \(T=.0059\) bound \(\int|c_\theta|<.089442\). In drift coordinates remove \(f/f_{\rm turn}\) and keep a single \(e_j\) component \(q(t)\), \(q(0)=1\). Its contribution to the complete ground energy is at least \(\int A|q'|^2+B(3j)^2t|q|^2\), where \(A=.01936668,\ B=.15969433\), from the multiplier \(\exp[-2(1.276)T-.089442]\) times .0215 and \(6.4/36.1\). Integration by parts with \(1-(t/T)^2\) and Cauchy gives a physical diagonal lower bound \([8T/(15A)+2/(B(3j)^2T^2)]^{-1}-1.719\). It exceeds .3033 on the entire tested range before using the joint trial Gram.

## Reproduction and retained data

The [signed trial](../notes/r508_physical_material_integral/r607_south_physical_dtn.py) ran in 48154960773/job 147791727209. Artifact 16212631234 has trial member 8b892c00a9c1d9e84870433b017eb93d7f2f61fbe4cedf3fbc758e3b32a21fa4. Artifact 16212781065 preserves all 24 original signed banks, ZIP 83d4cc596b97e52d71a8a7bd3af39e1a5fd9e1bd2b25ace5933488f2ebd5a987.

The [integrated witness](../notes/r508_physical_material_integral/r607_south_conormal_witness.py) ran in 48157808275/job 147801871548, artifact 16214821619, ZIP 2b2bae42be187c915d757f5974c65db5e68e2c2046d756bab0a750cf3f4de9fd, Gram member 52faf35b5cd9e73ac8c48f5d5f1e358baa36bce05de11b7ab48c67bd7ce765e3. Its real pull reached 2139964e761606112ed2848cd45563b563b18d03 at 20:47:53.218104622 UTC.

The [angular witness](../notes/r508_physical_material_integral/r607_south_angular_pressure.py) ran in 48159608795/job 147808266163. Its actual pull reached d2fd14dcadd9119f388bdde0f462bc1a2d8b012b at 20:57:20.534606156 UTC. Both jobs verified the unchanged root and topic rule blobs b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. Artifact 16212889474, ZIP 047188e893f3d134b221ffe2428b3d45a8325ba6e0324bed89abc661e073cceb, holds the complete angularly equilibrated pressure and all 17-by-17 form intervals. Its member angularly-equilibrated-south.npz has SHA256 b847d1696daa128e5336f78f0c9d083d629773d1baee61d9bf9445db5be040b7.
