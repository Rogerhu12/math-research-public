# A finite transverse Fourier degree isolates the exact circular tube

Use the genuine longitudinal arclength \(s\in[0,L]\) and the original material angle \(v\in\mathbb R/2\pi\mathbb Z\). The domain may first be cut at the initial longitudinal station. Suppose the reference tube is
\[
 X(s,v)=C(s)+\rho R(s,v),\quad R=E_1\cos v+E_2\sin v,\quad D=R_v,
\]
where \(C'=T,\ E_i'=-K_iT,\ T'=K_1E_1+K_2E_2\), and \(E_1,E_2,T\) form a positively oriented orthonormal frame. A constant rotation of the two normal columns includes a fixed section clock. Set \(K_R=K_1\cos v+K_2\sin v,\ K_D=(K_R)_v\). The reference world derivatives are \(X_s=H T,\ X_v=\rho D\), where \(H=1-\rho K_R>0\) is the complete pointwise physical speed. Assume the center curvature vector is nonzero on a dense set of longitudinal stations. This holds on the actual R1285 initial and terminal center curves, which have strictly positive horizontal curvature.

**Fixed-degree rigidity.** For each integer \(d\ge1\), the proper rigid-motion orbit of \(X\) is locally isolated among exact \(C^2\) isometric immersions whose *world position* is a trigonometric polynomial of degree at most \(d\) in \(v\) at every \(s\). Locally here one may use the uniform norm of world position; a strong spatial \(C^2\) neighborhood suffices in particular. Consequently any strongly spatial-\(C^2\) continuous exact movie from \(X\) in that fixed degree consists of proper rigid motions. All material coordinates are fixed in this statement.

## 1. Exact linearized equations and elimination of every high angular mode

Write a variation as \(W=uT+zR+wD\). Its entries need only the longitudinal derivatives used below and the indicated angular derivatives. For a finite-degree world field all of these angular operations are classical. Prescribe zero first variations of \(G_{vv}\) and \(G_{sv}\), and use \(f=\delta |F_s|=T\cdot W_s\) for the speed variation. From \(R_v=D,\ D_v=-R,\ R_s=-K_R T,\ D_s=-K_D T\) one obtains
\[
 z=-w_v,\qquad
 \rho w_s=-Hu_v+H_vu,\qquad
 f=u_s+K_Rw_v-K_Dw.                                                    \tag{1}
\]
For example \(D\cdot W_s=w_s+K_Du\) and \(T\cdot W_v=u_v\), so the middle equation uses \(H_v=-\rho K_D\).

Suppose \(W\) has finite transverse degree and \(f\) has degree at most one. The scalar functions \(u\) and \(w\) may have different finite degrees. Let \(k\ge2\) be their largest possible remaining degree. Write a subscript for the coefficient of \(e^{ijv}\). In the \(k+1\) mode of the middle identity the right side is \(-i(k-1)H_1u_k\). In the last identity the \(k+1\) coefficient is \(i(k-1)(K_R)_1w_k\). Both vanish, since the left sides and the remaining \(s\) derivatives have degrees at most \(k\). At a station with nonzero curvature both \((K_R)_1\) and \(H_1=-\rho(K_R)_1\) are nonzero. Hence \(u_k=w_k=0\) at those stations and by continuity everywhere. The functions are real, so the negative modes vanish as well. Descending finitely many times gives \(u,w\) of degree at most one.

It follows that the velocity of every entire section is of the form
\[
 W=V(s)+\Omega(s)\mathbin{\times}\rho R(s,v).                          \tag{2}
\]
Indeed the first angular harmonics of \(w\) contribute a constant vector in the normal plane to \(-w_v R+wD\); its mean contributes a multiple of \(D\). The mean of \(u\) supplies the axial translation, and its first harmonics supply the axial components of a section rotation. If \(u=u_0+u_c\cos v+u_s^*\sin v\) and \(w=w_0+a\cos v+b\sin v\), the explicit choices are
\[
 V=u_0T-bE_1+aE_2,\qquad \rho\Omega=u_s^*E_1-u_cE_2+w_0T.
\]
For zero \(f\), put \(Y=V'-\Omega\times T\). Removing the instantaneous rotation from \(W_s\) gives \(Y+\rho\Omega'\times R\). Its \(D\) and \(T\) components must both vanish. Their equations are \(Y\cdot D+\rho\Omega'\cdot T=0\) and \(Y\cdot T-\rho\Omega'\cdot D=0\). The means give \(\Omega'\cdot T=Y\cdot T=0\); the first harmonics give the remaining two components of each vector. Therefore \(\Omega\) is constant and \(V=b_0+\Omega\times C\). Every finite-degree zero-strain variation is one ambient infinitesimal rigid motion, already on a longitudinal interval.

This also tests the actual physical phase at its first nontrivial end. In the initial four-point frame of R1285 and R1528 the four positions are \(\sigma(1-j\rho)e_x\), \(\sigma,j\in\{\pm1\}\), up to a common translation. Their derivatives in physical phase \(\alpha\) at zero are \(j\rho e_z\), up to a common translation velocity; the horizontal center and \(\cos\alpha\) terms have zero derivative. Averaging a rigid velocity over \(\sigma=\pm1\) gives the same \(b_0\) for both \(j\). The prescribed velocities have different averages. Thus there is no finite-angular-degree infinitesimal solution for this first derivative of the full exact metric and all four marks. The projected local right inverse of R1285 permits further speed modes and solves a different linear system.

## 2. A finite-dimensional longitudinal evolution and nonlinear local isolation

For any exact \(C^2\) immersion with the stated three Gram entries,
\[
 F_s\cdot F_v=0,\qquad
 F_s\cdot F_{vv}=-F_{sv}\cdot F_v=-\tfrac12\partial_s|F_v|^2=0.
\]
At the circular reference \(F_v\times F_{vv}=\rho^2T\). Near it define
\[
 B(F)=\frac{F_v\times F_{vv}}{|F_v\times F_{vv}|}.
\]
The cross product stays nonzero in a \(C^2\) neighborhood. The exact equations imply \(F_s=H B(F)\) on the sign branch containing \(X\), since \(|F_s|=H>0\). Let \(\Pi_d\) act componentwise in \(v\). In the real finite coefficient space of three-vector trigonometric polynomials of degree at most \(d\), the exact angular section \(Y(s)=F(s,\cdot)\) satisfies the nonautonomous ordinary differential equation
\[
 Y'=\Pi_d[H(s,\cdot)B(Y)].                                               \tag{3}
\]
On the open set where \(\min_v|Y_v\times Y_{vv}|>0\), the vector field is smooth in the coefficient vector. The reference trajectory stays a positive distance from the complement on the compact interval \(0\le s\le L\). ODE uniqueness and smooth dependence therefore hold on this full interval for all initial sections sufficiently close to the reference one. Equation (3) is a necessary equation for the exact immersions under discussion. Solving its projection alone need not give such an immersion.

If a sequence of exact finite-degree immersions tends uniformly to \(X\), then all its \(v\) derivatives tend uniformly to the corresponding reference derivatives by finite-dimensional norm equivalence on each individual section. The binormal is defined for all large indices and the sign in \(F_s=\pm H B(F)\) is constant on the connected cylinder. A subsequence with the negative sign would have \(F_s\to-X_s\) uniformly while \(F\to X\). Integration on any short nonconstant reference longitudinal arc contradicts this. Thus (3) applies even for uniform convergence.

Suppose noncongruent exact immersions \(F_n\to X\) existed. Align their initial labeled angular sections to \(X(0,\cdot)\) by an optimal translation and proper rotation in angular \(L^2\). A minimizer exists by first centering and then minimizing on \(SO(3)\). The only proper Euclidean motion fixing this circle pointwise is the identity, because two linearly independent in-plane vectors are fixed. Consequently optimal aligning motions tend to the identity. The aligned difference of the initial sections is orthogonal to the tangent space of the proper rigid orbit at \(X(0,\cdot)\): equivalently minimize the distance from the observed section to the orbit of the reference, and transform the minimizer back to the reference. Using proper rotations keeps the selected binormal sign. Let \(\delta_n\) be this initial difference norm. If it is zero, uniqueness in (3) gives equality on the entire cylinder. Otherwise pass to a subsequence for which the differences divided by \(\delta_n\) converge in the finite coefficient space to a unit vector perpendicular to the rigid tangent space.

Differentiable dependence in (3) makes the whole normalized differences converge, with their first spatial derivatives, to the derivative of the reference trajectory with that initial vector. This world field has degree at most \(d\). Subtract the three exact Gram identities and divide by \(\delta_n\). The limiting field satisfies (1) with \(f=0\), so Section 1 makes it rigid. Its unit initial vector would then be both in and perpendicular to the rigid tangent space, a contradiction. This proves local isolation. On a material torus the set of times at which a continuous fixed-degree exact movie belongs to the proper orbit is open by this isolation and closed by compactness of rotations and boundedness of the aligning translations. It contains the initial time, so it is the whole time interval. This argument includes clocks which start with all phase derivatives zero.

## 3. The full finite-degree terminal homotopy

At a fixed actual terminal phase \(\alpha_*=\arccos(4/17)\), let \(H_*\) be the longitudinal speed of the original rooted circular tube and define \(H_\eta=(1-\eta)H_*+\eta H_0\). Both speeds are positive, have mean one and only first nonconstant harmonics. For every \(\eta\) these harmonics give prescribed Bishop components \(K_{1,\eta},K_{2,\eta}\) through \(H_\eta=1-\rho(K_{1,\eta}\cos v+K_{2,\eta}\sin v)\). Integrate the frame and unit center ODE on the *cut* interval with the same initial frame and center. This gives a comparison circular tube \(X^\circ_\eta\) with exactly the three desired metric entries on that interval. These tubes vary continuously in \(\eta\) with their spatial derivatives. Periodicity of an arbitrary comparison tube is not assumed.

Suppose an exact fixed-degree marked continuous homotopy with the two literal transverse rows and full speed \(H_\eta\) starts from the terminal rooted tube. The set of \(\eta\) at which the candidate equals \(X^\circ_\eta\) modulo proper rigid motions is closed. It is also open at each such parameter. Indeed, if \(\eta_n\to\eta_c\) were counterexamples, compare the two exact immersions \(F_{\eta_n}\) and \(X^\circ_{\eta_n}\), after one fixed adjustment at \(\eta_c\) and the same initial-circle alignment used above. The initial comparison section is independent of \(\eta\). The projected ODE (3) depends smoothly on both the initial vector and \(H_{\eta_n}\). Its normalized differences for the two solutions at the *same* \(\eta_n\) converge, on a subsequence, to the derivative in the initial vector at \(\eta_c\). No time derivative of the candidate is taken. The exact metrics of the two surfaces agree at each \(n\), so the limit satisfies the homogeneous linearized equations at \(X^\circ_{\eta_c}\).

Here the prescribed Bishop components of the actual R1285 family are real analytic in \(s\). The original radius trigonometric polynomial is positive, its arclength maps have positive derivative and the Bishop frame has analytic coefficients. If both components vanished identically, the comparison center would be a unit straight line. At this \(\eta_c\) the circular tube equals an actual periodic embedding, whose section average is a closed center, so that case is impossible. Thus nonzero curvature stations are dense. Section 1 and the transverse initial vector give exactly the preceding contradiction. The set of circular phases is therefore the whole interval. At \(\eta=1\), the comparison development is congruent to the initial R1285 tube by uniqueness of the Bishop ODE with its \(H_0\). Its four registered positions cannot equal the prescribed \(\alpha_*\) labels after any Euclidean motion, by the positive four-label quotient in R1528. Hence this complete exact fixed-degree terminal homotopy does not exist. This conclusion allows unrestricted longitudinal functions and is independent of the conditioning of a particular finite solver.

The full R1285 local section generally has infinite transverse spectrum and its speed output is projected. The proof concerns a uniform finite degree of the *world position*, not merely a projection used in an objective or a finite mesh for an infinite-spectrum surface. For the fixed metric the [compactness supplement](R1536-supplement-fixed-reach-and-a-positive-finite-degree-strain-floor.md) gives a qualitative positive strain floor under a prescribed reach lower bound. No numerical comparison with the target tolerances is made.

The finite-dimensional binormal evolution is related to the earlier R1513 projected Codazzi uniqueness argument for a finite Cartesian angular expansion, a radial metric and an open rotational germ. The moving circular-tube metric here depends on both material variables. The finite-mode kernel elimination about its Bishop tube, the isolation modulo all proper rigid motions without a fixed section, and the full variable-target continuation argument are the ingredients used here.

R1288 treats the separate Run165 ten-wave circular tube. Its total-mean-curvature identity implies rigidity when the transverse curvature norm has half-period symmetry. The present finite-degree fields need no such symmetry, and R1288 does not assume finite angular degree.

[Earlier R1513 radial continuation](R1513-finite-true-angular-spectrum-axis-continuation.md)  
[Earlier R1288 transverse-curvature identity](R1288-an-exact-circular-tube-flex-must-break-half-period-symmetry-of-transverse-curvature.md)  
[Original R1285 construction](R1285-a-closed-inner-loop-thickness-obstruction-and-a-revised-thick-torus-with-four-controlled-material-marks.md)
