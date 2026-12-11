# R1821 World two-jets of the actual Whitney shoulder and a local curvature formulation

## The retained physical input

This record uses the actual low four-turn belt, the radius-6/5 saddle disks and the saved broad word of R1847. The physical world chart has azimuth theta and the transverse fraction x, with

\[
 \phi=\phi_0(\theta)+x[\phi_1(\theta)-\phi_0(\theta)],
 \qquad F=\frac{r}{\sin v}(\cos\phi\cos\theta,\cos\phi\sin\theta,\sin\phi),
 \qquad r=.997.
\]

The function v is the original broad-word B-spline field with its actual two boundary-jet corrections. The parameters are n=7, m=7, width=.23 and sigma=.95. Both saved states, seed and control1, are treated as fixed physical inputs. No fit is repeated.

The purpose is to compute first and second derivatives of this same position function through the narrow original angular transition. The position itself, its two true ports, the coefficient arrays and the finite convolution rule are unchanged.

## Exact differentiation of the finite convolution

The angular kernel is

\[
 K(z)=\frac{35}{32}(1-z^2)^3\quad (|z|\le1).
\]

For either component f of the actual periodic cubic interpolant, write

\[
 C(q,w)=\int_{-1}^1 K(z)f(q+wz)\,dz.
\]

The six required derivatives are

\[
\begin{array}{lll}
 C=\int Kf,& C_q=\int Kf',& C_w=\int zKf',\\
 C_{qq}=\int Kf'',& C_{qw}=\int zKf'',&
 C_{ww}=\int z^2Kf''.
\end{array}
\]

Each integral is split at the actual cubic-spline knots inside the angular window. On every resulting segment the integrands have degree at most nine. The same five-point Gauss rule therefore evaluates all six exactly for the finite interpolant, up to floating-point arithmetic. Moving internal knots introduce no extra derivative terms because the cubic interpolant is C2.

At w=0, the evenness of K gives C_w=C_qw=0 and

\[
 C_{ww}(q,0)=\frac19 f''(q).
\]

For w=sigma |x-i| at port i, the ordinary chain rule gives C_x and C_xx. The expressions above have the correct continuous limits at x=i.

The finite interpolant is supplemented by the original exact-jet residual. If R(q) is that residual, the implementation retains

\[
 e^{-[(x-i)/.000035]^2} R(q).
\]

Its x, q and mixed derivatives are included explicitly. This term is part of the saved physical input. It is not discarded by the new derivative calculation.

## The true hard-port angular derivatives

The six physical port jets are P, F_y, F_q, F_yy, F_yq and F_qq. Their first and second angular derivatives require the belt curve through order four.

On a true turn write its unit tangent as W, its inward unit normal as N and its scalar curvature as kappa. The actual curve satisfies

\[
 C''=\kappa N,\qquad
 C'''=\kappa' N-\kappa^2W,\qquad
 C''''=(\kappa''-\kappa^3)N-3\kappa\kappa'W.
\]

Inside the transition, with z=(|u|-u0)/epsilon,

\[
 \kappa(z)=\frac1{1+\exp H(z)},\qquad
 H(z)=-1/z+1/(1-z).
\]

Thus

