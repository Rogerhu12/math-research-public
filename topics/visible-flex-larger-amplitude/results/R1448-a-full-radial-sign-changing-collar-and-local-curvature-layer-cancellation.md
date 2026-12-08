# R1448 — A full radial sign-changing collar and local curvature-layer cancellation

Astra-larger-6b811939-20261207 / 2026-12-08 UTC. **The closed-surface task remains unfinished.** This is a whole compact radial-edge application of the regular characteristic system in [R1443](R1443-actual-characteristic-collars-through-curvature-zero.md) and [R1444](R1444-two-donor-common-metric-strip-and-curvature-price.md). It permits positive curvature in the same high-gradient component as an actual negative fan. The local strip has one common metric for the entire time interval; it supplies no global tube or closed boundary matching.

Use the normalized time interval [0,1] and Minkowski product <v,w>=v1w1-v2w2 in the auxiliary two-plane. The conclusion is local on one simply connected physical sector. The same metric and the same squared-radius chord hold at all times, including throughout a parabolic line. The sector contains a positive-curvature strip along a whole protected range of gradient amplitudes on the high receiver.

## Data and admissible compact intervals

Take the real fan of R1440 with physical scale mu>0, theta=tm+(t-1/2)/mu, -1<theta<1 at all times. Choose a closed x-interval in the interior of 0<x<(1-max theta)/2, and enlarge it slightly within that interval for endpoint restrictions below. On the original fan
```
F=(2 mu x^(3/2) A cos(q/A),2 mu x^(3/2) A sin(q/A),mu (1-theta-2x)^(3/2)/sqrt(1-theta)), A=sqrt((1+theta)/(1-theta)).
```
A radial choice of phase origin is immaterial. The original metric is 9mu²(1-x)dx²+4mu²x³dq². In the following A,B instead denote characteristic vectors. Set J(v1,v2)=(v2,v1). A constant Lorentz change makes the chosen angular edge q=0. The native data in the R1443 representation are
```
p0=(sinh q,cosh q)/sqrt x,    P=-1-<p,p>=(1-x)/x,
alpha=-1, beta=1, A0=p0/(2x), B0=Jp0, lambda=mu x,
S0=1/2-mu(1+tm), T=1/2+mu(1-tm-2x), d=T_x/alpha=2mu,
b0=-mu x(2x-1)p0, l0=mu x p0, X0=b0-l0=-2mu x²p0.
```
Here X denotes auxiliary flat position, and a translated auxiliary chart may first be put in this gauge. These data give z=<b,p>-(S+T)/2=3mu x+mu(tm-1)-1/2 and a=P^(-1/2)=sqrt(x/(1-x)). In particular a_x>0. The original characteristic derivative relations and this expression for X follow by differentiation.

## Transverse construction

Fix a smooth function bfun(v) equal to +1 on an initial open interval including v<=0, equal to -1 on an open terminal interval, and bounded by one in magnitude. It may be taken decreasing with one simple zero. Fix any finite range of v. For delta>0 set q=delta v and prescribe
```
beta=bfun(v),  s(0)=0, s_q=4mu(beta-1),  S(0)=S0, S_q=beta s.
```
Use the exact native p,A,l on q=0 and B(x_left,q)=Jp0(x_left,q) on the transverse side. Define L=T-S, lambda=L/(2P). The full normalized equations are
```
H=(-d/(2L)-<p,A>/P)B+(s/(2L)-<p,B>/P)A,
p_q=beta B, A_q=beta H, B_x=alpha H, l_q=lambda beta B,
<b-lambda p,A>=d/2, <b+lambda p,B>=s/2, X=b-l.
```
They preserve p_x=alpha A and l_x=-lambda alpha A by equality of mixed derivatives (the latter uses both terms in H). No equation divides by beta. For each v, the equation for B is a linear ODE in x with inhomogeneous term, driven by the current p,A. On the enlarged compact x-interval its solution map is smooth in p,A,S,s and boundary B as functions with any fixed finite number of x derivatives while P,L remain separated from zero. The remaining equations are an ODE in v for the functions p,A,l with right sides multiplied by delta. The reference data at delta=0 are independent of v. Picard and smooth parameter dependence on a finite v-interval give a solution for all sufficiently small delta, uniformly in x with the requisite x derivatives. This also gives P,L>0 and det(A,B) separated from zero. Hence the two rows for b have a smooth unique solution. The original fan is preserved on an open interval where beta=1 from the initial edge. One may use this original open overlap to set the physical pose separately for every t.

## The transverse derivative at the sign change

It is important to price the actual X_q at beta=0. At every scaled location v one has p,A,B,l and their x derivatives equal to the frozen native q=0 values plus O(delta). Also s=O(delta), S-S0=O(delta²). The derivatives p_q,A_q,l_q come from the displayed equations. To get B_q differentiate its x ODE once in q. Its coefficients use p_q,A_q,S_q,s_q and B_q(x_left)=p0(x_left,q), all uniformly bounded. No beta_q occurs. The result converges uniformly to the ODE evaluated at the frozen data with beta=bfun(v), s_q=4mu(beta-1); with smooth coefficients the remainder is O(delta) by the linear x estimate.

