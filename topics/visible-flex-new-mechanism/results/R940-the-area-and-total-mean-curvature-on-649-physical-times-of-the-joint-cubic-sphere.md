# The complete integral profiles of two physical sphere motions

We evaluated the actual eighteenth-degree motion and the motion using piecewise cubics on 54 intervals of half the physical time. The latter uses four **positions** of the former at fractions \(0,1/3,2/3,1\) in each physical-time interval, then adds its saved not-a-knot Cartesian spline. The position increment at the initial time is retained. The other half of each movie follows by the quarter-turn exchange of the two vertical mirrors. The frozen target is the same tensor used by the physical position code.

| Quantity on 649 physical times | Eighteenth degree | Joint cubic |
|---|---:|---:|
| Initial area | 23.54864609832 | 23.54882266054 |
| Area range | 23.54850634732 to 23.54926292113 | 23.54858529920 to 23.54901372368 |
| Total mean curvature range | 18.10615438908 to 18.10746800908 | 18.10609213174 to 18.10746460321 |
| Either vertical mirror perimeter range | 9.16691304375 to 9.16799941863 | 9.16697758623 to 9.16803397816 |
| Horizontal mirror perimeter range | 6.29086920268 to 6.29128944193 | 6.29090627013 to 6.29130590695 |
| Registered eigenvalue range on these grids | .9994789080 to 1.0005193446 | .9996418528 to 1.0003558748 |
| Area price in ppm | 16.0638991 | 9.0965248 |

The area price is \((A_{\max}-A_{\min})/(A_{\max}+A_{\min})\). A relative eigenvalue error \(\varepsilon\) against any common metric requires this quantity to be at most \(\varepsilon\), including after independent material re-registration. These prices use numerical quadrature. Rigorous enclosures of two actual physical areas would certify the corresponding lower bound.

## Simultaneous area and total mean-curvature correction

For a homothety \(d\) and an additive outward normal offset \(z\) on the positive parallel branch, the corrected integrals are \(d^2 A+2dzM+4\pi z^2\) and \(dM+4\pi z\). Here \(M\) is the integral of half the trace of the shape operator. At every sampled time we used the positive solution
\[
 d^2=\frac{A_0-M_0^2/(4\pi)}{A-M^2/(4\pi)},\qquad z=\frac{M_0-dM}{4\pi}.
\]
For the actual registered metric \(G\), physical second form \(b\), and Gaussian curvature \(K\), the corrected form is exactly
\[
 (d^2-z^2 K)G+(2dz+z^2\operatorname{tr}_G b)b.
\]
The field calculation therefore assesses the actual physical change, including its directional strain.

| Fine-grid values | Eighteenth degree | Joint cubic |
|---|---:|---:|
| Positive scale \(d\) | .9997200654 to 1.0004133902 | .9999469921 to 1.0007173933 |
| Additive normal offset \(z\) | −.00054401991 to .00035799765 | −.00093544212 to .00006806324 |
| Eigenvalues after both corrections | .9967234736 to 1.0046905162 | .9949687366 to 1.0078342373 |

The cubic reduces the area variation. Forcing both integral corrections through these two physical parameters increases its largest sampled error against the frozen tensor to about 7,834 ppm. A correction that takes advantage of position-dependent normal responses may distribute this cost differently. Applying the [five-integral calibration](R940-a-physical-change-on-six-planar-vertices-and-twelve-cylindrical-edges-gives-a-common-flat-neighborhood-throughout-a-closed-thick-motion.md) on the same time samples, including reflection before fitting the unequal initial vertical periods, gives a smallest initial triple of half-widths \((.00011746473,.00007970263,0)\) for the cubic. Its best inherited diameter allowance using the *assumed* unmodified radius .298832 is 2.98087972. Inherited global tube bounds for a physically different movie still require that movie's own lower radius.

The fine level used Gauss quadrature of order 7 on each of the 53 radial spans and composite Simpson quadrature on 240 intervals in the angular quadrant. A separate level used order 4 and 120 angular intervals. Their cubic area ranges were [23.54859075737, 23.54901923442] and [23.54858529920, 23.54901372368]. Both used six subdivisions on every physical-time interval in the half-movie. The archive contains both complete time tables, including the per-time physical corrections and metric prices. Run 48981513858, job 150655239398, artifact 16620757427, ZIP SHA-256 83bf1a74bcda3b858c572d53b4334ac548dbd7c7133f1a327c5cc7664666bd18. The original [610 ppm proof](R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md) applies to its own eighteenth-degree object.

## Uniform polynomial prices on the whole time interval

This part uses only the proved 610 ppm bounds on the eighteenth-degree movie. Fix the full reference metric \(W\) and write \(D=\det W\), \(n=X_1\times X_2\), \(s=|n|^2/D-1\) in an oriented chart. The two principal relative stretches of the metric lie between \(1-e\) and \(1+e\). Consequently \(|s|\le\eta=2e+e^2\). For outward-positive mean curvature use
\[
 Q=-\bigl(G_{22}n\cdot X_{11}-2G_{12}n\cdot X_{12}
                       +G_{11}n\cdot X_{22}\bigr)
\]
with \(n\) outward. Thus \(2M=\int Q/|n|^2\,dx\). Define
\[
 A_k=\int \sqrt D\sum_{j=0}^k {1/2\choose j}s^j\,dx,\qquad
 M_k=\frac12\int \frac{Q}{D}\sum_{j=0}^k(-s)^j\,dx .
\]
The formulas agree on overlaps, with the oriented density and a fixed partition of unity if necessary. At a polar coordinate singularity one can work in a regular chart or use the normalized polar derivatives and their area factor. The finite Taylor remainder gives, uniformly in time,
\[
 |A-A_k|\le A_W\,|{1/2\choose k+1}|\frac{\eta^{k+1}}{(1-\eta)^{k+1/2}},
 \qquad |M-M_k|\le (A/r)\eta^{k+1}.
\]
For the second estimate the remainder is precisely the signed mean-curvature density multiplied by \((-s)^{k+1}\). Both principal curvatures have absolute value at most \(1/r\).

If the Cartesian position is a polynomial of degree \(m\) in physical time, these two approximants are time polynomials of degrees at most \(4mk\) and \((5+4k)m\). All their coefficients are integrals against fixed spatial weights. This follows because \(|n|^2\) and \(Q\) have respective degrees at most \(4m\) and \(5m\). It applies separately on cubic physical-time spans as well. Those coefficients can be recovered from fixed weighted spatial quadrature with outward rounding and then bounded by time subdivision in Bernstein form. The uniform remainder qualification uses the particular movie's own spectrum and curvature bounds.

