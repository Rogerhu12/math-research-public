# R897. An exact flat annulus inside the full R896 shoulder

## 1. The actual constant-speed part

Use the reference world of R896 before adding the separate spatial trial coefficients. All constants and integrals in this statement are real. Its increasing outer clock reaches speed \(50\) before its progress \(f\) reaches .37. Its last deceleration begins at \(f=1-50(10^{-5})/2=.99975\). Thus the entire closed interval \([.371,.999]\) is in one open constant-speed interval. Write \(t=t_0+mf\), with \(m=1/50=.02\). The end of the dwell occurs at the exact pair \((t,f)=(.64-10^{-5},1-25\cdot10^{-5})\). Hence its intercept is the exact rational \(t_0=.64-1/50-10^{-5}/2=.619995\). No numerical integration or numerical clock root enters the location or the whole-band inclusion.

Set \(a=.788,\ b=.21,\ r=.105,\ h=.365,\ c=.002/a\). Use horizontal vectors \(n_h=(\cos\theta,\sin\theta,0)\) and \(t_h=(-\sin\theta,\cos\theta,0)\), with \(k=(0,0,1)\). Before the normal offset, the sections have center \(b(1-f)(1,0,0)\), radius \(.002+af\) and height \(h+t_0+mf\). Consequently the exact outward parallel surface is
\[
 O+\lambda e-rn,\quad O=(b(1+c),0,h+t_0-mc),\quad
 w=an_h-b(1,0,0)+mk,\quad L=|w|,\quad e=w/L,\quad\lambda=(f+c)L .
\]
With \(d=a-b\cos\theta\), one has \(L^2=d^2+b^2\sin^2\theta+m^2\). Define \(d\gamma=|e_\theta|\,d\theta\), \(\gamma(0)=0,\ T=e_\gamma,\ n=e\times T\). In the original spatial coordinates
\[
 \gamma_\theta={a\sqrt{d^2+m^2}\over L^2},\qquad
 n={-m n_h+dk\over\sqrt{d^2+m^2}},\qquad
 k_g=\det(e,e_\theta,e_{\theta\theta})/|e_\theta|^3
 ={mL^3\over a(d^2+m^2)^{3/2}}>0.
\]
The outward normal is \(-n\). The sphere frame equations are \(T_\gamma=-e+k_g n,\ n_\gamma=-k_g T\). Hence at fixed \(\lambda\), the world angular derivative is \((\lambda+rk_g)T\). In particular the induced metric in \((\lambda,\gamma)\) has diagonal entries \(1,(\lambda+rk_g)^2\). A nonconstant \(k_g\) on this actual oblique cone prevents simply treating \(\lambda\) as a rotational material radius.

## 2. The true Euclidean center and a whole common annulus

Identify the developed plane with the complex plane and put \(E=e^{i\gamma}\) and \(J W=(W\cdot e)E+(W\cdot T)iE\) for a spatial vector \(W\). Differentiating this definition gives \((JW)_\gamma=JW_\gamma+k_g(W\cdot n)iE\). In particular
\[
 Z=\lambda E+v(\gamma),\qquad v_\gamma=r k_g iE
\]
is an isometric development on the universal cover. Write \(\Gamma=\gamma(2\pi)\). The deck motion is orientation preserving with rotation \(e^{i\Gamma}\); its translation must also be accounted for.

Here is an elementary bound on the rotation. The continuous lift of \(\alpha=\arg(w_x+iw_y)\) winds once, and \(\alpha_\theta=ad/(L^2-m^2)>0\). Write \(j=m^2/(L^2-m^2)\), \(\chi=b^2\sin^2\theta/d^2\). Then \(\gamma_\theta/\alpha_\theta=\sqrt{1+j(1+\chi)}/(1+j)\). Completing the square gives \(\chi\le b^2/(a^2-b^2)<.077\). Thus
\[
 {(1-.077)j\over2(1+j)}\le1-\gamma_\theta/\alpha_\theta\le{j\over1+j}.
\]
Integrating against \(d\alpha\) gives \(.00116<2\pi-\Gamma<.0076\) and \( |1-e^{i\Gamma}|>.00115\). The bounds use \(.578\le d\le .998\) and \(.578\le |w_{xy}|\le .998\). This proves in particular that the actual deck motion has a unique Euclidean center.

