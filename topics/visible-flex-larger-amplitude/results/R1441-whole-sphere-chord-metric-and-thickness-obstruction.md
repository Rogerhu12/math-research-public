# R1441 — A whole-sphere scalar chord metric with three actual inputs and a strict thickness obstruction

Use the common dimensionless time \(0\le t\le1\). The claim concerns a smooth, time-independent metric \(g\) and a genuine single-valued scalar \(u\) on a sphere. They satisfy
\[
 \det_g\nabla_g^2u=K_g(1-|du|_g^2)
\]
at every point. On each of three prescribed open sets these are the actual induced metric and the difference of endpoint squared radii of a specified Euclidean movie with \(c=1\). This first scalar coefficient includes all its global signed curvature moment constraints. A second scalar giving a Euclidean movie throughout the intervening annuli is still required.

**Positive and negative disks.** Use the Cartesian disk embeddings, normal, center translations, and \(A,B,D\) polynomials of R1438. Their identities are \(dA^2+dB^2-e\,dD^2=4(1-ed)^2(dx^2+dy^2)\), \(d=x^2+y^2,\ D=2(x^2-y^2)\). Up to its spatial constant the coefficient of \(\lambda\) in the squared radius is \(P A-Q B-2D/3\); the affine constant is \(Q^2-P^2\), and the quadratic coefficient is \((P^2+Q^2-4/(9e))/2\). Use **these new parameter laws**:
\[
 e=1:\quad P=\sqrt{53}/6,\quad Q=\sqrt{107}/6,\quad\lambda=(t-1/2)/2;
 \qquad e=-1:\quad P=Q=0,\quad\lambda=3+3(t-1/2)/2.
\]
Use the real placement \(F-o_\lambda\) from R1438, always relative to the same Euclidean origin. The coefficients per \(t\) are both exactly \(c=1\); the endpoint differences including their constants are
\[
 u_+=3/4+(P A-Q B)/2-D/3,\qquad u_-=2-D .
\]
On \(d\le10^{-4}\) both disk embeddings and their upward supports are regular throughout time: \(\|E\|<2,\ 0<\sigma<2.1,\ W> .9995,\ |N_{\rm hor}|<.041,\ N_z>.9991\). Their actual vertical coordinates exceed .63, and the horizontal displacement has norm below \(1.25\sqrt{40/9}+.021<2.66\); hence their supports exceed .51. Positivity of the horizontal differential \(2k I-4TT^t\) makes the projections injective.

Put \(k_0=\sqrt{10}/3,\ M=\sqrt{40/9}\) and denote the planar rotation of \((A,B)\) with components \(A_0=(P A-Q B)/M,\ B_0=(Q A+P B)/M\). Introduce **auxiliary**, global ambient coordinates \((X,Z,Y)\). The first donor maps to
\[
 X=B_0,\quad Z=3/4+k_0 A_0-D/3,\quad Y=Y_p+k_0D-A_0/3.
\]
With ambient form \(dX^2+dZ^2-dY^2\) its metric is exactly the positive donor metric and \(Z=u_+\), since \(k_0^2-1/9=1\). The negative disk maps into the positive-sign form \(dX^2+dY^2+dZ^2\) by \((X,Y,Z)=(A,B,2-D)\), and \(Z=u_-\).

**Reference sphere and third patch.** Set
\[
 R={5/4\over1-1/\sqrt{11}},\quad Z_c=2-R,\quad Y_p=R\sqrt{10/11},\quad
 Z_s=Z_c-R/2,\quad Y_s=\sqrt3R/2,\quad x_s=1/3 .
\]
Thus \(1.78<R<1.80\). Start with the ordinary sphere \(X^2+(Z-Z_c)^2+Y^2=R^2\). In the ambient metric below, it is a material model. The upper sheet at \((X,Z)=(0,3/4)\) has value \(Y_p\) and slope \(Y_Z=-1/\sqrt{10}\), the same first jet as the positive donor. At \((X,Z)=(0,Z_s)\) the slope is \(1/\sqrt3\).