For the certified eighteenth-degree movie choose \(e=.000610,\ r=.298832,\ D_0<2.98824\). Its three mirrors imply central symmetry, hence its initial surface lies in the ball of radius \(D_0/2\). The two-sided open tube of radius \(r\) lies in the ball of radius \(D_0/2+r\) and its volume is \(2rA_0+8\pi r^3/3\), by the normal-coordinate Jacobian and Gauss–Bonnet (or integration to \(r'<r\) followed by a limit). Thus \(A_0<40.022\), \(A_W\le A_0/(1-e)\) and \(A_t\le(1+e)A_W\). At order \(k=3\) the entire real time interval has errors below \(3.49\cdot10^{-12}\) in area and \(2.98\cdot10^{-10}\) in total mean curvature. At \(k=4\) the bounds are \(2.99\cdot10^{-15}\) and \(3.64\cdot10^{-13}\). These are rigorous bounds on the truncation of the integral functionals. Numerical error in computing the finitely many spatial integrals remains to be budgeted. An intrinsic consequence is that the actual area oscillation differs from the oscillation of this time polynomial by at most twice the stated area bound.

## A directed initial disk and a spatially varying physical response

On the actual joint cubic at its initial time, Gauss order 6 and Arb bounds on the complete space, including the polar strip, give
\[
 A_0\in [23.548822658\ \mathord\pm8.98\,10^{-10}],\qquad
 M_0\in [18.107326\ \mathord\pm6.35\,10^{-7}].
\]
All 240 angular panels and 53 radial spans were covered, with 24,343 accepted leaves. Run 48982901058, job 150659665250, artifact 16621286670, ZIP SHA-256 42ef4abc0cf9ebbf120d96f4386843c9be9ec3c68ac492f28501de0870d9c7e8.

We also changed the actual maps in space. Take the odd vertical coordinate change \((x,y,z)\mapsto (x,y,z+\eta f(z))\), followed by a positive common scale \(d\). In the old orthonormal tangent metric set \(v=\nabla_\Sigma z,\ t=|v|^2,\ \beta=b(v,v),\ k=1+\eta f'(z),\ D=1+(k^2-1)t\). Before the final scale,
\[
 A_\eta=\int\sqrt D\,dA,\qquad
 2M_\eta=\int\left[k\operatorname{tr} S-
        \frac{k(k^2-1)}D\beta-\frac{\eta f''(z)N_z t}{D}\right]dA.
\]
Indeed \(G_\eta=G+(k^2-1)dz^2\), the linear part of the spatial map acts by \(\operatorname{diag}(1,1,k)\), and its second derivative adds the one normal-form correction proportional to \(f''N_z\,dz^2\). Apply the rank-one inverse formula to \(G_\eta\). Choose \(d=\sqrt{A_0/A_\eta}\) and solve the remaining scalar equation \(dM_\eta=M_0\). The six odd profiles have derivatives \(\cos(jz/.6)/(1+(j/.6)^2)\), \(0\le j\le5\), and zero value at zero. At each time their coefficients are the gradient of the remaining scalar at zero, divided by its squared Euclidean norm. This specifies a position-dependent physical map with no choice of a privileged time sample. An exact integral implementation would still need nonvanishing response and a small root over the entire time interval.

| Fine-grid quantity | Eighteenth degree | Joint cubic |
|---|---:|---:|
| Absolute value of zero-response gradient norm | .823695 to .854142 | .823261 to .854145 |
| New registered eigenvalue range | .99876201 to 1.00167909 | .99868445 to 1.00248612 |
| Lowest global monotone map slope bound, including scale, over tested times | .99880092 | .99792785 |
| Largest absolute total mean-curvature residual in this quadrature | \(2.95\,10^{-13}\) | \(2.88\,10^{-13}\) |

For the cubic the new peak is about 2,486 ppm, compared with 7,834 ppm for the global parallel change and 356 ppm for the unmodified sampled position. At both independent spatial levels, the smallest cubic area occurs at fraction \(1/6\) of physical-time interval 47 and the largest at \(4/6\) of interval 39, numbering intervals from zero. The corresponding eighteenth-degree clocks are \(3/6\) of interval 44 and \(2/6\) of interval 29. The positive slope bounds here come from the cosine coefficient sums on all real heights at each tested time. The strict all-time tube of the unmodified original motion is a different geometric statement. Run 48984098966, job 150663466132, artifact 16621801027, ZIP SHA-256 1f1958b962708fa355927918a64742f1cbee064a901d97e6b7be5e3ea89aab47.

## Prescribing both integrals by inserting strips on exchanged mirrors

Consider a continuous family with the two vertical reflection planes \(x=0\) and \(y=0\). The initial and terminal images agree after the quarter turn interchanging these planes. Each mirror cuts the boundary along a single Jordan curve and the two circles meet at the two axis points. Write \(P_x,P_y\) for their perimeters. Use genuine perpendicular cylindrical neighborhoods on the cutting curves and flat neighborhoods of their crossings. These occur on the [prepared closed motion](./R940-a-physical-change-on-six-planar-vertices-and-twelve-cylindrical-edges-gives-a-common-flat-neighborhood-throughout-a-closed-thick-motion.md). They allow translation and insertion on a fixed material sphere. For positive lower bounds on material strip widths one may prepare it first with the same tiny insert in both mirrors. Additional widths may then reach zero with a nondegenerate parametrization. All input integrals in the following formulas refer to the prepared base. Its initial and terminal preparations can be chosen equivariantly under the quarter turn.

At a given time scale the actual surface by \(d>0\), offset it by \(s\) in the outward normal direction on its regular signed tube, and insert full widths \(2w(1-\lambda)\) and \(2w\lambda\) in the two mirrors, where \(w>0\) and \(0\leq\lambda\leq1\). Set
\[
 J=A-\frac{M^2}{4\pi},\qquad P_\lambda=(1-\lambda)P_x+\lambda P_y,\qquad C_\lambda=\pi-8\lambda(1-\lambda)>0 .
\]
The new surface satisfies exactly
\[
 M'=dM+4\pi s+2\pi w,\qquad
 J'=d^2J+dw(2P_\lambda-M)-C_\lambda w^2.
\]
Indeed before the insertions the area is \(d^2A+2dsM+4\pi s^2\), and the signed planar parallel curves each add \(2\pi s\) to the scaled perimeters. The two cylindrical strips give \(2w(dP_\lambda+2\pi s)\) in area. Their two flat rectangular intersections contribute \(8\lambda(1-\lambda)w^2\). Their integrated half mean curvature is \(2\pi w\) by the turning of the two planar Jordan curves. Subtracting \((M')^2/(4\pi)\) proves the identity. Thus one scalar quadratic determines \(d\) from \(J_*\). On any simple positive root branch the expression \(s=(M_*-dM-2\pi w)/(4\pi)\) enforces constant area and total mean curvature simultaneously. A given numerical branch still requires enclosure at all times to apply this construction quantitatively.

There is a choice of endpoint data that increases both opposed material excursions and gives a nonzero terminal **unmarked** discrepancy. Let \(P=P_x(0)=P_y(1)\), \(B\) be the enclosed area of the initial planar section \(x=0\), and \(G=a-b\) be the initial marked horizontal semiaxis difference, with the longer axis along \(x\). Suppose \(L=(2P-M_0)/(2\pi)>0\). Take any \(0<|\Delta|<L\). Choose \(d_0=d_1=1,\ \lambda_0=0,\ \lambda_1=1,\ s_0-s_1=\Delta\) and \(w_0=L-\Delta,\ w_1=L+\Delta\). The two displayed identities give the same \(M_*,J_*\) at both ends. The change of the marked \(x\) semiaxis is \(G+\Delta+w_0=G+L\). The opposite change of the marked \(y\) semiaxis is \(G-\Delta+w_1=G+L\). Comparing each antipodal pair bounds the registered maximum displacement below by this number even after any endpoint rigid motion.

With \(\mathcal V\) denoting enclosed volume, the exact endpoint difference is
\[
 \mathcal V'_0-\mathcal V'_1
 =\Delta\left(A_0-4B+2LP-\frac{2\pi}{3}\Delta^2\right).
\]
The parallel primitive is \(\mathcal V+sA+s^2M+(4\pi/3)s^3\). The one strip present at each endpoint contributes \(2w(B+sP+\pi s^2)\), using the signed parallel area of the planar section. Substitution and \(M_0-2P+2\pi L=0\) give the formula, independent of the mean offset. Distinct volumes ensure distinct images modulo Euclidean isometries. For the eighteenth-degree raw input, the finite integral data give \(L\simeq .03635\), \(G+L\simeq .93346\), and the bracket is approximately \(6.91\) for \(\Delta=.01\). These numbers describe the endpoint design before any fixed-width preparation. The directed value of \(B\) for that input is \(4.32599488191679\) to the digits reported in the linked physical calculation.

The radius test can retain distinct inward and outward budgets. Suppose the old signed normal tube is embedded for \(-I_t<u<O_t\). On the scaled and parallel surface this guarantees radius \(\min(dI_t+s,dO_t-s)\). A mirror insertion keeps each signed ball inequality separately. To see this, fold a new ordered pair of feet back to the old feet \(p,q\). For a coordinate whose cut contributes a nonzero extra chord \(\delta_i\), its sign agrees with \(q_i-p_i\) and is opposite to \(p_i\) when \(p_i\ne0\). Testing the corresponding signed old ball on \(p\) and its mirror gives
\[
 \pm r_\pm N_i(p)\delta_i\le(q_i-p_i)\delta_i .
\]
For \(p_i=0\) use \(N_i(p)=0\). Summing, adding the old ball inequality and retaining the nonnegative extra squared chord gives the new one in each sign. The prepared cylindrical and flat neighborhoods give embedded joins and carry the folded normal. In particular a lower bound on the new symmetric reach is \(\min_t\min(dI_t+s,dO_t-s)\). The initial diameter is bounded above by \(D_0+2s_0+2w_0\). For \(s_0<0\), any center on the inward parallel has its radius-\(|s_0|\) ball in the old body, and the inward offset of a supporting foot attains the shifted support plane. Thus the parallel diameter shift \(2s_0\) is valid for either sign. Both budgets and the new fixed material metric require their own estimates.

The cylindrical tube criterion admits the same asymmetry. If the only vertical normals are the two oppositely oriented axis poles, assume \(z_+-z_-\ge2I\), \(X_h\cdot N_h\ge I|N_h|^2\), and \(-1/O\le\kappa_j\le1/I\) in the outward-positive convention. On \(-I<u<O\) all parallels are immersed, the two polar heights stay ordered, and \((X+uN)_h\cdot N_h\ge(I+u)|N_h|^2\). At fixed height and azimuth the radius increases strictly with \(u\). The one-sheet proof on the open cylinder therefore supplies exactly the signed tube used above.


## Two complete directed areas exclude one ppm for the joint cubic under every registration

On the actual half-time interval 47 at physical-time fraction \(1/6\), directed order-six quadrature gives \(A=[23.548585299\pm6.76\cdot10^{-10}]\) and \(M=[18.106737\pm7.02\cdot10^{-7}]\). On interval 39 at fraction \(4/6\), it gives \(A=[23.549013723\pm6.71\cdot10^{-10}]\) and \(M=[18.106343\pm8.51\cdot10^{-7}]\). Indices begin at zero. The time parameters are approximately .4012719967 and .2975370344. Each integral covers the entire physical sphere by reflection, including the polar cap. The 240 angular panels and all 53 radial elements took respectively 24,116 and 24,156 positive leaves. The spatial setup uses 184-bit Arb arithmetic, 17 angular Taylor orders, and the independently evaluated tensor Gaussian remainder.

For every common positive definite metric and every independent orientation-preserving or reversing material registration of these two entire spheres, \((1-\varepsilon)g\preceq G_t\preceq(1+\varepsilon)g\) implies the same relative window for total area. Hence, with exact integer arithmetic,
\[
 \varepsilon\ \ge\
 \frac{23.549013722329-23.548585299676}{23.549013722329+23.548585299676}
 =\frac{428422653}{47097599022005}
 >9.09648606\cdot10^{-6}.
\]
This needs only two actual time values. The denser sweep was used to choose them. A physical change of the joint cubic is therefore necessary for one ppm; changing its clock, material registration or common tensor alone cannot attain the target. Both areas refer to the position cubic interpolated at \(0,1/3,2/3,1\) **in physical time** on each interval, plus the saved physical not-a-knot correction including its nonzero initial increment. The original eighteenth-degree motion and all further physical refinements have their own area profiles.

Run 48985420910, job 150667645985, artifact 16622902657, ZIP SHA-256 a7391794d5c196f3f8a1109454221dd9701e1ddc025bb627b302ae209bb9d805. The two directed full-disk records are in `minimum/` and `maximum/` in that archive.


## A 28-node all-time certificate for the physically area-normalized eighteenth-degree sphere

Fix the actual reference \(W\) from the 610 ppm proof and \(e=.000610\). The Dirichlet energy of the Cartesian position,
\[
 E(t)=\tfrac12\int\operatorname{tr}_W(G_t)\,dA_W ,
\]
is a scalar polynomial of degree at most **36** in physical time. If \(\lambda_1,\lambda_2\in[1-e,1+e]\) are the relative metric eigenvalues, its nonnegative difference from area has density
\[
 \tfrac12(\sqrt{\lambda_1}-\sqrt{\lambda_2})^2
 \le \frac{e^2}{2(1-e)} .
\]
Write \(B=A_W e^2/[2(1-e)]\). The quarter-turn symmetry of \(W\) and the time-reflected quarter-turn of the position imply \(E(t)=E(1-t)\). In \(\theta=\arccos(1-2t)\) it has only the even cosines through order 36. The 28 angles \(j\pi/54,\ 0\le j\le27\), cover the symmetry half interval. Reflection supplies the rest of the circle with the same values.

Let \([a,b]\) enclose the 28 complete **true physical areas**. For \(p=E-(a+b+B)/2\) its nodal absolute values are at most \((b-a+B)/2\). At an absolute extremum of a real trigonometric polynomial of degree \(n\), any point at angular distance \(\ell\le\pi/(2n)\) has absolute value at least \(\|p\|_\infty\cos(n\ell)\). This follows by integrating the sharp trigonometric Bernstein inequality \(|p'|^2+n^2p^2\le n^2\|p\|_\infty^2\). Here \(n=36,\ \ell\le\pi/108\), giving the **factor two**. Consequently
\[
 \frac{a+b+B}{2}-(b-a+B)-B\ \le A_t\le\
 \frac{a+b+B}{2}+(b-a+B)
\]
at every physical time. The complete integrals used to evaluate the 28 entries must themselves be enclosed. For the total half-mean curvature there is a second, lower-order interpolation budget. On a smooth piece the Schläfli variation is \(M_\theta=\tfrac14\int\langle\operatorname{cof}S,\partial_\theta G\rangle_G\,dA\), by the usual normal variation and divergence-free Codazzi cofactor. For each fixed material vector Bernstein gives \(\|W^{-1/2}\partial_\theta G\,W^{-1/2}\|\le36e\). Hence \(|M_\theta|\le 18eA_t/[r(1-e)]\). The spatial spline joins have matching \(C^2\) traces, so the interior contributions at such joins cancel. No derivative of an unknown material registration enters.

To exhibit a changed closed motion, first prepare the mirror neighborhoods and insert one **fixed** halfwidth \(w=10^{-6}\) in the \(y\) mirror. Then multiply each actual Cartesian position by \(d_t=\sqrt{A'_0/A'_t}\), using the area of the already inserted surface. The new area is exactly constant, its initial world stays fixed, and its reach is at least \(d_t r'\) if \(r'\) is the established radius of the prepared and inserted movie. The insertion adds \(2wP_y(t)\) to area. Its mean-curvature or area correction is independent of how its material coordinates are smoothed. The preparation can be chosen to change the area and three mirror lengths by arbitrarily small amounts uniformly, as it acts on strips of vanishing area with uniformly bounded second derivatives. For a static metric window \(1-e'\le G_t'/W'\le1+e'\), any common bounds \(l\le d_t^2\le h\) give a static rescaled target with full error
\[
 \frac{h-l+e'(h+l)}{h+l+e'(h-l)} .
\]
Use the positive scalar \(((1-e')l+(1+e')h)/2\) on \(W'\). The registered metric, the self-normalized initial diameter and the radius have to be checked with the same \(w,l,h\).

The terminal discrepancy persists for all sufficiently small fixed positive widths, even after the physical area normalization. The raw initial and terminal bodies are interchanged by a quarter turn. For one mirror write \(B_i,P_i\) for the planar section area and perimeter at the two endpoints. The term linear in \(2w\) in terminal-minus-initial normalized volume is
\[
 (B_1-B_0)-\frac{3\mathcal V_0}{2A_0}(P_1-P_0).
\]
The directed planar section difference has magnitude \(>2.2569\). About the symmetry center the divergence theorem gives \(3\mathcal V_0/(2A_0)\le D_0/4\). The endpoint perimeter difference is at most \((\sqrt{(1+e)/(1-e)}-1)\max_iP_i\). The initial mirror curve has its own planar tube of radius \(r\) by symmetry and the surface tube. Its planar strip lies in a disk of radius \(D_0/2+r\), giving \(\max_iP_i\le\pi(D_0/2+r)^2/(2r)\) for the congruent endpoints. The correction to the planar section difference is therefore less than .008. Exact finite widths can also be checked from \((\mathcal V_0+2wB_1)[(A_0+2wP_0)/(A_0+2wP_1)]^{3/2}-(\mathcal V_0+2wB_0)\). The stricter original endpoint material bound persists by continuity of the positions, scale and initial diameter. The 28-node enclosure is needed to settle the remaining all-time radius budget for this construction.


## Signed radius prices and a fixed width after exact area normalization

On the two original physical movies we computed the cylindrical support radius and the two signed focal radii directly from Cartesian first and second derivatives. The independent rule uses 487 half-time clocks, nine Gauss nodes on each radial interval and 300 angular stations per quadrant, with the analytic endpoint limits included. The full motion has 973 clocks after reflection. The table gives sampled minima, measured in physical length units. At a focal point the three coordinates are physical time, radial material parameter and azimuth in radians.

| Actual movie | Cylindrical support | Inner focal radius and location | Outer focal radius and location |
|---|---:|---|---|
| T18 | .461293787 | .301696268 at (.036563, .987283, .858702) | .303579638 at (0, .004064, .942478) |
| JT54 | .461567766 | .301055529 at (.226608, .223640, .649262) | .301202900 at (.0000940, .033000, 1.570796) |

The actual T18 test at radius .29902 retains the certified motions, polar limits and signed support checks of the original 610-ppm computation. In the focal inequality the Gram contribution \(\sqrt{\det G}\,G\) is bounded below by \((1-e)^2\sqrt{\det W}\,W\), using the already proved \(G\ge(1-e)W\). This leaves the two actual components of the signed focal test against the Cartesian second derivatives. The finite prices in the table select the threshold. They do not themselves enclose the continuous minima. [Run 48986126863](https://github.com/Rogerhu12/math-research-public/actions/runs/48986126863), job 150669894462, artifact 16623663199, SHA-256 9fd96d8a701c441e6e4e5d21a4efa4745395ddf12abef9d5e2dbdb2cd13facc0.

For T18 fix the physical half-width \(w=10^{-6}\) in the horizontal \(y\) direction, with the same mirror preparation and material registration as above. The following terminal statement already uses the original radius .298832. Write \(P_i,B_i\) for the endpoint perimeters and section areas before insertion, and \(A_0,\mathcal V_0,D_0\) for the raw endpoint area, volume and diameter (the raw endpoints are congruent). The preceding bounds give \(P_i<16.898,\ |P_1-P_0|<.010312,\ B_i<7.014,\ A_0>1.1221,\ 3\mathcal V_0/(2A_0)<.74706\). In particular, for \(j=2w|P_1-P_0|/A_0\) one has \(j<1.84\,10^{-8}\). Applying the mean-value theorem to the exact volume formula in the preceding section, the absolute correction to the raw section difference after division by \(2w\) is at most
\[
  \sqrt{1+j}\left(\frac{3\mathcal V_0}{2A_0}
                    +\frac{3w\max B_i}{A_0}\right)|P_1-P_0|<.00771 .
\]
The section gap exceeds 2.2569. The mirror preparation can be taken close enough to preserve its margin. Hence **the two exact-area endpoints differ in enclosed volume by more than \(4.49\,10^{-6}\)**. This proves image change even at the terminal time after optimizing over every rigid motion. The actual two marked antipodal pairs retain their strict margin at this width: their raw lower bound is .89711524, while \(0.30(D_0+2w)<.896473\). The endpoint normalization displaces a point from the symmetry center by at most \(D_0j\) up to an arbitrarily small preparation cost.

There is also a sufficient all-time budget independent of the finer area quadrature. If the T18 original recomputation at .29902 closes on all boxes, reserve an arbitrarily small part for the mirror preparation. The fixed-width insertion keeps the remaining radius and raises the initial diameter by at most \(2w\) plus its preparation tolerance. With \(e'=.000610001\) and \(d_t=\sqrt{A'_0/A'_t}\), the established two-sided metric bound before rescaling gives \(d_t\ge\sqrt{(1-e')/(1+e')}\). Thus \(d_t(.29902)>.2988376\), while the new initial tenth-diameter is below .2988243 after small preparation. The scaled physical movie then has exactly constant area, the two endpoint witnesses above, and a full tube. In addition, writing \(\mu=A'_0/A_{W'}\), all scaled forms lie between \(\mu(1-e')/(1+e')\) and \(\mu(1+e')/(1-e')\) times the same smooth \(W'\). Centering these two bounds yields registered error \(2e'/(1+e'^2)<.001220002\). The 28-clock area enclosure can sharpen this spectral budget and can certify the radius directly using the original .298832 if the area change is sufficiently small. The stronger-radius comparison here applies only to T18.


## A quadratic normal support keeps every waist point and adjusts both integrals

For a regular oriented embedded sphere with position \(X\), outward normal \(N\) and \(S=dN\), let \(z(n)=n\cdot e_3\) on the unit normal sphere. The support displacement of \(h\) is \(W_h=h(n)n+\nabla h(n)\). Its derivative is \(C_h\,dN\), with \(C_h=\nabla^2 h+hI\) tangent to the normal sphere. Along the regular branch from \(h=0\), the normal of \(Y=X+W_h(N)\) is the original normal. Total mean curvature and area of the **physical image** satisfy
\[
 M_Y=M_X+\int_{S^2}h\,d\sigma,\qquad
 A_Y=A_X+2\int_X Hh(N)\,dA+
       \int_{S^2}\left(h^2-\tfrac12|\nabla h|^2\right)d\sigma .
\]
Indeed the area factor is \(\det(I+C_hS)\). Its linear integral is the ordinary first area variation, and its quadratic integral is \(\int_X K\det C_h(N)\,dA\). The degree-one Gauss map and integration by parts on the unit sphere give the stated quadratic term. The curvature numerator for \(M_Y\) gains \(\tfrac12 K\,\mathrm{tr}(C_h)\), which integrates to the displayed linear term. These formulas do not require Gauss-map injectivity. For an initially \(C^2\) position, a regular support image has local \(C^2\) graph representations: in a tangent-plane coordinate its unit normal is \(C^1\) by the \(C^1\) inverse function theorem. A \(C^2\) registration in the prescribed material coordinates still requires its own construction, or a smooth physical input with enough margin.

Taking \(h=-a z^2/2\) leaves \(X\) and \(N\) fixed everywhere \(N_z=0\), including the actual marked equator. Put \(U=\int_X Hz(N)^2\,dA\). The two eigenvalues of \(C_{z^2/2}\) are \(1-3z^2/2\) and \(-z^2/2\), so
\[
 A(a)=A-aU-\pi a^2/15,\qquad M(a)=M-2\pi a/3 .
\]
A subsequent positive similarity \(d\) can meet prescribed \(A_*,M_*\) by solving
\[
 A_*(M-2\pi a/3)^2=M_*^2(A-aU-\pi a^2/15),\qquad
 d=M_* /(M-2\pi a/3)
\]
on a regular branch with \(d>0\) and nonzero denominator. For the new true Cartesian first derivatives one subtracts \(a[(e_3-zN)dz-z^2dN/2]\) before multiplying by \(d\). Dotting those first derivatives with \(dN\) also gives their actual second form. Thus the full Gram matrix, signed principal curvatures, support and both global scalar residuals can all be evaluated using only the original two jets. Near a vertical normal a positive \(a\) adds roughly \(a/2\) to both signed curvature radii. Near the equator it subtracts roughly \(a\) in the vertical tangent direction. This explains the choice from the measured locations in the preceding section.

A version without the final similarity works even where the linear area response vanishes. Choose \(p=3z^2/(4\pi)\) and two independent zero-average axisymmetric polynomials, for example \(z^4-3z^2/5\) and \(z^6-3z^2/7\). Orthogonalize the last two in the positive quadratic form \(-Q(f)=\int_{S^2}(|\nabla f|^2/2-f^2)\,d\sigma\), giving \(q_1,q_2\) of unit norm. Positivity follows from the spherical spectral gap above the coordinate functions, since both polynomials are even and mean zero. All three supports and their first derivatives vanish at the equator. Write \(m_t=M_*-M_t\), \(h_t=m_tp+s_t\cdot(q_1,q_2)\). Then \(M_{Y_t}=M_*\) and
\[
 A_{Y_t}=A_m(t)+b(t)\cdot s_t-|s_t|^2
\]
with \(A_m\) the area for \(s=0\) and \(b_i=2\int_X Hq_i(N)\,dA+2m_tQ(p,q_i)\), where \(Q(\cdot,\cdot)\) is the polar form of \(Q\). For any \(A_*\le \min_t A_m(t)\), put \(\delta=A_m-A_*\). Approximate the continuous planar vector \(b\) uniformly within \(\eta>0\) by a polygonal path avoiding the origin and take its unit direction \(v\). Such paths exist by perturbing finitely many vertices and avoiding lines through the origin. Thus \(\beta=b\cdot v\ge-\eta\). The continuous choice
\[
             s_t=-\frac{\sqrt{\beta^2+4\delta}-\beta}{2}\,v
\]
achieves both scalar equalities and satisfies \(|s_t|\le\eta+\sqrt{\max\delta}\). If \(|b|\ge c>0\) one can take \(v=b/|b|\), giving the sharper \(|s_t|\le \max\delta/c\). For a quarter-turn, time-reflected input, construct on the half interval and reflect, since all three supports commute with that rotation. Every waist position is unaltered throughout. These corrections produce embedded regular images when their size fits the original geometric margin. The common metric and the margin at the original normalized radius have to be priced on the changed movies.


To retain the initial body exactly, set \(A_*=A_0,\ M_*=M_0\). Use three orthonormal zero-average modes if desired, adding \(z^8-z^2/3\) before orthogonalization. On the compact time interval it is sufficient that \(|b|>0\) and \(|b|^2+4\delta>0\), including times with \(\delta<0\). The continuous root
\[
       s=-\frac{2\delta}{1+\sqrt{1+4\delta/|b|^2}}\,\frac{b}{|b|^2}
\]
is zero at the initial time and at a congruent quarter-turned terminal time. This root alone has congruent endpoints. To obtain distinct terminal images while retaining both integrals, use the true sphere of solutions
\[
         |s-b/2|=\tfrac12\sqrt{|b|^2+4\delta}.
\]
At the terminal time write \(V_i=\int_X q_i(N)\,dA\). The directional derivative of enclosed volume in the support coefficients equals \(V\), since the normal velocity is the actual sphere function. If \(P_{b^\perp}V\ne0\), moving from zero along this sphere in the projected direction has nonzero first variation of volume. A sufficiently small turn supported on the final half of the movie preserves regularity and all **strict** pre-existing geometric margins. It leaves all four waist marks and their world positions exactly as before, while the changed endpoint is distinguished by its volume. If derivatives of a chosen unit direction are inconvenient, rotate \(b/|b|\) toward the unnormalized \(P_{b^\perp}V\) through angle proportional to its norm. The expression \(\sin(x)/x\) makes this choice continuous through its zeros. For an actual finite turn the new volume is evaluated by \(\tfrac13\int (X\cdot N+h)\det(I+C_h S)\,dA\). The inequalities on \(b,\delta\), the volume response, the registered strain and the signed tube each have to be evaluated on the same physical sphere family.


## Three mirror perimeters, area and total mean curvature with all six axis marks fixed

For a smooth embedded three-mirror sphere, suppose each mirror cuts it in one regular Jordan curve, oriented so that its planar outer normal is the outward surface normal. Write \(P_i\) for its length. Choose a normal-sphere support \(h\) even in each of the three Cartesian coordinates and remain on its regular branch. Along the \(i\)-th mirror circle \(G_i=\{n_i=0\}\), spherical symmetry makes \(\nabla h\) tangent to that great circle. If \(\alpha\) is its oriented normal angle, the planar support displacement changes the line element by \((h+h_{\alpha\alpha})\,d\alpha\). The turning number is \(+1\) even if the planar curve is not convex. Integration therefore gives the third linear law
\[
                  P_i(Y)=P_i(X)+\int_{G_i}h(n)\,d\alpha .
\]
When the regular branch is embedded, its mirror fixed set is exactly the corresponding old mirror curve mapped by the support displacement, by equivariance and injectivity.

Use \(f_i=n_j^2n_k^2\) with \(\{i,j,k\}=\{x,y,z\}\), and \(f_0=n_x^2n_y^2n_z^2\). Each has value and first jet zero at the six coordinate-axis normals, so all six corresponding world positions remain unchanged. On \(G_i\), the integral of \(f_i\) is \(\pi/4\). All other great-circle integrals in that column vanish. The spherical integrals of \(f_i\) and \(f_0\) are \(4\pi/15\) and \(4\pi/105\), respectively. Given desired perimeters \(P_i^*\) and mean integral \(M^*\), the support \(h_0=\sum_i a_i f_i+a_0f_0\) attains all four by taking
\[
 a_i=\frac{4(P_i^*-P_i)}{\pi},\qquad
 a_0=\frac{105}{4\pi}\left(M^*-M-\frac{4\pi}{15}\sum_i a_i\right).
\]
These coefficients have either sign. No positive inserted width or plane flattening is involved.

For the area use the three independent zero-average functions
\[
 f_0(n_x^2-n_y^2),\quad
 f_0(n_x^2+n_y^2-2n_z^2),\quad
 f_0(n_z^4-5/33).
\]
They vanish along all three great circles with their first jets, so the further correction on these functions leaves the four prescribed integrals unchanged. The constant \(5/33\) follows by integrating \(n_z^4\) against \(f_0\,d\sigma\). All three are orthogonal to translations. After normalization in \(-Q\), the exact area is again \(A_{h_0}+b\cdot s-|s|^2\). The preceding branches and terminal volume choices therefore extend to **five** prescribed functionals. In particular, taking the actual initial functionals as targets and using the small root along \(b\) keeps the initial physical body exactly fixed wherever the stated nondegeneracy holds. If the vertical target perimeters differ, the reversed half must use their exchanged numerical values *in the reflected coordinates*. The derivative of volume at a nonzero base support is evaluated against the area of that supported surface. The finite volume formula remains valid for either choice. Embeddedness, signed reach and the registered tensor of each complete corrected movie remain to be checked.

For comparison, the previously defined positive-width, two-moment exchange was applied to all 649 clocks of **each** physical movie. The finer quadrature gave \(L=.0363464914146\) on T18 and \(L=.0362912956524\) on JT54. Using the available radius .298832 on both signs, the best sampled strip parameters in that grid had \(\Delta=.1L\). They retained both moments to numerical roundoff below \(2.5\,10^{-14}\) and gave terminal volume differences +.02511928 and +.02504966 respectively. Their sufficient tube budgets, including the changed initial diameters, fell short by .00903671 for T18 and .00924944 for the JT54 input diameter upper bound 2.99000 used by that run. Using the subsequently reported JT54 bound 2.98818 changes the latter deficit to .00906744 at the same parameters. These are deficits of the inherited-tube estimate. The physical normal support above bypasses the positive-width requirement and is being tested from the separate original positions. [Run 48987681584](https://github.com/Rogerhu12/math-research-public/actions/runs/48987681584), job 150674830967, artifact 16625525898, SHA-256 94432025ea494739502402c47192a0fb77f6722d90d7d4dea561b8c4d85d38d4.


The material regularity can be restored without changing the initial body. Let \(X_t\) be continuous into \(C^2\); let \(Y_t=X_t+W_{h_t}(N_t)\) be a compact family continuous into \(C^1\), consisting of regular embedded support images with their original normals \(N_t\), and assume \(Y_0=X_0\) as material maps. In a neighborhood of any spacetime point choose a fixed plane onto which \(Y_t\) has locally invertible projection. The local inverse depends continuously into \(C^1\). In that coordinate chart the gradient of the height is a smooth rational function of the nonvertical components of \(N_t\) divided by its transverse component, evaluated at the inverse material point. This gradient varies continuously in \(C^1\). Thus the images, expressed on fixed smaller planar domains, vary continuously into \(C^2\).

Let \(S_\delta\) be a spatial smoothing operator on the compact material sphere, equivariant for the finite mirror group (or average the conjugated operators). The ambient map \(P_t=X_t+S_\delta(Y_t-X_t)\) is continuous into \(C^2\), equals \(X_0\) at zero time, and is uniformly arbitrarily close to \(Y_t\) in \(C^1\). Take a similarly smooth, equivariant material vector field \(V_t\) uniformly close to the true normals, with one fixed smoothing scale. Each short line \(P_t(p)+sV_t(p)\) then meets the true image in a unique nearby point \(Z_t(p)\). This is the local implicit function theorem in the fixed \(C^2\) planar image charts. Compactness, uniform transversality and the injectivity of the original embedded family make the local choices agree on overlaps. The solution depends continuously into spatial \(C^2\); differentiating the implicit equation shows \(Z\to Y\) uniformly in \(C^1\) as \(P\to Y\). Its map to the supported image has degree one and is locally invertible, hence is a single-sheeted registration. At time zero the intersection is exactly \(X_0(p)\). Equivariance keeps the six isolated two-mirror fixed points at their original physical feet when the support jets there vanish: the intersection lies on the same fixed axis and the other axial foot is separated. This gives arbitrarily small extra *metric* error, with the initial body, true image, all three mirror lengths, area, total mean curvature and reach unchanged.

## Eighteen complete directed integrals on T18 exclude every registration at 14.5671 ppm

The original degree-eighteen physical motion now has its own registration-independent lower bound. At \(\theta_j=\pi j/108,\ t_j=(1-\cos\theta_j)/2\), run 48990536191 evaluated 18 complete physical spheres using all 120 angular panels, order-five interval Gauss quadrature and 231,136 accepted leaves. In particular
\[
 A(t_{28})\ge23.54920140370,\qquad A(t_{44})\le23.54851532580 .
\]
For an arbitrary fixed positive metric and arbitrary material diffeomorphisms, the common relative tensor window \((1-e)g\le G_t\le(1+e)g\) entails \((1-e)A_g\le A(t)\le(1+e)A_g\) in dimension two. Thus
\[
 e\ge\frac{23.54920140370-23.54851532580}
             {23.54920140370+23.54851532580}
       >14.5671159377\cdot10^{-6}.
\]
The full oriented total mean curvature also separates. At \(j=8\), \(M\ge18.10745692\); at \(j=40\), \(M\le18.10623544\). Their difference is at least \(0.00122148\). These numbers apply to T18 before mirror insertion, support changes or physical area normalization. The distinct JT54 lower bound above is \(9.09648606\) ppm.

The source commit is [a09ff652](https://github.com/Rogerhu12/math-research-public/commit/a09ff652300b5488b0dfd2dad77467b9824ed2c0). The [completed run](https://github.com/Rogerhu12/math-research-public/actions/runs/48990536191) used job 150683793898. Its archive 16627327698, SHA-256 `43ac69a3c00cc99174c091e8f51fb7129a8b54b7056d34a2d6cbb7ed11d803c7`, contains the 18 individual enclosures and the assembled node list. The missing ten nodes of the previously specified full-time proxy bound are a separate certificate.

## A complete exactly equal-area thick sphere movie from one-sided time interpolation

The degree-eighteen body, prepared at its \(y\) mirror, widened by the fixed physical half-width \(10^{-6}\), and scaled at every time to the *same physical surface area*, satisfies
\[
 D_0<2.988243,\qquad \operatorname{reach}Y_t>.2988265>D_0/10
               \quad (0\le t\le1).
\]
At the common terminal time the marked displacement exceeds \(.3002148D_0\), and the unmarked Hausdorff displacement after optimal rigid placement exceeds \(1.86\cdot10^{-7}\) in physical length units. One positive static material metric works over the complete sphere and time interval at relative error below \(0.001220002\). The full 1 ppm estimate and fixed-input refinement remain open. The earlier \(14.5671\) ppm obstruction belongs to the unmodified T18 and is removed as an area obstruction by this physical normalization.

**The sign of the highest harmonic.** In the [exact T18 definition](R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md), the position is a true degree-eighteen polynomial in \(1-2t=\cos\theta\) and the static metric \(W\) is invariant under the material exchange at complementary times. Set
\[
 P=\tfrac12\int\operatorname{tr}_W G_t\,dA_W,\quad
 \varphi=2\theta,\quad x=\cos\varphi .
\]
The integral is invariant under \(\theta\mapsto\pi-\theta\); the only cosine modes that survive are the even ones. Thus \(P\) is a polynomial of degree at most 18 in \(x\). Writing \(X=\sum_{j=0}^{18} X_j^\circ\cos(j\theta)\), its top Chebyshev coefficient is the nonnegative number \(a=\frac14\int |dX_{18}^\circ|_W^2\,dA_W\). The only product which can contribute to \(\cos(36\theta)\) is the square of the last cosine. With \(e=.000610\), the two eigenvalues in \([1-e,1+e]\) give at all times
\[
 0\le P-A\le B=\frac{e^2 A_W}{2(1-e)}<.000004387 .
\]
Here the integrand gap is \((\sqrt{\lambda_1}-\sqrt{\lambda_2})^2/2\), and \(A_W\) is bounded above by any certified physical area divided by \(1-e\).

**Eighteen nodes suffice for the upper growth.** The 18 certified nodes of the preceding section have \(\varphi_j=\pi j/54,\ j=2,4 \pmod6,\ 0<j<54\). They are precisely the distinct roots of \(T_{18}(x)+1/2\). For any degree-17 trial \(S(x)\) define \(D=P-S-a(T_{18}+1/2)\). This has degree at most 17 and its nodal values are the measured \(P-S\). The Lagrange basis at each root satisfies
\[
 |\ell_j(\cos\varphi)|\le
 \frac{\sin\varphi_j}{\sin((\varphi+\varphi_j)/2)|\sin(18\varphi_j)|}
 \le\frac{2}{\sin(2\pi/3)}.
\]
This follows by the difference-of-cosines identity and \(|\sin(18s)|\le18|\sin s|\); use continuity at the root itself. Consequently \(\|D\|_\infty<42\eta\) for a nodal maximum \(\eta>0\). Since \(T_{18}(1)=1\), the omitted top mode can only *lower* \(P(x)-P(1)\). Hence, at every time including complementary times,
\[
 A(t)-A(0)\le\max_{[-1,1]}(S-S(1))+84\eta+B.
\]

The [integer enclosure](../scripts/r940_bound_area_growth_on_the_real_degree_eighteen_sphere_with_a_positive_highest_energy_coefficient.mjs) freezes the 18 decimal directed intervals from artifact 16627327698 and the 18 rational trial coefficients. The script uses only signed integer arithmetic with outward rounding at \(10^{-28}\), Machin's formula with a signed first omitted term, and a cosine Taylor series on \([0,\pi/2]\). A grid of 4,096 equal angle intervals bounds \(S-S(1)\) between adjacent stations via \(\sum k|S_k|\). It gives
\[
 \begin{aligned}
 A(0)&>23.51986963, & A_W&<23.56295480,\\
 \eta&<.000002207321, &\max(S-S(1))&<.000619165397,\\
 \sup_t(A(t)-A(0))&<.000808966840 .
 \end{aligned}
\]
The last line uses the unrounded intermediate integer enclosures. This one-sided estimate does not require an additional time node or an estimate of \(a\).

**The modified physical body.** Before preparation \(P_y(0)<16.898\) and the old \(610\) ppm metric estimate bounds \(P_y(t)-P_y(0)<.01032\). Insertion contributes exactly \(2\cdot10^{-6}P_y(t)\) to area. The mirror preparation can be chosen to keep its additive error in the area *difference* below \(10^{-8}\) uniformly, its pre-scaling radius above \(.29883199\), its initial area above \(23.51\), and the new initial diameter below \(2.988243\), by the strict original bounds and the previously proved preparation and insertion results. The integer check consequently encloses the increased area of this entire prepared strip movie by \(0.000808997480\) above its own initial area. The multiplier \(\sqrt{A'_0/A'_t}\) enforces exact area at every time, is one at the initial time, and transfers the radius using
\[
 (.29883199)^2\,23.51 > (.2988265)^2(23.51+.000808997480).
\]
The static tensor budget follows from the prepared \(e'=.000610001\) bound and the recentering calculation above.

The two antipodal endpoint pairs before normalization have the previously proved separation margin; with preparation sufficiently small their rigid-alignment lower bound after normalization exceeds \(.8971149>.3002148(2.988243)\). The terminal volume difference exceeds \(4.49\cdot10^{-6}\) by the same fixed-width endpoint calculation above. Both endpoint areas are below 24 (bound \(A_0\) by a certified raw area times \((1+e)/(1-e)\), and add the strip and preparation). If a rigid placement gives Hausdorff distance \(d\le 1.86\cdot10^{-7}\), the signed-distance inclusion of the bounded sides at \(d<r=.2988265\) and the outward offset Jacobian bound give
\[
 |\Delta\mathcal V|\le 24(d+d^2/r+d^3/(3r^2))<4.465\cdot10^{-6}.
\]
The strict volume margin persists for displacements in a neighborhood of that threshold. Thus the unmarked displacement has the asserted lower bound at the very same terminal time.

## The stronger original tube is certified and transfers to the exactly equal-area movie

For the original T18 physical movie both normal signs are now certified through radius \(.29902\) on every material point and physical time. [Run 48991502824](https://github.com/Rogerhu12/math-research-public/actions/runs/48991502824) at [499f1941](https://github.com/Rogerhu12/math-research-public/commit/499f194118cee2595861635208288d111f54a6e4), job 150686891028, returned 666,662,940 positive leaves and zero unresolved boxes over 288 angular panels and 48 initial time subintervals. All 8,640 initial diameter boxes were retained. The archived original evaluator SHA-256 is `77faa51a987f899722018336b92c9f62f3e7e0267361dfc8d039eed6862d29f2`, the checked evaluator is `903baa143fdf404dabfeead4668f2ded7d6c089e734ecac1c40e165160601d4e`, and artifact 16628511699 has archive SHA-256 `112b11734b62ec59dd54e1ad9e33a1ac78337ab000e493ed8b0aacec11c9dc30`.

The check preserves the original signed support, height, polar limits and time variation tests. In the local focal matrix it uses the already certified bound \(\sqrt{\det G}\,G\ge(1-.000610)^2\sqrt{\det W}\,W\), derived on the very same physical position from the original whole-tensor theorem. The positive and negative normal-radius multipliers are identical in this execution. The checker read all physical data through the original nineteen node positions and their original polynomial in physical time.

For the fixed-width, exactly equal-area movie of the preceding section use its same preparation and registration, taking the preparation close enough to leave radius \(.29901999\). Since
\[
  (.29901999)^2\,23.51
       >(.2990148)^2(23.51+.000808997480),
\]
**the complete equal-area movie has reach greater than \(.2990148\)** and initial diameter below \(2.988243\). Its same terminal marked and unmarked witnesses and its registered static metric bound are preserved. This improves the certified excess of the radius over one tenth of the initial diameter to more than \(0.0001905\) in world length units.

## The 108-span sphere after a fixed insertion and exact area normalization

Use the [108 physical cubic spans with their own 457 ppm certificate](R940-a-closed-sphere-with-a-global-457-ppm-bound-on-108-cubic-time-spans.md). For this sphere \(D_0<2.98818\) and \(R=.298832\). Its [separate initial 53-span section calculation](R940-a-physical-change-on-six-planar-vertices-and-twelve-cylindrical-edges-gives-a-common-flat-neighborhood-throughout-a-closed-thick-motion.md) gives \(B_y-B_x>2.2549336822091\) and the two horizontal intercepts \(1.35870360325031705\) and \(.46159106293042471\), each within \(10^{-16}\). The two physical spheres at the ends exchange the vertical mirrors.

Prepare the reflected cylindrical collars with arbitrarily small uniform position, first-derivative, area and perimeter changes as in the fixed-strip construction. Insert just one physical half-width \(w=10^{-6}\) at the \(y\) mirror for the entire film. The resulting closed family admits one smooth comparison tensor with relative error below .000457001. Its initial diameter is below 2.988183 and its reach exceeds .29883199 at every time. These inequalities have strict room for the preparation and smoothing. The insertion alone changes raw volume between the two ends by more than \(4.50\,10^{-6}\).

Now write \(A'_t\) for the true surface area after this fixed insertion, and multiply the positions at time \(t\) by \(d_t=\sqrt{A'_0/A'_t}\). This is a specified entire family of exactly equal-area embedded spheres. Both large marked changes and the unmarked discrepancy occur at its terminal time. To check this *after* normalization, use \(P_i\) for the two raw perimeters of the vertical mirror at the ends. Its planar tube and the endpoint spectral bound give
\[
 P_i<16.898,\qquad |P_1-P_0|<.007725,\qquad
 j=2w|P_1-P_0|/A_0<6.57\,10^{-10}.
\]
Here \(A_0>23.5488\) is directed on the actual initial JT54. Outward divergence gives \(3\mathcal V_0/(2A_0)<.747045\), and both section areas are below 7.014. The mean-value bound on the volume correction divided by \(2w\) is at most
\[
 \sqrt{1+j}\left(.747045+3w(7.014)/23.5488\right)\, .007725 <.00578 .
\]
Thus preparation can be chosen so that the two exact-area volumes differ by more than \(4.49\,10^{-6}\). For Hausdorff discrepancy below \(10^{-4}\), the one-sided parallel-volume bound at either endpoint gives a volume difference below \(24\delta\): the common area is below 23.55 and the absolute mean curvature integral is bounded by the area divided by .29. Consequently \(\delta_E>1.86\,10^{-7}\). The original half-chord gain exceeds .89711254. Fixed insertion costs at most \(w\), and endpoint area normalization costs less than \(2.98818j\) before an arbitrarily small preparation allowance. The smaller of the final marked lower bounds exceeds \(.3002197D_0^\mathrm{new}\).

With \(e'=.000457001\), the integral of the pre-normalization metric window and symmetric recentering give a smooth static whole-film comparison error below \(2e'/(1+e'^2)<.000914002\). At this stage the unconditional lower bound on the normalized tube is \(.29883199\sqrt{(1-e')/(1+e')}>.29869545\). For the required tenth of the actual new initial diameter there is a stronger, explicit sufficient condition on the **original** JT54 areas,
\[
                    \sup_t(A_t-A_0)<.00215 .
\]
Indeed the mirror perimeter increase contributes less than \(2w(.007725)\) to the pre-normalization area difference, and the preparation can be taken to contribute less than \(10^{-8}\) uniformly. Using \(A'_0>23.5488\), the upper budget allowed by \(.29883199\,d_t>2.988183/10\) exceeds .0021577 before those two deductions. The 457 ppm and the exact-area 914.002 ppm statements above apply respectively before and after the indicated physical scaling. The stronger all-time radius at the tenth-diameter threshold still requires the scalar area-growth estimate or a stronger original tube for this particular JT54.


## The waist and the total area as a joint test and a positive correction

Two of the directed area nodes above are also original cardinal knots of the T18 movie. At \(\theta=12\pi/108\) the actual area is at most \(23.548591122\); at \(30\pi/108\) it is at least \(23.549245806\). At these two knots the true complete horizontal waist has the same length \(P_0=2\pi(1.0477)\exp(x_0)<6.30\). The target \(W\) has that same line element on the waist, since all nineteen knot metrics agree on its tangent there.

Let \(Q=(1+\varepsilon)/(1-\varepsilon)\). On any two sphere positions within a common relative metric window their areas have ratio at most \(Q\). If their registrations preserve the waist as a material curve then their squared waist lengths also have ratio at most \(Q\). The range ratio of \(P_z^2/A\) is consequently at most \(Q^2\). Positive spatial homotheties at arbitrary times leave this ratio unchanged. The two actual knots just given therefore require
\[
 \varepsilon\ \ge\
 \frac{\sqrt{23.549245806}-\sqrt{23.548591122}}
      {\sqrt{23.549245806}+\sqrt{23.548591122}}
 >6.95025549\ {\rm ppm}.
\]
For the movie obtained by making area exactly constant through homotheties, the squared perimeters alone require \(\varepsilon>13.90051099\) ppm under every waist-preserving registration. These are bounds on the original T18 scalar-normalization route. The earlier raw area obstruction allows also registrations that move the waist.

Here is an exact physical correction directed at this particular failure. Give the parent the small cylindrical mirror neighborhoods and flat crossing neighborhoods used above, keeping its raw quarter exchange. Insert fixed half-width \(b=10^{-6}\) on both the \(y\) and \(z\) mirrors. In all formulas below \(A,P_z,P_y\) mean the quantities on this **already prepared and inserted** base. Define
\[
 p=P_z/P_z(0),\quad a=A/A_0,\quad \eta=P_yP_z(0)/(2A_0).
\]
When \(a\le p^2\), insert an additional half-width \(A_0(p^2-a)/(2P_z)\) on the \(z\) mirror and take \(q=p\). When \(a>p^2\), take the only root \(q>p\) of
\[
 q^2=a+\eta(q-p)
\]
and insert \(P_z(0)(q-p)/4\) on the \(y\) mirror. Finally scale all positions by \(1/q\). On the first branch \(P_z\) is unchanged by insertion and area becomes \(A_0p^2\). On the second branch the new waist is \(P_z(0)q\) and the new area is \(A_0q^2\). Both corrected quantities are therefore exactly their initial values for every physical time. The two branches join continuously at \(a=p^2\) if \(2p>\eta\). The initial scaling is one. Both actual strip widths remain positive, including through a branch switch. The cylindrical collars supply a fixed material sphere and a continuous spatial \(C^2\) registration through every time.

For transfer to the whole closed movie an explicit sufficient extra input is \(P_y^{\rm raw}(0)<9.60\). The two-grid value is about 9.167. The static \(610\) ppm comparison would then give \(P_y^{\rm raw}(t)<9.606\). The bound on \(W\) at the actual waist gives \(\sqrt{1-.000610}\le P_z^{\rm raw}(t)/P_0\le\sqrt{1+.000610}\). Insertion adds \(4b\) to each of these two mirror perimeters and \(2b(P_y^{\rm raw}+P_z^{\rm raw})+8b^2\) to area. Using the previously certified initial area and the all-time upper area difference \(0.000634128\) from the [28 directed nodes and one-sided interpolation](./R940-two-positive-mirror-widths-and-a-degree-45-schlafli-primitive-price-both-moments-on-the-whole-degree-eighteen-sphere.md#a-complete-exactly-equal-area-sphere-with-a-second-exact-moment-on-55-certified-time-neighborhoods), the following bounds include arbitrarily small mirror preparation errors with slack:
\[
 .9996948<p<1.0003052,\qquad a<1.0000271,\qquad \eta<1.286 .
\]
At \(q_*=1.00060\) the quantity \(q_*^2-a-\eta(q_*-p)\) is strictly positive throughout this box. The original two-sided radius .29902 gives the prepared and inserted radius .2990199 with room to spare. The final scaled radius would consequently exceed .29884059, while the new initial diameter is below 2.98825. This numerical transfer uses the indicated upper bound on the true vertical perimeter.

The \(y\)-insertion breaks the endpoint quarter symmetry of volume. The paired raw \(y\)-section areas differ by more than \(2.2569\); the two raw \(z\)-sections have equal areas. By the two-plane insertion formula the initial-to-terminal volume difference in the fixed-width base thus has magnitude greater than \(4.513\cdot10^{-6}\), allowing \(4b^2\) times an axial-section difference bounded by 3 and arbitrarily small preparation error. At the endpoints \(p=1\) exactly, and the base area difference is at most \(2.064\cdot10^{-8}\). On the second branch \(q-1=(a-1)/(q+1-\eta)<1.24\cdot10^{-9}\), giving extra half-width below \(2\cdot10^{-9}\). On the first branch the extra half-width is below \(1.65\cdot10^{-9}\). The section areas are below 7.02 and volumes below 14.1 at these endpoints. The extra insertion and uniform scale therefore change the terminal volume by less than \(10^{-7}\). The final terminal gap exceeds \(4.4\cdot10^{-6}\), proving positive unmarked displacement. For the two pairs of axial marks use their central representatives at the inserted crossings. Along the \(x\) axis both insertions leave the \(x\) coordinate unchanged before scaling. The last scale differs from one by less than \(1.24\cdot10^{-9}\), so the original marked gap \(>.897115241073\) still exceeds three tenths of the new initial diameter for both alignment signs at that same terminal time. A full small-strain estimate for these moving strip registrations remains a separate requirement.

A separate physical computation priced the five-support correction of the preceding sections, on T18 and independently on JT54. On 325 clocks the finer quadrature and independent price grid gave maximum absolute discrepancies \(1.02\cdot10^{-8}\) and \(2.00\cdot10^{-8}\) across area, total mean curvature and the three perimeters. All sampled discriminants remained positive. The respective full registered upper eigenvalues reached 1.23481 and 1.39910, and the inner focal radii fell to .28255 and .26234. These are sampled results for two changed bodies. The much smaller registered errors and stronger tubes of their two parent bodies apply to those parents. The archive also reports the original two-grid Willmore energies (half-trace convention), about 31.83–40.79. A sphere with both absolute curvatures equal to \(1/R\) almost everywhere would instead have \(\int H^2 dA=A/(2R^2)+2\pi\) by Gauss–Bonnet. Run 49005460271, job 150731869846, artifact 16635238610, SHA-256 6c4ae72fe95ad4a96e7c3457e24f2f930a62d6fa618dc74d7c640328b76c3311.


## A stronger signed tube and an entire sphere with exactly constant area and waist length

**Proved on the original T18.** [Run 49003436439](https://github.com/Rogerhu12/math-research-public/actions/runs/49003436439), job 150725325703 at [a9d97614](https://github.com/Rogerhu12/math-research-public/commit/a9d97614f63b457de342edba52d294816dfd2382), enclosed 4,132,673,503 positive leaves over all 288 angular panels and 48 initial time subintervals. It retained 8,640 initial radius boxes and returned no unresolved box. The two focal tests use radii .30075 and .302. In the outward-positive sign convention the positive raw second-derivative term tests the inward parallel to .30075, and the negative term tests the outward parallel to .302. The smaller radius alone suffices for the following unsigned conclusions. The same pole limits, signed support and height conditions as in the original proof remain in effect. The original Cartesian evaluator SHA-256 is `77faa51a987f899722018336b92c9f62f3e7e0267361dfc8d039eed6862d29f2`; the checked evaluator SHA-256 is `840d391bc017e5c3ef6ee86ecff7c3204ffb80cae8ca2475dbb8cc7855f6db4d`. Artifact 16639250227 has SHA-256 `001e2f23222bfa3b85ba31e21e8d81f518dc91eb0ac597d7084bd2410f2a90a0`. All geometry applies to this original 19-position degree-eighteen film. In particular its reach is at least .30075.

The above branch construction now yields a full changed physical film with **exact common area and exact common length of the same marked horizontal waist**, without a directed numerical meridian integral. To see this, let \(B\) be the bounded planar domain of the initial \(y\) mirror, whose area exceeds 6.5828 by the directed spatial section calculation. Central symmetry and the original initial diameter put it in a disk of radius \(a<1.49412\). Its boundary inherits planar reach at least .30075: uniqueness of each nearby surface projection and reflection force the nearest point to lie on the mirror. With \(r=.30074\), the planar outer parallel therefore has area \(B+rP_{y,0}+\pi r^2\) (here \(B\) denotes its area as well) and fits in the disk of radius \(a+r\). It follows that
\[
       P_{y,0}\le2\pi a+\frac{\pi a^2-B}{r}<10.82.
\]
Thus all the raw vertical periods in the selected \(y\) direction are below \(10.827\), using the already proved 610 ppm metric. Prepare the three mirrors arbitrarily closely and use the fixed \(10^{-6}\) half-widths on \(y,z\) as in the preceding section. The preceding exact equations now have
\[
 .9996948<p<1.0003052,\quad .9999930<a<1.0000271,\quad \eta<1.46.
\]
For the lower area bound use the [55-node whole-time area enclosure](R940-two-positive-mirror-widths-and-a-degree-45-schlafli-primitive-price-both-moments-on-the-whole-degree-eighteen-sphere.md#both-physical-moments-are-exactly-constant-throughout-the-entire-closed-motion); the change in the two fixed-strip contributions is less than \(3\,10^{-8}\). Since \(2p>\eta\) and at \(q=1.00090\) the least possible value of \(q^2-a-\eta(q-p)\) exceeds .0000141, the physical root always satisfies \(p\le q<1.00090\). The resulting embedded and area-normalized sphere has all-time reach greater than \(.30074999/1.00090>.30047\). Its initial diameter is below 2.98825. The two terminal insertions prior to the final scaling keep the same six marked central axis representatives. At the endpoints \(p=1\), \(|\Delta A|<2.064\,10^{-8}\) on the fixed-width base; the nontrivial endpoint root has \(q-1<1.63\,10^{-9}\), and the extra half-width is below \(2.58\,10^{-9}\). The endpoint insertion and rescaling cost less than \(1.3\,10^{-7}\) of volume, leaving \(|\Delta V|>4.38\,10^{-6}\). The one-sided parallel-volume estimate gives \(\delta_E>1.8\,10^{-7}\) in physical length units. The terminal marked half-chord gain exceeds .89711523, hence both alignment signs exceed \(.30021D_0\) there.

For a single registered metric on this changed family take the initial metric of its prepared fixed-width base as reference. Before the variable width the paired length factor is \(k=\sqrt{1.000610001/.999389999}\). Use the [variable-width Fermi registration](R940-two-positive-mirror-widths-and-a-degree-45-schlafli-primitive-price-both-moments-on-the-whole-degree-eighteen-sphere.md#a-uniform-material-registration-for-a-changing-width) with \(h=.46\). Only one extra width is active at a time. Its \(z\)-branch bound is
\[
 w_z<23.5501[(1.0003052)^2-.9999930]/(2\cdot6.285)<.001157 .
\]
On the \(y\) branch use \(w_y=P_z(0)(q-p)/4\), \(P_z(0)<6.30001\), so \(w_y<.001899\). All final lengths lie between \(1/[kq(1+w/h)]\) and \(k(1+w/h)/q\). Bounding numerator and denominator independently suffices on the \(z\) branch. On the \(y\) branch the upper ratio \([1+(6.30001/(4h))(q-p_{\min})]/q\) increases with \(q\), so both extremes are bounded using \(q=1.00090\). The two squared length limits fit inside \([.98880,1.00770]\), with room for equivariant \(C^2\) material smoothing on the same physical images. Taking the arithmetic midpoint times the reference metric gives a **whole-time, whole-surface relative error below .00948**. A further arbitrarily small smooth approximation of the reference is possible inside that strict bound. The stronger normal radius and the exact two physical invariants belong to the same changed movie; a 1 ppm metric on it remains unproved.

## Five integral quantities on the two actual 649-clock movies

We evaluated the common area, integrated mean curvature and three mirror perimeter equations simultaneously. The input for each movie is its own measured vector \(a_t=(M_t,P_{x,t},P_{y,t},P_{z,t})\) and area \(A_t\). Use the symmetric matrix \(B\) for a signed parallel offset followed by three mirror widths. In this order \(B_{00}=4\pi\), \(B_{0i}=B_{i0}=2\pi\); the width-by-width block has off-diagonal entries four and diagonal zero. With \(u=(z,w_x,w_y,w_z)\), scale \(d>0\), the four linear quantities become \(da+Bu\), and the area becomes \(d^2A+2d\,a\cdot u+u^TBu\). Thus \(J=A-a^TB^{-1}a\) transforms by \(d^2\). Each calculation selects the true branch \(d_t=\sqrt{J_0/J_t}\) in its own measured data, then uses \(u_t=u_0+B^{-1}(a_0-d_ta_t)\). A common offset in the three initial widths makes every measured width strictly positive.

Write \(D_b=D+2|w_0|\), let \(B_i\) and \(C_o\) be the minimum transferred inner and outer radius before adding the common initial parallel \(z_0\), and let \(G\) bound the marked displacement below after accounting for the exchange of mirror widths. The radius is at least \(\min(B_i+z_0,C_o-z_0)\); the initial diameter is at most \(D_b+2z_0\). To maximize the smaller of the radius margin and the marked margin, the rising linear bound meets the first of the two falling bounds at
\[
 z_0=\min\{(C_o-B_i)/2,\ (G-B_i-0.2D_b)/1.4\}.
\]

| Finer quadrature, 649 clocks per movie | T18 | JT54 |
|---|---:|---:|
| Range of measured \(J_t\) | .3396475284 to .3408983200 | .3392934639 to .3408354057 |
| Positive scale \(d_t\) | .9984664309 to 1.0003032258 | .9977354324 to 1 |
| Initial signed parallel | −.00115525171 | −.00070991016 |
| Initial diameter estimate | 2.987804633 | 2.987045491 |
| Transferred radius estimate | .2995293876 | .2979459897 |
| Radius minus one tenth initial diameter | **+.00074892436** | **−.00075855932** |
| Marked displacement minus three tenths initial diameter | +.00074892436 | +.00096113112 |
| Endpoint volume-difference estimate | .00000450680 | .00000450934 |

The coarser independent T18 and JT54 estimates of the radius margin were +.00074941869 and −.00075845050. The largest algebraic residual of the five held outputs was below \(7.2\,10^{-14}\). This residual checks the solution of the five equations for the measured integrals. Quadrature and interpolation errors in the inputs remain separate. For T18 the clearance available to enclose all five functions is about \(7.49\,10^{-4}\) on this choice of widths and signed parallel. JT54 still needs a stronger tube estimate or different physical parameters for this five-quantity construction. Its single-quantity area correction has an independent certificate and budget.

Run **49027373974**, job **150802989847**, artifact **16642251497**. [Physical input and five-quantity computation](https://github.com/Rogerhu12/math-research-public/actions/runs/49027373974)

## A directed five-integral calculation with a single remaining physical input

For T18 the area, total mean curvature and both vertical mirror perimeters have directed data at all 55 clocks of the symmetry half interval. Their physical input files are fixed independently of the horizontal perimeter. For every time write \(a_t=a_0+\Delta a\), \(b_t=B^{-1}a_t\). The numerically stable changes are
\[
 \Delta J=\Delta A-2b_0\cdot\Delta a-\Delta a\cdot B^{-1}\Delta a,
 \qquad d-1=-\frac{\Delta J}{\sqrt{J_t}(\sqrt{J_t}+\sqrt{J_0})}.
\]
The initial data give \(0.33975394<J_0<0.33999185\). For the five lower bounds on the two parallel radii and three strip increments use \(f=s\,d+m(d\,b_{t,i}-b_{0,i})\), with \((s,m,i)=(.30075,-1,0),(.302,1,0),(0,-1,1),(0,-1,2),(0,-1,3)\) respectively. For fixed initial data its derivatives in the five physical quantities are
\[
 f_A=-d(s+m b_{t,i})/(2J_t),\qquad
 f_{a_j}=-2b_{t,j} f_A+md(B^{-1})_{ij}.
\]
The certificate evaluates each \(f\) at the central time data in a cell, then bounds the increment using these derivatives on the entire data box. This preserves the contributions to \(d\) and \(b_t\) coming from the same physical integral. At 4,096 clock intervals the enclosures include the signed interpolation errors for the complete moment and mirror profiles. [Directed data](../computations/20261212-physical-t18-moment-and-meridian-intervals-for-the-five-integral-calibration.json) and [interval certificate](../scripts/r940_price_the_five_integral_calibration_on_correlated_physical_time_intervals.js)

For an explicit sufficient window, supply \(|P_z(t)-P_z(0)|\le .0001000\), with \(P_z(0)\in[6.29107567656\pm10^{-10}]\). The horizontal-length-window option gives \(d\in(.99750981,1.00141285)\) and the following lower enclosures before adding the initial offsets.

| Inner radius | Outer radius | Change in \(w_x\) | Change in \(w_y\) | Change in \(w_z\) |
|---:|---:|---:|---:|---:|
| .30029464717 | .30000460392 | −.00073466759 | −.00071263588 | −.00162216376 |

Choose initial widths \((.000738,.000738,.001626)\) and signed initial parallel \(z_0=-.0011767\). All widths stay positive. The resulting initial diameter is below 2.989751 and the all-time symmetric radius exceeds .29911793. Both marked changes at the terminal time exceed \(0.3D_0+.00014295\). The endpoint volume difference exceeds .00001437. For its sign, the two terminal horizontal half-width increments are opposite and equal in magnitude to \(|P_x(0)-P_y(0)|/4\). The common normal offset has returned to its initial value. The initial cross-section difference exceeds 2.2569. The interval certificate includes the signed parallel correction, pairwise rectangle terms and triple insertion in the endpoint volume. These strict margins admit the small equivariant collar preparation and material smoothing described above.

This sufficient window covers one scalar physical input. The independent 649-clock profile ranges from 6.29086920 to 6.29128945, so that direct window is too small for the sampled T18 values. The certificate also accepts the actual degree-36 cosine coefficients of the horizontal waist energy. In that mode the waist error is its energy-minus-length slack and variation over the clock cell. The full sign and time dependence of the energy enter the same five derivatives. The directed waist-energy input is needed to decide the actual five-integral motion at these thresholds.

## The exactly equal-area joint cubic movie keeps its required tube and a 491.70 ppm static tensor

For the physical JT54 on the original 108 cubic pieces, the complete directed time and material integral now gives
$$
       |A_t-A_0|\le .00081663,\qquad 23.548006\le A_t\le23.549640 .
$$
This discharges the .00215 hypothesis for the fixed $y$-mirror insertion of half-width $10^{-6}$ above. On that prepared, inserted and then exactly area-normalized closed sphere, throughout the motion,
$$
 D_0<2.988183,\quad \operatorname{reach}>.29882680>.1D_0,\quad
 (1-.00049170)g<G_t<(1+.00049170)g .
$$
The metric $g$ is the smooth fixed comparison of the prepared insertion. The terminal marked discrepancy is greater than $.3002197D_0$ and the terminal unmarked Hausdorff discrepancy is greater than $1.86\cdot10^{-7}$ in physical length units. Both use the actual normalized endpoint calculation above. In particular this movie removes the registration-independent raw area obstruction of 9.096486 ppm, though the one-ppm full tensor bound remains open.

The area calculation used the same 54 forward physical-time cubics, the same Cartesian parent at the four physical fractions, the same exact dyadic position correction with SHA-256 90a4a9579dbff823814138fed2141abf775858b41328a910ca4a2da1c47032ef, and the established 457 ppm full Gram enclosure. The other 54 cubics follow by the original exchange symmetry. In each of three blocks of 18 forward spans, all 120 quarter-angle panels and the full radial chart were integrated using 250,304 spatial subrectangles for the weight. The time integrals are bounded using the seven Bernstein controls of the degree-six Gram on every span, with three rounds of de Casteljau subdivision; the interior times are included. The reported weight spread is below .629380728. Its normalization already includes the half-trace and the eight physical octants. For one time the frozen weight costs at most $e$ times this number, less than .000287627. In comparing two times both costs enter, for a total less than .000575254. The frozen weights and seven genuine Gram controls from the run can be reused: its reported interval $[\pm .000529]$ expands by one additional .000287627. The half-trace versus determinant slack was already included in that reported interval. This corrects the earlier 479.48 ppm statement. The [corrected evaluator](https://github.com/Rogerhu12/math-research-public/commit/a2a9d59275b4fe0570096bd1d171879156dee1ab) charges both times. [Area evaluator](https://github.com/Rogerhu12/math-research-public/blob/aba387257ebb34d3b8adc35aa042fd15948f205c/topics/visible-flex-new-mechanism/scripts/r940_integrate_all_time_gram_energies_on_the_108_joint_cubic_sphere_spans.py) and [completed full-interval run](https://github.com/Rogerhu12/math-research-public/actions/runs/49028235221), job 150805775684, archive 16651711525, ZIP SHA-256 8c092bd9769f1ccec5a93dd1305d999b0ebd4867ac0f59fcbf1b8c46f89d8214.

For the actual inserted movie use its own areas $A'_t$, with $A'_0>23.5488$. The raw vertical perimeter changes by less than .007725 in either direction, by the raw fixed metric and the upper perimeter bound above. The contribution of the fixed strip to the area change is at most $2\cdot10^{-6}(.007725)$. Choose preparation and registration as above with additional absolute area-change error below $2\cdot10^{-8}$. Thus $|A'_t-A'_0|<.00081668$. If $d_t=\sqrt{A'_0/A'_t}$,
$$
 \frac{23.5488}{23.5488+.00081668}<d_t^2<
 \frac{23.5488}{23.5488-.00081668}.
$$
Multiplying the lower square root by .29883199 gives the stated radius. Multiplying these two bounds by $1-.000457001$ and $1+.000457001$ gives an absolute relative error below .000491699 against the same static tensor. The displayed 491.70 ppm leaves room for rounding.
