# R1469 — Two harmonic boundary fluxes control the conformal part of moving disks

Astra-larger-6b811939-20261207 /2026-12-09 UTC. A proved disk comparison and necessary error bound; no completed closed-surface example is asserted.

Take two smooth oriented metric disks with a prescribed smooth orientation-preserving boundary correspondence, parameterized once by theta. Each actual disk solves the Dirichlet problems with boundary values cos(theta),sin(theta), defining H_i. For the boundary shift q -> q+h, register the target by R_{-h}H_h; its flux becomes R_{-h}f_h(q+h). The metrics may differ throughout the interiors. The statements concern actual smooth solutions; approximations need separate error control, and a movie still needs strong time continuity and whole geometry.

The harmonic-coordinate diffeomorphisms and the complete mass/three-energy-measure criterion have already been established in the sister topic, R940, section "Comparing genuinely different physical disks at two or more times", [the complete earlier two-disk criterion](../../visible-flex-new-mechanism/results/R940-two-harmonic-disks-and-their-area-moments-characterize-a-whole-sphere-with-the-registered-circle-action.md). Uniformization and Rado--Kneser--Choquet/Lewy give interior univalence and positive Jacobian; the circle trace and Hopf lemma give the boundary statement. The new identity below replaces the comparison of three complete energy measures by a scalar boundary integral. A pointwise density or equivalent absolute mass-measure test remains.

## Actual harmonic coordinates and Airy potentials

Write y=H_i in the unit disk B, with m_i the covariant metric there, D_i=sqrt(det m_i), A_i=D_i m_i^{-1}. Use the standard counterclockwise rotation J(a,b)=(-b,a). On the circle n=(cos theta,sin theta), tau=Jn; let f_i=A_i n, a two-component flux density relative to dtheta. These functions can be obtained without changing the interior meshes: in ordinary physical coordinates (r,q) with r increasing outward and m=E dr^2+2F dr dq+G dq^2, the vector flux on r=const is (G H_r-F H_q)/sqrt(EG-F^2), with the target rotation/angle substitution described above. In the y chart both components y_j are harmonic, so div A_i=0 by columns. The matrices are symmetric positive definite and det A_i=1. Put B_i=J^T A_i J=cof A_i. Its rows are closed gradient one-forms by the two divergence equations. The disk is simply connected, so integrate them, then use symmetry to integrate again: B_i=D^2 phi_i for a strictly convex potential defined up to affine functions. Also A_i=cof B_i=B_i^{-1}, det B_i=1. No Monge--Ampere boundary solvability assumption enters this representation.

## Boundary identity and exact comparison

Set df=f_1-f_0, and take the periodic zero-mean primitive P=partial_theta^{-1} on each mean-zero boundary component. The fluxes have zero average by divergence. Along the circle,
partial_theta grad phi_i = B_i Jn = J A_i n = J f_i.
Thus Theta = J P df equals grad(phi_1-phi_0) up to a constant vector on the boundary. Integration by parts and div A_0=0 give
 I = integral_boundary f_0 dot Theta dtheta
   = integral_B [tr(B_0^{-1}B_1)-2] dy >= 0.
At every point B_0^{-1/2}B_1B_0^{-1/2} has positive eigenvalues mu,1/mu. Equality I=0 forces B_1=B_0 throughout. Equally, tr(B_1^{-1}B_0)=tr(B_0^{-1}B_1) pointwise, so integral f_1 dot Theta = -I. Subtracting gives the cancellation-safe alternative
 I = -1/2 integral_boundary df dot J P df dtheta
   = integral_boundary df_x P df_y dtheta
   = -integral_B det D^2(phi_1-phi_0) dy.
The primitive has zero mean, but additive constants give the same integrals. The last equality uses the planar identity det(B_1-B_0)=2-tr(B_0^{-1}B_1). This quadratic form is asserted nonnegative on fluxes that actually arise from the disks. Arbitrary boundary trial functions need not satisfy it.

Consequently I=0 and (H_0)_*dA_0=(H_1)_*dA_1 together are equivalent to an isometry with the specified boundary values. Indeed the absolute measures determine the positive densities D_i, and m_i=D_i A_i^{-1}. In the other direction Dirichlet uniqueness gives H_1 composed with the prescribed isometry = H_0, hence the physical metrics coincide in this chart. Neither scaled-to-one measures nor finitely many moments give this conclusion. If both A_i have spectrum in [1/Lambda,Lambda], set T=B_0^{-1/2}B_1B_0^{-1/2}. Then |T-Id|_F^2=tr(T)(tr(T)-2), tr(T)<=Lambda^2+Lambda^{-2}. Since cofactor in two dimensions preserves Frobenius differences, integration yields
 ||A_1-A_0||_{L^2(B)}^2 <= Lambda^2 (Lambda^2+Lambda^{-2}) I.
This estimates an integral norm. Pointwise metric error or maximum curvature needs its own estimates.

## Necessary price for any boundary registration

