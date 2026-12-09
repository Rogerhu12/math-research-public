# R1480 — One thick displaced movie with two conserved integrals, and its intrinsic obstruction

**Completed claims, not task completion.** One connected closed smooth sphere movie has initial diameter D0<1.52, full-time reach>=.153, material displacement >.20313 D0 after the full Euclidean quotient (reflections included), different endpoint images, and exactly constant area and oriented total mean curvature. Its registered middle metric has a strict >1.1% common-metric operator-error floor. Moreover, total negative Gaussian curvature separates its middle and initial surfaces under every material re-registration. No arbitrary-registration numerical ppm bound follows.

## 1. The one actual family

Use the exact [R1475](R1475-thick-polarized-endpoints-with-matched-total-mean-curvature.md) regular bending X,Y and a root m* in [5001/5000,100041/100000] of the equality of the two endpoint total mean curvatures. All enclosures below include this WHOLE bracket and the whole regular-mode root bracket [1317272000,1317272450]/10^10, not rounded representative roots. Put
\[
 B=\operatorname{diag}(1,m_*,1),\quad E=BX,\quad
 O=\frac{21}{10}B^{-T}Y+v\times BX,\quad
 v=(3/100,42/1000,25/1000).
\]
The underlying profile has R=47/100,H=63/100 and the degree-eight Bernstein polynomial U from R1475. On the fixed material sphere define
\[
 c=1-2t,\quad h=3c(1-c^2)/20,\quad
 L_c=\operatorname{diag}(e^h,e^{-h},1),\quad Z_c=L_c(E+cO).
\]
At c=+/-1 these are exactly the R1475 endpoints, with identical first fundamental forms, common area A*, common oriented total mean curvature M*, different enclosed volumes, and the rigid-registration-independent labelled-pair displacement >.30876. These are properties of the exact endpoint positions, not an arbitrary-time diameter normalization.

Let nu be the outward normal of Z, with dnu=-dZ S. Set Hmean=tr(S)/2, A=integral dA, M=integral Hmean dA, G=4pi and W=M²-GA. The complete integral certificate below proves W>0 throughout. Define actual functions by those integrals:
\[
 s=\sqrt{(M_*^2-GA_*)/W},\qquad
 d=(M-M_*/s)/G,\qquad F_t=s(Z_c+d\nu_c).
\]
Thus s=1,d=0 at both ends. These formulas use the actual complete surfaces and are independent of quadrature grids.

For a regular parallel layer, Steiner's formulas give
\[
 A(F)=s^2(A-2dM+Gd^2)=A_*,
 \qquad M(F)=s(M-Gd)=M_*.
\]
The required regularity and global embeddedness are proved in section 3, so this use of the formulas has no unverified immersion assumption.

## 2. Whole space/time integral enclosures

Under det L=1, a raw area vector n becomes L^{-T}n. Hence poststretch area squared is n·L^{-1}L^{-T}n, the first form is dZraw^T L^T L dZraw, and unnormalized second-form entries are Zraw_ij·n. These give the signed H density and the positive analytic area branch used by the kernels.

Four original complete time covers prove
\[
 -M-\tfrac34 A>4.352948204283513>4\pi/3.
\]
The inequality (3/4)A+4pi/3>=2sqrt(pi A) then gives -M>sqrt(GA), so W>0. Their intervals also prove immersion through the actual area denominator.

The analytic polar chart removes the apparent pole singularity. There are337 radial cells, rational quarter-turn charts for all four quadrants, and both hemispheres. For each integration rectangle the order-four Legendre roots are enclosed by exact integer sign tests. Outward complex-disk arithmetic and one extra whole side width give average-error <=(mr+ma)/(9*70²). Five equally spaced time nodes in [-h,h] give a fourth-degree interpolant; its nodal product has modulus <=9h^5/64. The original time Cauchy radius2h therefore gives error <=9Mcomplex/2048. Bernstein coefficients enclose its whole real range. All errors are integrated and added outward; no unresolved box is omitted.

