# R872. Two chart-free longitudinal sources for the actual central Gram tensor

On each of the two complete central connectors incident to the true R866 sleeves, the entire relative-metric error can be recovered from a pair of scalar sources by a rotation and an integral. The rotation has norm one. Both ends of every physical meridian have their own genuine initial-metric Cauchy data. Consequently the smaller of the two directed partial-integral bounds controls the interior; the complete end-to-end integral cancels even on an inaccurate fitted connector. The identity applies to every physical phase and every material angle. It neither assumes a global height coordinate nor uses a derivative of a prescribed formal tangent in place of the Cartesian field.

## Physical frame, source and actual metric

Use the upper-to-lower physical coordinate \(l\) on either interval \(I=[.0095,.8905]\), of length \(L_c=.881\). Use the *same original* angular material variable \(\psi\) throughout, including the R866 displacement of its value in the incident core. At each phase let \(F(l,\psi)\) denote the actual \(C^2\) Cartesian field. First suppose, as for the continuous R866/R869 central arclength construction, that \(|F_l|=1\). Put
\[
 T=F_l,\quad P=F_\psi,\quad a=T\cdot P,\quad v=|T\times P|,\quad
 E=(P-aT)/v,\quad N=T\times E .
\]
These are ordinary world vectors. They are uniquely defined wherever \(v>0\), periodic in \(\psi\), independent of an ambient coordinate axis, and equally applicable to a highly tilted or twisted tangent. Let \(f=a_0,\ w=v_0>0\) be determined by the *actual phase-zero field* at exactly \((l,\psi)\). There is no fitted target substitution. Define \(x=a-f,\ y=v-w,\ k=E\cdot T_l\) and \(J(x,y)=(y,-x)\).

Because \(P_l=T_\psi,\ T\cdot T_l=T\cdot T_\psi=0\),
\[
 a_l=v k,\qquad v_l=E\cdot T_\psi-a k .
\]
The second formula follows by differentiating \(P=aT+vE\) and taking its \(E\) component. Subtract the derivatives of the true \(f,w\). The resulting exact *two real* sources and system are
\[
 A=wk-f_l,\qquad B=E\cdot(T_\psi-fT_l)-w_l,\qquad
       (x,y)_l=kJ(x,y)+(A,B).                                      \tag{1}
\]
No Gauss sign, chosen height component or square root of a signed discriminant occurs. All quantities through (1) use the spatial Cartesian two-jet at the phase and at zero. In particular \(k\) is the signed *in-surface* turning of the true unit meridian, not the full spatial curvature or a prescribed yaw.

The actual metric has entries \(1,a,a^2+v^2\). In the orthonormal material basis for \(g_0\) given by \(\partial_l,(\partial_\psi-f\partial_l)/w\), its difference from \(g_0\) is the symmetric matrix
\[
 M=\begin{pmatrix}0&X\\ X&2Y+X^2+Y^2\end{pmatrix},
                  \qquad X=x/w,\quad Y=y/w.                         \tag{2}
\]
Thus the exact relative Gram operator norm is
\[
 \|M\|=\tfrac12\bigl(|b|+\sqrt{b^2+4X^2}\bigr),\qquad b=2Y+X^2+Y^2 .
\]
The linear part of (2) has operator norm \(|Y|+\sqrt{X^2+Y^2}\); its remaining rank-one term has norm \(X^2+Y^2\). Writing \(\rho=|(x,y)|/w\) therefore gives \(\|M\|\le 2\rho+\rho^2\). Conversely, if \(\|M\|\le\epsilon<1\), then \(|X|\le\epsilon\), and
\(\sqrt{1-\epsilon}\le v/w\le\sqrt{1+\epsilon}\). Indeed the lower-right Schur complement of \(I+M\) is \((v/w)^2\), and minimizing its quadratic form over the first component of vectors with second component one gives these bounds. This makes (2) a quantitative test on the actual same-metric requirement, at angles traversing any number of R869 chart changes.

## Both complete ends and the complex integral

At either new rim the genuine central endpoint position and its angular derivative agree with the exact material sleeve. At the first end \(T=e\,u(\psi+\xi(L_s))\); at the other the upper-to-lower tangent has the opposite direction, with the corresponding position vertically translated by \(-H e_z\). Each metric trace agrees with its *own* phase-zero trace by R866. Thus \(z=x+iy=0\) at **both ends** for every \((\psi,\alpha)\) of the exact continuous construction, without assuming an interior metric bound.

