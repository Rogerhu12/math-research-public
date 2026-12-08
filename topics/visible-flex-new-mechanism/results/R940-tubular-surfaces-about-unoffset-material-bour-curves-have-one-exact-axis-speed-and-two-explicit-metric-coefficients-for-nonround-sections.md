# Complete tubular tori whose unoffset Bour axes have one material speed

Write \(C_v(u)=F_v(g(u),u)\) for the actual material curve in the Bour band. The older positive-width construction used \(C_v+RN_v\) as its spine. Here the spine is \(C_v\). All parts of the new tube are free physical material. The exact metric of the underlying screw band gives, at each fixed material longitude,
\[
 L(u)^2=|\partial_u C_v|^2=m(u)^2+f(u)^2g'(u)^2 .
\]
This number is independent of \(v\). Hence one material longitudinal arclength serves the whole family. A circular tube of one radius \(R\) has total area \(2\pi R\int L\,du\). Its solid has volume \(\pi R^2\int L\,du\). Its surface diameter is \(\operatorname{diam}C_v+2R\). This follows either from the support function or by the two balls centered at a diametrical pair of spine points. If a spine has reach \(S>R\), its circular tube surface has reach at least \(\min(R,S-R)\), by the normal tubular coordinates on the spine. The co-norm of \(dw+\omega\,du\) is \(1/R\), and this closed form integrates to \(2\pi\) on a primitive meridian. The marked meridian infimum is exactly \(2\pi R\), attained by the fibers. These equalities give intrinsic checks, while noncongruent round tubes still have different full metrics.

## A nonround parametrization and two actual metric coefficients

Put \(T=C_u/L\). Choose an oriented orthonormal periodic normal frame \(N,B\), and set \(\omega=B\cdot N_u\). For \(n=N\cos\theta+B\sin\theta\), \(e=n_\theta\), and \(k=T_u\cdot n\), a strictly convex planar cross section with support function \(h(u,\theta)\) gives
\[
 Y=C+hn+h_\theta e,\qquad H=h+h_{\theta\theta}>0,\qquad Q=L-hk-h_\theta k_\theta .
\]
Use sections with mean support \(R\), and choose the zero-mean periodic primitive \(W_\theta=h-R\). The common arclength angle and the shear coefficient are
\[
 Rx=R\theta+W+h_\theta,\qquad S=\omega h-W_u .
\]
The angle map has strictly positive derivative \(x_\theta=H/R\). At fixed \(\theta\), direct differentiation gives \(Y_\theta=He\) and
\(Y_u=QT-S_\theta n+(h_{u\theta}+\omega h)e\). Passing to fixed \(x\) yields the true Cartesian metric
\[
 (Q^2+S_\theta^2)\,du^2+(R\,dx+S\,du)^2.
\]
Thus each material speed in \(x\) is exactly \(R\), with both remaining metric coefficients determined by the actual shape. A full material registration of the moving tori may use both material variables.

If \(h(\theta+\pi)=h(\theta)\) and \(Q>0\), then \(\int HQ\,d\theta=2\pi RL\), since \(H\) is even under the half turn and \(hk+h_\theta k_\theta\) changes sign. The exact total area excess over the circular surface is
\[
 \Delta=\iint H\,\frac{S_\theta^2}{\sqrt{Q^2+S_\theta^2}+Q}\,d\theta\,du .
\]
For \(h=R+aF(u)\cos2\theta\), a fixed nonconstant smooth \(F\) gives
\(-S_\theta=a[F'(u)\cos2\theta+2\omega F(u)\sin2\theta]\). At \(a=0\) the coefficient of \(a^2\) in \(\Delta\) is the integral of \(R[F'\cos2\theta+2\omega F\sin2\theta]^2/(2Q_0)\). It is strictly positive. For a compact smooth family of embedded reference tubes with \(Q_0>0\) uniformly, the coefficient has a uniform positive lower bound. Apply the implicit function theorem to \(a\sqrt{\Delta/a^2}\) at zero, using its positive smooth extension. Every sufficiently small common positive excess has a unique small positive smooth amplitude \(a(v)\). This produces genuinely nonround closed tubes with the same complete area and every coordinate meridian length. If the reference family has strict geometric and movement margins, those margins persist under sufficiently small deformations in this parametrization. A finite measured margin still requires a continuous certificate before that last conclusion can be used for a concrete family.

## Measurements on the new complete tubes

