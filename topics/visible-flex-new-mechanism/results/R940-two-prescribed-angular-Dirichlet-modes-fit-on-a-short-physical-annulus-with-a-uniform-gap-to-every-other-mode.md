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

## The first four actual central profiles and a hard length obstruction

[Run 47595372918](https://github.com/Rogerhu12/math-research-public/actions/runs/47595372918), job 145910991368, used [the fixed configuration](../computations/finite_true_radial_annulus_with_two_exact_angular_dirichlet_modes_and_a_short_physical_radius_interval_20261206.json) and source blob e1d975c249dabb0e6c99bdd7993efdd7077b440a. Artifact 15965015643 has 8155148 bytes and SHA256 `4cfffa13e2d995a856c164c8672a88052977a488cf84f4440a93c7689f2970dc`. All four physical radial functions and their two physical modal fields are saved. Each mode was normalized to maximum displacement one on its central interval.

| Right regularization | \(r_+\) | Maximum slope | Peak sampled meridional curvature | Signed quadratic tilt coefficient | Signed center coefficient |
|---:|---:|---:|---:|---:|---:|
| .025 | 3.461769882 | .003170 | .749996 | \(3.49742\,10^7\) | 86284.8 |
| .010 | 3.390126560 | .003015 | .749996 | \(5.87881\,10^8\) | 1315830 |
| .003 | 3.356422875 | .002945 | .749997 | \(2.47973\,10^{10}\) | 53034081 |
| .001 | 3.346761397 | .002925 | .749997 | \(7.42114\,10^{11}\) | 1566677319 |

These are physical floating evaluations on this particular finite interval. The 32-angle evaluation of all three quadratic coefficients agrees with the independent two-frequency product calculation within \(1.02\,10^{-15}\) after division by \(1+\max|\text{coefficient}|\). The 8192 and 4096 panel radial integrations of the last two tilt coefficients differ relatively by about \(1.60\,10^{-6}\) and \(1.02\,10^{-4}\). The large values concentrate near the regularized outer end. At \(\eta=.003\), the outer radial height derivatives of the two modes are respectively \(-1472.86,-1486.58\); at .001 they are \(-4342.01,-4363.09\). In particular flat rigid openings do not carry these traces, and none of the numbers measures an actual finite tilt. The .025 profile exceeds the smaller outer material radius.

There is a stronger intrinsic budget for these hard positions than fitting their two radii. On any **monotone radius** completion with metric \(d\ell^2+r(\ell)^2du^2\), put \(Z=(dr/d\ell)^2\). Then
\[
 K=-r_{\ell\ell}/r,\qquad dZ/d(r^2)=-K.
\]
A true exact common metric coming from a surface with reach at least one has \(|K|\le1\). A flat circular open sleeve has \(Z=1\). Thus if \(2.095\le a\le2.175,\ r_-=2.19,\ 3.34\le r_+\le3.40,\ b=3.40\), and the central slope is bounded by .004, both remaining tails have \(Z>.59\) by integration from their own hard sleeves. Their combined length is at most \((2.19-2.095+3.40-3.34)/\sqrt{.59}\). The complete radial distance is less than \(1.42\), including the central length \((3.40-2.19)\sqrt{1+.004^2}\). The topmost point of the genuine vertical inner rim has height \(3.04+a\ge5.135\); every outer rim point has height zero. Its radial path would have to be at least 5.135. This excludes **every such exact monotone completion** on the smaller hard pair, independently of its unknown angular registration or the external natural lines. The theorem is a parameter-window exclusion; membership of a specific floating output in the window still requires outward enclosures. It does not use the unproved assertion that a single small relative metric error controls curvature.

The larger \(b=3.65\) leaves more radial room. For example if \(r_+\in[3.34,3.35]\), then \(b^2-r_+^2>2.09\), so the intrinsic bound \(|dZ/d(r^2)|\le1\) alone allows an intervening interval with \(Z\) very small before it returns to one. This is a way of paying a long intrinsic radial distance. It does not produce a surface with the two prescribed spatial rims or provide an axially symmetric donor with extrinsic curvature at most one.

## Flat endpoint modes can be matched at both ends on one complete radial metric

For any sufficiently long pair of deep flat-ended tails constructed by Hu, the short central profile above can be changed so that **both** its second and third angular bending fields extend through both genuine tails and vanish flatly at the hard openings. This is a statement about infinitesimal bendings. It does not postulate that a common-metric finite motion integrates either field.

The endpoint input used here is the fixed-frequency part of [Hu, §§5.3–5.5, Lemma 5.6](https://hexagonmath.org/pdf/2611.00534v1). To check the odd index explicitly, put \(x=\log r,\ h=r^{j^2}v,\ p_j=w r^{2j^2-1}\). The equation becomes \(-(p_j v_x)_x=\Lambda_j p_jv,\ \Lambda_j=j^2(j^2-1)\). On a sufficiently deep physical tail, \(p_3/p_2=r^{10}\) is bounded above and below, and its normalized oscillation tends to zero. The small-mass and large-resistance comparisons in (5.14)–(5.18) are unchanged for this fixed positive \(\Lambda_3=72\), with a sufficiently late first cell. Lemma 5.6 constructs the decaying line by a contraction and proves that its material derivatives of every fixed order vanish at the endpoint. The construction of these **two** individual natural lines requires no even-symmetry assumption, no high-frequency global inverse, and none of the simultaneous frequency selection in §5.8. Use one such tail at each end. At a positive cut on its interior define \(\zeta=w(h_r-j^2h/r)\). The exact equations are
\[
 h_r=j^2h/r+\zeta/w,\qquad
 \zeta_r=-j^2(j^2-1)w h/r^2-j^2\zeta/r .
\]
Every interior zero of \(\zeta\) of a nontrivial field is simple: there \(h\ne0\) and the first term on the right of the second equation is nonzero. The two zero sets can consequently be avoided by a common cut arbitrarily close to either flat endpoint.

Angular homogeneity is preserved under the *true radial dilation* \(r\mapsto l r\) and slope change \(w_{\rm new}(r)=\Sigma w_{\rm tail}(r/l)\). Thus the boundary states become \((h,\Sigma\zeta/l)\) at the new cut. For both fixed indices they converge projectively to the Dirichlet line as \(\Sigma\to\infty\). Dilation, rather than additive radial translation, is important here. The scale \(l\) is fixed by the physical location of the join for each member of the central family. The ratio of remaining tail width to the cut radius may be made arbitrarily small first, by the choice of the original cut.

Vary the two inserted energies \((e_1,e_2)\) in a compact neighborhood of \((4,9)\), maintaining the positive right regularization, and recover the actual central radius and slope as above. All central data and their first parameter derivatives are bounded on these closed intervals. For each finite \(\Sigma\), join the central and tail slopes on a short interval of physical width \(d>0\) by a smooth cutoff between positive logarithms of their continued germs, matching them on short open ends. The \((h,\zeta)\) propagation matrix there converges to the identity in \(C^1(e_1,e_2)\) as \(d\downarrow0\): in the rescaled interval the coefficient is \(d\) times the displayed matrix, involving only \(r,w,w^{-1}\). The parameter derivative has the same \(d\) bound for fixed \(\Sigma\); the arclength origin and tail cut are placed in normalized coordinates before differentiating. Only the radial derivative of the logarithmic interpolation becomes large. This derivative is absent from the state matrix. Taking successively large finite \(\Sigma\) and then small positive \(d\) makes the two effective natural lines at **both** central ends arbitrarily close to Dirichlet in \(C^1\) on the geometry parameter box. No limit geometry is needed for the two matched fields.

In the Dirichlet problem the two signed return determinants are nonvanishing smooth normalization factors times
\[
 (4-e_1)(4-e_2),\qquad(9-e_1)(9-e_2)
\]
near their simultaneous simple zero, by the exact characteristic function. The normalizations include the regular change \(h=v/u_0\) and its flux and cannot vanish. The geometric two-by-two derivative at \((4,9)\) is invertible. A sufficiently \(C^1\)-small perturbation of these two equations has an exact root in the same box, by the local inverse theorem (or a contraction using the inverse of the displayed derivative). Select this **one** geometry. At each of \(j=2,3\), the solution then meets the actual natural line from both ends. Its angular tangential amplitude \(U\) above also vanishes to every order at both flat openings, using the explicit formula for \(U\), the positivity of \(r\), and the smooth flat tails. Both sine/cosine choices are available for each index.

There is an independent uniform bending budget for this construction. After all choices of cuts, ratios, join widths and inserted energies are fixed, let \(W\) be the resulting positive slope, smoothly zero on the terminal open collars. The numbers \(\|W\|_\infty,\|W_r\|_\infty\) are finite even if large. For any \(B>0\) choose a single \(M>0\) with \(M\|W_r\|_\infty<B,\ M\|W\|_\infty/r_{\min}<B\). Replacing \(W\) by \(M W\) everywhere leaves each height equation and its two exact natural lines intact, and rescales the tangential amplitudes as dictated by \(U'=-MW H'\). It gives the stated curvature bound on the **entire** actual reference, including both transition intervals. Its height can be extended constantly inside the inner opening and outside the outer one, producing a smooth radial graph; the same Hessian bound then directly gives both ordered local or distant radius-\(1/B\) ball tests on this graph by one Cartesian Taylor integral. This operation does not preserve an independently prescribed long spatial separation or the mandatory hard length \(5.135\).

For a full initial body with these four compactly supported infinitesimal fields, close the almost planar top using the existing axisymmetric outer roll of radius \(1.035\), opening \(b=3.65\), and its bottom disk. Set the additive top height to zero at the outer opening. Place the terminal flat ends inside the top disk using the positive radial margins and take \(M\) sufficiently small. On the unperturbed roll the turn-rate and latitude curvature are strictly less than \(1/1.02\); its inward parallel profile and the two inward-shifted flat disks form a convex body whose Minkowski sum with the radius-1.02 ball recovers the original shell. The unperturbed shell has reach at least 1.02. Its radius is at most \(3.65+1.035(1+\pi e/(1-e))\), and its height range is at most \(1.035(2+\pi e/(1-e))\) by splitting the turn into its unit-radius contribution and residual length. The diagonal of this enclosing cylinder is less than 9.78. The new surfaces converge in \(C^2\) to this original body as \(M\downarrow0\). A sufficiently small positive \(M\) yields reach at least one and diameter below ten: near coincident labels use a tangent graph with Hessian norm strictly below one by the curvature margin and compactness, then Taylor's two signed inequalities; on the other compact pairs the old 1.02 bound gives a strict radius-one chord-squared margin. The top perturbation is an actual height graph and preserves embedding. The four independent fields extend by zero over the full closed surface, and none of their nonzero linear combinations is an ambient rigid motion since they vanish on a nonempty open set and have nonzero height on the band.

The four fields live on an already thick closed reference, including genuine flat ends. This proof does not establish a tame inverse on the rest of the spectrum of the *glued* operator, persistence of the finite-center mixed tilt after the tails are added, any finite isometric flex, or the large pose of the long handle. Most directly, the uniform small-slope choice leaves the complete radial paths much too short for that pose.

### Explicit mass and resistance plateaus for the two fixed frequencies

One can choose the tail functions used here without importing the higher-frequency cells of the complete Hu construction. Let \(k\ge k_0\), put \(\ell_k=c_0\,2^{-k}\), \(d_k=c_0\,2^{-12k}\), \(w_k=2^{-k^{3/2}}\), and \(z_k=w_k2^{-8k}\). Moving toward either flat endpoint in the signed log-radius coordinate, use a constant plateau of value \(w_k\) and length \(\ell_k\), a smooth monotone log-interpolation to \(z_k\) of width \(d_k\), a constant plateau \(z_k\) of length \(\ell_k\), and a log-interpolation to \(w_{k+1}\) of width \(d_k\). The interpolation cutoff is a fixed smooth function constant to infinite order at both ends. The positive tail has finite log-radius extent, and the extension by zero at the accumulating endpoint is smooth: a derivative of fixed order on either transition costs at most \(2^{C_j k}\), while the upper weight is \(2^{-k^{3/2}}\).

Here are the detailed hypotheses to apply the one-dimensional natural-line proof to this choice. Normalize \(p=w r^{2n^2-1}\) by its limiting radius factor for \(n=2\) or \(3\). This changes all comparabilities below by bounded factors. On the high plateau its mass \(\mu_k\asymp w_k\ell_k\) and resistance \(R_k^I\asymp\ell_k/w_k\); the rest of that cell has mass \(\nu_k\asymp z_k\ell_k\) and resistance \(R_k\asymp\ell_k/z_k\). In particular each log join adds at most \(Cw_kd_k\) in mass and \(C d_k/z_k\) in resistance for sufficiently large \(k\); \(w_{k+1}>z_k\) then holds. Thus \(\Lambda_n\mu_kR_k^I,\ \Lambda_n\nu_kR_k=O(2^{-2k})\), while \(\Lambda_n\mu_kR_k\asymp2^{6k}\) and \(\Lambda_n\mu_{k+1}R_k=2^{6k-O(\sqrt k)}\) up to fixed constants. These give (5.18) on every sufficiently deep tail, for both indices. The recurrence in Lemma 5.6(ii) makes the decaying nodal values at most \(2^{-3k^2+O(k^{3/2})}\). The edge interpolation in its proof is bounded by a constant times the two nodal magnitudes. At one point of an edge the first derivative is bounded by twice its supremum divided by edge length. Integrate the flux equation from that point and use \(\max p/\min p\le2^{Ck}\) on the edge to bound the whole first derivative. Further differentiation of the differential equation costs at most \(2^{C_jk}\) at fixed order, from the log join derivative bounds. All derivatives therefore vanish at the limiting endpoint. The same is true in physical radius because it approaches a finite positive number. This recovers genuine smooth natural lines for both modes on arbitrarily short physical tails. It gives no estimates uniform in the unbounded frequency \(n\).

For a numerical transfer on a constant plateau in \(x=\log r\), the state \((h,D)\), \(D=h_x-n^2h\), has constant matrix
\[
 A_n=\begin{pmatrix}n^2&1\\-n^2(n^2-1)&1-n^2\end{pmatrix},\quad
 A_n^2=A_n,\qquad e^{d A_n}=I+(e^d-1)A_n .
\]
Across a smooth transition use \((h,(w/\sqrt{w_Lw_R})D)\); its system involves the ratios \(w/\sqrt{w_Lw_R}\) and its reciprocal, with no derivative of \(w\). Solving each transition on its own rescaled interval avoids cancellation of tiny cut locations in ordinary floating radius. Propagation from two distant terminal lines separately checks the actual projective convergence. A solver using a finite truncation and floating interpolation only measures the two return determinants on that truncation; the infinite-line existence and subsequent small-\(M\) curvature bound follow from the arguments above.
## A nonzero mixed second-order relative tilt on the actual flat-ended annulus

The preceding matching can be made with a strictly nonzero *full* first-frequency tilt moment, including both accumulating tails. This gives a necessary value for the cosine tilt component if the exact metric equations admit a second-order correction with the rigid openings free. It also solves that first-frequency part of the second-order strain equations. Other frequencies and nonlinear integrability remain separate.

First keep the central inserted energies exactly 4 and 9, choose the same normalized Dirichlet heights \(v_j=S_{j^2}\) with \(v_j'(0)=1\), and temporarily fix the slope multiplier \(M>0\). Both mixed terms are taken from \(V_2+V_3\) in the cosine convention of the [first-frequency identity](R940-a-relative-tilt-between-two-flat-open-material-collars-is-an-exact-first-angular-quadratic-period-and-drives-a-rigid-inner-cap.md). With \(H_j=v_j/u_0,\ P_j=(H_j)_r,\ T_j=(j-1/j)U_j,\ Z_j=jH_j\), the actual three forcing coefficients are
\[
 \begin{aligned}
 A&=-[U_2'U_3'(1+1/6)+P_2P_3]/2,\\
 B&=-(T_2T_3+Z_2Z_3)/2,\\
 C&=(U_2'T_3+P_2 Z_3-U_3'T_2-P_3 Z_2)/2 .
 \end{aligned}
\]
Primes on \(U\) here denote physical radius derivatives. The mixed tilt coefficient is \(-\int (C-B'+2B/r+rA)\,dr/(r^2w)\). Pure squares of either mode have no first angular harmonic.

There is a sign proof independent of floating radial quadrature. Use the coordinate \(y\) from the outer end as above and set \(a_\eta=2.19\,u_0(T)/u_1(T)\), \(a_*=\lim_{\eta\downarrow0}a_\eta>0\). On the compact interval,
\[
 N_j=v_j'u_0-v_j u_0'=\eta-j^2\int_0^y v_j u_0,\quad
 P_j=-N_j/(a_\eta W),\quad w=M a_\eta W,\quad |dr|=a_\eta W\,dy/u_0^2 .
\]
For all sufficiently small \(\eta>0\), \(u_i\asymp\eta+y\), \(|v_j|\le C y\), \(W\ge c_1(\eta^2+y^3)\) and \(|N_j|\le C[\eta+(\eta+y)^3]\). The two-sided \(u_i\) bounds follow near zero from the positive initial slopes and beyond it from compactness and positivity of \(S_i\); the others follow by integration. In particular \(\eta|N_j/W|\) and \(|H_j|\) are uniformly bounded. The only term quadratic in \(P\) without factors \(w\) contributes
\[
 I=\int_0^T\frac{N_2N_3\,dy}{2r M a_\eta^2 W^2 u_0^2}.
\]
Set \(y=\eta t\). At fixed \(t\), \(u_i/\eta\to1+t,\ N_j/\eta\to1,\ W/\eta^2\to c,\ r\to a_*\). The integrand of \(\eta^3 I\) after this substitution, extended by zero beyond \(T/\eta\), is bounded in absolute value by \(C(1+t)^{-2}/M\). Hence
\[
 \lim_{\eta\downarrow0}\eta^3 I=\frac{1}{2M a_*^3 c^2}>0 .
\]
The other purely vertical terms involve at most one \(P_j\) and bounded \(H_j\). They contribute \(O(\eta^{-2}/M)\) since \(dr/w=dy/(M u_0^2)\). In the other terms \(U_j,U'_j=O(M)\) uniformly from \(U'_j=-wP_j\) and the formula for \(T_j\); their total contribution is \(O(M/\eta)\). Thus the vertical part alone has strictly positive coefficient for sufficiently small regular \(\eta\). This singular-limit argument selects **one fixed positive parameter** with a nonzero ordinary integral. It does not assert a uniform finite-perturbation range as \(\eta\) varies.

Now fix that regular central profile. Normalize each of the two matched height functions at the outer central end so its \(y\)-derivative in the transformed coordinate tends to one as the effective boundary lines tend to Dirichlet. Compact-interval ODE stability gives convergence in \(C^1\) of the two fields on the central interval, using its common \(y\) coordinate and its regular physical changes of variable. At either chosen tail cut the exterior height solution is a scalar multiple of its fixed decaying solution. The nonzero cut flux and finite central flux give that scalar as \(O(\Sigma^{-1})\), uniformly over the small spectral-control box. On an entire rescaled tail both \(H,H_r\) scale with this scalar; \(U,U_r\), being linear in \(wH,wH_r\), stay bounded relative to the corresponding fixed tail profiles. Its vertical and horizontal mixed contributions are accordingly \(O(\Sigma^{-3})\) and \(O(\Sigma^{-1})\). The constants are finite for the explicit tails just constructed: any fixed product of fields and their first derivatives decays as \(2^{-6k^2+O(k^{3/2})}\), while every fixed power of \(w^{-1}\) grows at most \(2^{O(k^{3/2})}\). In the very short joins the integrand involves only the first derivatives \(H_r,U_r\), since \(B'\) uses only these first derivatives. For fixed finite \(\Sigma\), the positive slope and its reciprocal and all propagated states there have uniform bounds independent of small join width, and the join integrals tend to zero. Equivalently one may choose the join width for each successively larger \(\Sigma\) so that the state transfer errors and the integrals are both as small as required before retuning.

Consequently the fully joined annulus has a strictly positive *vertical* mixed coefficient after one sufficiently large finite tail scaling, sufficiently short positive joins and the exact two-energy retuning. The final multiplication of the entire slope by a small positive constant \(M'\) divides this vertical coefficient by \(M'\) and multiplies the horizontal coefficient by \(M'\), since the actual \(H_j\) can be retained and \(U_j\) rescales by \(M'\). The total coefficient is therefore strictly positive while the whole initial closed-body tube and diameter bounds above hold. This is a second-order source for two genuine compactly supported global infinitesimal bendings; it neither supplies the other second-order metric components nor proves a finite tilted realization.

## One choice of tails without further positive-band integer kernels, and a full second-order angular correction

The following assertions concern fixed finite angular orders. There is no estimate uniform in angular frequency in this argument.

Use the explicit plateau tails. For every fixed integer \(n\ge2\), their deep natural lines exist by the same proof: \(r^{2n^2-1}\) is a bounded positive factor all the way to the finite limiting radius, and \(\Lambda_n\) is fixed. Continue each nonzero line to the interiors of the two selected positive plateaus. The cuts can be selected so that their fluxes \(\zeta_n\) are nonzero **for all** integer \(n\ge2\). Indeed the zeros of any one flux in an open plateau are isolated by the displayed differential equations, so only a countable set of cut locations is excluded.

For clarity about parameter dependence, choose the two cuts in constant-slope plateaus and the join width \(d=\Sigma^{-4}\) for sufficiently large \(\Sigma\), in either normalized radius or log radius. Use a fixed smooth cutoff of the rescaled join coordinate between the logs of the positively continued analytic central slope and the constant tail germ. In rescaled coordinates this matrix is analytic in the finite parameters even though the spatial cutoff is smooth. The real analytic central family and its first parameter derivatives stay bounded; the coefficient estimate for the join and its derivative is \(O(d\Sigma)\), since the central slope stays bounded away from zero on the regularized central interval. The central-to-effective-line deviation tends to zero in \(C^1\) for each fixed mode. The two tuned central energies therefore form a locally real-analytic, unique branch on a fixed box for every sufficiently large \(\Sigma\). Uniqueness on that box patches these local functions. For each fixed \(n\ne2,3,\ n\ge2\), the return determinant along this branch is a real analytic scalar function and, after projective normalization, tends to its nonzero central Dirichlet determinant as \(\Sigma\to\infty\). Its zeros are isolated. Excluding their countable union leaves finite values of \(\Sigma\) that simultaneously keep the positive mixed coefficient above and have no other homogeneous angular solution decaying at both ends. This argument neither estimates the distance to the excluded values nor gives an all-frequency inverse bound.

Take one such fixed geometry. Let \(V=V_2+V_3\), where both real modes use cosine in their radial and vertical components and sine in their angular component. On either tail each field and any fixed number of its derivatives are \(O(2^{-3k^2+O(k^{3/2})})\) on cell \(k\). We solve the strain equation for the nonconstant angular part of the second-order displacement \(Y\) of \(F_0+aV+a^2Y\). In order \(n\ge1\) the prescribed coefficients \((A,B,C)\) are from \(-|V_r|^2/2,-|V_u|^2/2,-V_r\cdot V_u\) as above. Reflection parity leaves just one polarization. Writing the correction as \((a_n\cos nu,b_n\sin nu,c_n\cos nu)\) and \(D=B'-2B/r-rA-nC\), its exact three linear strain equations are
\[
 a_n'+wc_n'=A,\quad r(a_n+nb_n)=B,\quad
 rb_n'-b_n-na_n-nwc_n=C.
\]
For \(n\ge2\), they reduce to
\[
 rL_n c_n=(n^2-1)A-D',\quad
 (n^2-1)a_n=rw c_n'-n^2 w c_n+D,\quad
 b_n=(B/r-a_n)/n .
\]
Only \(n=4,5,6\) are needed in this part. To verify solvability with the actual flat ends, the source in their Sturm–Liouville equation decays as \(2^{-6k^2+O(k^{3/2})}\), since it is quadratic in the genuine two decaying fields; polynomial powers of the reciprocal slope cost at most \(2^{O(k^{3/2})}\). A second independent homogeneous solution and its fixed-order derivatives grow at most \(2^{4k^2+O(k^{3/2})}\): in state \((c,D_1=c_x-n^2c)\), \(x=\log r\), the constant matrix is \(A_n\) above and the only extra entry is \(-(\log w)_x\) in the lower diagonal. Following either tail toward its endpoint, the Euclidean norm grows by at most \(\exp(C_n|\Delta x|)\) times the exponential of the total *decrease* in \(\log w\). This is at most \(2^{8k}\exp(C_n|\Delta x|)\) per full cell, because the return log join is increasing. Sum over cells. Differentiating the smooth transitions gives the same quadratic exponent at each fixed derivative order. Orientation toward the left endpoint changes the sign of the bounded constant matrix but leaves this log-weight estimate unchanged.

For a decaying solution \(d\), an independent solution \(g\), and forcing \(f\) in \(L_n c=f\), variation of constants integrates \(df\) and \(gf\) from the flat endpoint, with constant denominator \(w(dg'-gd')\ne0\). Both integrals converge with all the required fixed-order decay. Multiplication by \(g\) or \(d\) still leaves an exponentially flat particular solution: the two exponent bounds are respectively \(4-3-6=-5\) and \(-3+4-6=-5\), in units of \(k^2\log2\). Thus admissible forced solutions form one affine line at either central cut. Since their direction lines do not match through the central annulus, these two affine constraints have a unique global solution. Its angular and radial displacement components from the displayed formulas are flat at both openings as well.

For \(n=1\) use the explicit integral for \((c_1/r)'\), taking \(c_1/r=0\) at the outer opening. Integration of \(a_1'=A-wc_1'\) then fixes \(a_1=0\) on the outer collar, and \(b_1=B/r-a_1\). On the inner flat collar the field is a horizontal translation and an infinitesimal rigid tilt. To see that this gives a true \(C^2\) continuation, on its actual tail subtract the rigid infinitesimal rotation of the *original physical graph* corresponding to the limiting tilt, together with the limiting horizontal translation. In radius coordinates \(c_1=k r+\text{flat}\) there, and \(a_1=-k h+\text{constant}+\text{flat}\) by the first strain equation. The subtracted field is flat at the endpoint. The tilt coefficient \(k\) is strictly positive by the mixed-moment proof after sign convention is fixed. The angular mean term can be retained as a smooth change of the radial reference tensor. It vanishes on both rigid collars, because the original \(V\) is flat there.

This constructs the whole second-order angular correction for one closed initial sphere with two compact infinitesimal modes. The inner second-order rigid displacement can be continued on its cap, or exponentiated there with an \(O(a^4)\) smooth localized correction so the inner actual map is exactly rigid on its open collar at each small finite \(a\). The induced first form of the template then has angularly nonconstant part \(O(a^3)\) in the uniform norm, uniformly up to the limiting circles, and its leading tilt relative to the outer opening is \(a^2 k\). These estimates are for the single template at small \(a\). They do not give convergence of a nonlinear solver at any **fixed nonzero** amplitude, an exact fixed-metric finite movie, or the required marked displacement at the long-handle scale.

## Two compact radial controls remove the formal solvability conditions at every finite order

The spectral transversality needed after fixing the true tails can be realized by two functions entirely inside the central physical radius interval. For \(w\mapsto w+p f\), with \(f\) supported away from the end slopes, the return derivative in a normalized decaying zero mode \(H_n\) is a nonzero normalization times the pairing
\[
 \int f Q_n\,dr,\qquad Q_n=(H_n')^2-n^2(H_n^2/r)'.
\]
This follows by differentiating \(L_n\), integrating against \(H_n\), and using the Wronskian at the matching cut. The boundary terms from \(f\) vanish. At a Dirichlet end shared by the two central heights, \(H_n'=d_n\ne0,\ H_n''/H_n'=-w'/w\), so
\[
 Q_n=d_n^2,\qquad Q_n'/Q_n=-2(w'/w+n^2/r).
\]
These normalized derivatives differ by \(10/r\) in magnitude for \(n=2,3\). Therefore \(Q_2,Q_3\) restricted to a short *open* central interval are linearly independent. Choose two smooth compactly supported real bumps \(f_1,f_2\) such that their two-by-two matrix of integrals is invertible (localize at two separated points and use continuity). Actual natural-line and core convergence as \(\Sigma\) grows preserves this strict finite-dimensional determinant. Multiplication of the entire slope by a common constant leaves the height fields and this independence intact. Having fixed all previous parameters once, use \(w(p)=w_*+p_1f_1+p_2f_2\). This two-parameter control preserves the literal slope on both tails, all radii and both open flat collars. The constant height of an inner planar collar may move relative to the outer one as a result of the integral of the selected slope; that is an allowed design choice before fixing a template.

Here is the resulting **formal** statement. Write \(a\) for a shape-design amplitude and fix one mirror plane, retaining the cosine radial/height and sine angular polarizations. There are consistent real coefficients of \(p(a)=\sum_{k\ge1}p_k a^k\), an annular spatial template beginning at \(F_0\) with first displacement \(V_2+V_3\), an inner rigid motion beginning at order \(a^2\), and a rotationally invariant annular metric such that the angularly nonconstant strain of the template vanishes to every formal order. The two arms remain literal flat metric collars and the leading relative tilt is the nonzero second-order coefficient above. The \(p_k\) are chosen once, recursively; coefficients through an old order are not retuned when a higher order is reached.

For the induction one may use a smooth radial cutoff equal to one throughout the inner tail, zero throughout the outer tail, to extend the inner rigid pose to the annulus. Represent the actual map by this rotation applied to the radial donor plus spatial correction fields, followed by the corresponding translation. On each whole tail the rigid rotation and translation are spatially constant, hence drop out of its Gram tensor exactly. After subtracting assigned inner rigid terms the unknown correction coefficients are required to be flat at both ends. On the compact central part the derivative of the cutoff is included among the usual smooth forcing terms. This convention is necessary for iteration; retaining the Taylor coefficients of an absolute tilt as if they were decaying modes would give incorrect tail estimates.

At order \(m\ge2\) the first-form equation for its new coefficient is the same linear strain system as above. All right-hand sides have finite angular degree, since only finitely many previous coefficients and products enter. On the tails the nonconstant inhomogeneity is quadratic in previously computed flat corrections: the radial change \(w(p)-w_*\) vanishes there, and the constant-on-the-tail rigid pose has been removed. Each previous field with its fixed number of derivatives has decay \(2^{-3k^2+O_m(k^{3/2})}\). Products and a fixed number of extra derivatives therefore retain the \(2^{-6k^2+O_m(k^{3/2})}\) forcing bound. In a resonant mode the same local particular solutions exist at each end; global matching then has exactly one scalar compatibility condition, testing the forcing against the decaying homogeneous \(H_n\) in the Sturm–Liouville pairing. When compatible, fix its remaining homogeneous coefficient by one normalization. In a nonresonant mode the two affine lines intersect uniquely, giving the global correction. The \(n=1\) formula solves for the next inner rigid tilt and horizontal translation; subtract these from the inner end as above. The mean contribution defines the corresponding next radial metric coefficient. In this mirror class the mean mixed shear vanishes by parity. For each fixed \(m\) this is a finite set of equations.

The two free components of \(p_{m-1}\) appear at this order only through the change of the linear strain of \(a(V_2+V_3)\), apart from angle-independent baseline terms. Their effect on the two resonant compatibility conditions is the two-by-two matrix of compact integrals just proved invertible, up to fixed nonzero row scalings and sign. For example, for a pure slope perturbation \(f\), differentiating the eliminated height equation gives \((fH_n')'-n^2 f'H_n/r\); its pairing with \(H_n\) is \(-\int f Q_n\). This also follows from the direct three-component strain equations without changing the actual tangent frame. At order two the forcing has no resonant components, so \(p_1=0\) can be taken; the computed mixed tilt is unchanged. At every subsequent order choose \(p_{m-1}\) to meet both conditions, leaving all lower coefficients intact. This completes the formal induction. It does not require a parameter-dependent all-frequency inverse. The constants in the inversion and tail estimates may grow with \(m\) without any bound here.

For each prescribed finite order \(N\) the resulting finite Taylor polynomial, with the inner rigid pose implemented exactly by its rotation rather than a truncated nonorthogonal matrix, gives on the closed material interval a uniform angular metric error \(O_N(|a|^{N+1})\) as \(a\to0\). The same estimate holds over the entire phase parameter because the actual angular variable ranges over a full circle. These are compatible formal coefficients at the *design* parameter \(a=0\). They do not prove convergence at any fixed nonzero \(a\), convergence to one fixed positive-amplitude metric under refinement, preservation of the initial thickness at the large required handle pose, or the stated macroscopic amplitude. Those are separate existence and quantitative problems.

## Physical double-end computations for two different adjacent pairs

[Run 47599160896](https://github.com/Rogerhu12/math-research-public/actions/runs/47599160896), job 145923135994, used [the physical tail transfer](../scripts/r940_match_two_actual_flat_tail_natural_lines_of_a_physical_radial_annulus_by_moving_its_two_central_spectral_controls.py) at blob 4ef59d95cd42456f09e9e6135c0b8a8be723a77c and [fixed configuration](../computations/match_two_true_flat_endpoint_natural_lines_to_one_compact_two_mode_physical_annulus_20261206.json). Artifact 15966480802 has 2342839 bytes and SHA256 `65a4a045e58323c2b3369e26b12db007968a27e52a40edafc05c389b55267446`. Both tails use \(k_0=5,\ c_0=.02\). Each of four genuinely different central problems was solved with two distant truncations, through cell 8 and through cell 15. All piecewise transfers, both effective lines at each cut, all central ODE fields and the active two-energy Jacobians are preserved.

| Actual angular pair | Tail scale | Two inserted energies after matching | Central outer radius from 2.19 | Largest absolute return | Smaller control singular value |
|---|---:|---|---:|---:|---:|
| 2, 3 | \(10^8\) | 3.9997663618, 8.9999143017 | 3.3564929723 | \(2.89\,10^{-15}\) | .00133003 |
| 2, 3 | \(10^9\) | 3.9999767604, 8.9999914382 | 3.3564298483 | \(9.53\,10^{-15}\) | .00133000 |
| 6, 7 | \(10^8\) | 35.9999595866, 48.9999733659 | 2.3189972384 | \(1.75\,10^{-15}\) | .00034414 |
| 6, 7 | \(10^9\) | 35.9999959587, 48.9999973365 | 2.3189971465 | \(7.92\,10^{-15}\) | .00034414 |

The larger pair changes the original reference potential interval to \(T=\pi/\sqrt{53}\) and deletes 53.25 and 212.25. It is a new physical profile. The transfer calculations propagate through both smooth log joins of every retained cell using its true interval width, even where adding that width to the absolute radius in floating arithmetic would lose it. The central-to-tail log-slope joins match the central slope and its first derivative, giving a \(C^2\) graph; the analytic proof above can use smooth continuations of the full germs. For each frequency and each end the calculation propagated both a distant zero-height and a distant zero-normalized-flux condition. Their computed entrance lines had sine separation at most \(5.37\,10^{-17}\). The two deep truncations returned identical displayed roots. These are floating convergence observations, not rigorous error bounds for the infinite-tail numerical return. Existence for sufficiently deep tails and large finite scales is the independent argument above.

For the smaller modes the [true latitude-frame test](R940-the-full-latitude-frame-of-a-positive-curvature-band-bounds-the-length-available-for-a-large-opening-tilt.md) excludes the nearly horizontal 3.34–3.65 central-end window for the actual tilted hard mouths. The 6/7 pair leaves about 1.331 units before the large outer opening. Its unequal hard planes, long connecting material length, actual finite template and entire rolling tube still need to be met on one common object.
