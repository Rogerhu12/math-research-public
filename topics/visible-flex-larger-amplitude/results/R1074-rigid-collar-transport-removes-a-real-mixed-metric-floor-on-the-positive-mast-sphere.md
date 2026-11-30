# R1074. Two rigidly transported positive-width collars repair a true mixed-metric floor on the R1067 mast sphere

Use the actual sphere, clock, two clamped rigid pieces and initial metric of R1067. Fix the phase interval \([0,\pi]\) once. The radial unit-speed reconstruction in R1070 leaves an original open annular collar at each end. At a material width \(.026(b-a)\) this prescription has a mixed relative error exceeding \(1.7\,10^{-6}\) at an explicit material point and phase, for **every** choice of continuum words with those exact collars. We replace the actual collar positions. The inner collar moves rigidly with the mast, while the outer collar is stationary. Both full collars consequently have all three original metric entries exactly. We prove a uniform true-length margin for their two new ends, simultaneously for every material longitude, every phase and every collar width \(0<h\le .10\) in physical radius. We construct one closed parametrized field on the same fixed \(F_0\), clamped in all its jets to these collars and with the exact original radial metric between them. For a sufficiently small fixed positive \(h\) a second construction also preserves the genuine whole-sphere reach and embeddedness. We distinguish these ranges below.

## A strictly positive error in the original unaltered collar

Write \(W=b-a=3.63,\ a=1.02,\ b=4.65,\ m=.24,\ \lambda=.45,\ q=2\sqrt\lambda,\ C=2\sqrt2/\pi\). Use \(\theta=-\pi+\eta\) at the inner cuff, let \(B(\theta)\) be the actual normalized positive density, and put \(f_\phi(U)=\sqrt{1+v_\phi(U)^2}\), \(v_\phi=U_x\sin\phi-U_y\cos\phi\). The physical radius advances by \(dr=WB\,d\eta\). We use R1063's exact map \(I(R,s-\alpha)=I(r,s)\), \(I(r,s)=\int_a^r f_s(U(y))\,dy\). The relative mixed component in the original orthonormal material frame is
\[
                 e_{12}=\{\partial_s I(r,s)-\partial_s I(R,s-\alpha)\}/r.       \tag{1}
\]
Here the derivative at \(R\) precedes composition by the material map.

Take \(s=\pi/4,\ \alpha=\pi/2,\ r=a+.093\). The two angular derivatives of \(f\) have opposite signs on this cusp sector. Their respective magnitudes are \(|U|^2\cos(2\eta)/(2 f_{\pm\pi/4})\). To bound (1) at the true radial labels, we first bracket both integration endpoints. From R1063's paired Jensen lower bound and R1067's \(k>.915\),
\[
 B\ \ge k(2qC-q^2)/(2\pi q^2)>.0496 .
\]
For \(0\le\eta\le .35\), pairing the two actual conjugate source poles in the ordinary Poisson measure gives paired reciprocal denominator \(A_0/(A_0^2-D^2)\), where \(A_0=q^2+2(1-q\cos u)(1-\cos\eta)\), \(|D|=2q|\sin u\,\sin\eta|\), and \(u\in[-\pi/4,\pi/4]\). Uniformly \(A_0>1.756,\ |D|<.672\); the numerator has mean \(2qC-q^2<.617\). The R1067 upper factor \(K_1<1.107\) gives
\[
 B<\frac{1.107\cdot .617}{2\pi\cdot1.756[1-(.672/1.756)^2]}<.073 .
\]
On the same angular interval \(|U|\le.510\sin^2(.35/2)\) so \(f_\phi<1.001\). The length to \(\eta=.35\) in either meridian is less than \(3.63(.073)(.35)(1.001)<.093\). Both upper integration endpoints in (1) therefore exceed \(\eta=.35\). Conversely the first endpoint has \(\eta<.517\) by the lower density. Its full arclength is \(<.0931\), using \(|U|\le .510\sin^2(.517/2)\). Thus \(R-a<.0931\) and the other \(\eta<.519\). Both radii lie strictly inside \(a+.026W\), and \(\cos(2\eta)>0\) throughout both integration intervals.

On \(0\le\eta\le .35\), \(|U|\ge 2m\sin^2(\eta/2)>.118\eta^2\) for \(\eta>0\); also \(\cos(2\eta)>.764\). Summing the two respective positive integrals in (1) and discarding only positive pieces gives
\[
 e_{12}\ge
 \frac{3.63(.0496)(.118)^2(.764)(.35)^5}{5(1.001)(1.113)}
 >1.7\,10^{-6}.                                                        \tag{2}
\]
The symmetric operator norm bounds the absolute mixed entry. This is a lower bound for the exact original collar with its actual registration; it gives no lower bound for a represented field that changes that collar by quintic endpoint lifts, interpolation or a different spatial deformation.

