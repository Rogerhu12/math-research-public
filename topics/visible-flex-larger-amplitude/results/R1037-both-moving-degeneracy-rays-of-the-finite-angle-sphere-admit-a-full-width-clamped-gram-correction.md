# R1037. Both moving degeneracy rays of the finite-angle sphere admit a full-width clamped radial Gram correction

This is an actual global linearized result, including the two real material rims, on one fixed finite-angle sphere. It also supplies a direction that improves both members of every pair attaining the whole-phase radial defect. Finite-angle exact two-row geometry and normal balls come from R1036. An arbitrarily high angular boundary layer is not ruled out by the elementary finite-order remark below.

## The correct physical end order

Start with (1) of R1036, its actual complete rigid cap and its numeric \(a,b,w,A\). Hereafter let \(\delta=10^{-5}\) be fixed. In its body angular velocity multiply **both** components of \(U=r\omega\) by
\[
 g(t/\delta)\,g((1-t)/\delta),\qquad g(s)=
 \begin{cases}1-(1-s)^9(1+9s),&0\le s\le1,\\1,&s\ge1.\end{cases}
\]
This is a \(C^8\) splice and \(g(s)=45s^2+O(s^3)\) at zero. The actual endpoint order of \(U\) is now four. Its complex direction, the radii of its two maxima, and their exact magnitudes do not change. Integrate the actual new frame ODE with \(S(b)=I\) and use its actual inner pose; apply one common horizontal yaw as in R1036. Freeze this one input before any of the constructions below.

