# R904. The signed area of the actual rolling map determines its entire shear

On the genuine complete sweeps of R900, **one pointwise signed area ratio and one marked incoming shear value determine the full metric error**. The reconstruction is linear in the area discrepancy. Its coefficient is the actual tangential turning of a material coordinate line on the phase-zero shell. There is no division by a principal curvature, the Gaussian curvature, the curvature of a coordinate line or the angular connection defect. In particular, matching the area measure along these sweeps and matching one incoming scalar gives all three coefficients of the true metric. Both physical rim returns, the global degree and the open grip must still be realized by the same field.

The area entering this statement is at the target labels of the rolling ODE. The R896 generating map independently matches a specified area measure at its own labels. Both maps and the raw physical field can be evaluated against the same physically calibrated \(F_0\). A density estimate from one of these registrations can be transferred only with an estimate of the change of map and its Jacobian. The construction below keeps these three measurements distinct.

## The exact scalar reconstruction

Use one oriented source annulus \(x,\psi\), with the complete material torus available as target. Set \(g=F_0^*e,\ h=F_t^*e,\ u=\partial_x,\ v=\partial_\psi\). Let \(Y_x=Pu,\ \nabla_xP=0\) be the actual R900 sweep, starting at a specified rim \(x_0\). The operator \(P\) is an oriented isometry of tangent planes at the current material labels. With positive quarter-turns \(J_g,J_h\), put
\[
 a=|u|_g,\quad T_0=u/a,\quad T=PT_0,\quad
 w=\Omega_g(u,v)/a>0,\quad \omega=\langle\nabla_x^g T_0,J_gT_0\rangle_g .
\]
Here \(a\,dx\) is the reference arclength along an increasing coordinate line, \(w\) is the transverse angular length after removing its component parallel to \(u\), and \(\omega\) is turning per unit \(x\). If \(k_g\) denotes signed geodesic curvature per unit arclength, then \(\omega=a k_g\). All three functions use the actual reference immersion. In its ambient coordinates,
\[
 w\,\omega=\frac{1}{a}F_{0,xx}\cdot
 \left(F_{0,\psi}-\frac{g_{x\psi}}{g_{xx}}F_{0,x}\right).
 \tag{1}
\]
Thus no derivative of curvature is needed, even when a source material coordinate line is geodesic or reverses its turning.

Write \(A=Y_\psi-Pv=w(cT+dJ_hT)\) for the actual angular defect. The signed ratio
\[
                   r=\frac{\Omega_h(Y_x,Y_\psi)}{\Omega_g(u,v)}
\]
equals \(1+d\) exactly. It uses the determinant with its actual sign even on a trial that may fold. The R900 identity \(\nabla_x^h A=bJ_hPu\) has no component along \(T\), and \(\nabla_x^h T=\omega J_hT\) by parallel rolling. Hence
\[
       (wc)_x=(w d)\omega,\qquad
       c(x,\psi)=\frac{(w c)(x_0,\psi)+
                     \displaystyle\int_{x_0}^x w(s,\psi)\omega(s,\psi)[r(s,\psi)-1]\,ds}
                         {w(x,\psi)}.                                 \tag{2}
\]
The signed limits in (2) apply without change to a backward sweep. In particular, if \(r=1\), then \(wc\) is constant on each individual crossing. If also \(c(x_0,\psi)=0\) on the full incoming loop, then \(A=0\) and \(dY=P\): the map is a local isometry on the entire strip. Conversely a positive oriented local isometry produced by the sweep has \(c=d=0\). Only the incoming scalar \(c_0\) is an additional datum here. Matching \(r\) up to the boundary supplies its transverse scalar \(d_0\) there. No initial assumption on \(b_0\) needs to be added to this area criterion.

For the actual seed that aligns the oriented angular unit vectors on the coincident material rim, \(A_0=(|v|_h-|v|_g)\widehat v_h\). Thus \(w_0c_0=(|v|_h-|v|_g)\langle v,T_0\rangle_g/|v|_g\), with the factors evaluated at the two prescribed initial labels and \(v\) the common parametrizing vector. A small numerical rim-length mismatch has a real cost. On an exact common open metric collar the identity seed gives \(A_0=0\).

