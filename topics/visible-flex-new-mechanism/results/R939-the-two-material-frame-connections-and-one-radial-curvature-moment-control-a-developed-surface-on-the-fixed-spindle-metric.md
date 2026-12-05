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

## Recovering one true upper cap when its rigid pose can be selected

Assume that on a fixed upper sleeve the form \(b\) agrees with the form of a known exactly isometric cap \(Y_+\), whose frame rotation relative to the reference is \(Q_+\). The pose of this cap in space is free. Along each fixed material angle both \(R\) and \(Q_+\) solve the same radial rotation equation. Thus \(A(u)=RQ_+^T\) is independent of \(s\) on the sleeve. Fix an arbitrary spatial pivot \(o\). The positional equation gives a vector \(d(u)=X-A(u)(Y_+-o)\) which also is independent of \(s\). At one sleeve cross section,
\[
 A_uA^T=L,\qquad d_u=e-A_u(Y_+-o).
\]
Here \(L,e\) are precisely the zeroth and first signed curvature moments above. The two identities require no estimate of a derivative of the connection curvature.

Choose a base angle \(u_*\), \(\bar A=A(u_*)\), \(\bar d=d(u_*)\). Suppose \(\|L\|_{\rm op}\le M_0\), \(|e|\le M_1\) on that cross section, and \(|Y_+-o|\le P\) on the sleeve. With period \(2\pi\), the geodesic distance in \(SO(3)\) from \(A(u)\) to \(\bar A\) is at most \(\pi M_0\), integrating the shorter material arc. Likewise \(|d(u)-\bar d|\le\pi(M_1+PM_0)\). Require \(M_0<1\) so that the principal rotation logarithm \(W(u)=\log(\bar A^TA(u))\) has rotation angle \(<\pi\). Then
\[
 \|W\|_{\rm op}\le\pi M_0,\qquad
 \|W_u\|_{\rm op}\le(\pi/2)M_0 .
\]
Indeed the body differential of the exponential at \(W\) averages conjugations by \(\exp(-vW)\), \(0\le v\le1\). In axial-vector coordinates it fixes the axis, and on its perpendicular plane its singular value is \(2\sin(\theta/2)/\theta\ge2/\pi\). This also proves the uniform bound when \(W=0\).