## Actual finite lengths and positions available after replacing both collars

Let \(F^0(r,s)=r S(r)e(s)\) be the true initial field. Let \(Q_\alpha\) denote a vertical rotation, \(\mathcal R_\alpha=Q_\alpha S(a)Q_{-\alpha}S(a)^{-1}\). These are world poses about the marked origin. On \([a,a+h]\) prescribe \(\mathcal R_\alpha F^0\), on \([b-h,b]\) prescribe \(F^0\). They agree with the actual mast and housing at the old two rims in all the required jets, and both preserve the full original metric at every same material label. We will use precisely the points
\[
 p=\mathcal R_\alpha F^0(a+h,s),\quad q_1=F^0(b-h,s),\quad
 D=q_1-p,\quad d_D=|D|,\quad
 L_h(s)=\int_{a+h}^{b-h} f_s(U(r))\,dr .                                \tag{3}
\]
No independent choice of endpoints, phase-dependent target metric or relabelling of one rim is allowed.

We first improve the actual unnormalized mass \(M_0\). The ordinary source measure has mass one; the killed measure is pointwise bounded by it. With \(P=\cos(\theta/2)\), \(|w|^2=m^2P^4\) and
\[
 {\mathbb E}_{\rm ordinary}P^4
 =\big[3+4(qC-1)+(1-2qC+2q^2/\pi)\big]/8>.444.
\]
This is the evaluation of the two ordinary harmonic Fourier moments at the true poles, as in R1067. If \(0\le k\le .0576\), then \(\sqrt{(1-k)/(1+k)}\le1-.970 k\). Squaring leaves \(k[.060+(.970^2-1.940)k+.970^2k^2]\ge0\). Consequently
\[
 M_0\le l(\lambda m)\big[1-.970\,m^2(.444)\big]<.987.
\]
Keeping the displayed stronger expression in the denominator, and using
\(d_s=2\lambda m/(1-\lambda^2m^2)\), (5) in R1063 gives
\[
 \frac1W\int_a^b f_s(U)\,dr
 \ \ge\ \frac{1+d_s^2/[2(1+\sqrt{1+d_s^2})]}
                  {l(\lambda m)[1-.970\,m^2(.444)]}>1.025 .             \tag{4}
\]
The symbol \(d_s\) here is a constant source modulus. Equation (4) holds at every material longitude.

At either physical end a width of .10 corresponds to \(\eta\le .10/(3.63\cdot .0496)<.556\), measuring \(\eta\) from the matching cusp. Throughout both intervals \(|U|\le .510\sin^2(.556/2)<.039\), hence \(f_s\le1+.039^2/2\). In particular \(L_h\ge (W-2h)+.025W-2h(.039)^2/2\).

For the end chord one needs the **full rotation**, including axial spin. Write \(S(a)\) as a unit quaternion with positive scalar part. R1067 gives \(2|q_H|=2\sin(\vartheta/2)<.316\) for its two horizontal vector entries and total driver norm \(T_U<.52\). The vertical vector component has zero terms of odd degree in the ordered exponential because the angular velocity is horizontal. Its absolute value is bounded by \(\cosh(T_U/2)-1<.0341\), from the ordered-integral factorial bounds. The scalar part is positive by \(T_U<.52\). Its full rotation angle is therefore \(<2\arcsin\sqrt{(.316/2)^2+.0341^2}<.325\). Its conjugate \(Q_\alpha S(a)Q_{-\alpha}\) has the same bound. The two small end intervals cost at most \(.1(.039)/1.02\) and \(.1(.039)/4.55\) in frame angle. Thus the angle between the two unit endpoint positions in (3) is \(<.330\). With \(l=W-2h\) the actual space chord consequently satisfies
\[
 l\le d_D\le l+\frac{(a+h)(b-h)(.330)^2}{2l}
 \le l+\frac{1.12(4.55)(.330)^2}{2(3.43)}<l+.0810 .                 \tag{5}
\]
The middle ratio increases with \(h\in[0,.10]\), since its numerator has positive derivative \(b-a-2h\) and its denominator decreases. Combining (4),(5) yields
\[
                L_h(s)-|D(s,\alpha)|>.0090                             \tag{6}
\]
uniformly for all actual parameters. For \(h=.10\) this includes the entire material window previously responsible for (2), while leaving more than 3.52 units of actual central meridian length.

## A global one-parameter bow at every actual pair of new rims