\[
 \kappa_z=-\kappa(1-\kappa)H',
\]
\[
 \kappa_{zz}=\kappa(1-\kappa)
       [(1-2\kappa)(H')^2-H''].
\]

The signs and powers of epsilon needed for differentiation in the signed u coordinate are retained. The flat and cylindrical plateaus have their exact constant-curvature derivatives. Every mixed material derivative follows from the fixed linear change u=cX-sY.

The disk derivatives use its explicit analytic primitive. Its q derivatives are evaluated through automatic differentiation of the same complete six-jet formula.

The world azimuth is recovered from the true physical port. Its inverse satisfies

\[
 q_\theta=1/\theta_q,\qquad
 q_{\theta\theta}=-\theta_{qq}/\theta_q^3.
\]

Consequently a physical port jet Z has

\[
 Z_\theta=Z_q q_\theta,\qquad
 Z_{\theta\theta}=Z_{qq}q_\theta^2+Z_q q_{\theta\theta}.
\]

Applying these identities before constructing the radial port data supplies their actual second theta derivatives. No finite difference across the original epsilon layer is used at this stage.

## Differentiating the saved position function

At each queried world point, the two true port records and the transported jet correction are replaced locally by their exact second-order Taylor polynomials in the query increments. Automatic differentiation of the original shape formula then gives the first and second derivatives of that formula at the query point.

This use of Taylor polynomials changes no queried position or derivative through order two. It also retains the original positive radial continuation outside the nominal coefficient range. The derivatives of that continuation are included.

The outward normal is computed from F_theta cross F_x. The two principal curvatures are obtained from the same first and second fundamental forms, using the convention that an outward round sphere has positive curvatures. Boundary normals and curvatures can therefore be compared directly with the actual hard surfaces.

## Complete native return and independent checks

The repaired native audit completed all ten prescribed states. It evaluated 6,489 actual world points in each state. The grid combines 33 transverse fractions and 129 azimuths with nine transverse depths at the actual angular transition samples.

| Phase | Seed curvature interval | Saved final curvature interval | Saved final minimum support |
|---|---|---|---|
| 0.00 | [-16.095220, 18.992004] | [-17.788806, 20.358942] | 0.380028708 |
| 0.25 | [-14.862590, 13.117550] | [-23.995763, 33.631676] | 0.515116439 |
| 0.50 | [-16.180996, 16.317585] | [-13.456268, 21.469891] | 0.633857069 |
| 0.75 | [-25.766197, 27.505392] | [-19.910748, 44.156427] | 0.461430704 |
| 1.00 | [-107.265994, 69.023607] | [-134.432451, 360.144465] | 0.041896254 |

The largest discrepancy between the audited positions and the original saved position producer is 3.82e-14. The two hard-port checks give normal error at most 1.27e-13 and principal-curvature error at most 1.99e-10. Independent centered differences of the actual position function, with final step 4e-7, agree with the analytic normals at the four most curved queried points of each state to within 2.44e-9.

The terminal saved final state has a queried positive principal curvature 360.1444650555859 at x=.8125 and theta=4.724565696096278. Its actual position and outward normal are

\[
 P=(.03797391950809406,-3.1184141570518356,2.6112105503079786),
\]
\[
 N=(.6331992155471784,.008678940398539264,.7739401975760118).
\]

This failure occurs in the free shoulder away from the original narrow belt transition. The analytic audit establishes that the earlier broad word did not control its true whole-shoulder curvature. These are floating-point derivative results with independent checks. They are not interval enclosures. The separate exact hard-data obstruction to the low-height fixed-metric family also remains in force.

The original attempt stopped during a preparation comparison before returning this audit. Its tolerance was applied to unweighted transported-jet values. The repair retains the original port values at every query and uses the independently differentiated geometric inverse for their angular derivatives. At the terminal phase the two evaluation routes for the transported jet differ by as much as 6.36e-9. The actual shape multiplies these differences by the vanishing transverse factors, and the full position discrepancy remains below 3.82e-14. The hard normal, hard curvature and independent position-difference checks above were all retained. No coefficient fit was rerun.

## Immutable sources and returned arrays

The complete native return is run 48738647879, job 149825162836, at trigger 6c115c7c79a7e2552e56d20880455b3439290889. The workflow is .github/workflows/larger-6b811939-spatial-four-fans-1661.yml with blob e3d9a32bdcd9ebd23d42de6b46fdbdbbe2bfa191.

Artifact 16497604087 is named spatial-analytic-whitney-103. Its ZIP has 10,084,878 bytes and SHA256

\[
 \texttt{ca7da723c485dad150afa40269a9bae4c786302f98ba4d11de6b25d549deabb2}.
\]

It contains the two saved coefficient states, the restored source files, the complete queried position, normal, first-derivative and second-derivative arrays, and the ten JSON records. The source coefficient NPZ is the unchanged broad artifact from run 48731705928. Its SHA256 is f8d29149a739b8f5f54778641c20333012a7bea1879bd7aa48501aec65629674.

The small manifest notes/r1821-native-sources.json restores the two unique audit files from this immutable workflow through scripts/r1813/restore_cpp_workflow_sources.py. The audit's own restorer then extracts and verifies the five original physical producers from workflow revision 11b605e3326d9671157f6c3c80344670e886aeca. Source bodies already recorded in those immutable workflows are not duplicated in the topic.

The actual native pull was at 2026-12-11T07:43:21Z with main b50a70bd1348c31bce9360820f40cf92e6d279ea. The root, topic and definition README blobs were unchanged. The initial failed audit remains separately recorded at run 48735677793 and artifact 16496727139.



## A pointwise formulation for geometric repair

Let sigma denote the round metric on the unit sphere, set rho=r/sin(v), and use spherical gradient and Hessian. Put

\[
 p=\nabla_\sigma v,\qquad
 W=\sqrt{1+\cot^2(v)|p|^2}.
\]

The radial graph has

\[
 I=\rho^2[\sigma+\cot^2(v)\,dv\otimes dv],
\]
\[
 II=\frac{\rho}{W}
      [\sigma-dv\otimes dv+\cot(v)\operatorname{Hess}_\sigma v].
\]

Here II uses the positive-sphere convention above. The support condition is exactly

\[
 F\cdot N>r \quad\Longleftrightarrow\quad |p|<1.
\]

The bound on both absolute principal curvatures is exactly the pair of matrix inequalities

\[
 -Q\preceq
 \sigma-p\otimes p+\cot(v)\operatorname{Hess}_\sigma v
 \preceq Q,
\]
\[
 Q=\frac{W}{\sin v}
        [\sigma+\cot^2(v)p\otimes p].
\]

These identities follow by writing log(rho)=log(r)-log(sin(v)) in the standard radial-graph first and second fundamental forms. They permit an independent local test of the physical curvature bound.

For a fixed v and p, the two matrix inequalities are affine constraints on the Hessian. This observation suggests successive convex geometric subproblems with a check against the actual updated v and p after every step. A frozen-coefficient subproblem alone does not certify the updated surface.

In spherical latitude coordinates, a scalar function v(phi,theta) has orthonormal Hessian components

\[
 H_{11}=v_{\phi\phi},\quad
 H_{12}=\frac{v_{\phi\theta}+\tan\phi\,v_\theta}{\cos\phi},
 \quad
 H_{22}=\frac{v_{\theta\theta}}{\cos^2\phi}-\tan\phi\,v_\phi.
\]

The hard data determine the change from x to phi. Hence the analytic jets above also provide these components without altering the material or spatial input.

The low-height hard data have since been excluded from the full fixed-metric and normalized-reach target by a cross-time chord comparison. Their saved geometry remains useful for derivative verification. The high-height input of R1879 requires its own physical reference and all free-annulus constraints. In particular R1825 prevents treating the strong support condition above as a universally available repair constraint. Ordinary positive support and the full ordered normal-chord conditions remain separate admissible goals. This record supplies a complete same-source derivative audit and a curvature formulation. The closed large-amplitude common-metric construction remains open.
