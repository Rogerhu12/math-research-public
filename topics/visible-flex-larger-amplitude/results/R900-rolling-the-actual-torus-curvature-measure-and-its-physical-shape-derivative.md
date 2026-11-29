# R900. Rolling the true closed shell reduces the full first-form error to a single curvature measure and its marked return

Use one represented physical family \(F_t\) on the material torus with coordinates \(x\bmod4,\ \psi\bmod 2\pi\). The four charts of the positive-director construction give this torus, including both lips, the open grip, and the adjoining cores. Put \(g=F_0^*e,\ h=F_t^*e\). The initial field includes every physical correction made at time zero. The construction below also works on any closed oriented surface cut into such marked strips, with a genuine coordinate identification at their boundaries. All target paths run on the whole material surface, even when their target \(x\) coordinate leaves their source chart.

Along each material crossing, one can choose both the new target label and its full tangent-plane isometry by a three-dimensional ordinary differential equation. The new map pays one Gram row identically. The two remaining errors are the components of one vector whose evolution is driven by a single **curvature two-form**. A twice-integrated bound has no exponential curvature factor. Endpoint position and frame, degree, both real rim collars and the fixed grip enter separately. The curvature measure has a weak physical shape derivative involving only the Cartesian two-jets of the actual two fields and their chosen deformations, including a deformation of the initial field where applicable.

