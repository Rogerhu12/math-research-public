# Nearby exact free-boundary Smyth caps at one rotational metric

Keep the R350 early-cut experiment's positive-curvature Smyth disk with \(\eta=-1.86,\xi=.0645,R=1.994,h=1.86\). On each proper subdisk these are the same analytic metric and anchored immersion already defined by its radial Gauss and orthonormal frame equations. The aim is to vary its physical joining curve and two-jet while preserving this disk metric.

## The reference radial graph

Take \(C=(0,0,.65)\). The whole-disk bounds in `2026-11-29-3f95-strong-smyth-early-r350.md` give \(z>.71\). They also give \(W(X)\cdot N>.66\) and \(|\lambda_W(z)-(z-.79)|<.08\). Therefore \(h_0=(X-C)\cdot N>.44\). Both principal curvatures lie below \(-.65\) in the outward unit normal orientation. Indeed the excess over \(-|\eta|/R\) is bounded by \(2(.07)(1+1.88^2/4)^2e^{.014}/R\), and \(1.84-2(.07)(1+1.88^2/4)^2e^{.014}>.65(2.02)\). In particular the reference disk has positive Gaussian curvature.

The central perspective projection \(P=(X_x,X_y)/(X_z-.65)\) has positive Jacobian in its oriented Cartesian material disk, since \(h_0>0\). It is globally one-to-one. To see this directly, along every noncentral material circle let \(\phi=\arg(X_x+iX_y)\). The waist comparison sphere has horizontal distance \(r_0=Rt/(1+\eta^2t^2/4)\) and angular unit tangent \(e_\phi\). The disk-wide bounds \(|X-X_0|<.047Rt^3,\ |U-e_\phi|<.136t^2\) imply
\[
 \det(X_{xy},U_{xy}) \ge r_0(1-.136t^2)-.047Rt^3 >0 .
\]
Thus \(\phi\) increases around each circle, with degree one by continuity from the center. At fixed \(\phi\), the projected radius has positive radial derivative since the full projection Jacobian and \(\phi_u\) are positive. Its range starts at zero. Distinct parameter points have distinct projections. The reference disk is a regular embedded positive-curvature disk, and sufficiently small \(C^2\) perturbations remain embedded.

## The scalar boundary-value problem

For any immersion \(X\) of this fixed metric \(g\) with positive radial support, put
\[
 \rho=|X-C|^2/2,\qquad h=\sqrt{2\rho-|\nabla\rho|_g^2}.
\]
Use \(II_{ij}=N\cdot D_iD_j X\). Differentiation gives \(\nabla_i\nabla_j\rho=g_{ij}+h II_{ij}\). The Gauss equation becomes one scalar Dirichlet problem on the disk,
\[
 \det\nolimits_g(\nabla^2\rho-g)
 = K(2\rho-|\nabla\rho|_g^2),\qquad
 \rho|_{\partial D}=\rho_0|_{\partial D}+\beta .
 \tag{1}
\]
Its reference tensor \(h_0II_0\) is uniformly negative definite. Fix \(m\ge4\) and \(0<\alpha<1\), and regard (1), together with its trace, as a smooth map on an open neighborhood in \(C^{m,\alpha}(\overline D)\), with image in \(C^{m-2,\alpha}(\overline D)\times C^{m,\alpha}(\partial D)\). The linearized interior operator is uniformly elliptic after multiplication by \(-1\).

The strictly positive function \(v=X_z-.65\) belongs to the kernel of this linearized *interior* operator. Translate the entire original immersion by \(\epsilon e_z\) and differentiate its exact squared-distance solution. For homogeneous boundary conditions, conjugation by \(v\) gives an elliptic equation with zero zeroth-order coefficient, since \(L(v)=0\). The Dirichlet maximum principle gives uniqueness, and the standard linear Dirichlet Schauder theorem gives existence and the bounded inverse (with a smooth boundary lifting for inhomogeneous trace). The implicit function theorem consequently supplies a solution of (1) for every sufficiently small \(C^{m,\alpha}\) boundary function \(\beta\), with \(h>0\), uniformly negative \(\nabla^2\rho-g\), and smooth dependence on \(\beta\). The size of this existence neighborhood has not been estimated here.

