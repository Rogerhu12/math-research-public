# Two prescribed angular Dirichlet modes fit on a short physical annulus with a uniform gap to every other mode

For the comparison surface \(F(r,u)=r e_r(u)+h(r)e_z,\ w=h_r>0\), the \(j\)-th height mode of its infinitesimal bending solves
\[
 (wH_r)_r-j^2w_r H/r=0.
\]
There is a regular analytic **finite central interval** of genuine material radii starting at \(r_-=2.19\), with \(r_+<3.362\), on which the angular Dirichlet eigenvalues are precisely
\[
 4,\quad9,\quad 23m^2+\tfrac14\quad(m=3,4,\ldots).
\]
Both bending modes have their full two tangential displacement components. The angular travel is \(T=\pi/\sqrt{23}\). Every other integer square has distance at least \(1/4\) from every eigenvalue except its possible equality with the two prescribed ones. The slope is strictly decreasing with strictly positive minimum and can be multiplied by any positive constant, so the two actual principal curvature magnitudes of the central surface can be bounded by any prescribed positive constant. This construction uses the physical radii available between the two **flat** sleeves in the [long-handle calculation](R940-a-long-axisymmetric-insert-can-be-certified-on-its-whole-meridian-before-filling-the-remaining-rotational-metric-annulus.md). It supplies no flat-edge accumulation, finite nonlinear bending or closed surface by itself.

## A width constraint on the earlier whole-line seed

The left-decaying radius selected in the [whole-line double-kernel construction](R940-a-positive-radial-profile-has-exact-second-and-third-angular-central-kernels-a-diophantine-travel-angle-and-a-gap-at-every-other-frequency.md) is \(r(X)=e^{aX-X^2/2}I_\nu(X)\) before the forbidden-zone perturbation, where the integral \(I_\nu\) is strictly increasing. Between \(X=\pm\sqrt A\) its ratio exceeds \(\exp(2a\sqrt A)\ge\exp(6\sqrt6/5)>18.9\). Multiplication by a common scale preserves this ratio. These two turning circles therefore cannot fit in the monotone radius interval of either long-handle pair. The selected radius is part of this obstruction.

## A short inverse-spectral interval

Use \(y\in[0,T]\), increasing from the outer edge toward the inner edge. Start from \(-v''+\tfrac14v=\lambda v\) with zero Dirichlet data. Write \(\lambda_1=4,\lambda_2=9,\lambda_3=23.25,\lambda_4=92.25\), \(k_i=\sqrt{\lambda_i-1/4}\), \(f_i(y)=\sqrt{2/T}\sin(k_i y)\), and put
\[
 J=\operatorname{diag}(1,1,-1,-1),\quad
 D(y)=J+\int_0^y f f^T,\quad
 {\cal K}(y,z)=-f(y)^T D(y)^{-1} f(z).
\]
This uses the classical finite-rank Gel'fand–Levitan transformation, detailed here for these four columns. The underlying inverse spectral method and the Dirichlet setting are reviewed by R. Hryniv and Ya. Mykytyuk in [Inverse spectral problems for Sturm–Liouville operators with singular potentials IV](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/CC035FD877F8118D7A0C41B23749AB6B/S0013091504000859a.pdf).