For accurate s,d near an endpoint e=sign(c), use smooth divided differences
\[
 a=(A(c)-A(e))/(c-e),\quad m=(M(c)-M(e))/(c-e),
\]
and
\[
 \psi=((2M(e)+(c-e)m)m-Ga)/W_*,
 \quad s^{-1}=\sqrt{1+(c-e)\psi},
 \quad d=(c-e)\{m-M(e)\psi/(1+s^{-1})\}/G .
\]
Endpoint equality at the exact m* makes the two endpoint choices consistent. Eight complete covers use64 time slabs,16 closed subdivisions per slab,order-six spatial quadrature with error factor1/(13*924²),337 radial cells and8 angular cells per quadrant/hemisphere. They bound s>.91343 and |d|<.073755.

Four time groups need tighter parameter enclosures for the tube test. At each time node integrate the three rational m values1.0002,1.000305,1.00041. The analytic disk centered at1.000305 of radius.0201 contains around every real bracket point a disk of radius.0199. Three-node interpolation error is less than (.000105/.0199)^3 times its supremum, hence <1.6e-7 times that supremum. Its quadratic Bernstein controls are fL,2fM-(fL+fR)/2,fR. Time interpolation uses a uniform radius5h, giving9Mcomplex/200000. This changes the enclosure only, not the input family.

## 3. A global .153 tube

For each c let
\[
 Q_c=\operatorname{diag}((249-141c)/200,(249+141c)/200,51/100),
 \qquad \tau=153/1000 .
\]
The complete directed check proves regularity of Z, positive definiteness of both matrices
\[
 I_Z-(d+\tau/s)II_Z,\qquad I_Z-(d-\tau/s)II_Z,
\]
and
\[
 \nu\cdot Q_c[Z+(d-\tau/s)\nu]>0.
\]
The verifier uses the true orthonormal spherical tangent limits at the poles, the two leading principal minors, and the actual outward normal N/|N|. Positive definiteness at both endpoints implies it for every intermediate offset. Since Q is positive definite, the support inequality also holds for every |u|<=tau on P_u=F+u nu. Thus each P_u is a regular oriented immersion with normal nu and nu·Q P_u>0.

Every nonzero point lies on exactly one orbit exp(lQ)omega, omega on the unit sphere. The orbit projection of P_u is a local diffeomorphism from a compact connected sphere onto a sphere. It is a one-sheeted covering, hence P_u is embedded. At a fixed orbit, differentiating its unique level point and taking the normal component gives
\[
 \partial_u l=1/(\nu\cdot QP_u)>0.
\]
Distinct parallel levels are disjoint. Consequently the whole normal map for |u|<tau is injective and nonsingular. A nearest-point segment to a compact surface is normal; two nearest points at distance<tau would violate this injectivity. Therefore reach(F_t)>=tau for every t. The definitions and positive margins also give strong spatial-C² continuity in time.

All original budgets returned. Native48270856316 contains the four W checks; native48272098893 contains all eight first integral/tube groups. Their original unresolved geometry counts were
[0,49184,62671,0,0,32695,20558,0]; these are retained, not reclassified as successes.
The separate native48273710076 re-enclosed groups1,2,5,6 with the three-node m interpolation. Its visited/accepted geometry counts were respectively
1096540/591406,639236/362754,769100/427686,1389996/738134,
with zero unresolved cells and maximum depth12. All four integral covers returned with zero unknowns. Selected original groups0,3,4,7 plus these four groups cover the entire closed time interval and both full root brackets:7108700 geometry visits,3899438 accepted leaves,zero unknowns. The minimum certified area, focal-minor and support margins are
.26233590405645774,9.840330943752096e-10,3.783472152739033e-6.

## 4. Initial diameter and displacement

The separate radius verifier covers337 radial cells,12 angular intervals per quadrant and both hemispheres,allowing depth20. It checks |E+O|²<(.76)² on the whole root brackets. Original complete return:103684 visits,68018 accepted,zero unknowns,maximum depth9,minimum squared-radius margin8.694846687085073e-8. Therefore D0<1.52.

The unchanged R1475 labelled-pair lower bound gives delta_mat>.30876>.20313D0. It uses chord lengths, so translations, rotations and reflections are all included. The unchanged unequal enclosed volumes imply noncongruent compact endpoint images, and therefore a positive image Hausdorff quotient. Together with tau=.153>D0/10, these bounds concern the SAME actual family in section1.

## 5. The registered common-g obstruction

