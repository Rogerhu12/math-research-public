# R934. Boundary scattering and full-time correction on one frozen annular metric

## 1. A fixed material for both halves and all times

Use the R932 marked closed sphere with its generalized cylindrical waist, its two signed bent disk wings and the two R926 stationary relief caps. The radius-.305 joining circle lies in a flat round open neighborhood. The waist is an open cylinder of positive height, with angular material label given by normalized physical arclength. The shape amplitudes lie in the R932 range. The two hard port circles for one half are the intermediate cylindrical waist and the outer edge of the inwardly continued bent disk; they are actual prescribed positions, first derivatives and tangent planes. The mirror half uses the same physical parameters and material run, including its own orientation. The static cap keeps its full non-axisymmetric metric and named material points.

Fix one orientation-preserving annular registration, equal to the complete prescribed material registration on both open hard collars. This fixes every angular label, its winding and all prescribed material derivatives on those collars. The identity in the R932 raw coordinates is a permitted choice. A preparatory numerical flow can suggest a registration, but only an independently defined diffeomorphism with the required boundary traces gives the coordinates below. In orbit coordinates write the registration as `(c,theta)` and use the exact action `(c,theta) -> (c,theta+beta)`. Its full period is two pi. The application uses zero through pi. The choice of action is independent of any measured approximate return time of a numerical trajectory.

One exact target prescription is as follows. Fix a finite set of named angular labels and strictly positive weights summing to one, one regular registered seed and its complete coefficients. At each radial material coordinate, take the weighted sum of its actual three Gram coefficients at these angular labels. Denote the resulting radial functions by E, B and C. Their matrix is positive definite by positivity of the individual metrics. This prescription defines functions on the entire radial interval. The mathematical definition uses the actual physical fields and the registered seed; a sampled table alone would require an additional global interpolation definition. On each known intrinsically rotational hard part the sum is its actual metric, including the cylindrical waist and the interior of the bent disk under its physical planar development. Use the real cap metric on the stationary material. The physical joins inherit their original coordinate changes. For centered analytic port curves use the canonical physical primitives, including the full sine and cosine on the folded disk. Polynomial evaluation in a finite solver has its own approximation error.

One can instead specify a different positive radial metric before freezing. For example, add a nonnegative smooth radial function to E with support strictly inside the free annulus. This changes the meridional material lengths and leaves all hard collar data fixed. It is an alternative material identity and must be tested and paid as such. The proofs below do not assert that either choice admits the bridge.

## 2. Exact directions and lengths through the fixed annulus

Write its line element as `E dc²+2B dc dtheta+C dtheta²`. Set D=sqrt(C), m=sqrt(E-B²/C), ds=m dc and d alpha=d theta+(B/C)dc. The radial integration constants are fixed at the first port. The line element is `ds²+D(s)² d alpha²`. Let the two ports be a<b in the s coordinate. Let p be any signed constant with |p|<min D. At unit speed the conserved angular momentum of a geodesic is p=D² alpha-dot. The outward choice obeys s-dot=sqrt(1-p²/D²), which is positive. Consequently the geodesic starting on the first port at alpha_0 reaches the second port at alpha_0+Delta(p), with

```math
\Delta(p)=\int_a^b {p\over D\sqrt{D^2-p^2}}\,ds,
\qquad L(p)=\int_a^b {D\over\sqrt{D^2-p^2}}\,ds.
```

Subtract the actual accumulated integral of B/C to convert the second angle back to the named theta. This conversion is part of the boundary pairing. Directions of positive and negative p, winding number and the common initial angle are retained. On each known boundary define T_alpha=X_theta/D and T_s=(X_c-(B/C)X_theta)/m. Under exact isometry these are orthonormal and the oriented initial and terminal spatial unit tangents are

```math
U_i=\sqrt{1-p^2/D_i^2}\,T_{s,i}+(p/D_i)T_{\alpha,i}.
```

The negative radial direction can equivalently be obtained by reversing the whole curve. These geodesics exist on the compact specified strip for the registered smooth metric, also piecewise smooth with continuous first derivatives and the stated positive radial speed. The displayed separable equations themselves define the solution across the finitely many joins. Competing paths in the remainder of the closed sphere do not change its length or endpoint.

Assume an exact isometric C² closed embedding with reach at least r. Each unit-speed intrinsic geodesic on this strip has ambient acceleration normal to the surface, of magnitude at most 1/r. (A two-sided radius-r normal ball, taken first at smaller radii and passed to the limit, bounds both principal curvatures.) For a spatial unit vector e let a_0=angle(e,U_0), a_1=angle(e,U_1). If A,B_1 are the paired physical positions and L=L(p), necessarily

```math
 e\cdot (B_1-A)\ \leq\ J(L,r,a_0,a_1)
 =\int_0^L\cos\!\left(\max\{0,a_0-t/r,a_1-(L-t)/r\}\right)dt .
```