Fix these two physical parameters and put \(K(l)=\int_{\inf I}^l k(u)\,du\). The complex form of \(J\) is multiplication by \(-i\), giving
\[
 \partial_l(e^{iK(l)}z(l))=e^{iK(l)}(A(l)+iB(l)).
\]
In particular
\[
 \begin{split}
 z(l)&=e^{-iK(l)}\int_{\inf I}^l e^{iK(u)}(A+iB)(u)\,du\\
     &=-e^{-iK(l)}\int_l^{\sup I} e^{iK(u)}(A+iB)(u)\,du.          \tag{3}
 \end{split}
\]
These partial integrals contain the full interior information, including all sign and rotation cancellation. Their full-interval integral vanishes identically whenever *both* physical traces are imposed. It can check the joint evaluation of world jets, integration and seams; it imposes no additional independent scalar equation on an already correctly closed word. For an open construction carrying only the first trace it would instead measure the two actual components still due at the second trace.

If \(Q(l)=\sqrt{A(l)^2+B(l)^2}\), formula (3) gives
\[
 |z(l)|\le \min\left\{\int_{\inf I}^l Q(u)\,du,\ 
                              \int_l^{\sup I}Q(u)\,du\right\}
 \le \frac{L_c}{2}\sup_I Q .
\]
The same pointwise conclusion holds with actual nonzero boundary discrepancies added inside the corresponding two alternatives. There is no exponential amplification by \(\int |k|\), however much an actual meridian turns. With \(w_*=\inf_{I,\psi}w>0\), a sufficient uniform criterion for the central \(10^{-6}\) tolerance is
\[
 .4405\,\sup_{I,\psi,\alpha}Q
 \le w_*\frac{10^{-6}}{\sqrt{1+10^{-6}}+1}.
\]
One may instead bound the *rotating signed partial integrals* directly and divide by the actual \(w(l,\psi)\). The sup-source condition is merely sufficient. Fast but exactly compensated local derivatives can leave small Gram errors, so a finite large \(Q\) does not reverse this implication. If \(v\) were to vanish, the frame would first lose rank. Starting at a regular end, a certified partial-integral bound strictly below the local \(w\) prevents this first loss on that connected meridian, by \(v=w+y\) and continuity. The two-ended version applies to a known immersed field, or after proving the covered intervals from the two ends meet.

## Full shape in the same physical frame

The true second fundamental form on the phase's *own* orthonormal tangents \(T,E\) has entries
\[
 b_1=N\cdot T_l,\qquad b_2=N\cdot E_l,\qquad
 b_3=N\cdot(E_\psi-aE_l)/v,\qquad
 {\cal S}=\begin{pmatrix} b_1&b_2\\b_2&b_3\end{pmatrix}.
\]
Indeed \(N\cdot P_l=ab_1+vb_2\) and \(N\cdot P_\psi=aN\cdot T_\psi+vN\cdot E_\psi\), with \(T_\psi=P_l\). Subtract the tangential-coordinate cross terms and divide by \(v^2\) to obtain \(b_3\). In particular \(k^2+b_1^2=|T_l|^2\). A meridional turning reserve does not bound \(b_2,b_3\). The full symmetric matrix and the same world flow \(n\cdot X_{16}(F+d n)\) can be measured on the same points as (1). R868 already pays these tube conditions on the actual extended cores and all four new material sleeves. Independent central shape and signed-offset control is still required.

## Finite representations with their true nonunit speed

A finite quadrature or finite physical representation may not have unit speed in the intended arclength coordinate. Let \(s=|F_l|>0,\ T=F_l/s\), and retain \(P,a,v,E,N\) as above. Set \(s_0=|(F_0)_l|,\ f=T_0\cdot P_0,\ w=|T_0\times P_0|\) from that same represented initial field. Commuting the *actual* derivatives gives \(P_l=s_\psi T+sT_\psi\). Now (1) and (3) hold with the two sources
\[
 A=wk+s_\psi-f_l,\qquad B=sE\cdot T_\psi-fk-w_l .
\]
For instance \(a_l=vk+s_\psi,\ v_l=sE\cdot T_\psi-ak\). Let \(b=s/s_0\). The pushforward of the actual \(g_0\)-orthonormal coordinate basis has upper triangular matrix in the current \(T,E\) frame
\[
 L=\begin{pmatrix} b&(a-b f)/w\\0&v/w\end{pmatrix}.
\]
The complete true relative Gram is \(L^\top L-I\). A bound \(q\ge\|L-I\|_{\rm op}\), for example its Frobenius norm, gives \(\|L^\top L-I\|\le 2q+q^2\). A small \(z\) alone does not pay the speed row when \(b\ne1\). If numerical jets were acquired independently and have commutation defect \(D=P_l-s_\psi T-sT_\psi\), the exact discrepancy in evaluating the two source identities is \(T\cdot D,\ E\cdot D\) respectively. Errors in a tagged tangent used in place of \(F_l/s\) also change the Gram itself; substituting that tag does not define the physical \(F\).