For clarity, the hard geometric inequalities are strict on this fixed new item too. The two collars where the input changed have original \(|U|\le .595\sqrt7\,\pi^2\delta^2<16\delta^2\), and \(|U'|<12\delta\) in physical \(r\) by differentiating the two component formulas. Since \(g'=90s(1-s)^8<4.3\), the new \(|U'|\) there is \(<36\delta\). The ambient Hessian bound (6) of R1036 on these collars is now \(<.001\); on the rest its pointwise estimate is unchanged, since it depended on body velocities, not on the accumulated matrix pose. The sign and length estimates (3)–(5) are unchanged to less than \(10^{-11}\) on their primitive inputs by the two length-\(3\delta\) intervals and their \(16\delta^2\) bound. Equation (7) is still valid, and the loss to either lower bound on \(\int U_i^2dr\) is at most \(6\delta(16\delta^2)^2\). Thus reach \(\ge.48,\ D_0<15.73,\) whole held \(>3.24\), the fixed grip of diameter 3.30 and positive reflection-allowed quotient still hold. The central annulus still has its complete period and exact \(g_{\psi\psi}=r^2,\ g_{r\psi}=0\). The nonconstant part of \(g_{rr}=1+v^2\), \(v=U_x\sin\psi-U_y\cos\psi\), is the actual remaining quantity.

## Complete linear equations on this annulus

Put \(e=(\cos\psi,\sin\psi,0),\,t=e_\psi,\,n=e_z\). Express a Cartesian variation as \(Y=S(r)(X e+y t+z n)\). All three letters are actual functions on \([a,b]\times S^1\). Direct differentiation of the position \(F=rS(r)e\) gives
\[
 \delta g_{\psi\psi}=\delta g_{r\psi}=0
 \quad\Longleftrightarrow\quad
 X=-y_\psi,\qquad r y_r=(1+\partial_\psi^2)y+v_\psi z-v z_\psi .   \tag{1}
\]
Under precisely these two equations the remaining row is
\[
 \tfrac12\delta g_{rr}
 =v(z_r+z_{\psi\psi}/r)
 -\{y_{\psi\psi\psi}+(1+v^2)y_\psi-vv_\psi y\}/r.                  \tag{2}
\]
For example \(S^TY_r=(X_r-vz/r)e+(y_r-v_\psi z/r)t+
(z_r+(vX+v_\psi y)/r)n\). Insert \(S^TF_r=e+vn\), differentiate (1) in \(\psi\), and use \(v_{\psi\psi}=-v\) for the cancellation of the undifferentiated \(vz/r\) terms. In particular prescribing \(z_r\) by division by \(v\) alone would neglect the two actual labels where this coefficient vanishes.

Use the target \(\delta g_{rr}=V^2/2-v^2\), where
\[
 v=V(r)\cos\xi,\qquad \xi=\psi-\phi(r),\qquad
 e^{i\phi}=(-U_y+iU_x)/V,\quad V=|U|.
\]
Each wave must be evaluated at the same original material angle when taking \(r\) derivatives. Put \(x=\log r\), dot \(=d/dx\), \(p=\dot\phi\). The direction is determined by \((-\,\sqrt6\cos\pi t,1)\). On the entire open physical interval \(p\ne0\) since \(\sin\pi t>0\); it has a simple zero at either end, with a real analytic one-sided germ. Both limits of the direction itself exist. On the two rays \(\xi=\pi/2,3\pi/2\), (2) requires
\[
 (\partial_\psi^3+\partial_\psi)y=-rV^2/4=:P(r).                    \tag{3}
\]
We next solve (1) and (3) on the entire continuum, without imposing a Fourier cutoff on a subsequently unmeasured solution. The fields constructed in this step are specific finite harmonics.

Take \(z=f\cos3\xi+g_1\sin3\xi,\ y=\sum_{j=2,4}(A_j\cos j\xi+B_j\sin j\xi)\). In its sine columns the actual operator \(v_\psi z-vz_\psi\) sends \(\cos3\xi\) to \(V(2\sin2\xi+\sin4\xi)\); for the other column it sends \(\sin3\xi\) to \(-V(2\cos2\xi+\cos4\xi)\). Thus the four genuine equations are
\[
\begin{split}
 \dot A_2&=-3A_2+2pB_2-2Vg_1, &\dot B_2&=-3B_2-2pA_2+2Vf,\\
 \dot A_4&=-15A_4+4pB_4-Vg_1,&\dot B_4&=-15B_4-4pA_4+Vf .
\end{split}                                                         \tag{4}
\]
In this even \(y\) sector the two conditions (3) agree, giving \(6B_2-60B_4=P\). Set \(D=B_2-2B_4,\ C=A_2-2A_4\). Subtract in (4) to obtain the following exact reconstruction:
\[
\begin{split}
 B_4&=(6D-P)/48,\qquad B_2=D+2B_4,\\
 A_4&=(\dot D+P/2+2pC)/(4p),\qquad A_2=C+2A_4,\\
 \dot C-9C&=6\dot D/p+3P/p+\tfrac32pD+pP/12.                       \tag{5}
\end{split}
\]
Choose \(D\) near each endpoint as the local primitive \(\dot D=-P/2\) vanishing at that endpoint, then splice smoothly between these two choices in the interior. Add a single real compactly supported smooth interior multiple to make the integral of \(e^{-9x}\) times the right-hand side of the last equation vanish. This is possible on the actual fixed donor: the functional on compact variations of \(D\), after integration by parts, has coefficient
\[
 e^{-9x}(54/p+6\dot p/p^2+\tfrac32p).
\]
It is not the zero function; near the left endpoint its middle term has a nonzero second-order pole whereas the other terms have at most a simple pole. Use a bump of one sign where the coefficient is bounded away from zero. The ordinary constant-coefficient initial value problem for \(C\), with \(C(\log a)=0\), now also gives \(C(\log b)=0\). Formula (5) determines the other four functions. Complete (4) by
\[
 Vf=\dot B_4+15B_4+4pA_4,\qquad Vg_1=-\dot A_4-15A_4+4pB_4 .
\]
The two remaining rows follow from the differences used in (5). This achieves both continuum rays, with the actual moving direction and no zero of \(V\) in the interior. No shooting parameters are reset at a different \(r\).

At either endpoint let \(l\) be distance in \(x\) to the endpoint. Both \(r-r_{\rm end}\) and the one-sided time \(t-t_{\rm end}\) are comparable to it. If the order of \(V\) is \(k=4\), then \(P=O(l^{2k})\), \(D=O(l^{2k+1})\), and \(C=O(l^{2k+2})\) by its IVP at that end after the cancellation \(6\dot D+3P=0\). Here (5) gives \(A_4=C/2\). Thus \(B_j=O(l^{2k})\), \(A_j=O(l^{2k+2})\), \(f=O(l^{k-1})\) and \(g_1=O(l^{k+1})\). These statements retain both differentiated endpoint orders since all the one-sided functions in these formulas have smooth germs after division by the displayed leading powers. The \(C^8\) join away from the ends is ample for the actual \(C^2\) fields. Every Cartesian trace through order two of \(Y\) vanishes at both physical rims, including the material mixed and angular jets. Hence extending it by zero to the actual cap and disk is \(C^2\).

This end issue matters. On the old order-two clock, if one insisted on this same finite system and the clamped \(C^2\) field, then \(f,g_1=o(l^2)\); solving (4) from zero would give \(y=o(l^5)\) in these fixed modes. That cannot give the nonzero fourth-order leading coefficient in (3). This observation concerns the specific modal class and the clamped physical rim. It is not a general uniqueness assertion about a \(C^2\) field with uncontrolled higher angular derivatives.

## Noncentral radial motion and the actual extrema

The construction so far moves physical radii, since \(\delta|F|=X=-y_\psi\); \(P\ne0\) requires \(y\) to have a nonconstant angular term. A different release is also needed for a possible exact solution. If a full radial-metric candidate retained \(F(r,\psi+\pi)=-F(r,\psi)\) about one fixed center, its oriented normal would be equal at the two labels and its second fundamental form would change sign. On any positive-curvature parallel that form is definite, whose two signs cannot be joined continuously around the same circle. Hence a target \(E(r)dr^2+r^2d\psi^2\) of such an exact field must have \(K=E'/(2rE^2)\le0\) everywhere. The actual planar end jets give \(E(a)=E(b)=1\); hence \(E\equiv1\), in contradiction with the longer endpoint chord of a genuinely tilted centered pair. This rules out the exactly centrally antisymmetric class even after releasing the pointwise spherical-radius constraint. It is an exact-metric observation and imposes no such symmetry on Run 125.

There is an independent noncentral direction compatible with the two true rays and both rims. Take another \(z=f_2\cos2\xi+g_2\sin2\xi\), so that (1) couples \(y_1,y_3\). Its cosine column feeds the two sine rows with factors \(3V/2,V/2\); its sine column feeds the two cosine rows with their negatives. Condition (3) for this additional sector is zero on both rays and amounts to \(A_3=0\). Set
\[
 Vg_2=6pB_3,\qquad Vf_2=2(\dot B_3+8B_3),\qquad B=B_1-3B_3.
\]
Then exactly the two remaining real equations are
\[
 \begin{pmatrix}\dot A_1\\\dot B\end{pmatrix}
 =\begin{pmatrix}0&p\\-p&0\end{pmatrix}
  \begin{pmatrix}A_1\\B\end{pmatrix}
 +\begin{pmatrix}-6p\\24\end{pmatrix}B_3 .                          \tag{6}
\]
On any interior open interval take nonzero \(B_3\) smooth of compact support annihilating the two real terminal variation-of-constants integrals for (6) with zero incoming state. Such functions exist: a linear map from three independent disjoint bumps to \(\mathbb R^2\) has a nontrivial kernel, and their independent supports ensure the resulting function is nonzero. Then \((A_1,B)\) vanishes before and after that interval. This angular sector has an actual even physical deformation under \(\psi\mapsto\psi+\pi\). In particular the third harmonic in \(X=-y_\psi\) cannot come from merely moving the common center (a translation has radial projection of angular degree one). Choose the interval away from the two radii where \(|U|=M\); the new contribution and its derivatives vanish there. An arbitrarily small nonzero constant multiple suffices to release the old common-center constraint to first order. Each mark and each physical cap is unchanged by this field.

For additional control set \(z_1=h(r)v/V\), \(y_1^{\rm add}=0\), with \(h\) smooth and compact in the open radial interval. The right side \(v_\psi z_1-v(z_1)_\psi\) vanishes identically. Equation (2) shows that this cannot affect the two zero rays; at a radius where \(h=0\) and \(v=\pm V\) it contributes \(Vh'\) to \(\delta g_{rr}/2\) at either maximum. The maximum of \(y^2(7-6y)\) is achieved at \(y=7/9\) for exactly two interior radii \(r_1,r_2\). At each of them the existing even sector from (4) gives identical values of \(\delta g_{rr}\) at the two antipodal maxima; the noncentral sector was supported away from them. Prescribe independently \(h(r_i)=0\) and \(h'(r_i)\) so that
\[
    \delta g_{rr}= -M^2/2\quad(v=\pm M),\qquad
    \delta g_{rr}= +M^2/2\quad(v=0),\qquad r=r_1,r_2 .              \tag{7}
\]
Two ordinary disjoint linear-times-bump functions realize these conditions without touching either true rim.

For the resulting single \(Y\), the remaining discrepancy \((V^2/2-v^2)-\delta g_{rr}\) vanishes at every zero of \(v\), at every \(r\); by (7) it also vanishes at each global pair that realizes the original whole-phase metric maximum. Dividing by \(v\) gives a smooth angular polynomial rather than a singular formal prescription. Indeed its angular degree is at most six, and with \(e^{i\xi}\) as the variable the two roots of \(e^{2i\xi}+1\) divide its Laurent numerator at every interior radius. The quotient has degree at most five. In the one-sided germs all its coefficients divided by \(V\) are \(O(l^{k-2})\): \(v z_r\) has order at least \(2k-2\), the trigonometric derivatives of \(y\) have order at least \(2k\), and the extra compact controls are absent there. The true two-jet variations have no unreported endpoint term.

For a finite scalar \(s\), the closed Cartesian field \(F+sY\) and its rigidly registered orbit are defined and \(C^2\); strict reach, held and grip margins persist for sufficiently small \(|s|\) by ordinary compact \(C^2\) continuity of the normal tube below its established radius. The two angular Gram variations vanish to first order; finite metric terms quadratic in \(s\) remain. On any genuinely two-row-restored branch having this same derivative, the derivative of the full worst relative Gram is strictly negative. The base positive maximum \(M^2\) is attained only by pairs with original \(v=0\) and final \(v=\pm M\) at the two radii above; a negative ratio of reversed labels has magnitude at most \(M^2/(1+M^2)\). At every positive maximizing pair (7) gives derivative \(-M^2(1+M^2/2)\). The envelope statement follows by taking maximizing points for a null sequence \(s\downarrow0\), extracting a limit on the compact circle/radius/phase product and using the uniform first-order expansion. This is a directional derivative, not a deduction that a fixed finite angle can be perfected by successively shrinking an unrelated input. The present result supplies an actual clamped, noncentral all-width physical direction and its complete residual. It does not assert its own nonlinear metric right inverse or a vanishing full radial error.