On the third material sector take the actual R1440 family at scale \(\mu=3,\ t_m=Z_s/3,\ d_t=1/3\), with physical parameter \(t_m+(t-1/2)/3\). Its coefficient is 1, its true scalar is \(Z=3(3x-1+t_m)\), and its true induced metric is \(9[9(1-x)dx^2+4x^3dq^2]\). Its auxiliary realization on the negative-sign sheet is
\[
 X=6x^{3/2}\sinh q,\qquad
 Y=Y_s+6x^{3/2}\cosh q-2/\sqrt3 .
\]
Indeed \(dX^2-dY^2=36x^3dq^2-81x\,dx^2\). At \(x=x_s,q=0\) the projected center \((0,Z_s)\), graph value and first derivatives agree with the sphere. On this entire patch \(K<0,\ |du|^2>1\). In particular the negative supercritical mass is carried by actual Euclidean states. The material rectangle \(|x-1/3|\le .0025,\ |q|\le .013\) is legal throughout time: \(-.40<t_{\rm physical}<-.05,\ 1-t_{\rm physical}-2x>.37\), and the R1440 support formula is positive. Its projected radius is below .029 since \(|Z-Z_s|\le.0225,\ |X|<.016\).

**Literal cutoff and quantitative chart control.** Use radial distance \(v\) in the respective horizontal projection planes. Keep each donor graph for \(v\le.032\) and the reference sheet for \(v\ge.06\), with weight \(\chi(v)=B((v-.032)/.028)\). To define \(B\), convolve the nonincreasing continuous ramp equal to 1 on \((-\infty,1/20]\), affine on \([1/20,19/20]\), and zero on \([19/20,\infty)\), with the normalized even bump proportional to \(\exp[-1/(1-(25s)^2)]\) on \(|s|<1/25\), zero outside. Thus \(0\le B\le1,\ |B'|\le10/9\), with constant open end collars. All higher derivatives exist and are bounded; for order \(n\ge1\) a literal bound is \((10/9)(.028)^{-n}\|\beta^{(n-1)}\|_{L^1}\) for the radial cutoff. Radial distance is only differentiated away from \(v=0\). The changed surface is \(C^\infty\) across all chart seams.

The following estimates use finite radii, not a limit of smaller and smaller grafts.

* On the source disk \(\sqrt d\le.04\) the cubic part of \((A,B)\) has derivative norm \(2d\) (a scaled conjugate cubic). The positive projection \((B_0,k_0 A_0-D/3)\) differs in derivative from its linear part of smallest singular value 2 by at most \(2k_0(.04)^2+4(.04)/3<.057\). Chord integration gives inverse Lipschitz constant \(1/1.94\) on its image and injectivity. Its image contains the entire .06 disk by degree about every point there, since its boundary stays at distance \(>.0776\), and the linear homotopy has the same bound. The source donor \(\sqrt d\le.01\) maps inside .022, hence is retained exactly. The positive graph differs from its tangent \(Y_p-(Z-3/4)/\sqrt{10}\) by \(3D/\sqrt{10}\). On this projection its absolute height difference is at most \(.51v^2\), its gradient difference at most \(1.02v\). For the spherical reference, \(Y/R\ge\sqrt{1-(1/\sqrt{11}+.06/R)^2}>.94\) on this disk; hence its graph Hessian norm is at most \(1/(R(.94)^3)<.68\). Its discrepancies from the same tangent are at most \(.34v^2,.68v\). The interpolated gradient norm is at most \(1/\sqrt{10}+1.02(.06)+(10/9)(.51+.34)(.06)^2/.028<.50\).
* Near \((0,Z_s)\), the third graph is \(Y=Y_s+\sqrt{b(Z)^2+X^2}-2/\sqrt3\), \(b=6x^{3/2},\ x=1/3+(Z-Z_s)/9\). Here \(b>1.10,\ |b'|=\sqrt x<.584,\ |b''|=1/(18\sqrt x)<.10\). The norm of the graph Hessian is bounded by \((1+.584^2)/1.10+.10<1.33\), using the Hessian of the Euclidean length of \((b,X)\). The reference has \(Y/R\ge\sqrt{1-(1/2+.06/R)^2}>.845\) and Hessian norm \(<.94\). Thus the interpolated gradient is bounded by \(1/\sqrt3+1.33(.06)+(10/9)(1.33+.94)(.06)^2/(2\cdot.028)<.83\).
* The negative disk projects by \((A,B)\) onto the \((X,Y)\) plane. Its differential perturbation from \(2I\) is at most .0032 on \(\sqrt d\le .04\); the same chord and degree argument covers the .06 disk and maps the full .01 original disk inside .021. Its interpolated \(Z\) graph stays in a region with the ordinary Euclidean ambient form. For example \(|D|\le 2(.06/1.99)^2<.002\), the reference's distance to \(Z=2\) is at most \(.06^2/(R+\sqrt{R^2-.06^2})<.0011\), and the lower sheet there lies below \(-1.55\). The two upper-\(Y\) edits have disjoint \(Z\) intervals away from the negative edit. Each of their upper values remains positive, away from its untouched lower sheet. The resulting closed auxiliary sphere is smooth and embedded.

**The fixed metric through the ambient change of sign.** Let \(J(Y)=2B((Y/R-.73)/.10)-1\) with the same smooth, normalized ramp. Restrict \(dX^2+dZ^2+J(Y)dY^2\) to the sphere just constructed. All three preserved donors lie in their prescribed constant-sign regions. Indeed the first two upper-sheet edits have \(Y/R\ge\sqrt{10/11}-.50(.06)/R>.83\) and \(Y/R\ge\sqrt3/2-.83(.06)/R>.83\), respectively. The third (positive ambient) location has \(|Y|\le.06\). On unchanged upper sheets with \(Y/R\ge.73\), \(|\nabla_{(X,Z)}Y|\le\sqrt{1-.73^2}/.73<.94\). On the edited upper sheets the respective bounds are .50 and .83. Since \(J\ge-1\), the induced metric is positive everywhere, with a smallest eigenvalue \(>1-.94^2\) relative to the graph projection in all three relevant upper regions. Elsewhere the ambient form is Euclidean. These estimates explicitly include the whole set \(J=0\).

On \(J\ne0\) use the local ambient coordinate \(Y_*=\int\sqrt{|J|}\,dY\). The ambient metric is flat with either signature, and \(\partial_Z\) is a unit spacelike parallel vector; the tangential derivative of its height is \(\nabla Z\). If \(\nu\) has ambient square \(\epsilon_N=\pm1\), the Gauss and height formulas give
\[
 \det_g\nabla^2 Z=K_g\,\epsilon_N\langle\partial_Z,\nu\rangle^2
                 =K_g(1-|dZ|^2).
\]
The exceptional set \(J=0\) is one regular horizontal circle since the ramp is strictly decreasing in its central range. Continuity extends the identity there. Equivalently in any graph \(Y=f(X,Z)\) put \(A=1+J|\partial f|^2\). Then
\[
 K_g=[J\det D^2f+\tfrac12J' \operatorname{cof}(D^2f)(df,df)]/A^2,\qquad
 \nabla_g^2 Z=-f_Z [J D^2f+(J'/2)df\otimes df]/A.
\]
These regular formulas are also a direct check through \(J=0\).

The three different Euclidean laws agree with the very same \(g,\ u=Z,\ c=1\) wherever they have been prescribed. They impose further values of \(w_0=|F_0|^2/2\) on those pieces. To finish the physical construction one must solve \(E(w_0)=0\) and its linear-in-time coefficient
\[
 \operatorname{cof}_g(\nabla^2u):\nabla^2 w_0+2K\langle du,dw_0\rangle
 =\Delta u+2K(u-1/2)
\]
on the same whole sphere with the true traces, then prove positive support, whole-time thickness, and both displacement conditions on the resulting single family. The auxiliary ambient embedding supplies neither an initial Euclidean solution nor any of those global geometry conditions.

**The narrow cutoff precludes the final thickness at this particular fixed metric.** This concerns the specified graph, and is useful when choosing the width of the next input. Put \(s=.0586,\ (X,Z)=(s,Z_s),\ b_0=2/\sqrt3\). The two third-patch sheet values differ by
\[
 \Delta=s^2[(\sqrt{b_0^2+s^2}+b_0)^{-1}
 +(Y_s+\sqrt{Y_s^2-s^2})^{-1}]>.00256,\qquad 0<\Delta_X<.09.
\]
The cutoff argument equals .95. By the normalized even kernel and its support, \(0\le\chi<.05\), \(\chi_v=-5/(9\cdot.028)\). Its second derivative here is \(\beta(0)/(.90\cdot.028^2)>17715\) since \(\beta\) has support of length .08 and a strict maximum at 0. At this point both unmixed \(XX\) graph Hessians exceed \(-.66\). The donor \(ZZ\) Hessian is at most \(.1+(.584)^2 s^2/b_0^3<.101\) (differentiate \(\sqrt{b^2+X^2}\)); the reference \(ZZ\) Hessian is at most \(-1/R\). Since \(v_Z=0\) and \(v_{ZZ}=1/s\),
\[
 f_{XX}>-.66-2(19.842)(.09)+17715(.00256)>41,\qquad
 f_{ZZ}<.05(.101)-.95/R-19.84(.00256)/s<-1.38 .
\]
The ambient sign is \(-1\) here, and \(0<1-|\partial f|^2\le1\), so \(K>56\).

For a hypothetical embedded initial Euclidean sphere of diameter \(D_0\), reach at least \(\tau=.1D_0\) gives a disjoint two-sided tube for \(-\tau<t<\tau\). Its volume is \(2\tau A+(8\pi/3)\tau^3\) by the parallel-layer Jacobian and Gauss–Bonnet. Its diameter is at most \(D_0+2\tau\); the Euclidean isodiametric inequality gives \(A\le(107/75)\pi D_0^2\). Here the unmodified \(Y\le-R/2\) round cap has area \(\pi R^2\), so \(D_0>1.48\), while the same reach bound forces both principal curvature magnitudes at most \(10/D_0\). This is incompatible with \(K>56\). Therefore the narrow-graft input cannot carry a Euclidean sphere meeting the required thickness. This geometry test depends on the entire metric choice; the exact R1440 sector and the sign-changing scalar construction remain available for other choices.

**Cold evaluation.** Run `node three_patch_chord_metric.js`. The cutoff is defined by the exact smooth convolution above; the reader evaluates its few scalar quadratures by Simpson's rule and obtains exact implicit first and second graph derivatives up to its numerical arithmetic. The 40 radial subdivisions by 96 directions returned maximum graph-coefficient residual \(6.822\,10^{-13}\) on the two upper grafts and \(1.777\,10^{-15}\) on the unmodified upper sphere sample, minimum upper graph determinant .52749864, and maximum corrected upper slope .68738735. On the retained third disk the sampled maximum \(K=-.185567\) and minimum \(|du|^2-1=.4921661\). The negative-disk metric is checked analytically as an ordinary Euclidean graph above. A separate 80-radius, 32-angle pass found \(K\in[-50.925,161.555]\) on the positive graft and \([-49.462,324.664]\) on the third graft; these are sampled ranges. The single-point and all-time impossibility estimates above are independent of those samples.

## Independent complete review

Root independently read the entire source and proof, checked the exact graph placements, the finite-chart positivity bounds, the two unsolved equations for w0, and the single-point curvature/tube obstruction. Both original40×96 and80×32 finite budgets were rerun without reducing their domains. The first returned donor residual6.821210263296962e−13, reference residual1.7763568394002505e−15, minimum Gram determinant.5274986411693432 and maximum corrected slope.6873873426465291; the two sampled curvature ranges were[−50.924717889618265,161.5546624675261] and[−49.46135096184288,324.663452371635]. These numerical diagnostics do not certify the exact convolution. The analytic derivative and tube estimates above prove that this same narrow-graft metric cannot satisfy the topic thickness requirement. A wider or otherwise changed metric is a new physical input, with its own remaining w0 and geometry obligations.