The rolling equations and their commutator are classical for smooth Riemannian manifolds. Chitour and Kokkonen define the rolling lift in Sections 3 and 5 and compute the difference of the two curvature operators in Proposition 5.9 and Definition 5.10. Here we use only a prescribed foliation of the actual annulus, obtain an error and shape derivative on that foliation, and handle its marked physical returns directly. [Chitour and Kokkonen, *Rolling Manifolds: Intrinsic Formulation and Controllability*, Sections 3 and 5.2](https://l2s.centralesupelec.fr/wp-content/uploads/chitour-yacine/rolling-arxiv.pdf)

## A complete sweep with measured initial data

Write \(u=\partial_x,\ v=\partial_\psi\). At a real rim or a circle within a known grip collar give an actual target loop \(Y_0(\psi)\) and an oriented isometry \(P_0:T_{(x_0,\psi)}M_g\to T_{Y_0(\psi)}M_h\). Use the common identity data where the physical metrics coincide on an open collar. Otherwise the two mismatch terms below must be charged. For a numerical or analytic seed there is always an oriented isometry taking the normalized angular vector to the normalized target angular vector, with the normal-to-rim direction determined by orientation. This choice does not by itself make the boundary speeds or connections agree.

On each source crossing solve
\[
 Y_x=P u,\qquad \nabla_x P=0,\qquad (Y,P)(x_0,\psi)=(Y_0,P_0)(\psi).
 \tag{1}
\]
The covariant derivative is for \({\rm Hom}(TM_g,Y^*TM_h)\). In lifted coordinates the second equation reads
\(\partial_xP=P\Gamma^g(u)-\Gamma^h(Y_x)P\).
It preserves \(P^*h=g\) and orientation. The target is compact, and all oriented isometries over a pair of points form a circle. Uniformly regular metrics on this compact domain give a complete solution over the full finite crossing. A lift has bounded speed in any fixed background metric. There is no geodesic-normal coordinate or absence-of-focal-points assumption. In particular a sweep can be evaluated before its resulting two-dimensional label map is known to be one-to-one.

Take \(J\) to be positive rotation by \(\pi/2\), \(\Omega(a,b)=\langle Ja,b\rangle\), and \(R(a,b)=\nabla_a\nabla_b-\nabla_b\nabla_a-\nabla_{[a,b]}=-K\Omega(a,b)J\). Distinguish the actual map \(Y\) from the plane isometry \(P\). Set
\[
 A=Y_\psi-Pv,\qquad \nabla_\psi P=bJ_hP,\qquad
 Q\,dx\wedge d\psi=Y^*(K_h\Omega_h)-K_g\Omega_g .
\]
In particular the determinant in \(Y^*\Omega_h\) is signed, including on a folded trial map. Torsion freeness and (1) give \(\nabla_x^h A=bJ_hPu\). The curvature identity for the Hom connection gives
\[
                     b_x=-Q,\qquad
 Q=(K_h(Y)-K_g)\Omega_g(u,v)+K_h(Y)\Omega_h(Pu,A).
 \tag{2}
\]
These two equations, using the expression on the right of (2), are a **closed linear forced system** in the components of \(A,b\) along a sweep already determined by (1). They compute \(Y_\psi\) and the angular derivative of the frame without differentiating Christoffel symbols. The initial values are \(A_0=Y_0'-P_0v\) and the actual \(b_0\) of the seed. Both vanish on a common metric collar with the identity seed.

The radial Gram coefficient is exactly \(g(u,u)\). On all tangent vectors the differential is \(dY=P+A\otimes d\psi\). Denote \(w=\sqrt{\det g}/|u|_g>0\). Then \(|d\psi|_g=1/w\) and pointwise
\[
 \|g^{-1/2}(Y^*h-g)g^{-1/2}\|_{\rm op}
 \le 2e+e^2,\qquad e=|A|_h/w .                                    \tag{3}
\]
In fact the two components in the \(g\)-orthonormal frame \(T=u/|u|,\ JT\), writing \(P^{-1}A/w=cT+dJT\), give the exact matrix
\[
       (dY)^Th(dY)-g=\begin{pmatrix}0&c\\c&c^2+(1+d)^2-1\end{pmatrix}.
 \tag{4}
\]
The relative positive area factor is \(1+d\) on an orientation-preserving map. After a physical area calibration, the remaining shear \(c\) must still be paid at the labels of this map. This map and the R896 generating map generally have different target labels. Equation (4) cannot use the other map's measured area.

For a direct sufficient bound for the \(10^{-6}\) operator tolerance in this gauge one can use \(e\le 10^{-6}/(1+\sqrt{1+10^{-6}})\). Exact Gram on an orientation-preserving sweep forces \(c=d=0\). If \(A=0\) on a strip then its derivative forces \(b=0\) since \(u\ne0\), and \(Q=0\). Conversely, zero \(Q,A_0,b_0\) gives \(A=b=0\). Equivalently one can use merely \(K_h(Y)=K_g\) and zero seeds in the homogeneous linear system (2). The two formulations give different numerical residuals off a solution.

## The two radial primitives and actual angular period

For clarity orient \(x\) from the starting endpoint and subtract \(x_0\). Trivialize the target along each crossing by parallel transport and write \(S\) for \(J_hPu\) in this frame. Define
\[
 I(x,\psi)=\int_0^x(x-s)Q(s,\psi)\,ds .
\]
Integration by parts in the exact equations gives, in the parallel frame,
\[
 A(x)=A_0+b_0\int_0^xS(s)\,ds-S(x)I(x)+\int_0^x S'(s)I(s)\,ds .
 \tag{5}
\]
Here \(|S'|=|\nabla^g_x u|\) is known from the actual phase-zero metric. Thus a bound on \(|I|\) uniform along the same crossing is multiplied by at most \(|u(x)|+\int_0^x|\nabla^g_s u|\,ds\). The other terms cost \(|A_0|+|b_0|\int_0^x|u|\,ds\). This gives a continuous sufficient estimate from signed oscillatory contributions if bounds on the original full integrals and the actual \(w\) are available. It concerns a single dynamically registered curvature measure. The fixed-material sources estimated in R872, R876 and R882 concern different maps.

Continuous periodic initial data and uniqueness in (1) supply the entire angular period, including the initial target loop's angular winding. The second torus period has its own return. For a full forward sweep require that the target labels and isometry \(P\) at \(x=4\) agree with their initial values on the torus and in its tangent bundle. At exact zero defect this yields a periodic local isometry. It is a covering by compactness. For example, if the seed winds once in the \(\psi\) direction with zero \(x\)-winding and the transverse return has lifted displacement \((4,2\pi k)\), its induced integer matrix has determinant one. The covering therefore has one sheet. More generally use a computed degree or a phase-continuous family starting with the identity. Target label coincidences are on the material torus; a pair of equal ambient Cartesian positions would not establish such a coincidence on an immersed subsector.

The two real annular rims can instead be imposed independently. Start a sweep on each true collar, integrating the upper one backwards with the same signed definitions. Match actual target labels and the oriented \(P\) on one common full angular circle. Uniqueness in (1) then makes the complete states agree on their overlap. With zero defect and matched collar data this gives a single exact isometry, identical in both collars if the original metrics already agree there. Keep the identity on both adjoining cores. The resulting local isometry has degree one by relative annular winding, provided the image of each annular interior lies in its corresponding annulus and no extra transverse winding is inserted. Alternatively check the full torus return as above. Matched data on a closed boundary line alone cannot be called an open grip.

## Regularity at actual spatial spline seams

Assume \(F_0,F_t\) are \(C^{2,1}\) immersions on the compact torus, meaning their spatial second derivatives are locally Lipschitz in smooth material coordinates. This holds for piecewise smooth finite \(C^2\) fields with bounded third derivatives in a finite regular subdivision, and for \(C^2\) compositions with locally Lipschitz second derivatives. Regularity and positive metric floors must be established for the represented field in use. A bare \(C^2\) immersion gives only continuous Christoffel symbols and does not supply the Lipschitz ODE argument used here.

For these assumptions the initial ODE has Lipschitz coefficients. Smooth the actual two Cartesian torus fields by periodic convolutions to converge in \(C^2\) with uniform spatial \(C^{2,1}\) bounds. Positive metric floors persist. Metrics and their Christoffel symbols converge in \(C^1\) and \(C^0\), respectively, and the Christoffel symbols have uniform Lipschitz bounds. The Gauss curvatures converge uniformly by the immersion Gauss formula involving only Cartesian second jets. Smooth \(C^1\) seeds in \(C^1\), expressing \(P_0\) in smooth positive oriented frames of the approximate metrics and conserving its rotation angle in the limit. On the torus global oriented frames can be built by Gram--Schmidt from \(u,v\). A circle-valued angle can be smoothed locally or by a periodic displacement from its fixed winding lift.

The smooth states in (1) converge uniformly by ODE stability. The smooth \(A,b\) converge uniformly by the closed linear system (2), with convergent coefficients, seeds and forcing. Consequently the angular derivatives of the positions and frames converge uniformly, since \(Y_\psi=Pv+A\) and \(\nabla_\psi P=bJ_hP\); their \(x\) derivatives converge by (1). The actual state is \(C^1\) and (2)--(5) hold by passage to the limit. If \(A=0\), then \(dY=P\) is \(C^1\), so \(Y\) is \(C^2\). A family of exact solutions with common uniform bounds, \(C^2\)-continuous underlying immersions and continuously varying \(C^1\) seed data similarly gives \(C^2\)-continuous exact maps. This implication does not yield strong \(C^2\) convergence of an approximate numerical solution.

## Changing the physical shape with only spatial two-jets

Let a physical word vary with parameter \(\tau\). The true source \(g=F_{0,\tau}^*e\) and target \(h=F_{t,\tau}^*e\) may both change. First suppose all fields smooth. For a differentiable metric \(k\) define
\[
 C_k=\tfrac12 k^{-1}\dot k,\qquad
 m_k(i)=\tfrac12\{(\nabla^k_{e_1}\dot k)(i,e_2)-(\nabla^k_{e_2}\dot k)(i,e_1)\},
 \tag{6}
\]
where \((e_1,e_2)\) is any positively oriented \(k\)-orthonormal frame. This expression is invariant under rotation of that frame. Extend the tangent connection in the parameter direction by \(\nabla_\tau W=\partial_\tau W+C_k W\) at fixed spatial label. It is metric compatible. For a parameter-dependent point add the spatial connection in the direction of its velocity. The mixed curvature for the order \((\partial_\tau,i)\) at a fixed label is the skew endomorphism \(\dot\Gamma(i)-\nabla_i C_k=m_k(i)J_k\). To check this contract it against \(e_1,e_2\) and use
\[
 2k(\dot\Gamma(i)e_1,e_2)
   =(\nabla_i\dot k)(e_1,e_2)+(\nabla_{e_1}\dot k)(i,e_2)-(\nabla_{e_2}\dot k)(i,e_1).
\]
The first term cancels \(2k((\nabla_i C_k)e_1,e_2)\).

Write \(\zeta=\partial_\tau Y\) at fixed \((x,\psi)\), and \(\nabla_\tau P=\beta J_hP\) for the extended Hom connection. Differentiating (1) and commuting the two covariant derivatives yields
\[
 \nabla_x^h\zeta=\beta J_hPu+P C_g u-C_h Pu,\qquad
 \beta_x=-K_h\Omega_h(Pu,\zeta)+m_g(u)-m_h(Pu).                     \tag{7}
\]
The initial \(\zeta_0,\beta_0\) are the derivative of the actual seed position and isometry in these connections. The term from \(C_g\) matters when the calibrated initial shell changes with the physical parameters. For fixed seed material and identical metrics varying together on that collar, the identity seed has zero position variation and zero relative covariant frame variation.

The curvature two-form has an especially direct physical derivative. In an oriented orthonormal frame write \(\nabla e_1=\omega e_2\); then \(d_M\omega=-K_k\Omega_k\). For the extended oriented connection, \(\partial_\tau\omega(i)-d_M(\omega_\tau)(i)=m_k(i)\). Taking the spatial exterior derivative gives
\(\partial_\tau(K_k\Omega_k)=-d_M m_k\).
It follows that
\[
 \partial_\tau(Q\,dx\wedge d\psi)=d\eta,\qquad
 \eta(i)=m_g(i)-m_h(dY\,i)+(K_h\Omega_h)(\zeta,dY\,i).             \tag{8}
\]
The last term is along the map; it is defined at a target label for each source point even if the map is not globally invertible. Formula (8) follows by the pullback homotopy formula, or by differentiating the two pulled-back frame connection forms. Consequently the actual variation against any fixed smooth material test \(f\) on a closed annular strip \(D\) is
\[
 \partial_\tau\int_D fQ\,dx\,d\psi
       =\int_{\partial D} f\eta-\int_D df\wedge\eta .               \tag{9}
\]
The two marked circles have their opposite induced orientations. On a full periodic angular interval the two artificial longitudinal sides cancel. On the full uncut torus the constant-test integral vanishes identically; it gives no optimization row. Nonconstant marked angular and radial loads, including tests with unequal rim traces, are needed. Products of arbitrary angular trigonometric polynomials and ordinary radial polynomials determine the continuous curvature measure by density. Finitely many such tests only impose those tests unless one also pays a quantitative tail for the actual field. A weighted primitive of \(Q\) with upper material limit \(x\) can equivalently use (9) on the substrip; the bound (5) requires the supremum in both material variables.

For an actual Cartesian perturbation \(W\), \(\dot k_{ij}=F_i\cdot W_j+W_i\cdot F_j\). Its ordinary first derivatives use \(F_{ij}\) and \(W_{ij}\), and subtracting the two usual Christoffel terms gives \(\nabla\dot k\). The actual curvatures are \(\det II/\det k\), computed from the same Cartesian two-jets. Thus (7)--(9) supply physical response columns and both endpoints using just these data. In particular (9) does not differentiate \(K_h\) spatially at a spline seam. Boundary positions and frames have their own response from (7). For a differentiable physical parameter in a family \(C^1_\tau C^2_{\rm space}\), with locally uniform \(C^{2,1}_{\rm space}\) bounds on the underlying immersions and regular metric floors, the formulas hold in the weak parameter calculation above. Indeed use spatial smoothing as before, also converging for the \(\tau\) derivatives in \(C^2_{\rm space}\). The coefficients and right sides of (7) converge uniformly on a compact parameter interval. The smooth variations of \(Y,P\) converge by (7), then the fundamental theorem of calculus in \(\tau\) identifies them with the actual variations. The integrals on the right of (9) likewise converge uniformly and the same argument gives (9) for the represented data. No derivative with respect to a physical word through a failed or nondifferentiable branch is claimed.

## A genuine closed material map from approximate returns

When (2) has a residual, \(Y\) furnished by the low-regularity proof is \(C^1\). One can use it as a material-map target and keep the actual approximate surface \(C^2\). On one real annulus start from both rims, using the identity on specified open buffers. Wherever a sweep already equals the required map on a collar, no alteration is needed there. Otherwise compare to the identity map on that genuine collar and include the transition. On a common overlap choose compatible lifts \(Y_L,Y_R\); a pointwise minimum image distance does not select a consistent winding. Choose a \(C^2\) cutoff \(\chi\) equal to one on the initial side and zero on the final side, with its transition supported in the overlap. Use
\[
                 Z=Y_R+\chi(Y_L-Y_R)
\]
in the fixed lifted torus coordinates. This is also the local formula for correcting a nearly matching real collar. Suppose, on this entire overlap,
\(\|Y_L-Y_R\|\le d,\ \|DY_L-DY_R\|\le v\), and put \(e=v+d\|d\chi\|_\infty\). Relative to \(Y_R\), \(Z\)'s displacement and derivative costs are at most \(d,e\). If its least coordinate singular value is bounded below by \(s>e\) for \(DY_R\), this repair preserves positive orientation there whenever the original \(Y_R\) was positively oriented. On a collar comparison use the same inequalities with the real identity germ. If there are exact periodic lifts after these repairs and the resulting local diffeomorphism has degree one, it is a global diffeomorphism. For an exact area-preserving preliminary map this subsequent repair generally changes its area; use (3) or the full measured form on the actual composed map.

A full uniform cost can be stated without derivatives of the target curvature. Let \(H=\sup\|h\|,\ U=\sup\|DY_R\|\) in the fixed periodic coordinates. Let \(\omega_h(d)\) bound the actual coordinate variation of \(h\) between labels at most \(d\) apart, and \(\lambda_0>0\) bound the smallest eigenvalue of the true \(g\). Then
\[
 \big\|g^{-1/2}(Z^*h-Y_R^*h)g^{-1/2}\big\|
 \le\{(U+e)^2\omega_h(d)+H(2Ue+e^2)\}/\lambda_0 .                \tag{10}
\]
This follows by adding and subtracting \(DZ^T h(Y_R)DZ\). The same cost applies to replacing a marked \(C^1\) map by a genuine \(C^2\) periodic approximation with known uniform position and first-derivative errors. For qualitative existence, smooth a periodic displacement from its prescribed degree-one linear lift on the torus. Its \(C^1\) error tends to zero. Exact identity on each smaller fixed collar or grip with a positive buffer is preserved by a local convolution of sufficiently small support, applied to the displacement from the identity there. More generally combine local smoothings with a finite smooth partition, leaving the identity germ on the chosen open set. Positive singular margin and the marked degree survive. For a finite computed map, actual coefficient bounds, overlap widths, singular margins, a metric modulus and the actual initial field are needed to translate (10) into a certified tolerance. This qualitative approximation does not supply any of their numerical values.

Finally, a degree-one reparametrization of an embedded world shell preserves its complete image, reach, held-frame Hausdorff distance and unmarked Euclidean congruence class. It preserves a *pointwise* grip only when its labels remain fixed there as well and the physical shell itself is fixed there. The physical shape changes used to optimize (9) still need their own whole closed geometry, full \(C^2\) convergence and actual images at every phase. Neither the preceding double primitive nor finite boundary-load response proves that such a physical shape already solves the curvature, return and global geometry conditions together.