For a general represented speed \(s\), the vector fields for the actual orthonormal frame are \(s^{-1}\partial_l\) and \(v^{-1}(\partial_\psi-(a/s)\partial_l)\). Thus the same shape operator, in that frame, has entries
\[
 b_1={N\cdot T_l\over s},\qquad b_2={N\cdot E_l\over s},\qquad
 b_3={N\cdot(E_\psi-(a/s)E_l)\over v}.
\]
This follows by differentiating the unit tangent basis along the displayed physical directions. Equivalently put \(d=N\cdot F_{l\psi}/s\). Then \(b_1=N\cdot F_{ll}/s^2\), \(b_2=(d-a b_1)/v\) and \(b_3=(N\cdot F_{\psi\psi}-2a d+a^2b_1)/v^2\). These are the general six-jet formulas for the actual position. The ambient curvature of a represented meridian is \(|T_l|/s\), including its geodesic contribution; the three earlier unit-speed formulas follow when \(s=1\).

There is one explicit positive \(C^2\) finite representation for the R869 meridians that retains their original discrete closing moments. Freeze the actual nodes \(\sigma_j\), positive residual densities \(p_j\), and true unit central traces \(U_j=U(\sigma_j)\) for the material label and phase. On each interval put \(t=(\sigma-\sigma_j)/(\sigma_{j+1}-\sigma_j)\), \(H(t)=3t^2-2t^3\), and define
\[
 p_h=(1-H)p_j+H p_{j+1},\qquad
 B_h=(1-H)p_jU_j+H p_{j+1}U_{j+1}.
\]
Use the exact analytical preallocation \(\rho_r=r|U_\sigma|\), and its true scalar and vector primitives, on every arc. The numerical world curve is **defined** by
\[
 l(\sigma)=\int_0^\sigma(\rho_r+p_h)\,du,\qquad
 X(\sigma)=X(0)+\int_0^\sigma(\rho_r U+B_h)\,du
\]
in its true orthonormal world frame. The second integration uses the actual vector primitive, without normalizing \(B_h\). Both interpolants are \(C^1\) with zero nodal derivative, and \(p_h>0\). The stopped source guarantees the needed regularity of \(\rho_r,\rho_r U\) at all its joins. Hence \(X(\sigma(l))\) is \(C^2\) in \(l\). For smoothly varying node data and a fixed grid the construction also preserves mixed and angular derivatives. The elementary primitive of \(H\) is \(t^3-t^4/2\). Thus each *complete* interval contributes exactly its original trapezoid mass and vector, including all three physical components. A previously solved discrete moment is preserved to the accuracy of its original root. Its discrepancy from the exact continuous exponential moment remains measurable.

For \(V=\rho_r U+B_h,\ m=\rho_r+p_h\), the true radial jets of this represented curve are \(X_l=V/m,\ X_{ll}=(V_\sigma m-Vm_\sigma)/m^3\). Neither jet presumes unit speed. If all three trace directions \(U(\sigma),U_j,U_{j+1}\) on the interval lie in a cone of half-angle \(\omega_h<\pi/2\) around an actual unit vector, the convex combination \(V/m\) has \(\cos\omega_h\le|V/m|\le1\). The upper bound follows by the triangle inequality and the lower by projection. As a bound based solely on finite mesh size one may take \(\omega_h\le(\sigma_{j+1}-\sigma_j)\sup|U_\sigma|\) about \(U_j\). This tends to zero for a fixed smooth trace as the physical quadrature is refined. It addresses the finite speed, not the other central metric rows. At radial endpoints the stopped trace gives the exact incident tangent and zero second transverse derivative. Actual four-port matching must still use the same material-angle transport and translated core positions as R866.

The zero-slope example just given is a finite \(C^2\) curve and provides a speed estimate. Its residual derivatives \(p_{h,\sigma}\) and \(B_{h,\sigma}\) vanish at every integration node. Generally the true derivatives there do not vanish. In particular the nonzero contribution of the true residual direction derivative to \(X_{ll}\) is lost at those nodes even though the preallocated contribution can remain nonzero. Dense zero-slope nodes do **not** give uniform convergence of true second spatial jets. The speed estimate alone cannot establish strong \(C^2\) refinement.