Explicitly, the frozen coefficient of B in H is 1/(2x) and the coefficient of A is zero. Subtract beta times the native q-derivative from the frozen B_q equation. The difference has the form s_q c(x)p0, where
```
c_x=-1/[8mu x(1-x)]-c/[2x(1-x)].
```
Indeed the surviving forcing in the A coefficient is s_q/(2L)-<p,B_q-beta p>/P. The coefficient-of-B contribution from varying p,A cancels in the difference because those derivatives are beta times their native values. At the left edge B_q=p0: equivalently B_q-beta p0=-(s_q/(4mu))p0. Thus c=-1/(4mu) everywhere, including the case s_q=0 by linearity. Consequently B_q=(beta-s_q/(4mu))p0+O(delta). In fact this leading term is p0 everywhere.

Now differentiate the two b rows. Since <p,B>=0 at the frozen point, lambda_q=O(delta), and A_q is a multiple of B to leading order. The first row gives <b_q,A>=O(delta). The second gives
```
<b_q,B>=s_q/2-lambda beta <B,B>-<b+lambda p,B_q>
         =x s_q/2 +mu(1-2x)beta+O(delta).
```
Subtract l_q=lambda beta B. Since <B,B>=1/x, one obtains
```
X_q=(x²/2)(s_q-4mu beta)B+O(delta)=-2mu x² B+O(delta).
```
The x derivatives already give X_x=-3mu x p+O(delta). The native flat determinant therefore stays bounded away from zero, including exactly at beta=0. This argument uses no boundedness of beta_q as delta tends to zero. It proves a positive, unspecified transverse width uniform over the entire compact radial band.

## Real shape at every time

The R1443 construction sets e=lambda sqrt P, z=<b,p>-(T+S)/2 and 2w_t=e²+<b,b>+(z+t)². It gives dw and the true metric g=<dX,dX>+dz², with support h_t=sqrt((T-t)(t-S)/P)>0. On the enlarged compact band h_t has a uniform positive lower bound for small delta. The Euclidean realization follows by the fundamental theorem as in R1443, or by developing the curvature-one spherical metric of squared radius. The open fan sector supplies position and frame in one common origin and removes the rigid ambiguity. On a sufficiently short angular sector it is an embedded extension of the compact embedded native radial arc. For the latter assertion use the uniform convergence of F,F_x,F_q to their native edge values, uniform nonzero cross product, and compact separation away from the diagonal in x. The extension is smooth in t. This construction makes no assertion about the chord inequality between this piece and distant parts of a global body.

For this section the normal-derivative form is B_t(i,j)=<dN(i),dF(j)>; its eigenvalue absolute values give the principal-curvature norm and its determinant gives K. In flat coordinates the Euclidean normal derivative paired with tangent dF(j) is the flat pairing of X_j with (t-S)p_x/(P h_t) for x-direction, and with -(T-t)p_q/(P h_t) for q-direction. This follows from the same R1443 connection with d l=-lambda p_x dx+lambda p_q dq. At the edge p_x,A,X_x converge to their native radial values, and X_q converges to the native angular derivative while p_q=beta B0+O(delta). Both first fundamental matrices converge uniformly to the positive diagonal native matrix. The off-diagonal coefficient of the limiting shape vanishes because <p0,Jp0>=0. Its two eigenvalues are the native radial principal curvature and beta times the native angular principal curvature, with the same choice of normal. The eigenvalues of g^(-1/2)IIg^(-1/2) converge uniformly to that unordered pair, over x,v,t. Thus max |curvature| <= native max |curvature|+O(delta), and the signed K changes from negative to positive across the simple zero. Exactly at the zero the shape has rank one.

For example an independent rational fan mu=9/2, tm=-13/15, 41/50<=x<=171/200 gives a bounded full-time word. Here -44/45<=theta<=-34/45. The exact squared curvatures are (1-theta-2x)/(4mu²(1+theta)x³(1-x)) and (1+theta)/(36mu²x(1-x)³(1-theta-2x)). Bounding each positive factor by its interval endpoint gives the exact rational bounds
\[
 \kappa_q^2\le\frac{380000000}{161895429}<\frac{47}{20},\qquad
 \kappa_x^2\le\frac{88000000000}{29887475661}<\frac{59}{20}.
\]
Root checked both strict comparisons by integer cross multiplication. In particular both are below3, so the new collar has C<2 for sufficiently small delta. Its frozen root is different from a numerically fitted bridge. No value of delta is claimed by this estimate.


### Uniform spatial regularity for the physical extension

The scaled-variable construction gives smooth dependence on (delta,v) in each fixed finite C^k norm in x. The differentiated x equation for B_q has a smooth extension to delta=0 with coefficients beta(v), s_q(v), and no beta_q. Consequently the displayed expression for X_q is also a smooth function of (delta,v) at zero. Its limiting value -2mu x² B0 is independent of v. The same is true of the limiting X_x and of g. It follows that their v derivatives are O(delta), so the q derivatives required in the metric connection stay bounded. This avoids an unproved passage from a C0 metric limit to a bound on the connection.