Indeed the spherical distance between two tangents is at most the integral of their angular speed. Apply the triangle inequality on the unit sphere from each measured end and integrate e·T. As a separate condition angle(U_0,U_1) is at most L/r. The maximum in J retains an overlapping-turn interval and also the case in which one endpoint bound dominates everywhere. If L>=r(a_0+a_1), its explicit value is L-r[(a_0-sin a_0)+(a_1-sin a_1)]. These tests hold for every p, every initial angle and every e. A single reliably strict violation excludes every exact embedding of this frozen material with these fixed physical end traces and reach. A nonviolating sample grants no global compatibility.

## 3. A test at a specified nonzero metric tolerance

Let the actual closed embedded sphere have a physical metric h satisfying (1-eta)g<=h<=(1+eta)g, where 0<=eta<1. The material path from section 2 joins the same named points, so its physical length is at most L_+=sqrt(1+eta)L(p). An actual length-minimizing physical geodesic between these points exists on the complete compact surface and has length ell<=L_+. It may leave the annulus or run through a stationary cap. Its endpoints lie in the two prescribed tangent planes. Its ambient unit tangent has angular speed at most 1/r by the reach bound. For C² embeddings the induced metric is C¹. A unit-speed length minimizer solves the geodesic Euler–Lagrange equation in local smooth charts: its momentum is absolutely continuous by the weak equation, its velocity is then continuous, and the continuous Levi-Civita coefficients give a C² curve. This argument uses no assumed relation between derivatives of h and g.

For either compatible choice of unit normal N_i to the physical end plane, the angle of any unit vector in that plane to e is at least b_i=arcsin|e·N_i|. Thus e·(B_1-A)<=J(ell,r,b_0,b_1). Both b_i lie in [0,pi/2]. For larger ell the second endpoint constraint weakens on the old integration interval and the extra integrand is nonnegative. This proves the computable necessary inequality

```math
             e\cdot(B_1-A)\ \le J(L_+,r,b_0,b_1).
```

In particular it applies with eta=10^-6. Using the exact-isometry vectors U_i as tangents of this shortest physical geodesic would be unjustified. The same argument applies at a single phase of any candidate family; at a nonzero phase it uses the actual moved hard port positions and normals at that phase. If the required physical radius is .03 times an unknown diameter, a proven lower bound on that diameter yields a permissible smaller r for a necessary rejection. Using a larger unverified diameter would strengthen the test without a physical basis. In directed arithmetic use a lower bound for the left-hand side and an upper bound on J; a finite negative residual or a bound that crosses equality remains open.

## 4. Exact reduction of the time variable, and a continuing numerical problem

Let X be an unknown full corrected spatial embedding in the fixed orbit coordinates. Keep both physical port maps, their six traces and the known folded wings. On each moving half set X_beta(c,theta)=Q_(-beta) X(c,theta+beta), with Q_(-beta) the named vertical rigid rotation. Reflect the lower construction across its registered joining plane and leave both stationary cap maps at the same material labels. The two copies agree with the same cylindrical waist on an open neighborhood. On the flat coaxial open collars between each folded wing and stationary cap the angular shift followed by the rigid rotation cancels pointwise. Therefore the pieces have their common C² jets at every phase. The fixed caps retain all four original marks and both reliefs. Each half is regular whenever X is. Global injectivity, reach, held-frame displacement and rigid-registration separation still require the actual closed-geometry gates.

The differential of the angular shift in these coordinates is the identity, and Q is rigid. The three entries of the physical Gram matrix at (c,theta,beta) equal exactly those of X at (c,theta+beta,0). The frozen target on this annulus has no theta dependence. Thus the supremum over the whole continuum of times and material points of the relative two-eigenvalue error is exactly its supremum at time zero on the full annulus and the fixed pieces. This identity also holds for an approximate X. It does not divide a numerical error estimate by the number of phases. On the common hard part the known map has the prescribed target; the same material metric is used throughout.

At successive levels retain E,B,C, the material registration and the port data bit-for-bit while allowing new spatial corrections. One actual spatial direction Z gives the three directional entries 2<X_c,Z_c>, <Z_c,X_theta>+<X_c,Z_theta> and 2<X_theta,Z_theta>. Every correction and its first two material derivatives vanish on the prescribed joining boundaries; Cartesian bases supported on either side of an internal chart interface must also share their jets there. A level can refine the radial and angular functions, retain earlier controls exactly in the larger space, measure and solve all three residuals against the same g, and pay for true positive and negative score changes on independent grids. The subsequent full closed geometry and both ordered ball tests use the new physical realization. A directed cover of the material annulus bounds all time phases by the preceding identity. Recording decreasing tolerances requires actual distinct corrected approximants or a mathematical proof of zero error. A proof at one tolerance and unchanged coefficients does not imply convergence to smaller tolerances. No full bridge solution or decreasing error sequence is asserted here.