## A positive, slope-consistent rule that retains all of the same closing moments

For either the scalar \(Y=p\) or each component of the vector \(Y=pU\), let \(m_j\) now denote its actual nodal \(\sigma\)-derivative. Let \(a_j=\sigma_{j+1}-\sigma_j\), \(H=3t^2-2t^3\), \(b(t)=30t^2(1-t)^2\). For a single shared slope \(d_j\) at each node put
\[
 Y_h=(1-H)Y_j+HY_{j+1}
   +a_j\left[t(1-t)^2d_j-t^2(1-t)d_{j+1}
                         +\frac{b(t)}{12}(d_{j+1}-d_j)\right].      \tag{4}
\]
The endpoints and their physical derivatives are precisely \(Y_j,d_j\) and \(Y_{j+1},d_{j+1}\). The first two slope coefficients have integrals \(1/12,-1/12\) and \(\int_0^1 b=1\), so their total interval integral is **zero for all slopes**. The complete scalar and all three vector moments therefore remain the original trapezoids exactly. The partial integrals of (4) are ordinary polynomials. Its difference from the usual Hermite interpolant with the same endpoint jets is \(a_j b(t)(d_{j+1}-d_j)/12\).

Here is one globally smooth positive choice on every grid for strictly positive node densities. Put \(a_*=\max(a_{j-1},a_j)\) at node \(j\), omitting nonexistent neighbors at endpoints; use the same rule for
\(\mu_j=(\sum_{i:\,|i-j|\le1}1/p_i)^{-1}\). For the scalar or the vector derivative use
\[
             d_j=\frac{m_j}{\sqrt{1+(8a_*/\mu_j)^2 |m_j|^2}} .        \tag{5}
\]
The same fixed nodes and differentiable functions of their data are used on both adjacent intervals. On an interval of length \(a_j\), both \(a_j |d_j|\) and \(a_j|d_{j+1}|\) are bounded by \(\mu/8\), with \(\mu=\min(p_j,p_{j+1})\). Since \(t(1-t)^2+t^2(1-t)\le1/4\) and \(b\le30/16\), the change to each zero-slope interpolant has norm at most
\[
               (1/4+2(30/16)/12)\mu/8=(9/128)\mu .
\]
In particular \(p_h\ge(119/128)\mu>0\). The corrected vector may differ in direction from the cone combination; its projection along a cone axis is at least \((\rho_r+p_{\rm zero})(\cos\omega_h-9/128)\). This certifies nonzero true speed whenever the displayed right side is positive. Otherwise one must use the true \(V/m\). The convex-combination upper bound for the zero-slope rule does not apply to the corrected rule; its true speed and full \(L^\top L-I\) are read directly.

For a fixed smooth positive density and trace on a compact family with uniformly bounded nodal derivatives and \(\min p>0\), (5) approaches the real derivatives uniformly as the largest \(a_j\) tends to zero. On each interval the usual cubic Hermite derivative converges uniformly to \(Y'\) by continuity of \(Y'\) (subtract the affine function with slope \(Y'(\sigma_j)\) and use the mean-value bound on the secant). Changing the slopes by a uniformly vanishing amount preserves that estimate. The additional derivative in (4) is \(b'(t)(d_{j+1}-d_j)/12\), uniformly vanishing by the modulus of continuity of \(Y'\) and slope consistency. Thus (4) is genuinely \(C^1\)-consistent and produces uniform true \(X_l,X_{ll}\) convergence under the positive mass condition, from the exact \(V/m\) and derivative formulas above. With uniform angular regularity the same argument applies to the required parameter derivatives: \(p,B\) and their angular derivatives through order two, and their first \(\sigma\)-derivatives with the required angular regularity, must be consistent at the nodes. Differentiation of (4), (5), the actual integrals and the inverse with \(m>0\) then yields convergence of the angular and mixed spatial two-jets as well. If the nodal minimizer changes with level, those consistency hypotheses must be proved for its sequence or tested by a genuinely fixed-word refinement. These are statements about faithful representation of a specified physical field. A central solution of the metric equations has still to be found.

Thus both scalar sources, true \(g_0\), each partial integral, actual Cartesian speed, the finite moment error and full shape have compatible continuous definitions on the two original central intervals. No bound for a chosen interior density word, global reach, exact isometric central field, or convergent closed solution is inferred without paying the still open quantities on that very field.