Take a smooth scalar cutoff \(\zeta(s)\in[0,1]\) identically one on the inner open end of the sleeve and identically zero on its upper open end. Use the actual map
\[
 \widetilde X(s,u)
 =\bar A\exp(\zeta(s)W(u))(Y_+(s,u)-o)
       +\bar d+\zeta(s)(d(u)-\bar d).
\]
It agrees on open collars with the full radial development below and one fixed-rigidly-placed copy of the true cap above. The chosen rigid pose may vary continuously with physical time. Inside the sleeve differentiate this expression and remove the common rigid rotation from the two tangent columns. The difference from \(dY_+\) has operator norm, on unit \(G\)-tangent vectors, at most
\[
 \eta= \|ds\|_{G^{-1}}|\zeta'|
          \{\pi P M_0+\pi(M_1+P M_0)\}
       +\|du\|_{G^{-1}}\zeta
          \{(\pi/2)P M_0+M_1+P M_0\}.
\]
The radial rotation derivative is \(\zeta' W\) in its body coordinates. The angular derivative of \(\exp(\zeta W)\) has norm at most \(\zeta\|W_u\|\), by the same conjugation average. The translation derivative has the displayed bounds from \(d-\bar d\) and \(d_u\). The relative metric error therefore is at most \(2\eta+\eta^2\) everywhere on the sleeve, with regular immersion wherever \(\eta<1\). The coordinate norms are finite on a fixed nonpolar compact sleeve. For a \(C^2\) sewn map use inputs making \(A,d\) twice continuously differentiable in \(u\), as holds for smooth radial data and a smooth connection. For an interface construction of lower regularity, that requirement must be checked for the actual developed traces.

In particular, on one fixed \(G\), uniform decay of the first signed moment in the free annulus (relative to \(d_{22}\)) and of the zeroth and first moments on one upper sleeve cross section suffices for uniform decay of the complete metric error after this explicit sewing. The statement allows the upper endpoint pose dictated by the constructed field; a prescribed pose requires its own position and orientation comparison. Conditions on reach, diameter, endpoint displacement and any convergence required of the physical family still concern the resulting sewn maps. A fixed macroscopic end condition cannot be replaced by letting the time interval shrink.

## Fix the rotation field on both caps and integrate only its position form

A different choice of unknown avoids integrating a trial connection around loops. Let \(Y\) be a genuine candidate immersion on the material cylinder and suppose both of its open caps already induce \(G\). In the preceding material frames put \(H=DD_0^{-1}\). Its polar rotation is the following two-by-two matrix, having positive denominator since \(\det H>0\):
\[
 U(H)=\frac{1}{\sqrt{(\operatorname{tr}H)^2+(H_{21}-H_{12})^2}}
       \begin{pmatrix}
       \operatorname{tr}H&H_{12}-H_{21}\\ H_{21}-H_{12}&\operatorname{tr}H
       \end{pmatrix}.
\]
Indeed \(U(H)^TH\) is symmetric positive definite. With \(Q=E\,\operatorname{diag}(U(H),1)E_0^T\), \(QdX_0\) is the uniquely closest oriented isometric tangent map to \(dY\) in the reference Hilbert–Schmidt norm. This is the rectangular polar decomposition of \(dY\) on a \(G\)-orthonormal basis, completed by its oriented unit normal. On each genuine isometric cap \(QdX_0=dY\). The first material derivatives of \(Q\) require only the two real jets of \(X_0,Y\). The expression is independent of the particular orthonormal material basis.

Choose any periodic rotation \(R\) equal to \(Q\) on both genuine cap sleeves, for example by multiplying \(Q\) on the left by successive exponentials of periodic compactly supported skew fields. Its rotation transport between two points is single valued. Its position form \(A=R\,dX_0\) induces exactly \(G\) pointwise. Set \(\alpha=A-dY\). On the cylinder with lower sleeve at \(s=s_0\), define the genuine periodic spatial map
\[
 Z(s,u)=Y(s,u)+\int_{s_0}^{s}\alpha_s(v,u)\,dv,\qquad
 e(s,u)=\int_{s_0}^{s}[(\partial_uR)X_{0,s}-(\partial_sR)X_{0,u}](v,u)\,dv.
\]
Here subscripts on one-forms denote their coordinate components. Then \(Z_s=A_s,\ Z_u=A_u+e\), by equality of the reference mixed derivatives and agreement on the bottom sleeve. In particular the two-column relative Gram formula already given above applies with this \(R,e\), without a separate loop-rotation estimate. If the curl vanishes identically, \(e=0\) and \(Z\) is an isometric immersion of the immersed cylinder. The integral around the angular generator closes because \(Z\) is periodic and the form is exact on the lower sleeve.

On the upper sleeve \(Z=Y+d(u)\). Its vector displacement \(d\) is the full radial integral of \(\alpha_s\) up to the sleeve and \(d_u=e\). Choose a cutoff \(\zeta(s)\) equal to zero near the lower end of this upper sleeve and one near its upper end. Subtract \(\zeta(d-d_*)\) from \(Z\) there, continue with the unchanged lower development, and use the true cap \(Y+d_*\) above. The resulting material differential differs from \(A\) on the sleeve by precisely
\[
 -\zeta'(d-d_*)\,ds+(1-\zeta)e\,du .
\]
Taking \(d_*=0\) gives exactly the prescribed upper cap in its original pose. If only its translation is free one may instead use the angular mean \(d_*\); the shortest circular arc gives \(\|d-d_*\|_\infty\le\pi\|e\|_\infty\) for material period \(2\pi\). For instance the Gram error on this join is bounded by \(2\eta+\eta^2\) whenever
\[
 |\zeta'|\,|d-d_*|\,|ds|_{G^{-1}}+|1-\zeta|\,|e|\,|du|_{G^{-1}}\le\eta .
\]
These conclusions apply to genuine differentiable fields. For a \(C^2\) closed construction require the corresponding two angular derivatives of the integrated form, with continuous traces across sleeve boundaries, or build and check a separate actual \(C^2\) Cartesian fit. A \(C^1\) rotation by itself does not supply that extra derivative. The auxiliary rotation's zero loop error and pointwise first form do not establish integrability of its position form, global reach, or the two endpoint displacements.

For a discrete edge in material coordinates following a straight coordinate segment, use \(Y(b)-Y(a)\) exactly and integrate only \(\alpha\) along the edge. The endpoint Hermite rule is the average of the contracted endpoint values plus one twelfth the difference of their contracted derivatives, in the order start minus finish. For an infinitesimal left rotation \(\eta\) (identified with its axial vector), \(\delta A_i=\eta\times A_i\) and \(\delta(\partial_j A_i)=(\partial_j\eta)\times A_i+\eta\times\partial_j A_i\). All radial prefix translations, each transverse discrepancy and the top mean translation therefore have explicit derivatives. Finite quadrature errors remain to be bounded for a continuous certificate. A uniform reference strain bound can be checked independently on any \(C^2\) spatial fit through its actual differential.
