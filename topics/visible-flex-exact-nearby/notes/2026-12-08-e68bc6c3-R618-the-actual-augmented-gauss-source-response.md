# Response of the original rotation-locked block to the actual Gauss error

At the explicit R607 meridian, let \(f=P_{0:354}G(e)\) include the two physical gauge values. Use both actual polar maps and the compact type-fixed material differential \(B\) of [R608](../results/R608-the-complete-355-mode-meridional-inverse-at-the-explicit-cauchy-matched-rotation-lock.md). The phase component of the residual is zero at this lock. For the augmented system of [R618](../results/R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md), the response to \((f,0)\) satisfies
\[
 |\delta\xi|<7.639\,10^{-7},\qquad
 \|(h,16\delta\eta,\delta\kappa)\|<5.863\,10^{-7},\qquad
 \|(h,16\delta\eta,\delta\kappa,\delta\xi)\|<9.630\,10^{-7}.
\]
The meridional field norm is the full radial \(H^1\) norm on every cosine order \(0,\ldots,354\). This estimate uses the two-sided source comparison on the actual residual.

**Both gauges.** The cap correction has zero height at both cuts. The narrow smoothing preserves the scalar value at the two cuts and at the material anchor \(\tau=5.244888502563817\), node 2032. The metric pulse is supported away from all three points. At these nodes evaluate the three Bernstein coefficients of the five quintics with weights
\((1,-s,1,0,0),(1,0,-1/2,2,-1/2),(1,s,0,0,1)\) for the original dyadic \(s\), and subtract the three actual 355-mode nodal fields. The first gauge reads the difference of the southern and northern means. The second uses \(j(1-r^2)r^{j-1}\) with \(r=43/100\) on every positive physical order. Including the signed Q128 centers \(150339791332564632726461/2^{128}\), \(29756493648893159442542/2^{128}\) and their original uncertainties \(10^{-30},2.24\,10^{-20}\), the two absolute values are below \(2.975\,10^{-28},2.240000001\,10^{-20}\) on the entire Bernstein interval. In particular the norm of the two source ports is \(f_c<2.3\,10^{-20}\). [Exact rational evaluation](r508_physical_material_integral/material_terminal_original_gauges.py) · [Run 48111509277, job 147637501785](https://github.com/Rogerhu12/math-research-public/actions/runs/48111509277), artifact 16188934723.

**Joint physical and phase estimate.** Write \(e=e_0+L\), \(f'=f-B(PL,0,0)\). By the [actual R608 source calculation](2026-12-08-e68bc6c3-R608-actual-source-resolvent.md), \(\|PL\|<3.917\,10^{-17}\), the local operator costs less than .47 on the zero-height lift, and \(\|B^{-1}f\|<2.528155\,10^{-7}\). Write \(f'=f'_m+f'_c\) for its field and scalar covectors. The projected lift has zero gauge values. In the common field weights of R618, take \(\rho=4.79154174\,10^{-10}\) and \(U=1.220\,10^{-15}+.47(3.917\,10^{-17})\). A diagonal root for \(f'_m\) is
\[
 \sqrt{\left[5.156404\,10^{-13}(1+10^{-8})+8.054700\,10^{-13}
     +{D}/{\sqrt{\rho}}\right]^2+
     (306/.0998)(1.533U)^2}<2.259010\,10^{-12},
\]
where
\[
 D=2.516927\,10^{-18}+2\,10^{-23}+4.583150\,10^{-19}
 +4.329382(7.223\,10^{-20})+5.169\,10^{-22}
 +1.716416\,10^{-17}+10^{-21}+2.3\,10^{-20}.
\]
The first two terms before \(D\) are the signed reference retained bound at its original reserve and the supported Taylor bound at the smaller R608 reserve. Increasing that reserve improves each dual weight. \(D\) includes the full independent raw conversion, the polar correction, smoothing, both true source ports and auxiliary removal. The last squared term prices every complementary radial test.

Use the calibrated trial \(q=q_0+\lambda q_\eta\) and \(r=\ell-B^*q=r_m+r_c\) of R618. The measured norms give \(\|q\|\le6.754583+.029194207(532.702421)\). The scalar residual satisfies \(\|r_c\|<1.012397\,10^{-7}\). By the parallelogram estimate on the two signs of the common dilation,
\[
 |\langle r_m,B^{-1}f'_m\rangle|
 \le900.455035\,\sqrt{\Gamma(f'_m)}.
\]
Moreover \(\|B^{-*}r_m\|\le\|B^{-*}\ell\|+\|q\|+\|B^{-1}\|\,\|r_c\|<112991000\). Hence the remaining terms in \(\ell B^{-1}f\) cost at most
\[
 \|q\|(U+f_c)
 +1.012397\,10^{-7}(2.528155\,10^{-7}+3.917\,10^{-17})
 +112991000 f_c+600(3.917\,10^{-17}).
\]
Using the unrounded common diagonal expression gives \(|\ell B^{-1}f|<2.036812\,10^{-9}\). The Schur equation is \(S\,\delta\xi=-\ell B^{-1}f\), with \(|S|>.0026665044906\). The material response then costs \(2.528155\,10^{-7}+.436576|\delta\xi|\), and the product norm is the Euclidean combination of these last two bounds. This calculation keeps the field source, polar rows and original metric parameter. Strong radial regularity and feedback from exterior material orders require additional information.