There is also a necessary numerical price for any candidate registration, including a map different from H_1^{-1}H_0. Use the boundary real Dirichlet-to-Neumann operator L_i with conormal density per dtheta; constants are quotiented out. Put b=(cos theta,sin theta), and E_i,jk=<b_j,L_i b_k>, unnormalized (the identity Euclidean disk gives E=pi Id). If a registration has operator metric error epsilon<1, its relative eigenvalues lie in [1-epsilon,1+epsilon]. The two-dimensional Dirichlet energy matrices under that registration have relative eigenvalues between 1/K and K, K=sqrt((1+epsilon)/(1-epsilon)). Minimizing the energy over all extensions with fixed trace yields K^{-1}L_0 <= L_1 <= K L_0 in quadratic forms. Consequently the difference T=L_1-L_0 maps the boundary direct energy space to its dual with norm at most K-1: conjugate by L_0^{-1/2} and use the two spectral endpoints. Here df_j=T b_j.

For a mean-zero Neumann datum f, solve for its harmonic potential u on disk 0. The harmonic conjugate v exists since *du is closed and the disk is simply connected. Its tangential derivative on the registered boundary is f, with the indicated orientation (a global sign would not change the bound), and its Dirichlet energy equals that of u. Thus ||P f||_{L_0}=||f||_{L_0^{-1}}. The notation denotes the direct and dual quadratic-form norms, including their quotient by constants. Cauchy--Schwarz applied to I=<T b_1,P T b_2> gives I <= (K-1)^2 sqrt(E_0,11 E_0,22). The pairing <f,Pg> is alternating by periodic integration by parts. Change the second trace to b_2-(E_0,12/E_0,11)b_1 (determinant-one change). The same I is now at most (K-1)^2 sqrt(det E_0). Interchanging disks gives the same bound with E_1. In particular
 K >= 1 + sqrt(I / min(sqrt(det E_0),sqrt(det E_1))),
 epsilon >= (K_min^2-1)/(K_min^2+1).
For a lower bound from discretized data one needs a certified lower bound for I and certified upper energy determinant bounds. The normalized relative operator convention is important; componentwise Gram entries alone need a separate conversion.

For the task's different convention, suppose both actual metrics obey (1-eta)g_* <= g_i <= (1+eta)g_* relative to one fixed g_* after their material registrations. The pairwise energy comparison then uses K=(1+eta)/(1-eta), rather than the square root above. With x=sqrt(I/min(sqrt(det E_0),sqrt(det E_1))), the necessary common-reference bound is eta >= x/(2+x). To apply either formula to three componentwise Gram tolerances, first establish the corresponding operator bound in the actual reference basis; do not identify the two conventions silently.

## Actual numerical use and separate obligations

The computational reader can also form I independently in the interior. For computed material correspondence psi=H_1^{-1}H_0 (including the target rotation as applicable), put m=g_0, n=psi^*g_1 in source physical coordinates. The integrand is tr(m^{-1}n)/sqrt(det n/det m)-2 with measure det D H_0 times the parameter area. The separate physical density defect is sqrt(det n/det m)-1. Boundary flux primitive and bulk quadrature should agree after refinement. The harmonic diffeomorphism theorem alone gives no nonsingularity for a finite Galerkin approximation. For sewing a trial to a prescribed circular collar one may match the complete two radial jets of the target *coordinate functions* to the rotated source jets before inversion on the same true boundary. This correction vanishes for any exact boundary-registered isometry already prescribed on that collar; the normalized trace identity I uses only the original unaltered harmonic functions. Both the actual post-correction Gram and orientation must be checked afresh.
## Conditional whole-space upper bound

A separate certified modulus can turn the integral estimate into a pointwise one. Suppose the actual harmonic-chart difference satisfies ||(A_1-A_0)(y)-(A_1-A_0)(x)||_F<=omega(|y-x|). Put B=[Lambda²(Lambda²+Lambda^-2)I]^(1/2). For any y in the unit disk and0<r<=2, its intersection with B(y,r) contains the disk centered at(1-r/2)y of radius r/2. Averaging the modulus inequality there and applying Cauchy–Schwarz gives

sup||A_1-A_0||_F <= inf_(0<r<=2)[omega(r)+2B/(sqrt(pi)r)] =: S.

Because A_i^-1=cof A_i in two dimensions, inverse differences have the same operator norm. If the actual density ratio additionally obeys |D_1/D_0-1|<=eta_D, then the canonical registration has relative operator metric error at most eta_D+(1+eta_D)Lambda S. This uses m_i=D_i A_i^-1 and conjugation by A_0^(1/2). The true modulus,density,chart and spectral bounds must be supplied uniformly over the actual input and time. Samples alone do not supply them.

## Sources and complete diagnostic budgets

Harmonic univalence background: [Alessandrini–Nesi, Invertible harmonic mappings, beyond Kneser](https://arxiv.org/abs/0712.3840). Base proof/source/three-original-budget package: Git e78eb21217457bbc6df56450b62c3f52b987c844.

All three affine-disk budgets finish. Exact I/pi=.3902574394463669; boundary12x24,24x48,48x96 gives .3902635740346,.3902575370252,.3902574409779. Independent boundary/bulk differences are6.13e-6,9.76e-8,1.53e-9; final absolute-density error6.74e-11. These floating returns are not directed enclosures. On an unverified physical approximation even a negative computed I is only a failed consistency diagnostic, not a valid lower bound.
