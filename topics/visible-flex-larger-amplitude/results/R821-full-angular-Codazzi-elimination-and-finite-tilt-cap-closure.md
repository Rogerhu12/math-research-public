# R821. The complete angular Gauss–Codazzi problem with exact cap moments, mean equation, physical tilt and Cartesian recovery

Write \(r_i=.075,r_o=.22,\ x=\log(r/r_i),\ L=\log(r_o/r_i)\). Fix one radial material metric \(E(r)dr^2+r^2d\phi^2\), \(E\ge1\). Set
\[
 e=\sqrt E,\quad \eta=e^{-1},\quad w=\sqrt{1-\eta^2},\quad H=w w_x=-\eta\eta_x.
\]
Here \(w>0\) in the open annulus and \(w,w_x\to0\) at both true cap rims, as in the original two-valley material. The phase parameter subsequently rotates this one material field. Derivatives, integrals and Fourier coefficients below all use its physical \(2\pi\)-periodic angular label. The formulas first apply to classical fields in the open annulus, with the stated continuous limits at the rims. Whenever first angular derivatives of a residual are estimated we assume those derivatives exist and are bounded. Piecewise smooth radial inputs with common jets can be read slab by slab with the indicated integral identities continued across the seams.

## A full two-cap problem in the real shape operator

Take \(C=F_r/e,\ T=F_\phi/r,\ N=C\times T\), and order the frame as \(O=(C,T,N)\). The whole system, in three dimensionless real shape coefficients \(a,b,y\), is
\[
 b_x=a+e y_\phi,\qquad y_x=e a_\phi-y,\qquad ab-y^2=H.            \tag{1}
\]
Its rotational reference is \(b=w,\ a=w_x,\ y=0\). The frame equations are
\[
\begin{array}{lll}
 C_x=e a N,&T_x=e yN,&N_x=-e(a C+yT),\\
 C_\phi=\eta T+yN,& T_\phi=-\eta C+bN,&N_\phi=-yC-bT .
\end{array}                                                        \tag{2}
\]
The coefficient matrices \(A_x,A_\phi\) on the right of \(O_x=O A_x,\ O_\phi=O A_\phi\) are skew. Their compatibility gives (1) by equating the three off-diagonal entries. Conversely, actual solutions of (1) with periodic coefficients, complete outer horizontal circular frame and \(a,b,y\to0\) at each rim determine the physical annulus. Integrate the \(x\)-equations starting from the complete outer frame. Compatibility propagates the angular equations identically, with their actual period. Integrate \(F_x=r e C\) starting from the entire outer circle. The identity \((r e C)_\phi=(r T)_x\) gives \(F_\phi=rT\) identically, hence all three entries of the prescribed metric at once.

At either rim \(e=1,\ a=b=y=0\). The angular equations give \(C_\phi=T,\ T_\phi=-C,\ N_\phi=0\). Hence the world circle is precisely \(c+r C(\phi)\) for a constant centre, with its actual frame obtained at one ray. All curvatures vanish at that rim. Since \(e_x=0\) there as well, (2) and the position equations give the exact planar polar two-jet \((F,F_r,F_\phi,F_{rr},F_{r\phi},F_{\phi\phi})=(c+r C,C,r T,0,T,-r C)\). This closes the physical inner rigid disk in its obtained pose and the fixed outer cap at its actual rim. It uses neither a free period adjustment nor an assumption of global embeddedness. The latter, the reach and the macroscopic movement are separate geometric requirements.

Reflection in the material plane \(\phi=0\) amounts here to \(a,b\) even and \(y\) odd. Along that spoke \(T\) stays fixed, while \((C,N)\) rotate through the actual signed angle determined by \(e a\). With the usual \(R_y(\theta)\) convention and outer frame at \(\phi=0\), the inner pose has
\[
 \theta=\int_0^L e\,a(x,0)\,dx.                                    \tag{3}
\]
This is a finite angle, including its sign, up to the natural \(2\pi\) choice. The inner centre follows by integrating \(F_x\) on that same spoke and subtracting \(r_i C(0,0)\). An exact field in this system, together with its two rigid caps, therefore provides its complete material-rotation orbit on a single metric.

