# R1361. A complete reflected resonant two-sphere with a certified metric and tube

**Status: proved for the specified finite Cartesian sphere.**

The unmarked Cartesian sphere with SHA-256 **eefdf7d37de7b41acd3e3472f34b8710207d998bcba1840cff7178911aebcc11** admits a rotationally invariant material metric $g$. On the whole closed sphere the relative spectral error of the induced metric is below $10^{-6}$. Its diameter, principal curvatures, and reach satisfy
$$
 2.6286<D<2.725,\qquad |\kappa_i|<3.64,\qquad
 \operatorname{reach}(X(S^2))\ge .2735>.1D .
$$
Four antipodal waist labels give $\delta_{\rm mat}(\pi/2)>.29084$ and hence $\delta_{\rm mat}(\pi/2)/D>.1067$. Every material phase in this movie has $\delta_{\rm mat}<.322<.12251D$. Its unmarked spatial image is constant. The rotations of the material disk charts define a smooth circle action on the domain, fixing its poles. Thus $X_t(s,q)=X(s,q+t)$ is strongly continuous in $C^2$. Rotational invariance of $g$ carries the same whole-domain metric estimate to every phase; the image, diameter and reach are unchanged. The Euclidean quotient here includes all orthogonal maps, including reflections.

## The metric, Cartesian charts and common rim

The public frozen reference has SHA-256 58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686 and comes from artifact 15906213433. The R1358 radius constructor uses the public 61e input 806062c05054b26a5e8a9776a671ba8a6bbf031e22f48398291f79b513548376. The present design uses stretch 1.18, endpoint .224, 40 acceleration spans and a .8 forward-difference budget. The resulting five radial fields have archive SHA b711b6486b1dbbf50035d1b25d2dac725722f334e611cc14f926b407ea67ef2e and agree bit for bit with the five fields in the earlier carrier f2c686166ba4c3ec58beb3c3899a8f44429972bb5fd0ebdf3e3c4cca85618da1.

On the shoulder $g=ds^2+r(s)^2dq^2$. The inner $r$ is the exact double integral of the cubic acceleration spline, starting at the constant waist radius with zero slope. On the last interval use the unique quintic matching this radial two-jet and the outer spherical two-jet. Its right endpoint is the last stored meridional station. The fixed width parameter in the resolution sequence is binary64 0.5578853345232102. On the disk let $\lambda(\xi)=\ell/(1+a\xi^2)$, using the two scalar coefficients in the archive. The metric is $\lambda^2(d\xi^2+\xi^2dq^2)$. The quintic's right data are $R=\ell/(1+a)$, $r_s=-(1-a)/(1+a)$, $r_{ss}=-(4a/\ell^2)R$. These agree exactly in meridional arclength.

