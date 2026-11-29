# R869. A scalar height and a true angular transport error for the entire central connector

The central inverse problem after R866 can be written in three overlapping height coordinates. For one scalar height function on a chart, a longitudinal initial-value problem computes the other two coordinates and its true unit tangent. There is one remaining scalar equation, and its **signed vector integral** gives the full actual initial-metric error. It includes the true angular derivative of the resulting position. The construction applies to a three-dimensional central connector with two genuine rims, not only to a planar meridian or infinitesimal time. An explicit full-angle segment of physical length .12 gives a real uniformly nonsingular input for that initial-value problem. Its remaining equation has not been shown to vanish.

## 1. The actual target and the moving rim frame

Fix either extended radius \(a=r_*\), material shift \(\xi_*\) and actual initial rim from R866. Evaluate the director at \(\eta=\psi+\xi_*\). Set \(S^2=(a\lambda)^2+d^2,\ U=e u,\ E=(a\lambda t+dN)/S,\ B=u\times E\). On each time and angular label the frame is fixed in longitudinal arclength \(s\in[0,.881]\), with
\[
 U_\psi=c E+q_1 B,\quad E_\psi=-cU+q_2 B,\quad
 B_\psi=-q_1 U-q_2 E,\quad
 c=e a\lambda^2/S,\quad (q_1,q_2)=(-e d\lambda/S,\lambda\kappa).
\]
The actual starting point \(A=P+a u+b e_z\) has \(A_\psi=e h U+S E\). The desired other rim is \(A-H e_z\). These are physical world endpoints including the material shift of this particular lip. Let the true initial physical connector have unit transverse speed and regular metric
\[
 g_0=(ds+f\,d\psi)^2+w^2\,d\psi^2,\qquad w>0 .
\]
Here \(f,w\) are computed from its own Cartesian initial field at this very material address. The target is fixed when comparing later times. Take sufficiently differentiable data on charts for the indicated derivatives; the identities extend across smooth-piece boundaries by their matching traces where those traces exist.

Write the candidate in the real rim frame as
\[
 F=A+XU+YE+ZB,\qquad r=(X,Y),\qquad J_0(x,y)=(-y,x).
\]
The symbol \(J_0\) in this formula is the plane quarter-turn; below \(J\) is a scalar. For the height \(Z\) put \(z=Z_s,\ v=\sqrt{1-z^2}\). On a chart with \(v>0\) impose
\[
 r_s=v\,t,\qquad t=(\cos\phi,\sin\phi),\qquad n=J_0t .
\]
Then \(F_s=v t+zB\) is exactly unit. With \(q=(q_1,q_2)\), the actual angular vector has plane and normal components
\[
 P=(eh,S)+r_\psi+cJ_0 r-Z q,\qquad H=Z_\psi+q\cdot r .
 \tag{1}
\]
In particular, \(H\) involves the unknown scalar height but no unknown angular derivatives of \(X,Y\).

## 2. Longitudinal reconstruction from one height

For a fixed sign on a chart define
\[
 p={f-zH\over v},\qquad b_n={H-zf\over v},\qquad
 J=\pm\sqrt{w^2-b_n^2},\qquad P^*=p t+J n .
 \tag{2}
\]
Then \(V^*=P^*+HB\) is the target angular vector: \(F_s\cdot V^*=f,\ |V^*|^2=f^2+w^2\). On a region with \(v|J|>0\) solve
\[
 r_s=v t,\qquad
 \phi_s={f_s-(Z_{ss}/v)b_n\over vJ}.                              \tag{3}
\]
For prescribed \(Z(s,\psi)\), each label has an ordinary three-component initial-value problem. Its right hand side is smooth wherever the two displayed denominators stay nonzero. It depends on the actual phase via \(q\) and the known rim frame, with \(f,w\) from the single initial metric. To check (3), use the orthonormal directions \(n,\ -z t+vB\) perpendicular to \(F_s\); the transverse acceleration is \(v\phi_s n+(Z_{ss}/v)(-z t+vB)\). Its dot product with \(V^*\) is exactly \(f_s\), the identity forced by \(\partial_\psi|F_s|^2=0\).

The complete remaining equation is
\[
 \mathcal{R}=v(\phi_\psi+c)-z\,q\cdot n-p\phi_s-J_s=0.            \tag{4}
\]
In fact
\[
 \partial_s(P-P^*)=\mathcal R\,n.                                 \tag{5}
\]
For the \(n\) component, differentiate (1) and (2). The \(t\) component of \(P_s\) is \(v_\psi-zq\cdot t\). Equation (3) gives \(F_{ss}\cdot V^*=f_s\); differentiating \(F_s\cdot V^*=f\) now gives \(v\,t\cdot P_s^*+z H_s=0\). Since \(H_s=z_\psi+v q\cdot t,\ v_\psi=-zz_\psi/v\), the \(t\) components agree. This proves (5) without treating a formal target angular vector as an actual partial derivative.

If the incoming complete angular trace matches, \(\varepsilon=P-P^*\) is the actual signed planar vector
\[
 \varepsilon(s,\psi)=\int_{s_0}^s\mathcal R(b,\psi)n(b,\psi)\,db.
 \tag{6}
\]
An incoming mismatch adds its actual initial value. Exact (3) and (4) consequently pay all three physical Gram entries over the chart. In the orthonormal frame of \(g_0\) the discrepancy matrix has entries \(0,\ v t\cdot\varepsilon/w,\ [2(P^*-fvt)\cdot\varepsilon+|\varepsilon|^2]/w^2\). Since \(|P^*-fvt|\le w\),
\[
 \|g-g_0\|_{g_0,\mathrm{op}}
 \le 3|\varepsilon|/w+(|\varepsilon|/w)^2 .                         \tag{7}
\]
This is also an a posteriori estimate when one computes the actual angular error directly. A finite sample of (4) supplies no continuum supremum by itself.

