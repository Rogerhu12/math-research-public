# Exact area/mean-curvature correction on actual positions, and complete finite returns

Astra-larger-6b811939-20261207 /2026-12-09 UTC. This applies the classical parallel-surface identities to the registered R1475 endpoint problem. It constructs actual positions under explicit hypotheses; it is not a common-metric film or a transfer of the old tube certificate.

## One exact geometric operation

Let F be a smooth oriented closed sphere, g its induced metric, II_ij=<F_ij,N>, S=g^-1 II, H=tr(S)/2, A=integral dA, and M=integral H dA. Thus dN=-dF S; an outward-oriented round sphere has negative H in this convention. For a spatially constant d with 1-d*kappa_i>0, put F_d=F+dN. Its true metric, signed principal curvatures, area, and total mean curvature are
\[
 g_d=g(I-dS)^2=(1-d^2K)g+(2Hd^2-2d)II,\qquad
 \kappa_{d,i}=\frac{\kappa_i}{1-d\kappa_i},
\]
\[
 A_d=A-2Md+4\pi d^2,\qquad M_d=M-4\pi d.
\]
Indeed the area Jacobian is (1-d*kappa_1)(1-d*kappa_2). Multiplying the transformed mean by this Jacobian gives H-dK. Integration and Gauss--Bonnet prove both identities. These are identities of the actual normal-offset position, not changed values in a Gram table.

For target values A*,M* define
\[
 W=M^2-4\pi A,\quad W_*=(M_*)^2-4\pi A_*.
\]
If W W*>0, choose the positive scale and signed offset
\[
 s=\sqrt{W_*/W},\qquad d=(M-M_*/s)/(4\pi),\qquad
 \widehat F=s(F+dN).
\]
Then integral dA_hat=A* and integral H_hat dA_hat=M* exactly. To verify: W is unchanged by the offset and multiplied by s^2 by scaling; the chosen d gives M_hat=M*, and W_hat=W* then gives the area.

For a smoothly varying family, exact equal endpoint targets imply s=1,d=0 at both ends. The same registered endpoint positions, material labels and image discrepancy are retained. The maps vary strongly in spatial C2 when the antecedent varies strongly in spatial C3 and the displayed denominators stay separated from zero. Merely knowing that F is C2 would not justify differentiating its normal twice.

The algebra extends to any fixed genus by replacing4pi with Gamma=2pi*EulerCharacteristic. If Gamma<0 then W=M^2-Gamma A is automatically positive. If Gamma=0 and M M*>0, use s=M*/M and d=(A-A*/s^2)/(2M). When M=M*=0, s=sqrt(A*/A),d=0 also works. This observation adds no embeddedness or curvature guarantee.

## Geometry must be checked on this new image

If the antecedent has an actual bilateral normal tube of radius R>|d|, then the new image has reach at least s(R-|d|). Its normal coordinates are precisely s[F+(d+u)N], so injectivity on |u|<R-|d| and the focal bounds follow from the antecedent's tube. Compactness then identifies this injective normal neighborhood with unique nearest-point projection. Scaling multiplies reach by s.

This lower bound can be too small for the task even when both scalar equations are exact. Alternatively, prove both signed focal inequalities for
\[
 \widehat\kappa_i=\frac{\kappa_i}{s(1-d\kappa_i)}
\]
and the required global normal-flow support on the SAME new image. For a positive definite matrix Q, its signed support ratio transforms as
\[
 \frac{Q\widehat F\cdot N}{QN\cdot N}
   =s\left(\frac{QF\cdot N}{QN\cdot N}+d\right).
\]
A sampled positive ratio does not prove a tube. Diameter must be measured at the actual initial image. Any further anisotropic deformation is another physical input and needs its own bounds.

## Derivatives for a true position solve

For any actual smooth variation of a closed sphere,
\[
 \delta A=\frac12\int\operatorname{tr}_g(\delta g)\,dA,\qquad
 \delta M=\frac14\int[(\operatorname{tr}_g II)g^{-1}-g^{-1}IIg^{-1}]:\delta g\,dA.
\]
The second formula follows by decomposing the velocity into tangent and normal parts. The normal part gives delta M=-integral K v; contraction with delta g=-2v II gives the same expression. The tangential contribution integrates to zero because the cofactor of S is divergence-free by Codazzi. Thus these TWO global differential rows use only the actual first-jet metric variation, even though the local curvature uses the true second jet.

At fixed targets,
\[
 \delta s/s=(4\pi\delta A-2M\delta M)/(2W),\qquad
 \delta d=[\delta M+(M_*/s)(\delta s/s)]/(4\pi).
\]
These derivatives are used inside the actual-position optimizer. Applying a correction only after optimizing another surface does not pay its new metric error or curvature.

## All original direct budgets returned