At x=q=0, R1475 gives Y_q=0 and X_q=R e_y. At c=0, Z=BX and its outward normal derivative in this waist direction is e_y/m*. Consequently
\[
 (I_{\rm start})_{qq}=R^2m_*^2(1+v_x^2+v_z^2),\quad
 (I_{\rm mid})_{qq}=s^2(Rm_*+d/m_*)^2.
\]
Original central group3 proves d>.0507,s>.91343. Therefore their ratio exceeds
\[
 \frac{[.91343(1+.0507/(.47\cdot1.00041^2))]^2}{1.001525}
 >1.02234829 .
\]
If both forms lie between (1-e)g and (1+e)g, the ratio is at most(1+e)/(1-e), forcing e>.011. This is an operator-form assertion for the displayed material registration. Under the convention that all three entries in a g-orthonormal basis have absolute error<=eta, operator error<=2eta, so eta>.0055 follows. An arbitrary coordinatewise relative convention needs its own conditioning conversion.

## 6. An obstruction independent of material numbering

Define B(F)=integral max(0,-K_F)dA_F. Gauss's equation makes B intrinsic and invariant under every material diffeomorphism. For a parallel layer followed by positive scale, the principal curvatures become k_i/[s(1-dk_i)] and area multiplies by s²(1-dk_1)(1-dk_2). The full tube check proves both factors positive. Thus KdA, including its negative part, is preserved pointwise. At c=0 it suffices to compute B(BX).

For the rotational X let l be arclength from the waist and p=dr/dl. Since K=-r''/r, the two waist-to-|x|=3/8 annuli together contribute at least4pi[p(3/8)-p(0)], with p(0)=0. Write y=x² and j=-xU+(1-x²)2xU_y. Then
\[
 p^2=R^2j^2/[R^2j^2+H^2(1-x^2)] .
\]
U and j depend affinely on the exact mode parameter. Rational Bernstein evaluation at both bracket endpoints proves j>0 and p>4679/10000 throughout. The exact positive margin is
570664759374055499185741782077482039414839 /
20769187434139310514121985316880384000000000000.
The Gauss-map transformation N->B^{-T}N/|B^{-T}N| has positive area Jacobian det(B)^(-1)|B^{-T}N|^(-3)>=1/m*. Using4pi>12.566 gives
\[
 B(F_{\rm mid})=B(BX)>
 29398157/5002050>5.8772.
\]

At c=1 put n=T2 cross T1 and b_ij=n·Uij for the actual spherical tangent vectors and covariant second derivatives. Negative-K density per sphere area is max(0,b12²-b11b22)/|n|³. In each hemisphere/quadrant use y=1-|x|,w=tan(q_local/2) and multiply by2/(1+w²). Direct outward interval rectangles enclose this nonnegative density on the whole root brackets; regular polar limits are included. All integration boundaries and weights are dyadic.

The original full budget uses337 radial cells,16 angular cells,relative width threshold.22 and maximum depth8. It visited1339084 cells,accepted691110,retained7606 wider leaves at the maximum depth,and had zero unbounded denominators. A wide leaf still contributes its full rigorous rectangle interval; it is not discarded. The result is
\[
 B(F_{\rm start})\in[4.325621356169154,5.414758520713323],
\]
strictly below the middle lower bound. Thus these two actual surfaces are not intrinsically isometric under ANY material re-registration. This is an exact exclusion, not a computed arbitrary-registration ppm floor.

## 7. Reproducibility and scope

Complete pure kernels, mathematical explanations and ALL original/supplementary scalar returns: Git blob5b5623840e1aaca354ab28ebc3dc75e37f954475 (80024 UTF-8 bytes). Negative-curvature kernels and complete return:783db8536a97552bcc9ca0ce6f6ab0bd9941fbd6 (7554 bytes). Their explicit parents contain the R1475 regular-mode interval kernel and endpoint construction. Extract each package's files with its exact filenames; execute the exported run entry points and the original listed budgets. Root reviewed every new kernel, the analytic error arguments, all scalar returns and independently ran the exact middle rational kernel. No fitted runtime arrays or discretized certificates were deposited in these sources.

The two conserved integrals and whole tube are now paid. The same family fails the required common metric. New physical positions and a new common-g construction are necessary; this result does not exclude other families.