If, in a differentiable physical family, \(c=d=0\) and the incoming mixed seed is fixed throughout the variation, the linearization of (2) gives
\[
                  w\,\dot c(x,\psi)=\int_{x_0}^x w\omega\,\dot r\,ds .
\]
This includes a varying original \(F_0\). The variations of \(w,\omega\) multiply zero at such an exact field. Away from that field the full terms \(\partial_\tau(w_0c_0)-c\,\partial_\tau w+\int[\partial_\tau(w\omega)(r-1)+w\omega\,\partial_\tau r]\) are present. The finite physical objective below uses the varying true area forms directly.

## A full operator tolerance from the true area

In the source orthonormal frame \(T_0,J_gT_0\) the relative first-form error is the actual two-by-two symmetric matrix
\[
                 \begin{pmatrix}0&c\\c&2d+d^2+c^2\end{pmatrix} .
 \tag{3}
\]
Let the suprema be over all real source labels and, for a whole motion, all phases. Define
\[
 \eta=\sup |r-1|,\quad
 z_0=\sup \frac{|(wc)(x_0,\psi)|}{w(x,\psi)},\quad
 \kappa=\sup\frac{\displaystyle\int_{\min(x,x_0)}^{\max(x,x_0)}
                       |\omega|w\,ds}{w(x,\psi)},\qquad z=z_0+\kappa\eta .
\]
These use the actual material direction, with \(x\) as its parameter. Formula (2) gives \(|c|\le z\); the actual *signed* integral in (2) can give a strictly sharper estimate. Setting \(V=2\eta+\eta^2+z^2\), (3) bounds the full operator by
\[
                  \frac{V+\sqrt{V^2+4z^2}}{2} .                       \tag{4}
\]
For target \(\epsilon>0\) a sufficient inequality is
\[
             (1+\epsilon)(z_0+\kappa\eta)^2+2\epsilon\eta+
                      \epsilon\eta^2\le\epsilon^2 .
\]
Indeed this gives \(z^2\le\epsilon(\epsilon-V)\) and \(V\le\epsilon\), which is exactly the squared inequality for (4). For zero incoming mixed defect the simple threshold is
\[
        \boxed{\quad\eta\le
             \frac{\epsilon}{1+\sqrt{(1+\epsilon)(1+\kappa^2)}}\quad}.
 \tag{5}
\]
For \(z_0>0\) put \(A_*=(1+\epsilon)\kappa^2+\epsilon,\ C_*=(1+\epsilon)z_0^2-\epsilon^2,\ B_*=2[(1+\epsilon)z_0\kappa+\epsilon]\). When \(C_*\le0\) one can use \(\eta\le-2C_*/[B_*+\sqrt{B_*^2-4A_*C_*}]\). When \(C_*>0\) that particular sufficient uniform estimate has no nonnegative allowance; the exact signed formula still applies. These bounds are for the full form relative to the actual initial metric, with \(\epsilon=10^{-6}\) for the project test. They require true uniform bounds rather than a maximal value on a finite array.

A rigorous finite-cover conversion is available when quantitative information on the physical density is known. On each actual material cell \(C\) set \(B=Y^*\Omega_h-\Omega_g\), \(m_C=\int_C\Omega_g>0\), \(u_C=\int_CB\). Their ratio is the positive-\(\Omega_g\)-weighted mean of \(r-1\). If \(\omega_C\) is a valid modulus of continuity of the **actual** \(r-1\) on this cell and the two integrals have reported values \(\widehat u_C,\widehat m_C\) with certified absolute errors \(e_C,\delta_C\), then
\[
 \sup_C |r-1|\le
       \frac{|\widehat u_C|+e_C}{\widehat m_C-\delta_C}
           +\omega_C({\rm diam}\,C),\qquad \widehat m_C>\delta_C .
 \tag{6}
\]
Use a consistent coordinate distance for the modulus and the diameter. One may also use the exact weighted oscillation on each cell. Taking the maximum supplies the \(\eta\) in (4). Neither positivity of the *original* two physical area targets nor a low-degree moment fit gives (6) without such interpolation and quadrature costs.