A direct estimate independent of the tilt of a chosen initial frame resolves the small denominator. Take \(v=rJk+R\), where \(R(0)=0,\ R_\gamma=r k_g(1-k\cdot n)iE\). The vector \(Jk\) at the two ends differs by the pure rotation \(e^{i\Gamma}\). If \(C=R(\Gamma)/(1-e^{i\Gamma})\), the centered development
\[
 \zeta=\lambda E+rJk+R-C
\]
satisfies \(\zeta(\gamma+\Gamma)=e^{i\Gamma}\zeta(\gamma)\). The formula for \(k_g\) and \(\chi<.077\) give \(k_g<.0286,\ \int_0^\Gamma k_g\,d\gamma<.180\). Also \(1-k\cdot n<.00060\) and \(|Jk|=m/\sqrt{d^2+m^2}<.03461\). Throughout one turn it follows that
\[
 |\zeta-\lambda E|\le r(.03461)+r(.180)(.00060)(1+1/.00115)<.014 .
\]
Use \(\rho=|\zeta|\) and \(\phi=2\pi\arg\zeta/\Gamma\), taking the continuous argument within \(\pi/2\) of \(\gamma\). The two positions at \(\theta=0,2\pi\) have exactly a \(2\pi\) difference in the material angular lift. The lower boundary \(f=.371\) has \(\rho<.388\) at every angle and the upper \(f=.999\) has \(\rho>.565\). The radial derivative \(\rho_f=L\operatorname{Re}(\overline{\zeta}E)/\rho\) is positive throughout the strip. The developed Jacobian in \((f,\theta)\) is \(L(\lambda+rk_g)\gamma_\theta>0\). On each fixed \(\rho\) between these enclosures there is therefore exactly one \(f\) for every \(\theta\); the induced material angle has positive derivative and degree one. The whole annulus
\[
 .39\le \rho\le .56,\qquad g_{\rm mid}=d\rho^2+\left({\Gamma\over2\pi}\rho\right)^2d\phi^2
\]
is realized exactly and without overlap by the actual R896 shoulder. Its width .17 is intrinsic meridional length. It occupies part of the thin vertical strip where this shoulder moves nearly horizontally. The original spectral capacity chart was not used to define either material coordinate.

## 3. A family of spatially different shoulders with the same prescribed middle metric

One can change the physical sections of this band while preserving a complete exact annulus and its original cone angle. This gives additional parameters for matching both adjoining pieces. Write \(g_1(\theta)=v_x\cos\theta+v_y\sin\theta\) for a horizontal vector of length at most .004 and choose any periodic \(C^3\) function \(g_2\) with
\[
 \|g_2\|_\infty\le.002,\qquad \|g_2'\|_\infty\le.006,\qquad \|g_2+g_2''\|_\infty\le.03 .
\]
Thus \(g_2=.002\cos3\theta\) is admissible. On the same constant-speed branch replace its base support by \(H_0+b_*(f)(g_1+g_2)\). The window rises from zero to one on [.372,.442], stays one to .925, and returns to zero by .995. Use \(S(x)=35x^4-84x^5+70x^6-20x^7\) and its reversed copy on the two transitions. They match the constant pieces through three derivatives. The waist, entrance, centered cut, entire fixed return and marked disks keep all their respective positions and derivatives.