Each physical chart is a real trigonometric series of degree at most 128 in $q$. Each radial interval carries the quintic Hermite interpolant of its endpoint two-jets. Reflect across the waist plane for the second hemisphere. At the common rim let $C$ denote the disk coefficient and define the terminal shoulder jet by the exact rational formulas
$$
 C,\quad -C_\xi/\lambda,\quad
 (C_{\xi\xi}-(\lambda'/\lambda)C_\xi)/\lambda^2
 \qquad(\xi=1).
$$
The checker uses these values at the redundant floating-point shoulder rim record. The waist jets obey reflection parity through order two. At $\xi=0$ position is constant, the first radial jet has only frequency 1, and the second only frequencies 0 and 2. Thus the terms through degree two are Cartesian polynomials in $(\xi\cos q,\xi\sin q)$. The remaining finite sum and its Cartesian derivatives up to order two are $O(\xi^3),O(\xi^2),O(\xi)$. This proves global $C^2$ regularity of the map.

## Construction from the rotational predictor

Write the convex waist radius of curvature as $\rho(\phi)=r_0+\sum d_j\cos(2j\phi)$ in tangent angle. Its material angle is $q=\phi+\sum d_j\sin(2j\phi)/(2jr_0)$. Integration of the tangent with speed $\rho$ closes the planar waist. In the $\phi$ clock the shoulder evolves its normal and mixed curvatures $n,m$ with meridional curvature $(K+m^2)/n$. The boundary solver imposes the full waist data and matches its outer nonconstant $n,m$ modes to the actual regular spherical Darboux disk. The disk's Dirichlet heights are independent unknowns. The outer mean of $n$ is a diagnostic.

The public producer starts with a rotational surface and its degree-two Jacobi field. It increases the gap at low order, fixes the radius profile, and raises angular order. It integrates the actual Cartesian frame on both charts. A quintic correction matches the terminal radial jets across the collar. All subsequent checks include this correction. In the original continuation the largest full-physical audit errors at degrees $5,6,8,10,12$ are about $6.25\,10^{-4},4.31\,10^{-4},2.16\,10^{-5},2.71\,10^{-6},3.72\,10^{-7}$; degree 20 gives $3.45\,10^{-9}$ on the tested grids. The $10^{-11}$ full-domain target remains a separate refinement question. The source-only cold construction reproduces the same fixed metric and determines its own Cartesian archive and certificate.

## The continuous estimates

Intersect the shoulder's physical cells with the exact radial polynomial cells. If $m_0>0$ is the lower Bernstein bound of $r$ on an intersection, compare the Gram of $X_s,X_q/m_0$ with ${\rm diag}(1,r^2/m_0^2)$. Conjugating by the contraction ${\rm diag}(1,m_0/r)$ gives the residual in the orthonormal material frame. On the first disk interval exactly divide $X_q$ by $\xi$ before evaluating the two normalized derivatives. On a later disk interval $[l,h]$, $l>0$, use the polynomial vectors $(\xi/l)X_\xi/\lambda$ and $X_q/(l\lambda)$, with reference $(\xi/l)^2 I$. Division by that common scalar can only decrease the error.

At 4,096 angular nodes the kernel verifies both PSD inequalities on every radial Bernstein control, using the outward $3.0001\,10^{-13}$ entry allowance of R1360. All physical Fourier row norms are below 30 and evaluated vector components below 3.9. Multiplications and polar cancellations preceding the Fourier conversion are exact rational operations. The root enclosures and long-double FFT are those of R1360. Dot products have three terms. Bernstein products and degree elevations are positive convex combinations. Here the final degree is at most 16 and the reference controls are bounded by 4. The additional final elevation and reference conversion consume less than $2\,10^{-14}$ of the allowance. Every polarized trigonometric polynomial in this test has degree at most 256. At an absolute extremum its first derivative is zero, so the trigonometric Bernstein inequality and a nearest angular node justify the factor $1-20(256/4096)^2$.

All 1,484 shoulder intervals, covering all 1,523 metric intersections, passed. The largest shoulder control diagnostic was $3.7198994639247923\,10^{-7}$. All 280 disk intervals passed, with diagnostic $7.75696824481531\,10^{-12}$. Reflection includes both hemispheres.

The regular disk frame is $V=X_\xi,\ U=X_q/\xi$. The three second-form numerators use
$$
 X_{\xi\xi},\quad (\xi X_{\xi q}-X_q)/\xi^2,\quad
 (X_{qq}+\xi X_\xi)/\xi^2.
$$
The connection terms added to the ordinary second derivatives are tangent. The first-cell numerator cancellations are exact. The kernel encloses these vectors and the position over every radial Bernstein control and every complete angular cell. The outward normal numerator is $V\times U$ on the disk and its negative on the shoulder. Eight strict inequalities establish positive area, both curvature matrix inequalities, the ball bound, and the signed support inequalities for $Q={\rm diag}(1/16,1,1)$. All shoulder intervals passed. The 280 disk intervals used 289 successful leaves. In particular, for one global outward normal $\nu$,
$$
 (QX)\cdot\nu > .2735\,\nu^TQ\nu .
$$
For each $|h|\le .2735$ project $X+h\nu$ along the $e^{tQ}$ flow to its unit-sphere cross section. The curvature inequality gives immersion and the support inequality gives transversality. The resulting local diffeomorphism is a connected covering of $S^2$, with one sheet. On any fixed flow orbit the parameter of the offset intersection has derivative $1/(Q(X+h\nu)\cdot\nu)>0$. The whole normal tube is therefore one-to-one. The nearest-point condition gives the stated reach of the compact closed surface, as in R1315. The local certificate receipt has SHA f4b2fe510382de94d1477c5bb5b3b9a7ba9d497c96f50a023eb7463554d1859f.

## Material displacement

On the exact waist the two opposed chord lengths differ by more than $2(.29084)$. The two poles give $D>2.6286$. For the upper bound set $w=y+iz$, and compare phases $0,t$ by the axial rotation $w\mapsto e^{it}w$. Its action agrees identically on the $+1$ frequency of $w$. For each exact radial position control let $x_k,y_k,z_k$ denote the real axial, imaginary transverse and real transverse Fourier values. The transverse constant and Nyquist coefficients vanish. With $J=128$ the axial and transverse absolute differences are bounded by
$$
 A=4\sum_{k=1}^{J-1}|x_k|+2|x_J|,\qquad
 B=2\sum_{k=2}^{J-1}|y_k+z_k|+2\sum_{k=1}^{J-1}|z_k-y_k|.
$$
Exact rational evaluation over all Hermite position controls gives $A^2+B^2<.322^2$; its largest value rounds to .10320263069264406. Convexity applies this bound to the full radial intervals uniformly in both phase and material angle. The marked-image condition and required macroscopic amplitude remain open for a new physical family.

## Reproduction

The complete source-only construction and certificate are in [the public workflow](../../../.github/workflows/visible-larger-199e704e-closed-resonance.yml). It constructs the fixed radial input, runs `199e704e_normal_closed_gc.py` at orders 6, 8, 10 and 12, and builds the finite Cartesian sphere with `199e704e_normal_closed_world.py`. The two `199e704e_normal_closed_sphere_*` kernels check every shoulder and disk interval; `199e704e_normal_closed_displacement.py` evaluates the exact rational displacement bounds. The common regular polar producer is `199e704e_spherical_dirichlet.py`. Their command-line arguments and fixed package versions are recorded in that workflow.

The original local result above is identified by eefdf7d37de7b41acd3e3472f34b8710207d998bcba1840cff7178911aebcc11 and its actual local receipt. A cold public construction has its own computed archive SHA; its kernels must check that same archive. It does not inherit the original receipt merely from having the same metric or nearby coefficients. Derived fields and receipts are retained as Actions artifacts.