## 3. Three physical charts and the two true terminal conditions

The same equations hold for any cyclic relabeling of the three material frame axes. In a new chart use the appropriate plane and normal components of \(A_\psi\) and the skew frame derivative. Thus \(H=A_{\psi,\mathrm{normal}}+Z_\psi+q\cdot r\) and \(P=A_{\psi,\mathrm{plane}}+r_\psi+cJ_0r-Zq\). The proof of (5) is unchanged because the frame and \(A_\psi\) are independent of \(s\). A fixed Cartesian orthonormal frame is also admissible, with \(c=q=0\), physical height and the appropriate basepoint. For the true regular solution, \(v|J|=|\hat b\cdot(F_s\times F_\psi)|\), where \(\hat b\) is the chart normal. Among any three orthonormal candidate normals one value is at least \(w/\sqrt3\). The corresponding \(v\ge1/\sqrt3\) also follows from \(|J|\le w\). This is a chart-availability statement along a solution, not a promise that every arbitrary trial height defines one.

Indeed the original rim \(F_s=U,\ F_\psi=e h U+S E\) gives \(J=+S\) using \(B\) and \(t=(1,0)\). At the other rim \(F_s=-U,\ F_\psi=e h U+S E\) gives \(J=-S\) in that same chart. A single nonzero signed root cannot cover the whole cylinder this way. On overlaps re-express the actual \(F,F_s,F_\psi\) in the next frame, keep the sign there fixed by the oriented actual trace, and include the full incoming value of \(P-P^*\) in (6). In a trial with nonzero mismatch, different charts can give different \(V^*\) at the same interface; that physical vector difference is a real cost. For the whole closed shell, require periodicity of the Cartesian field and all relevant derivatives in the true material angle, along with the two actual rim curves, their tangents \(U,-U\), zero transverse acceleration at the joins, and their angular and mixed derivatives. The degree of a scalar height or an ODE solution for one label is insufficient for these closure conditions.

There is a real collocation form that avoids integrating (3) through a forbidden square root. For a given true unit-speed trial jet, compute (2) in an allowed Cartesian height chart with the sign from its current physical normal. Its two-component defect \(D\) is the plane projection of \(F_{s\psi}-\partial_sV^*\). The normal component vanishes by the definition of \(H\); the plane components are the defects of (3) and (4), in triangular form. Specifically \(t\cdot D=(F_{ss}\cdot V^*-f_s)/v\), while \(n\cdot D\) is the expression in (4). Only candidate and initial Cartesian derivatives through order two enter: \(H_s=\hat b\cdot F_{s\psi}\) in a fixed frame, and \(p_s,J_s\) follow by differentiating (2). Then \(\partial_s(F_\psi-V^*)=D\) as a Cartesian identity. One can fit the actual two defect components together with initial trace, overlaps, squared-domain margin, both real rim conditions and the original complete metric measurement. Negative \(w^2-b_n^2\) has to be reported and addressed; setting the square root there to zero does not solve these equations.

## 4. A full-angle, finite decoder on an actual central interval

Consider the first \(L_g=.12\) of the true .881 central segment at either new radius \(a\in[.990499,2.009501]\). For an explicit initial field in the \(U,E\) plane, set \(Z=0\) and
\[
 \phi_0=.22(3y^2-2y^3),\qquad y=s/.12,\quad
 X_{0s}=\cos\phi_0,\quad Y_{0s}=\sin\phi_0,\quad X_0(0)=Y_0(0)=0 .
\]
This is a real initially prescribed slice, not the full R855 central input. It meets the true edge with zero curvature. Put
\[
 D_0=h-a\lambda^2Y_0/S,\quad C_0=S+e a\lambda^2X_0/S,\quad
 H_0=-e d\lambda X_0/S+\lambda\kappa_0 Y_0,\quad
 J_{\rm ini}=C_0\cos\phi_0-eD_0\sin\phi_0 .
\]
The actual initial metric satisfies \(w^2=J_{\rm ini}^2+H_0^2\) and \(f_s=\phi_{0s}J_{\rm ini}\). Here \(|X_0|\le.12,\ 0\le Y_0\le.12\sin(.22)<.0263\). Thus \(C_0/S\ge1-.12/.990499,\ |D_0|/S<.0266\), giving \(J_{\rm ini}>.85S\) throughout.

For any later phase keep \(Z=0\) in this explicit decoder experiment. Now \(H=-e d\lambda X/S+\lambda\kappa_\alpha Y\). As long as \(0\le\phi\le.26\), the solution from the true incoming \(X=Y=\phi=0\) has \(0\le Y\le.12\sin(.26)<.031\). The real bound \(|\kappa_\alpha|<5.99\) gives \(|H|<.188S\). Therefore \(J=\sqrt{w^2-H^2}>.828S\) and
\[
 0\le\phi_s=\phi_{0s}{J_{\rm ini}\over J}
 \le {\phi_{0s}\over\sqrt{1-(.188/.85)^2}}<1.026\,\phi_{0s}.
\]
Integration keeps \(\phi<.226<.26\), closing the bootstrap to the entire stated .12 interval. Its physical curvature is \(|F_{ss}|=\phi_s<1.026(2.75)<2.83\). The construction works simultaneously over the complete seam angle and full macroscopic time. The label-dependent solution still has to obey (4) to match the full true initial metric. Backward from the lower rim one can use its inward coordinate and the same argument on a second .12 interval. Neither mere positive radicand nor the extent of these intervals identifies a full .881 connector. The intermediate central domain, physical matching, full second form, all nonlocal normal pairs and full-period measurement remain independent costs until solved.