The following bounds pay for the actual modified closed shape. The window derivatives obey \(|b_*'|<31.3,\ |b_*''|<1633\), using \(\max S'=140/64\) and \(\max |S''|<8\). Put \(d_*=d+b_*'(g_1+g_2)\), so \(d_*>.390\). The true signed meridian curvature in the modified region is bounded above by
\[
 {2500 b_*''(g_1+g_2)\over(1+2500d_*^2)^{3/2}}
 \le {.006(1633)\over50(.390)^3}<3.31 .
\]
Outside this region the original positive upper bound \(1/.195\) applies. The sectional curvature radius of the support remains at least \(.002+.788(.372)-.03>0\). The maximum support stays at most .79: before progress .925 the original margin is \(d(1-f)\ge.578(.075)\), and on the last ramp \( .006 b_*\le .006(31.3)(.995-f)<.578(1-f)\). Hence the origin ball used in R896 still contains the base. In the modified strip \(H_t=50d_*>19.5\); throughout it the true upper height is at most \(1.005-.105(19.5)/\sqrt{1+19.5^2}<.901\). It is also above \(h+.64-.02001-.105>.879\), because the entire strip begins after the end of acceleration, or equivalently because every point at \(f\ge.372\) has at most \(1/50+10^{-5}\) of time remaining. Thus it stays separated from the static markings and the opposite-phase witness. The actual waist and both bounding circles in the all-path estimate remain fixed. The whole support-slice rolling proof of R896 (signed curvature, true global outside balls, radius-.105 parallel inside balls, reflected cap and stationary graph marks) now applies to each changed shape. Thus reach \(\ge.085\), \(D<2.784\), stationary grip diameter \(.60\) and unaligned phase-\(\pi\) distance \(\ge.84\) hold throughout this explicit physical family. These are full-space estimates, including for all intermediate phases. The witness compares the phase-zero and phase-\(\pi\) images; the end supports and the displayed modified-height bound also allow different admissible amplitudes at those two times.

On the central plateau the change in world position is \(V=(g_1+g_2)n_h+(g_1'+g_2')t_h\). Its first-harmonic part is exactly the constant rigid translation \((v_x,v_y,0)\). This translation may be omitted from the intrinsic development and retained in the actual spatial endpoint positions. For the remaining part \(V_2=g_2n_h+g_2't_h\), one has \(V_{2,\theta}=(g_2+g_2'')t_h\) in the original tangent plane. In particular the ruling and normal fields \(e,T,n\) do not change. The term to be added to the development has derivative \(JV_{2,\gamma}\). It equals \(JV_2+R_2-C_2\), where \((R_2)_\gamma=-k_g(V_2\cdot n)iE\), \(R_2(0)=0,\ C_2=R_2(\Gamma)/(1-e^{i\Gamma})\). In addition to the .014 budget of Section 2 its norm is at most
\[
 \sqrt{.002^2+.006^2}+.180(.03461)(.002)(1+1/.00115)<.0173 .
\]
Thus the actual maximum \(\rho\) at \(f=.442\) is below .476 and the minimum at \(f=.925\) exceeds .504. The radial derivative stays positive and the whole material band \([.477,.503]\times S^1\) is covered. For orientation directly at fixed \(\lambda\), the developed angular component is \((\lambda+rk_g)\gamma_\theta+(g_2+g_2'')(t_h\cdot T)\), which is strictly positive since \(\lambda>.25,\ \gamma_\theta>.45\). The translated first harmonic has no angular derivative as a spatial vector. All these worlds carry precisely the same \(g_{\rm mid}\) on this prescribed band, irrespective of the spatial coefficients, the mesh or the phase. The noncircular third harmonic changes the support curvature radius by \(-.016\cos3\theta\) on the full plateau. The unchanged return anchors its world frame. On the unmodified initial world Section 2 retains the larger band of width .17.

## 4. The marked two-port data and the residual boundary problems

Let \(U=\zeta-\lambda E\), including the centered correction for \(V_2\) when present. At any prescribed \(\rho\) the actual \(\lambda\) is the positive root
\[
 \lambda=-\operatorname{Re}(\bar E U)+
       \sqrt{\rho^2-\operatorname{Im}(\bar E U)^2}.
\]
Then \(f=\lambda/L-c\); invert the strictly increasing angular lift to get the actual \(\theta(\rho,\phi)\). Evaluating \(O+\lambda e-r n+V\) gives the unique marked world point. Fixing the argument branch as in Section 2 and its integral basepoint at \(\theta=0\) makes all phases of the two-port data comparable. In the plane the target is \(Z(\rho,\phi)=\rho\exp(i\Gamma\phi/(2\pi))\). For \(A=(\lambda,\theta)\) and the real \(2\)-by-\(2\) Jacobian \(J_\zeta=D_A\zeta\), compute at the recovered \(A\)
\[
 A_i=J_\zeta^{-1}Z_i,\qquad
 A_{ij}=J_\zeta^{-1}\left(Z_{ij}-D_A^2\zeta[A_i,A_j]\right),\qquad
 F_i=F_A A_i,\quad F_{ij}=F_A A_{ij}+F_{AA}[A_i,A_j] .
\]
Both \(\rho\) endpoints therefore supply \(F,F_\rho,F_\phi,F_{\rho\rho},F_{\rho\phi},F_{\phi\phi}\) on the full true marked circle, with the same orientation. Whole \(2\pi\) transport preserves the world positions and all derivatives. The upper bridge pose at phase \(\beta\) is \(Q_\beta F(\rho,\phi-\beta)\), and the lower one is its physical reflection. The two-ended stationary cap and marked disks beyond the hard cut keep their original pointwise material registration. On the intervening waist cylinder one can also use the true polar angle about its center \((.21,0)\) and actual height; its entire positive length carries \(ds^2+.107^2d\phi^2\) and the center moves under \(Q_\beta\). Neither Euclidean center is inferred from circumference alone.

This gives genuine internal Dirichlet and normal-derivative data, with their complete tangential, mixed and second normal traces, for the remaining bridge. One may retain the known waist cylinder as a further fixed-material piece. On each of the residual annular domains use the original entrance arclength mark, one of the centered-development marks, the waist mark if retained, and the true coaxial return mark as applicable. Positive angular boundary lifts of degree one extend over the reference annulus by convex interpolation of their lifts on collars. For the radial coordinate use increasing collars in a common orientation with disjoint assigned intervals, then interpolate a positive radial derivative and adjust its interior integral to the required width. Collar coordinates defined by the development already give a genuine overlap at each new port. These reference charts set the global labels; a reference extension by itself does not solve any remaining metric equation.

In the meridian coordinate with the displayed common metric, the two new boundary values of \(D,D_s,D_{ss}\) are \((\Gamma\rho/(2\pi),\Gamma/(2\pi),0)\). Fix these and the actual six world traces at every new port. Keep the complete return and both disk metrics fixed, and solve the three full two-variable Gram equations for the remaining pieces, including the mixed row and the angular zero modes. The R896 inequalities continue to give the closed geometric family here. This paper proves exact isometry on the material bands just located. It leaves the rest of the common-metric boundary problem and its whole-bridge error unpaid.