## Linear elimination for every physical angular mode

The mean of \(y_x=e a_\phi-y\) solves \(m_x=-m\). The rim value forces it to vanish. Write \(y=V_\phi\) with \(\langle V\rangle=0\), and \(b=m+B,\ \langle B\rangle=0\), where brackets denote the normalized angular integral. The complete two Codazzi equations now have the following exact common solution:
\[
\begin{split}
 a&=m_x+\eta(V_x+V),\\
 B&=\eta V+J,\qquad J(x,\phi)=\int_L^x [(\eta-\eta_x)V+eV_{\phi\phi}](s,\phi)\,ds.            \tag{4}
\end{split}
\]
For every legitimate solution these identities follow by angular integration and the prescribed outer rim. Conversely every \(V\) with the specified regularity gives the two pointwise identities in (1), before imposing any Gauss equation. Require \(V,V_x\to0\) and enough angular continuity that \(V_\phi\to0\) at both rims. Write
\[
 c=\eta^2-\eta\eta_x=1-w^2+H.
\]
For \(n\ne0\), \(J_n'=e(c-n^2)V_n\), where the prime means \(d/dx\). The full inner-rim angular condition \(B(0,\cdot)=0\) is exactly the single radial moment in each physical mode
\[
 \int_0^L e(c-n^2)V_n\,dx=0.                                      \tag{5}
\]
No additional Cauchy condition on \(J_n\) is needed. The mean must still satisfy \(m,m_x\to0\) at the rims.

One can impose (5) on an entire smooth or strip-analytic angular field with one bounded projection. At an interior maximum \(E>1\) one has \(\eta_x=0\), \(c=1/E<1\). Choose one nonnegative nonzero smooth radial bump \(d\) where \(c<1-\epsilon\). For every \(n\ne0\) subtract
\[
 d(x)\,\frac{\int_0^L e(c-n^2)V_n\,dx}{\int_0^L e(c-n^2)d\,dx}
\]
from \(V_n\). The denominator is strictly negative and grows in magnitude at least as a constant times \(n^2\). The multiplier on the integral is bounded uniformly in mode after accounting for its numerator. This single projection retains every field already satisfying the true rim condition. Another exact construction on an interior region where \(c\ne n^2\) is to prescribe any compactly supported \(J_n\) and use \(V_n=J_n'/[e(c-n^2)]\). Compact packets serve as corrections; the original genuine endpoint rays can be kept.

The same linear system has a stable unrestricted high-frequency form. A prescribed \(b_n(x)\) gives
\[
 y_n'+(1-En^2)y_n=in e\, b_n',\qquad
 y_n(x)=-in\int_x^L e^{-\int_x^s(En^2-1)\,dt}\,e(s)b_n'(s)\,ds. \tag{6}
\]
For \(n\ge2\) this bounds its sup norm by \(n\|e\|_\infty\|b_n'\|_\infty/(n^2-1)\). Negative indices follow by conjugation. In particular the high-frequency part of this Codazzi elimination has a one-angular-derivative gain, regardless of the alternating sign of the material Gaussian curvature. The remaining nonlinear Gauss equation does not acquire an inverse from this estimate.

The true \(j=2,3\) infinitesimal height rays \(f_j(r)\cos(j\phi)\) in R814 enter these variables directly. At the rotational reference the identity \({\rm II}_{r\phi}=(u_{r\phi}-u_\phi/r)/(N\cdot e_z)\) and \(N\cdot e_z=\eta\) give
\[
 V^{(1)}=(f_j'-f_j/r)\cos(j\phi).
\]
Here the prime on \(f_j\) is the original \(r\)-derivative. Both this function and its \(x\)-derivative tend to zero on the two true cap rays. This identifies physical initial directions without dividing by the rapidly vanishing \(w\).

## Nonlinear mean, inner closure and a signed amplitude control

Define the quadratic radial density
\[
 S(V)=\langle V_\phi^2\rangle-\eta\langle B(V_x+V)\rangle .
\]
The angular mean of the Gauss equation in (1) is precisely
\[
 m\,m_x=H+S(V),\qquad
 m(x)^2=w(x)^2+2\int_L^x S(V)(s)\,ds.                            \tag{7}
\]
Where the right side is positive choose the positive root, the continuation of the original cap branch. Its vanishing at the inner rim is exactly the scalar condition \(I(V)=\int_0^L S(V)\,dx=0\). For general noncompact endpoint rays one also verifies \(m_x\to0\) and the cap regularity from the actual rate of this primitive; a vanishing endpoint value alone is insufficient.

For fields obeying (5) and the clamped endpoint limits, integration by parts gives
\[
 I(V)=-\int_0^L e\langle J_\phi V_\phi\rangle\,dx.                \tag{8}
\]
Indeed \(B_x=\eta(V_x+V)+eV_{\phi\phi}\). Integrate the term containing \(V_x\) in \(S\) by parts, and integrate \(\eta^2\langle VV_x\rangle\) once more. This gives \(-\int(\eta-\eta_x)\langle J V\rangle\). Now use \(J_x=(\eta-\eta_x)V+eV_{\phi\phi}\); the \(JJ_x\) boundary term is zero. In any nonzero mode supported away from zeros of \(c-n^2\), its contribution to (8), with conjugate modes counted in the sum, is
\[
 -n^2\,{\rm Re}\int_0^L\frac{\overline J_n J_n'}{c-n^2}\,dx
 =-\frac{n^2}{2}\int_0^L\frac{c_x|J_n|^2}{(c-n^2)^2}\,dx .      \tag{9}
\]
The identity (8) remains valid without division when \(c=n^2\).

Suppose two smooth interior intervals have opposite strict signs of \(c_x\). Choose two different positive frequencies with \(n^2>\sup c\) there and one real cosine packet \(J_n\) compactly supported on each interval. Both packets obey every moment and two-jet rim condition, and their finite quadratic fees \(I_+>0>I_-\) have strictly opposite signs. Their mixed fee vanishes by angular orthogonality. The combination of the first packet and \(\sqrt{I_+/(-I_-)}\) times the second pays \(I=0\) exactly, at arbitrary common scale. The same two distinct modes can compensate an existing \(I\) if unused by the original field. For an original field with coefficients in these slots use the actual quadratic including its cross term, or choose controls orthogonal in the corresponding radial bilinear form. In the latter case each sign-definite interval has an infinite-dimensional test space and removing one real constraint leaves a nonzero packet of its original strict sign. This gives an exact real-amplitude balance on a fixed \(E\). Compact additions completed in this way perturb \(m^2\) only in the interior if the background has the true endpoint rates. For small enough compact perturbations around an interior with strict positive radicand this preserves the positive branch. The full finite-scale radicand and \(m_x\) must still be evaluated.

After (4), (5), (7) and this scalar closure, the entire remaining intrinsic field equation is the *zero-mean* real equation
\[
 {\mathsf P}_{\ne0}
 \{m\,\eta(V_x+V)+m_x B+\eta B(V_x+V)-V_\phi^2\}=0.              \tag{10}
\]
It is posed on one unrestricted periodic angular function. The signed true tilt (3) in the reflection class becomes the nonsingular finite functional
\[
 \theta=\int_0^L V(x,0)\,dx-\int_0^L e_x(m-w)\,dx .              \tag{11}
\]
Use \(\int e\,w_x=\int dw/\sqrt{1-w^2}=0\) and the clamped endpoints of \(V,m,w\) in (4). Neither (9) nor a small nonzero tilt coefficient solves (10) or proves that (11) can attain a specified macroscopic angle on one of its solutions.

## From a zero-mean residual to true Cartesian jets

Write \(G=ab-y^2-H\) for the actual value of the left residual. When the two Codazzi equations hold, the entire connection curvature
\[
 {\cal K}=\partial_x A_\phi-\partial_\phi A_x+[A_x,A_\phi]
\]
has only entries \((1,2)=-eG,\ (2,1)=eG\). Its operator norm is \(e|G|\), and its angular derivative has norm \(e|G_\phi|\). Integrate the skew \(x\)-ODEs and position from either complete rigid rim, using the exact material ring jets there. For the resulting world field let
\[
 D=O_\phi-OA_\phi,\qquad H_1=F_\phi-rT .
\]
These satisfy
\[
 D_x=DA_x-O{\cal K},\qquad (H_1)_x=r e D{\bf e}_1,\qquad
 (D_\phi)_x=D_\phi A_x+D\,\partial_\phi A_x-O_\phi{\cal K}-O{\cal K}_\phi.     \tag{12}
\]
Each defect is zero at its starting rim when the true coefficient limits hold. Right multiplication by the skew evolution is isometric. Thus \(\|D\|\le\int e|G|\) along the actual spoke and \(\|H_1\|\le\int r e\|D\|\). Each one-sided field has exactly \(F_x=r e C\), and its relative metric discrepancy from the radial design is at most \(2q+q^2,\ q=|H_1|/r\).

For explicit uniform costs let \(d=\int_0^L e\|G\|_\infty dx,\ h_1=d\int_0^L r e\,dx\), where angular maxima are taken at each radius. Then
\[
 d_1=\int_0^L[d\|\partial_\phi A_x\|_\infty+
                (\|A_\phi\|_\infty+d)e\|G\|_\infty+e\|G_\phi\|_\infty]\,dx
\]
bounds \(\|D_\phi\|\); set \(h_2=d_1\int_0^L r e\,dx\). From (2) and (12) every one-sided jet is given by
\[
 F_{xx}=(re)_x C+r e^2 a N,\quad
 F_{x\phi}=r e(\eta T+yN+D{\bf e}_1),\quad
 F_{\phi\phi}=r(-\eta C+bN+D{\bf e}_2)+(H_1)_\phi,
\]
with \(\|(H_1)_\phi\|\le h_2\). These formulas address the genuine second derivatives needed for a curvature test.

Register the inner full circle and frame by the actual outer solution on the one spoke \(\phi=0\), then develop from the inner true circle in the opposite direction. There is equality of both world positions and frames on that entire spoke by uniqueness of the \(x\)-ODE. At fixed \(x\), integrate around the shorter material angular arc (length at most \(\pi\)). The difference of the two angular frame equations has right multiplication by the same skew \(A_\phi\) and forcing \(D_o-D_i\), so \(\|\Delta O\|\le2\pi d\). Also \(\|\Delta F_\phi\|\le r\,2\pi d+2h_1\) and \(\|\Delta F\|\le \pi(r_o\,2\pi d+2h_1)=:d_0\). These costs use complete periodic curves. In the exact case all are zero.

Use a fixed radial \(C^2\) cutoff \(\chi(x)\) which is zero near the inner rim and one near the outer rim, \(0\le\chi\le1\). The sewn \(F=(1-\chi)F_i+\chi F_o\) is periodic, has the two actual rigid cap jets and is reflected if the scalar data are reflected. Relative to the inner orthonormal target frame, its normalized \(x\)-column deviation is at most \(2\pi d+\|\chi_x\|_\infty d_0/\min(re)\). The angular column deviation is at most \(2\pi d+h_1/r_i\). Thus the Euclidean norm \(q\) of these two upper bounds gives a whole-strip relative Gram guarantee \(2q+q^2\). For the second jet, use the one-sided formulas above and the actual product-rule additions \(2\chi_x\Delta F_x+\chi_{xx}\Delta F\) in \(F_{xx}\) and \(\chi_x\Delta F_\phi\) in \(F_{x\phi}\). This supplies explicit bounds or direct field evaluation without inferring curvature from the first fundamental form alone. In the actual rotated family the positive-tolerance target is its real fixed initial metric. If the all-phase bounds relative to the rotational design are \(\epsilon<1\), the corresponding true-initial bound is \(2\epsilon/(1-\epsilon)\), as in R816.

The full shell still requires positivity of the radicand and immersion, true cap clearance, a fixed open grip, all-world macro witnesses, and uniform reach. R662 can transfer verified local principal-curvature and the two positive normal-plane projection bounds to suitable same-piece normal-ball checks under its actual nesting hypotheses. Equations (10) and (11) on the same field remain the central nonlinear and finite-amplitude requirements.