The direct generator and independent Cartesian checks are stored at d3aedb947945d615947ff30836ac67dd31cee05f, blob e9480dbeab83723985569c919f70a645b925f912. The initial invocation 48026279734 stopped in the source-manifest step before the program ran. The corrected manifest registered the same program at [run 48026464543](https://github.com/Rogerhu12/math-research-public/actions/runs/48026464543), job 147340256997. Its complete endpoint Cartesian jets, 25-phase summaries and actual movement witnesses are in artifact 16153215582, 28752288 bytes, SHA256 `509a5c54ba7ed7aa071d25ffb21a471151f843ad5e8329cb6980b6d6b4763f93`.

The original and revised Bour cuts gave centerline tube-thickness estimates of 0.0686152 and 0.0737831 times their own initial diameters. Two new cuts gave 0.09523994 and 0.09254509. The independent maximum material speed error was below \(1.55\times10^{-13}\) for all four cuts. For the cut with the best thickness fraction, the full circular surface gave marked motion \(0.442512D_0\), half the diameter change 0.209129, area range below \(9.1\times10^{-14}\), and the worst pairwise log Gram eigenvalue magnitude 1.260536. Its actual focal price was 1.049830 and its worst rolling test −0.032259. Both effects violate the required thickness at sampled stations. Equal-perimeter ellipses with log aspect parameters +0.035, −0.035 and +0.08 gave focal prices 1.19264, 1.18736 and 1.48756. The unoffset physical inputs in this first experiment therefore remain below the thickness threshold even though the measured marked and unmarked movements exceed their thresholds.


## Active centerline clearance

A change of the shared Bour parameters, both pitches and the physical tube radius traded excess endpoint motion for focal and two-foot clearance. All 31 accepted steps retained the two signed weighted movement witnesses. The independent 640-longitude, 41-pitch check measured initial diameter 2.62098979928, fixed radius 0.31857779650 and the minimum of the radius and the residual centerline reach divided by the initial diameter 0.10884474276. The inherited two-sign witness gave 0.3434760 times this diameter. These are finite checks on this new shape.

The 25 complete round tube surfaces gave a new marked lower estimate 0.35307724 times the initial diameter, half the diameter change 0.15905666, maximum absolute principal curvature times the target tube radius 0.91800727, and a worst signed ball residual of −5.6e−16. Their maximum pairwise log metric distortion was 1.34361694. The actual ellipse with log aspect −0.035 also passed the sampled rolling checks, with focal price 0.95909484, marked estimate 0.35498031 times diameter and unmarked estimate 0.16719601. Its area range 0.001719643 and maximum log metric distortion 1.29981532 remain positive. Ellipses with +0.035 or +0.08 failed the focal check. All four actual shapes and their failed tests remain together in [run 48027203437](https://github.com/Rogerhu12/math-research-public/actions/runs/48027203437), job 147342748971, artifact 16153271088, 14375452 bytes, SHA256 `5639a1f385164cacb72367c5129f0cd6b207b9f944850f4cb9ba65037e453d6b`. The source is 8e088c8901e3a77b0c58492823d78b1c2ff7fafb, blob 3fd086b514ea5a61d9352438dcdb8156dc8d6bdb.


## A physical area root and two independently moving material coordinates

For the first nonround support field, thirteen true surfaces use a common area excess 0.0004377433061746. The independent integral differs by at most 1.26e−15. Each meridian perimeter is fixed by its support mean, including when the physical second and fourth angular harmonics change. Two periodic material coordinates were also varied. The physical support formula for the raw material Gram and the Gram of the actual Cartesian first jets agree within 2.5e−9 on the independent mesh. The worst pairwise log metric distortion decreased from 1.3255722945 to 0.9860590479. At the retained initial diameter 2.6147446482 the worst focal product was 0.91350473, and both sampled signed rolling checks stayed within roundoff. Half the diameter change was 0.16569627. Repricing the two orthogonal branches in these actual moving material coordinates yielded only 0.26541178 times the initial diameter, below the required 0.3. The previous round tube's marked bound cannot be assigned to these changed trajectories. The geometric image change and both conservation equations survive.

The complete support source is 6e018077bf9258e42984d3325af07c0fff8eafcc, blob e7becacd5f70994ccaf40af1ceb0ad3263df533a. [Run 48028051615](https://github.com/Rogerhu12/math-research-public/actions/runs/48028051615), job 147345628593, saved both complete endpoint fields and all thirteen area roots in artifact 16153565404, 2719102 bytes, SHA256 `caf8ca2fae404d465760e3a700784eac01a5f7b9306b7ccab824a3d1b09d8516`. A [relative equal-area registration](R940-equal-area-nonround-bour-tori-admit-a-single-material-area-form-with-all-signed-motion-witnesses-fixed-and-arbitrary-convex-section-asymmetry.md) gives an exact way to preserve finite movement witnesses. The full common metric remains open.