## Direct physical feedback from both genuine area forms

Let a physical parameter vary both \(F_t\) and \(F_0\), keeping all intended target weights fixed. Use \(\zeta=\partial_\tau Y\) determined by the true R900 two-jet system (7), including its measured marked initial data. Write \(C_h=\tfrac12h^{-1}\dot h,\ C_g=\tfrac12g^{-1}\dot g\). With the area forms in source orientation, one has
\[
 \dot B=(\operatorname{tr}C_h\circ Y)Y^*\Omega_h-
           (\operatorname{tr}C_g)\Omega_g+d\gamma,\qquad
             \gamma(i)=\Omega_h(\zeta,dY\,i).                         \tag{7}
\]
This follows from \(\partial_\tau\Omega_k=(\operatorname{tr} C_k)\Omega_k\) and the pullback variation formula; a two-form on a surface is closed. It holds weakly for the spatially \(C^{2,1}\) physical immersions and \(C^1_\tau C^2_{\rm space}\) perturbations with uniform floors and bounds specified in R900, by spatial smoothing and convergence of (7) of that note. In particular \(F_t\) and \(F_0\) here are the physical immersions with \(C^{2,1}\) regularity; a merely \(C^2\) immersion alone gives weaker ODE coefficients. For any fixed smooth material load \(f\), integrate the first two terms against \(f\) and add \(\int_{\partial C}f\gamma-\int_C df\wedge\gamma\). For each individual material cell, \(f=1\) gives four signed fluxes with no derivative of the curvature or the angular variation of \(\zeta\). On the periodic material seam the neighboring edge is on the corresponding lift. At a real rim its own flux is retained. No orientation or local root may be replaced by its absolute value.

In the R104 weighted-area realization the physical field is \(G+sU\), with \(U\) made from disjoint patches in their actual anchor-normal directions. Differentiating at a fixed positive-derivative root gives \(\dot s=-\partial_{\tau|s}{\cal A}/{\cal A}_s\) separately on each real lip and phase, including time zero. The fixed-\(s\) derivative includes the changes of all anchor normals. In (7) and the R900 response one therefore uses the entire Cartesian derivative \(\dot G+s\dot U+\dot s U\) and its spatial jets for each side. The frozen root targets are shared by every evaluation level of the candidate. A missing or nonpositive \({\cal A}_s\) invalidates this physical derivative at that state and is retained as a measured failure.

The Run107 scientific source uses both complete physical moment foundations, new compact Cartesian modes with genuine common static components, and the unchanged two weighted-area targets. For both shooting directions it measures \(B\) on every training cell, global marked loads of \(B\), the original curvature two-form \(Q\) and its two primitives, and both marked returns. Each physical response for area is the bulk plus four-edge flux in (7), evaluated with the current real shape and its calibrated initial shape. A nonlinear trial reevaluates those quantities on both actual physical surfaces. The angular shear, signed area ratio, initial mixed seed, actual integrated reference turning, and the difference between directly measured shear and the transverse quadrature of (2) have separate raw fields. The continuum bounds of (4)--(6) and the sampled numbers are distinguished.

## Real returns and the final material field

All statements up to (7) concern the exact rolling map. The two directions either meet at one complete material circle with identical target position and frame, or their discrepancy and the actual repair must be charged. On a closed sweep the true transverse period and degree-one condition of R900 still apply, and labels at the grip must be fixed on its open region. If the identities hold and the regularity and positive metric floors of R900 hold, \(dY=P\) gives a genuine \(C^2\) isometry throughout the solved strip. For an approximate field the clamped quintic/Fourier material map has its own Cartesian six-jet, actual full three-Gram measurement, and the repair costs of R900 (10). It cannot inherit (4) simply because it was fitted to nodal rolling positions. Likewise a new physical root must pay the diameter, full-image displacement, normal pairs and curvature of its own entire closed shell. This result reduces the continuous metric problem at the rolling labels; it does not assert the existence of a completed physical candidate from finite search outputs.