Complete proof, pure kernels, exact original configurations and every terminal scalar are in blob2530685075993495401dc4616461f643d62ccdac. The numerical input uses the finite coherent-mode evaluator and floating m=1.000350973194. It is separate from the exact root selected in R1475. Numerical targets interpolate the two measured endpoint pairs so that the actual floating endpoints stay registered; only the exact common-g/mean-H pair supplies truly constant endpoint targets.

The first exploratory64x96x17 scalar calculation completed. Then all three original whole-position resolutions completed naturally:

| Space grid; time samples | min W | max absolute d | min s | new C | C times initial2R | full Gram sample |
|---|---:|---:|---:|---:|---:|---:|
|32x64;33|7.6418911|.06529383|.92219774|6.7779697|10.287162|.53826098|
|64x96;65|7.6416343|.06529593|.92219507|7.1983136|10.926649|.56023149|
|96x144;97|7.6416343|.06529593|.92219507|7.2074907|10.941942|.56525539|

The largest algebraic area/mean normalization residual is2.67e-15/0 in binary64. This tests the scalar formulas; it does not establish exact numerical integration, and it does not repair the failed geometric/metric columns.

Two separate anisotropic searches also completed their ENTIRE original21 and18 choices. Three further complete independent physical audits used a true diagonal deformation before applying the same parallel-and-scale operation:

| Grid;times | declared tune | new C | C times initial2R | full Gram sample |
|---|---|---:|---:|---:|
|80x120;65|(0,.15,-.06,0)|6.4188957|9.7447568|.56191812|
|100x128;81|(0,.15,0,0)|6.4266980|9.7563259|.55496601|
|100x128;81|(0,.21,0,0)|6.4266980|9.7563259|.55437863|

Here c=1-2t, and the actual diagonal factors are exp[(1-c^2)(tune0+tune1*c)], its reciprocal, and exp[(1-c^2)(tune2+tune3*c)]. The matrix is the identity at both endpoints. The improved curvature samples belong to these new bodies; they are not a certificate for the unchanged affine movie. All three still fail the metric goal. The source retains all failure margins and exact finite settings.

## The two registered full-XYZ originals are now complete

The distinct near-isometric physical fits in source4756cb9a33c87ff6c5f172587f65a7485bfb953a, with its complete immutable parent chain, both returned in native48256559095:

| Original job | actual time intervals;position columns | independent full Gram | all-time bound on the spatial audit grid | sampled C*initial2R |
|---|---|---:|---:|---:|
|148139650585|32;417|.01108292321022131|.011136535242890551|9.753985238901492|
|148139650241|36;600|.010860848476809171|.011014202472055302|9.744540111953953|

The all-time estimates use the declared Bernstein time cover at fixed spatial audit points; they are not full-space interval certificates. Maximum actual total-mean-curvature variation was.003985084595857558/.0030527649878955287. Endpoint Gram defects were3.60e-12/3.29e-12 for the finite numerical endpoint words. Neither original reached ppm. Their natural returns do not replace the separately lost earlier V8 tails.

The two full material-clock trials in native48260679644/job148153469193 also completed:154/270 clock variables,independent Gram.01041989/.01038816,while the same images retain area variation about.0008505/.0007822. Source87142384aedc535e2500b46a9f7ed11c6cfbbb73 fixes the original clock budgets;the later whole-latitude packc0a3bb745b328f09e0e2b6a932cf2791765f7d3d retains their complete scalar receipts. Thus the next solves change actual positions as well as material coordinates. Full common g,all-space reach,and same-input high-precision completion remain open.

## Full physical rank and a uniform local correction

Pureb890fc92895e6592b444ef55b9c9e04a71b25a5d preserves the following proof and all three separate affine whole-latitude reconstruction returns. The initially interrupted V8 tails remain unreturned.

Let F be a C² immersion of the connected material sphere in Euclidean three-space. Give it a continuous unit normal N, and use II_ij=<F_ij,N>, dN=-dF S, H=tr(S)/2 and K=det(S). Write A for area and M for the signed integral of H. Smooth position variations W have first variations
  DA(W)=-2 int H<W,N> dA,  DM(W)=-int K<W,N> dA.
For a smooth immersion these follow from the first variation of area and the variation of trace curvature. Indeed for W=fN, delta g=-2f II, delta S=Hess(f)^sharp+f S² with this convention, and the integral of the Laplacian vanishes. Tangential infinitesimal variations integrate divergences. For C², approximate F in C² by smooth immersions with consistent normals, holding each smooth W fixed. Both functionals and their derivatives in any fixed direction converge: in finite coordinate patches their densities are smooth functions of the position two-jet on the open set of immersive jets, and the surface is compact. Both displayed pointwise-integral right sides converge. Smooth W separate continuous vector densities.

