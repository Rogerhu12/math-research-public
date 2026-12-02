# Neutral transport and a two-phase family of closed cylinders

For the actual homogeneous transport in [second_shoot.py](../resonant-torus/second_shoot.py), let meridian arclength be s and use r_s=sin(phi), z_s=cos(phi). The two equations are A_s=-((m²-1)sin(phi)A+m²cos(phi)H)/r and H_s=-tan(phi)A_s. On a monotone angle interval put T=sin(phi)A+cos(phi)H. Directly differentiating gives T_phi=cos(phi)A-sin(phi)H, hence A=sin(phi)T+cos(phi)T_phi, H=cos(phi)T-sin(phi)T_phi. Substitution of A_phi=cos(phi)(T+T_phiphi) yields
\[
 Q T_{\phi\phi}-\sin\phi\cos\phi\,T_\phi+(m^2+Q-\sin^2\phi)T=0,\qquad Q=r\phi_s\cos\phi=r r_{ss}.
\]
Since r_phi/r=sin(phi)cos(phi)/Q this gives
\[
 -(T_\phi/r)_\phi+(\sin^2\phi-Q)T/(rQ)=m^2T/(rQ).
\]
The inner cuff H(0)=0 and the regular simple turn A(1/2)=0 give Dirichlet endpoint values T(0)=T(pi/2)=0. The singular center requires the regular A,H expansions in the original transport as well. This calculation gives a tunable equation for the physical meridian. It proves neither exact shooting for the decimal parameters below nor global nonlinear flexibility.

The implementation [two_primary_cuffs.py](two_primary_cuffs.py) changes the meridian, independently tunes m=3,12, then freezes a *new* full target. In the inner half v=2 pi y, phi=pi y²(3-2y) and ell=(.6+.1 hypot(phi_y,.5)) exp(sin²v(B0+B2 cos²v)); in the outer half v=2 pi(y-.5), add sin³v(d+k cos v+cos²v) to phi and omit the exponential. The parameters in source order are (-.4448499455481412,.3611263212249223,.8113252411180616,.7743037691375688). An independent 32768-step RK4 four-dimensional shooting experiment with center A=0,H=1 produced inner (A3,H3,A12,H12)=(-.415667249,2.2e-16,.227461207,-2.6e-16) and outer (60.687975855,-8.7e-15,-607715319.758,-2.2e-7). Only the normalized fourth shooting condition is near machine precision. The physical coefficients use scale .000575 for m=3 and .0005/A12(1) for m=12; the finite 256-span interpolation clamps the two-jet at each cuff exactly.

For either radius R, the actual cylinder directrix is centered and given by
\[
 C_\theta'(u)=iR\exp\!\left[iu+i\lambda_3\sin 3u+i\lambda_{12}\sin(12u+\theta)\right],\qquad \lambda_m=(m-1/m)A^{\rm physical}_m/R.
\]
Threefold equivariance gives zero integral of the tangent, hence an exactly closed constant-speed planar directrix for each phase. The cylinder has the same metric dz²+R²du² at every phase. This is a new physical boundary, independently of the earlier nonanalytic window. Its curvature is (1+3 lambda3 cos3u+12 lambda12 cos(12u+theta))/R. The outer lambdas are both positive. At theta=0 their two maxima coincide, whereas at theta=pi a maximum of cos3u forces cos(12u+pi)=-1. Compactness gives strictly different endpoint maximum curvatures. The finite shoulder uses the exact integrated directrices with compact C² cutoff functions; its endpoints share the full two-jet with their cylinders. The numerical position primitive uses a 3072-point Fourier quadrature truncated at world mode 150, while the derivative through order two is evaluated directly.

With t=3h/pi and theta=pi t, the upper shoulder is X_t(y,u)=R_{-h}Y_theta(y,u+h), and the lower shoulder is its horizontal-plane reflection. Freeze g0=I(X_0) with its full angular dependence and mixed term. The cancellation of angular means for the raw unpatched two distinct primary modes follows from Fourier orthogonality. It makes no claim about the actual cutoffs or the nonconstant components of g0.

In [run 46907945281](https://github.com/Rogerhu12/math-research-public/actions/runs/46907945281), job 143555192715 completed the independent new-family steps before its different old-control CPU dispatch. Commands are python two_primary_cuffs.py --ny 257 --nu 144 and --ny 513 --nu 191. The native controls had SHA-256 57bbf4a5ab996e8ad28a64a469e607eea117baf259dc01796db8544f66ca42ef. The finer grid gave the following relative operator norms against that single g0.

| t | 0 | 1/8 | 1/4 | 1/2 | 3/4 | 1 |
|---|---:|---:|---:|---:|---:|---:|
| whole-shoulder Gram peak | 0 | .01259019 | .02159987 | .02895491 | .02354037 | .01611001 |

The computed three-point outer endpoint radius change is .0705188022, the largest sampled 2|X| is 1.32118676, and maximum sampled principal curvature is 7.40356348. The endpoint maximum outer waist curvature goes from 3.41441383 to approximately 3.14524655. A certificate for the entire three-dimensional time-space parameter range and an exact isometry on the shoulders remain outstanding.

Separately, on the earlier fixed g2, [run 46905502472](https://github.com/Rogerhu12/math-research-public/actions/runs/46905502472), successful job 143546436311, nested the 1638 controls from [complete-fixed-restorations.md](complete-fixed-restorations.md) into [4064 physical coordinates](monotone_bridge_fine.py) by true radial knot insertion and retention of every old angular channel. Six-grid maximum went from .0039557664467 to .0029384243519 in 16 accepted steps. Terminal controls f41c390b05598f32e1d5cc6ef54fd150d2591150e38e2edc5fc345640bc5014d, archive 106833529e41a54bb07912b1490a1e0899bd94dd3fd96fc0c739bf4d512379ef. Four retained and two newly shifted peaks in order were .0029076730, .0028969698, .0028736346, .0029376334, .0029384244, .0029232507. The sampled physical curvature was 7.24624033, positive-target branch deficit .52396236, and the two protected bands retained 1.244e-9 and 2.826e-10. The new complete material metric above is a separate fixed problem.