For a fixed \(h\in(0,.10]\) write \(E=D/d_D\), and use the graph \(p+yD+f(y)\), \(f\cdot E=0,\ 0\le y\le1\), in the plane bundle perpendicular to the chord. The direction \(E\) lies within .110 radians of \(e(s)\). In fact \(D\) makes with the outer unit endpoint angle at most \(\arctan((a+h)\sin(.330)/(W-2h))<.106\), and the outer frame cost is \(<.00086\). The true initial radial tangent makes with \(e(s)\) angle \(<.52+\arctan .510<1.00\) on the entire ray, so at \(\alpha=0\) the full initial ray is a genuine smooth such graph. The two prescribed rigid continuations are also graphs near their ends, uniformly in phase and longitude. At the inner cut the orientation of the rotated reference frame costs \(<.325+.004\) and the radial tangent's angle inside that frame \(<\arctan .039\). At the outer cut the corresponding costs are \(<.00086,\arctan .039\). Uniform compactness gives a common positive graph interval at either end, into the central domain. The extensions here are the two actual rigid fields evaluated just beyond the cuts, so their derivatives are the true spatial derivatives of those same fields.

Let \(f_L,f_R\) be these two graph functions, vanishing at \(y=0,1\), respectively. Choose a smooth cutoff, one on an end interval of parameter size \(\delta\) and zero beyond \(2\delta\) at each end. Multiply and add the respective two graph functions to obtain \(k_\alpha(s,y)\). Each height is \(O(\delta)\) on the support of its cutoff derivative and the graph slopes are uniformly bounded. Thus \(\int_0^1|k_\alpha'|dy\le C\delta\) with \(C\) independent of \(s,\alpha,\delta\). Choose \(\delta\) once so \(C\delta<.004\), also staying in the graph domains. The actual length satisfies
\[
       {\mathcal L}_{D}(k_\alpha)
       =\int_0^1 \sqrt{d_D^2+|k_\alpha'|^2}\,dy <d_D+.004<L_h-.005 .
\]
It already agrees with the full prescribed rigid graphs on both true end intervals.

At \(\alpha=0\), write \(f_{\rm old}\) for the actual whole central graph, and set \(b_0=f_{\rm old}-k_0\). It is zero on both complete end intervals and its derivative is not identically zero, since \(\mathcal L_{D_0}(f_{\rm old})=L_h\). In fact \(\int |b_0'|\ge L_h-\mathcal L_{D_0}(k_0)>.005\). Carry \(b_0\) to \(E^\perp\) by the shortest proper rotation from \(E(s,0)\) to \(E(s,\alpha)\). The dot product of these unit vectors is at least \(\cos(.220)>0\); the Rodrigues formula gives a smooth periodic rotation on the full parameter cylinder. Call the result \(b_\alpha\). Now set
\[
 f_\alpha=k_\alpha+\rho b_\alpha,\qquad
                    {\mathcal L}_{D}(k_\alpha+\rho b_\alpha)=L_h .       \tag{7}
\]
For every ray the scalar left side is strictly convex in \(\rho\). Indeed the Hessian of \(w\mapsto\sqrt{d_D^2+|w|^2}\) is positive definite for \(d_D>0\), and \(b_\alpha'\) is nonzero on an open set. It tends to infinity as \(\rho\to+\infty\) since \(\int|b_\alpha'|>.005\). At zero the strict lower-length margin holds. Consequently there is a unique positive root with positive derivative. All constants can be taken uniform over the whole parameter cylinder: the reverse triangle inequality bounds the positive root above using \(L_h+\int|k_\alpha'|\) and \(\int|b_\alpha'|\), and convexity gives positive derivative at least \(.005/\rho\). The ordinary implicit function theorem thus gives smooth dependence, including at the angular seam. At initial phase its root is exactly one, so the original **entire** \(F^0\), including all central nonplanarity, is returned. The terminal phase is the original prescribed one for the mast and the exterior.

Recover the actual material radius by the unique increasing change equating accumulated graph arclength from the inner cut to \(\int_{a+h}^r f_s(U)\,dr\). The graph is regular, with speed at least \(d_D\). Its full length is \(L_h\), and each rigid end graph already has the prescribed native speed in its own material radius. Inversion forward at the inner cut and backward at the outer cut gives the exact original material labels on genuine open intervals. This pays the complete seam jets and preserves \(g_{rr}=f_s(U)^2\) everywhere, with both other Gram entries exactly original throughout the two collars. The rays themselves are embedded graphs. This construction at the explicit width .10 gives a globally defined strong \(C^2\) map on the marked closed sphere. The initial sphere and terminal crown alone give the full held distance and fixed grip from R1067. Immersion between different angular fibers and a two-sided normal tube for this particular wide shooting construction require additional control.

## A uniformly embedded realization on a fixed positive pair of collars

We give a different realization to retain the strict reach on the same core and collars when \(h\) is sufficiently small and positive. Let \(F^*(r,s,\alpha)\) be the R1067 registered original field. It and the just-prescribed rigid collar agree in their full two-jet at their common end circle, including the \(s\) labels: this uses \(U=O(\mathrm{dist}^2)\), the exact clock register and the true planar rigid pose. All one-sided higher derivatives in this argument are bounded uniformly in angles and phases. On each end, with \(x\) its material distance to the rim, the differences and their \(j\) radial derivatives are \(O(x^{3-j})\), \(0\le j\le 2\). These estimates also hold after any fixed finite number of angular and phase derivatives by differentiating the identical seam jets. Multiply the difference by a smooth function of \(x/h\), equal to one for \(x\le h\) and zero for \(x\ge 2h\), to replace \(F^*\) with the rigid fields there. Call this Cartesian interpolation \(J_h\). It differs from \(F^*\) by \(O(h^{3-j})\) in its first three radial orders on end supports of total width at most \(4h\). In particular its total radial length differs from the fixed true target \(L=WF_*\) by \(O(h^3)\), also after any fixed number of angular and phase derivatives.

Choose a fixed smooth nonnegative \(\chi\), compactly supported in a central radial interval, strictly positive on a subinterval. Write \(T^*=F_r^*/|F_r^*|\) and \(\zeta=\chi\partial_r T^*\). Each genuine original meridian is an analytic non-straight curve in the open interval. This follows from the affine-spanning endpoint expansions (2),(3) in R1070, the analytic positive density there and invariance under the actual rigid motion and strictly increasing arclength registration. Thus
\(\int\chi|\partial_r T^*|^2\,dr\) has a strictly positive minimum over all \(s,\alpha\). For small \(h\), \(J_h=F^*\) on \(\mathrm{supp}\,\chi\). The derivative at \(u=0\) of the length of \(J_h+u\zeta\), by integration by parts, is exactly \(-\int\chi|\partial_r T^*|^2dr\). Positive speeds and smooth dependence give a uniform neighborhood with this derivative bounded away from zero. Consequently there is a unique near-zero \(u(s,\alpha)=O(h^3)\) restoring the full radial length, with the same order for its first two angular derivatives by implicit differentiation. At \(\alpha=0\), \(u=0\) and \(J_h=F^0\). This correction pays the true two endpoint positions without any jump: it vanishes identically near both collars.

Reparametrize each resulting curve by the fixed initial accumulated arclength as above. Before the inverse its speed differs from that of \(F^*\) by \(O(h^2)\) on the end transitions and by \(O(h^3)\) on the fixed central support; the radius derivative of that difference is \(O(h)\). The periodic angular derivatives up to order two obey the same estimates. The accumulated lengths and their first two angular derivatives differ by \(O(h^3)\). Differentiating the scalar inverse with positive speed bounded away from zero yields a material map differing from the identity by \(O(h^3)\) in value, \(O(h^2)\) in first radial derivative and \(O(h)\) in second radial derivative; the mixed and angular derivatives obey the preceding integrated and once-differentiated bounds. Forward and backward equality on the exact rigid sleeves proves they survive this final registration unchanged. The entire resulting phase family thus tends to \(F^*\) uniformly in spatial \(C^2\) as \(h\downarrow0\), with the initial field **identical** for every \(h\).

Fix once any sufficiently small positive \(h\). For this single input and this fixed family the original radial metric is exact everywhere, all three rows hold throughout both sleeves, the full error on the central complement is at most the actual R1067 bound plus \(O(h)\), and the normalized reach, fixed open grip, held and reflection-allowed separation continue to hold. For reach, use any fixed tube radius strictly between \(.03D_0\) and .47; the compact phase normal-product argument for \(C^2\) perturbations of the embedded closed surface is exactly the one in R1067/R1070. For the quotient the four unique floor marks are retained and the changed upper maps are spatially smooth away from the same piecewise-smooth seams. The held witness uses the unchanged entire initial sphere and terminal rigid crown. Neither \(h\downarrow0\) nor evaluation of the scalar roots in (7) eliminates the other two Gram entries through the remaining middle region. In particular (2) explains why a fixed original positive-width clamp can survive nominal refinement as a physical error; (3)–(7) give actual compatible boundary data for correcting the central spatial field without that inherited defect.