These solutions reconstruct genuine isometric immersions. Define \(II=(\nabla^2\rho-g)/h\). Equation (1) gives the Gauss equality and differentiation gives \(h_i=-II_{ij}\rho^j\). With the convention \(R(e_1,e_2)e_k=K(\delta_{2k}e_1-\delta_{1k}e_2)\), the commutator on the covector \(d\rho\) is \(-d\rho(R(e_1,e_2)e_k)\). Its two entries are \((K\rho_2,-K\rho_1)\). In a local orthonormal frame diagonalizing \(II=\operatorname{diag}(a,b)\), the corresponding entries of \(h_1II_{2k}-h_2II_{1k}\) are \((ab\rho_2,-ab\rho_1)\). Subtracting leaves \(h(\nabla_1II_{2k}-\nabla_2II_{1k})=0\), hence Codazzi. On the simply connected disk Gauss–Codazzi integrates a frame and immersion \(X\), unique up to a Euclidean rigid motion. For \(Z=X_*(\nabla\rho)+hN\), the Gauss and Weingarten equations give \(dZ=dX\), while \(|Z|^2=2\rho\). A translation fixes \(X-Z=C\). Fix the remaining rotation by an anchored central frame.

A \(D_3\)-invariant choice of \(\beta\) preserves the disk's reflection and threefold action by local uniqueness and by anchoring the frame equivariantly. This gives a smooth infinite-dimensional family of nearby joining mouths at one exact rotational metric. Generic boundary variations are genuine changes of shape: labeled rigid motions contribute only a constant and a linear combination of the three components of \(X_0|_{\partial D}\) to the squared-distance trace. For image congruence one can also allow the intrinsic isometries of the metric. Its strictly decreasing radial \(K(t)=\eta^2/R^2-4\xi^2t^2e^{-4\lambda}/R^2\) forces all such maps to preserve \(t\), hence to act on \(u\) by one constant rotation or reflection. Strict decrease follows from \((t\lambda')'<0\) by positive \(K\). The finite-dimensional congruence orbit cannot contain an open neighborhood of the \(D_3\)-symmetric boundary data.

## A nonzero common-input test

For \(\beta=.004\cos3u\) solve (1) for \(w=\rho-\rho_0\) in a disk-regular Fourier–Chebyshev basis. The exact physical boundary value stays fixed under refinement. Compute the new second form and integrate its radial Gauss–Weingarten system in ordinary three-space. The angular derivative for metric observations is computed independently by differentiating the Fourier representation of the physical **position**. Using the transported angular frame in its place would hide errors in the scalar PDE.

Initial independent sampling on 17 material radii and 89 half-sector angles, with the pole checked by regularity, gave the following spatial Gram peaks:

| Free harmonics / radial polynomials | Scalar equation max | True spatial Gram max |
|---|---:|---:|
| 3 / 4 | 2.60989e-4 | 8.26879e-6 |
| 5 / 6 | 1.81873e-5 | 2.46648e-7 |
| 7 / 8 | 1.36794e-6 | 5.77007e-9 |
| 9 / 10 | 1.36621e-7 | 2.03127e-10 |
| 11 / 12 | 1.88737e-8 | 3.40018e-11 |

At the last level, recomputing the original unvaried cap using the same radial integrator gave 3.41634e-11. The new physical rim moves by .00447785, its outward first radial jet by .01286760, and its second radial jet by .04448235. The new pole height is 1.86198067. These are measured values. The qualitative existence argument does not give an explicit radius reaching amplitude .004, and the computed fixed-data sequence does not establish a continuous error bound on the finite disk. No joining annulus or full closed strong family follows from this disk result alone.

The standalone default command `node scripts/3f95_strong_smyth_darboux_cap.cjs` repeats the five scalar fits and reconstructs each cap separately. Its denser common 65-by-193 half-sector observer, including the regular pole, gives spatial peaks (8.3107062\cdot10^{-6},2.4632342\cdot10^{-7},5.5913540\cdot10^{-9},1.3941319\cdot10^{-10},2.2156504\cdot10^{-11}). Each free spatial trigonometric field repeats by its exact defining threefold symmetry. On this common grid the last observed maximum physical absolute curvature, computed using independent first and second angular derivatives of position and of the outward radial velocity, is 1.19876226. The minimum observed (W)-support is 1.03029666, maximum norm is 1.86198067, and mixed distance bound is 3.50985678. No interval claim on this varied finite disk is inferred from these observations.

To produce a temporary oriented physical PVA for a downstream shared-bridge solve, use `node scripts/3f95_strong_smyth_darboux_cap.cjs --amplitude .004 --frequency 1 --modes 9 --bands 10 --port WORK/smyth-beta-port.json`. The short scalar output includes both the coefficient and exported port hashes. No generated coefficient array or port table is committed. The scalar radius Dirichlet problem is a local application of the elliptic isometric-embedding method. Related positive-disk free-boundary results concern a different spherical boundary condition. [A free boundary isometric embedding problem in the unit ball, Calc. Var. (2021)](https://doi.org/10.1007/s00526-021-02173-5).