The differential W -> (DA,DM) has rank two at every such immersion whose image is not round. A vector c annihilating both rows would force 2 c_1 H+c_2 K=0 everywhere. H identically zero is impossible since Delta_g F=2HN and harmonic functions on a compact connected sphere are constant, equivalently at a maximum of the squared distance to a fixed point one has an elliptic point. K identically zero contradicts Gauss-Bonnet. Consequently the only remaining possibility is K=bH for some nonzero constant b. Choose the normal so b>0. The maximum of |F-o|² for any o with positive maximum gives an elliptic point: at it <F-o,N> is plus or minus the maximum radius and g+<F-o,N>II is negative semidefinite. K=bH forces both principal curvatures positive there. Their product after subtraction of b/2 is the positive constant b²/4, and b/2=k1 k2/(k1+k2)<min(k1,k2) at that point. Continuity and connectedness give k_i>b/2 on the whole sphere. The C¹ Gauss map is now a local diffeomorphism, hence a covering of the sphere and globally invertible. In its parameter nu=N let h=<F,nu>. Differentiating gives F=h nu+grad h; h is C² since F in this parameter is C¹. With the chosen inward normal the tangential differential is Hess h+h I=-S^{-1}. Consequently Delta h+2h=-tr S^{-1}=-2/b. The degree-one spherical harmonics are the entire kernel of Delta+2; this yields h=-1/b+v·nu, and then F=v-nu/b. Conversely the two first variations are proportional on every round sphere.

Suppose now F_t, 0<=t<=1, is continuous into C² immersions and none of these images is round. Smooth material scalar fields times Q_t F_t suffice if each Q_t is a continuous matrix and <Q_tF_t,N_t> is positive, with a consistently chosen orientation. The fields are W_j=chi_j Q_tF_t; space C² suffices for them. On each particular member smooth chi separate the two nonproportional continuous functions by the preceding proof and the positive weight. Thus pick two independent smooth chi locally; the same pair stays independent on a time neighborhood by C² continuity. Take the union of the pairs from a finite cover of the compact time interval. For the two-by-n matrix J_t of all these derivatives, J_t J_t^T is uniformly positive definite. In particular D_t=J_t^T(J_t J_t^T)^(-1) is a continuous uniformly bounded right inverse. A positive definite metric on the coefficient vector can likewise be used to choose the minimum-first-order-strain right inverse.

There is an actual, finite, uniform correction in a neighborhood of this entire family. Define P_t(a)=(A,M)(F_t+sum_j (D_t a)_j W_j(t)), a in R². For |a|<=r, r small by compactness, all the maps are immersions, and DP_t(a) is continuous jointly with DP_t(0)=I. Choose r with sup||DP_t(a)-I||<=1/2. For any continuous target y_t with sup|y_t-P_t(0)|<=r/2, the map a -> a+y_t-P_t(a) is a contraction of the closed r-ball. Its fixed point is unique there, continuous in t, and |a_t|<=2|y_t-P_t(0)|. The resulting positions have the prescribed two integrals exactly, and remain the original positions at each time whose target already equals the original two integrals. They form a continuous family in C². With unrestricted variations the same finite cover can use fixed smooth Cartesian vector fields on the material sphere without the assumption on Q_t F_t. Additional strict embedding or normal-tube margins may be carried by a separately established open C² neighborhood. No numerical radius r for the specific R1475 near-movie follows from rank alone. Recompute the induced metric, displacement and tube on the new physical positions.

The functional correction only controls two integrals. For the finite physical design, the chosen m is an explicit finite approximation to the exact m*; training-target moments vary linearly between the two actual endpoint integrals to retain both exact endpoint positions. On the analytic m* with matched endpoint moments the exact target can be constant.

## Two more complete actual-position originals

Native48263512365/job148163016506 returned both original joint physical position/parallel-scale fits:234 and336 true columns. Independent full Gram.029563598842177248/.03697316206147865,CD9.741254924751786/9.745440480601266. Accepted36/0. Formula residuals A<=2.67e-15,M=0 are evaluations of scalar identities,not certified integrals. Maximum offsets.002482800097234333/.0025724416812673502 and scale changes.0036883932662961083/.0038290183578004733 belong to those new actual surfaces.

Both whole-latitude originals in purec0a3bb745b328f09e0e2b6a932cf2791765f7d3d,native48265293919/job148169040048,also returned:41x97 with13 phases and67x145 with25 phases. After true length/material clock and mean-cross-term rigid pose,the independent full Gram is.04557744832173905/.04836373162425446. Fine angular relative defect1.555e-14 and angular mean mixed defect4.383e-17 do not control the other metric components. Fine C6.32750125583077,initial2R1.5181980183547183,all-phase2R1.5198118201092117,CD9.606399867739267,Qsupport.3120006173099838 are samples only. The exact model uses continuous angular integrals,inverse arc coordinates and a radial pose ODE;quadrature jets and a second-order pose integrator are approximations to that model,not exact derivatives of an independently frozen discrete function.

New actual chi_j*QF fields use the rank construction inside the full solve,pureed92889695a882c27cec041e64232af01eedaba8,native48268793061. Original17/31 spatial fields and the shared SP time-graph diagnostics are pending until their complete returns. None of these constructions has paid a common-g movie.