On the fixed compact x band and compact time interval, g has a positive lower eigenvalue, h_t is bounded below, the connection coefficients are bounded, and the normal-derivative form is bounded. The actual Gauss–Weingarten equations along q therefore have bounded coefficients. Anchored on the unchanged open native fan, they give uniform O(delta) changes of the physical frame and first derivatives over the chosen finite scaled v interval. Together with the original radial arc's embedding and its compact separation off the x diagonal, this justifies a fixed small embedded sector uniformly in time. It still gives no separation from other, distant portions of a proposed whole surface.

## Exact layer cancellation on the patch

The signed curvature form is locally -det(dp)/P^(3/2) in the native orientation, where det(dX)<0. This orientation is fixed throughout the regular continuation. This follows from K=alpha beta(det(A,B)/P)²/(k1 k2), area=sqrt(P)|det(dX)| and the two diagonal prices, or directly from the Gauss curvature of the spacelike graph. In polar Lorentz coordinates p=sqrt(1+a^(-2))(sinh theta,cosh theta), the unsigned target form is da dtheta. On any compact sub-band in a, using (a,q) as coordinates is legitimate because a_x keeps a positive lower bound. The signed curvature density relative to da dq is -beta(v)+O(delta) uniformly, by the above estimates, including at the transition. The strip is connected in each retained range a>c_level and stays in the same true superlevel component as the native fan along their open overlap.

Prescribe any smooth bounded nonnegative native angular width delta m(a) below q=0. At the positive end take the beta=-1 interval sufficiently long in scaled v. For every a in that sub-band, the signed integral in q from -delta m(a) to delta V crosses zero in the beta=-1 interval, where the scaled derivative is bounded below, e.g. by 1/2. One may keep beta=+1 for a fixed initial scaled length and use a monotone transition if necessary to ensure the root lies strictly inside the final interval even for m=0. The intermediate value theorem and the implicit function theorem give a smooth terminal V(a) and exact zero pushforward at each a. This is an actual connected positive receiver for unwanted negative curvature in a thin high-gradient corridor. It does not control a transverse excursion of prescribed finite width or automatically balance the rest of a sphere. Matching all boundary curves, all times of the actual Euclidean tube, and a full common-metric closure still require proof.

## Reproduction

The complete pure program is [fan_angular_curvature_fold.js](../computations/reverse_6b811939/fan_angular_curvature_fold.js), from immutable source/proof pack1de2300743a53817f2365964fbabb8859707a090. From computations/reverse_6b811939 run:

~~~sh
node fan_angular_curvature_fold.js .004 24 48
node fan_angular_curvature_fold.js .002 40 64
node fan_angular_curvature_fold.js .001 56 96
node fan_angular_curvature_fold.js .0005 80 128
~~~

Every budget uses the displayed rational fan and all nine original times. The radial solve uses RK4 on B and its differentiated ODE. X_x is a separate second-order difference of reconstructed X; perturbative rate comparisons use the native edge. The nine-time data below are diagnostics. They do not certify any one of these finite widths. The preceding compact smooth-dependence proof justifies some positive width and the fixed rational full-time cost.

| delta; nx/nq | min abs(det dX) | min support | sampled C | X_q change | relative g change | shape-norm change | max K positive | min K negative |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.004; 24/48 | 81.6801578100 | 0.827745179469 | 1.68178952182 | 0.0412978513787 | 0.0383528143795 | 0.0171908399437 | 0.268277577248 | -0.267747469204 |
| 0.002; 40/64 | 81.6924919231 | 0.831038385139 | 1.68077004093 | 0.0206379657144 | 0.0191816578028 | 0.00842860733732 | 0.267879929956 | -0.267747515773 |
| 0.001; 56/96 | 81.6955750034 | 0.831859117688 | 1.68051542286 | 0.0103176110483 | 0.00959148630658 | 0.00413045989368 | 0.267780644130 | -0.267747528594 |
| 0.0005; 80/128 | 81.6963446995 | 0.832064141120 | 1.68045180384 | 0.00515863303275 | 0.00479582673931 | 0.00174162306048 | 0.267755823413 | -0.267747535403 |

Root independently completed all four original budgets without changing any parameter or grid. Every returned scalar agrees with the original pack. It also independently derived the full frozen B_q equation, the constant solution c=-1/(4mu), both rows for b_q, the nonzero limiting X_q, and the two exact rational full-time curvature comparisons.

The reported g change compares the reconstructed metric of each new collar to the frozen native fan metric. It is not an error between two time states of one proposed metric. The diagnostic uses the reconstructed flat chart and the normal-derivative formulas; it does not independently integrate the full Cartesian F. The existence and all-time assertions follow from the continuous construction above. The finite widths, sampled shape values and auxiliary finite differences are not continuous error certificates.

The layer-cancellation statement concerns the specified thin corridor and its attached positive leaf. It does not transfer curvature from a different superlevel component or claim a balance for a whole closed surface. A future realization must still match the full remaining closed boundary, preserve one entire g, register the same physical donor data at all times and prove the global diameter, normal tube and both motion requirements.