The integral operator on \(L^2[0,y]\) with kernel \(f(s)^TJ f(t)\), plus the identity, is positive definite. To see this, extend its argument by zero to \([0,T]\) and subtract its orthogonal projection onto the last two columns, which are orthonormal. For \(y<T\), a function supported on \([0,y]\) in their span must be zero by analyticity. For \(y=T\), the first two added columns detect every nonzero vector in the deleted span: their two-by-two overlap is a Cauchy matrix in the distinct values \(k_i^2\), up to nonzero row and column scalings by the elementary sine integral. Finite rank now gives invertibility of \(D\) at every \(y\). In particular the following potential is real analytic through both endpoints:
\[
 V=\tfrac14+2\frac{d}{dy}{\cal K}(y,y)
   =\tfrac14-4 f'^TD^{-1}f+2(f^TD^{-1}f)^2.
\]
For the original normalized solution \(p_\lambda(0)=0,\ p_\lambda'(0)=1\), the new solution with the same initial data is
\[
 S_\lambda(y)=p_\lambda(y)-f(y)^T D(y)^{-1}\int_0^y f(z)p_\lambda(z)\,dz.
\]
One may verify the transform by differentiating the Volterra equation. Its kernel satisfies \( {\cal K}(y,0)=0\) and \( {\cal K}_{yy}-{\cal K}_{zz}=(V(y)-1/4){\cal K}\). The latter follows from \(D'=ff^T\), \(f''=-\operatorname{diag}(k_i^2)f\), and the integrated Wronskian commutator for \(D\). Two integrations by parts give \(-S_\lambda''+VS_\lambda=\lambda S_\lambda\).

At \(T\), the deleted-deleted block of \(D\) vanishes, the overlap block is invertible, and the last two entries of \(f(T)\) vanish. The first two entries of \(D(T)^{-1}f(T)\) therefore vanish. For either added energy, the integral column is the corresponding column of \(D-J\) divided by the sine normalization, so \(S_4(T)=S_9(T)=0\). For arbitrary energy the two remaining sine overlaps are proportional to \(p_\lambda(T)/(\lambda-\lambda_i)\), \(i=3,4\). At infinity their correction factor approaches zero, giving the exact entire characteristic function (at the displayed poles take limits)
\[
 S_\lambda(T)=p_\lambda(T)\frac{(\lambda-4)(\lambda-9)}
                                  {(\lambda-23.25)(\lambda-92.25)} .
\]
This proves the spectrum and all asserted gaps. The two new energies can also be varied independently while they stay distinct and below the first deleted energy. Changing the two positive normings of the added columns preserves the entire spectrum and changes the shape of the actual potential.

## Returning from spectral data to an actual metric

Let \(u_i\) solve \(-u_i''+Vu_i=i\,u_i\), \(i=0,1\), with actual right-end data
\[
 u_0(0)=u_1(0)=\eta,\qquad u_0'(0)=1,\qquad u_1'(0)=1-c\eta,\qquad c>0.
\]
For all sufficiently small positive \(\eta\) both functions are positive on the entire interval. Indeed the Dirichlet solutions at energies zero and one are strictly positive on \((0,T]\) because the first eigenvalue is four (a first zero earlier would violate domain monotonicity). Their slopes are positive near zero, which gives the same positivity on the closed interval after perturbation. Put \(s=T-y\) and \(W=u_0'u_1-u_0u_1'\) with the derivatives here in \(y\). Then \(W(0)=c\eta^2>0\) and \(W'=u_0u_1>0\). Choose \(a>0\) such that \(r(0)=2.19\) in the \(s\) coordinate and define
\[
 r=a u_1/u_0,\qquad r_s=aW/u_0^2,\qquad
 w=M u_0^2 r_s,\qquad w_r=-M r u_0^2/r_s,\qquad M>0.
\]
Both \(r_s\) and \(w\) are strictly positive on the closed central interval. Every \(v=S_{j^2}\) gives \(H=v/u_0\) satisfying the actual radial height equation by the quotient Wronskian. The travel length \(\int\sqrt{-w_r/(r w)}\,dr=T\) is an exact identity for this same radius. Integrating \(h_r=w\) gives a surface of revolution. Its principal curvatures have magnitudes \(|w_r|/(1+w^2)^{3/2}\) and \(w/(r\sqrt{1+w^2})\). On this fixed compact interval the factors multiplying \(M\) are bounded. Thus the choice of \(M\) can control the true curvature without moving the angular spectrum or radii.

At positive \(\eta\) the ratio of outer to inner physical radius is \(u_0(T)/u_1(T)\). Its limit as \(\eta\downarrow0\) is
\[
 \frac{S_0(T)}{S_1(T)}
 =\frac43\frac98\prod_{m\ge3}\frac{23m^2+1/4}{23m^2-3/4}<1.527 .
\]
The product follows directly from the sine product and the rational factor above. For its upper bound use \(\sum_{m\ge3}m^{-2}\le\int_{5/2}^\infty x^{-2}dx=.4\) by convexity, and \(23m^2-3/4>22.9m^2\). In particular positive sufficiently small regularizations really have ratio below 1.535. The stricter limit is not taken as a regular physical endpoint.

| Physical radial budget | Bound |
|---|---:|
| True inner flat-sleeve radius, including the full quarter shoulder and lip | \(a_{\rm hard}<2.175\) |
| Central inner radius | \(2.19\) |
| Central outer radius | \(<2.19\cdot1.535<3.362\) |
| Smaller static hard opening | \(3.4\) |
| Radial room left before and after the central part | \(>.015,\ >.038\) |

Indeed the unit quarter turn has meridian length \(\pi/[2(1-.024)]\), and curvature at most one. Each radial drop is bounded by the unit quarter-circle drop plus the excess length over \(\pi/2\) (split \(ds=d\gamma+(ds-d\gamma)\)). The smaller hard pair has inner radius \(.045+2(1.025)c_{\rm quarter}<2.175\). These are radial room bounds. They do not certify the length, normal reach, or opening rotation of a connector installed in those two intervals.

## Boundary conditions that remain

The genuine displacement of frequency \(n=2,3\) has cylindrical components \(U\cos(nu),-(U/n)\sin(nu),H\cos(nu)\), with \(U'=-wH'\) and \((n-1/n)U=w(rH'/n-nH)\). Central Dirichlet height vanishes at a boundary, and its radial derivative generally does not; the associated tangential trace matters there. The two exterior natural lines must be met at the actual boundaries of a complete smooth accumulating flat-edge construction. Small perturbations of those two scalar matching equations could be compensated using the two independently adjustable eigenenergies if the perturbed full returns are defined and sufficiently close in \(C^1\). Neither the required return-line estimates nor nonlinear solvability with a finite tilt or preserved reach follow from this central spectrum. The [physical source](../scripts/r940_recover_a_short_true_radial_profile_with_two_angular_modes_and_measure_their_complete_quadratic_tilt_source.py) computes the two signed first-frequency quadratic forcings and stores the actual traces, quadrature refinements and radial functions for four positive regularizations.
