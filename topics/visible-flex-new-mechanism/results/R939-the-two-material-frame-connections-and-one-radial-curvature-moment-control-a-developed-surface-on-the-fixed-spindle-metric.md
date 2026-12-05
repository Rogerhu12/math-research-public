# Two material frame connections and a radial curvature moment on a fixed reference metric

Let \(X_0(s,u)\) be a regular oriented reference annulus, periodic in \(u\), with induced metric \(G\), tangent matrix \(P_0=(X_{0,s},X_{0,u})\), unit normal \(N_0\) and signed second form \(b_0=N_0\cdot d^2X_0\). The objective is a family with this same \(G\) and specified material patches at the two ends. The fixed-metric connection and its development were established in [R940B11](R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md). For a proposed symmetric form \(b\) set
\[
 \omega_i=-N_0\times P_0G^{-1}(b-b_0)_{i\cdot}^{\,T},\qquad
 \Omega_i w=\omega_i\times w .
\]
In particular \(\Omega_i P_{0,j}=(b-b_0)_{ij}N_0\). Congruences \(b=T^Tb_0T\), \(\det T=1\), preserve the Gauss equation for this induced \(G\). They preserve rank and inertia as well. An input with \(b_0=0\) admits only \(b=0\) in this parametrization. Passing through a parabolic line requires a regular field \(T\), beyond pointwise agreement of two determinants. A previous finite-moment construction uses the same congruence and examines its derivative even at rank one. [R935](R935-fixed-metric-Gauss-calibration-and-a-finite-right-inverse-for-weak-Codazzi-moments.md)

## Six connection entries directly from the actual position and its first two derivatives

For another regular physical map \(Y\) of the same material annulus, form
\[
 t_1=Y_s/|Y_s|,\quad n=(Y_s\times Y_u)/|Y_s\times Y_u|,\quad
 t_2=n\times t_1,\quad E=(t_1,t_2,n),\quad
 D=(t_1,t_2)^T(Y_s,Y_u).
\]
Use the same conventions with subscript zero for \(X_0\). The rotation \(Q=E E_0^T\) is everywhere proper. Let \(b_Y=n\cdot d^2Y\), \(\gamma_i=t_2\cdot Y_{si}/|Y_s|\). In the \(E\) frame the axial vector of \(E^T\partial_iE\) is \(\big((b_Y D^{-1})_{i2},-(b_Y D^{-1})_{i1},\gamma_i\big)\). Indeed the first two components are the normal components of the frame derivatives, and the last is \(\partial_i t_1\cdot t_2\).

Consequently the six scalar entries of \(Q^T dQ-\Omega\) in the orthonormal reference coordinates are, up to the fixed exchange and sign of the first two components,
\[
 D_0^{-T} b_Y D^{-1}-D_0^{-T}bD_0^{-1},\qquad
 D_0^{-T}(\gamma-\gamma_0).
\]
The first matrix can be nonsymmetric away from exact isometry. In these frames the positional equation \(dY=QdX_0\) is equivalent to \(D D_0^{-1}=I\). The relative metric in the same frame is \((D D_0^{-1})^T(D D_0^{-1})\). These identities hold at \(C^2\) regularity and include the connection change caused by the actual material metric of \(Y\). In particular, temporal differentiation of \(Y\) and third spatial derivatives of either surface are unnecessary.

On a positive-curvature hard patch which already has the fixed \(G\), one explicit congruence is available. In the orthonormal reference coordinates take \(A=\pm D_0^{-T}b_0D_0^{-1}\) and \(B=\pm D_0^{-T}b_YD_0^{-1}\), using the common sign that makes both positive definite. The positive symmetric matrix
\[
 T=A^{-1/2}(A^{1/2}BA^{1/2})^{1/2}A^{-1/2}
\]
satisfies \(T^T A T=B\). Its determinant is one because the two Gauss determinants agree. Under a change of reference orthonormal basis the formula transforms by orthogonal conjugation, including at an umbilic. Thus a genuinely different isometric cap can prescribe the end tensor without agreeing in its principal directions with the original cap.

## An exact first spatial moment for radial development

For this part take \(X_0\) smooth and \(b\) of class \(C^1\), or work separately on smooth pieces with matching traces. Let \(R(s,u)\) and \(X(s,u)\) solve, from an actual compatible lower boundary curve and material frame,
\[
 R_s=R\Omega_s,\qquad X_s=R P_{0,s},
\]
where \(P_{0,s}\) here denotes the first column of \(P_0\), namely \(\partial_sX_0\); likewise \(P_{0,u}=\partial_uX_0\). Compatibility of the lower data means \(R_u=R\Omega_u\) and \(X_u=R P_{0,u}\) there. Define
\[
 {\cal F}=\partial_s\Omega_u-\partial_u\Omega_s+[\Omega_s,\Omega_u],
 \qquad f=\operatorname{axial}{\cal F}.
\]
The rotational defect \(L=(R_u-R\Omega_u)R^T\) obeys \(L_s=-R{\cal F}R^T\). The positional defect \(e=X_u-R P_{0,u}\) then obeys \(e_s=L X_s\), since \(\Omega_u P_{0,s}=\Omega_s P_{0,u}\). Therefore
\[
 \operatorname{axial}L(s,u)=-\int_{s_0}^s R(\sigma,u)f(\sigma,u)\,d\sigma,\qquad
 e(s,u)=-\int_{s_0}^s [R(\sigma,u)f(\sigma,u)]
                  \times[X(s,u)-X(\sigma,u)]\,d\sigma .
\]
The second formula follows by exchanging the order of the two radial integrals. It uses the actual spatial lever and the transported signed curvature vector. A direct upper bound replaces the cross product by the product of norms and integrates over this same radial interval. When the determinant is exact, the curvature density of the connection comes solely from the two Codazzi defects. With smooth time-dependent inputs the formulas apply for every time to the same \(G\).

To pass from \(e\) to the relative metric, write \(\partial_u X_0=d_{12}t_{1,0}+d_{22}t_{2,0}\), \(d_{22}>0\), in the oriented reference frame. The two physical columns after multiplication by \(D_0^{-1}\) are \(R t_{1,0}\) and \(R t_{2,0}+e/d_{22}\). If \(w=e/d_{22}\), put \(A=2(Rt_{2,0})\cdot w+|w|^2\) and \(B=(Rt_{1,0})\cdot w\). The exact largest absolute relative Gram error is \((|A|+\sqrt{A^2+4B^2})/2\). This is the transposed two-column identity from the [unit-tangent development](R939-a-closed-unit-tangent-evolution-controls-the-complete-fixed-metric-by-one-periodic-primitive.md), now driven by the transported connection curvature moment. At the upper end a matching full frame and position are also required. If both connection equations hold on the whole cylinder and the upper-end forms agree on a connected common cap collar, checking one upper position and frame fixes the relative rigid placement on that collar. With residual curvature the separate upper matching conditions persist. Principal-curvature bounds, nonlocal rolling and recognition of the desired two displacements remain independent conditions on the actual developed map.
