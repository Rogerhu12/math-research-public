# R1103. The true linearized metric on the entire mirrored cap, including two independently moving planar rims

Take the actual initial sphere and the single mirrored endcap of R1099. A pointwise linearized isometry with the four homogeneous marked cap boundaries vanishes. There is a stronger conclusion. Permit the upper and lower planar cross-section arcs of the long cylinder to move independently, with arbitrary functions of their marked transverse coordinate. Retain the actual cylinder axis and permit the two saturated lateral sectors to undergo separate infinitesimal rigid motions about that axis and translations. Then the entire cap slot still undergoes only one infinitesimal rigid motion. This includes the equator at which the two height graphs used in the proof meet with vertical slope. The calculation uses the genuine spatial second derivative there. In particular the nonlinear averaged square-root start of R1100 cannot serve as a nonzero differentiable leading profile of an exact pointwise metric branch.

## Actual surface, coordinates and edge data

Use the original phase of R1099. In the fixed orthonormal basis \(H,E,n\) the slot is
\[
 F(x,u)=C_1(x)+S(u)E+z(u)n,\qquad
       -1.60\le x\le1.60,\quad 0\le u\le M.
\]
Here \(C_1\) lies in the \(H,n\) plane, \(C'_1\cdot H>0\), and the physical unit-speed \((S,z)\) curve goes from the upper disk to the lower disk. Put \(X=C_1(x)\cdot H\), \(q(X)=C_1(x)\cdot n\), and \(I=(X_-,X_+)\). The independent variable \(X\) and the basis are those of the *single initial surface*. They are never reselected to fit a varied cap. Let \(u_e=M/2\), \(y_0=2.10\), \(Y=S(u_e)\). On each half use \(y=S(u)\). The two charts both have the rectangular domain \(I\times(y_0,Y)\), with reference graph
\[
                  (X,y,q(X)+h_\pm(y)),\qquad h_\pm(S(u))=z(u).
\]
Thus \(h_-=-D-h_+\), with \(D=3.52\), and \(h'_+(y_0)=h'_-(y_0)=0\). The upper graph is strictly concave on its open interval, the lower one strictly convex. To see the strict assertion for the actual housing, the unoffset cap section for \(S>2.10\) is the right half of
\[
       ((S-2.10)/.003)^6+((z+1.76)/.01)^2=1 .
\]
Its tangent curvature is strictly positive there: the Hessian on any nonzero tangent is positive. At the outwardmost point it is positive and finite. Exterior parallel displacement by \(1.75\) replaces its curvature \(\kappa\) with \(\kappa/(1+1.75\kappa)\). It preserves the turning directions and strict sign, as well as the symmetric reflection in \(z=-1.76\). The two endpoints meet the flat faces with zero curvature. Consequently \(S'(0)=1,\ S'(M)=-1,\ S'(u_e)=0,\ S''(u_e)<0,\ z'(u_e)=-1,\ z''(u_e)=0\). These are smooth true curve values near \(u_e\). The formula \(h''=(S'z''-S''z')/(S')^3\) then gives
\[
             |h_\pm''(y)|\le C(Y-y)^{-3/2}
                    \quad\text{near }Y.                                \tag{1}
\]
At \(y=y_0\) both second derivatives extend continuously. No bound on the order or rate of vanishing of \(q''\) at the true angular transitions is needed. There are open intervals on which it is zero, and it changes sign.

Let \(Z\) be a spatial \(C^2\) displacement, with pointwise zero linearized Gram
\[
 F_X\cdot Z_X=F_u\cdot Z_u=0,\qquad F_X\cdot Z_u+F_u\cdot Z_X=0 .       \tag{2}
\]
The four clamped conditions of R1100 imply the weaker hypotheses used below. For the more general result assume just the following physical data.

* On both angular sides \(X=X_\pm\), the single component \(Z\cdot n\) is constant in \(u\), with possibly different constants on the two sides. In particular this holds if the saturated side at each end has any infinitesimal rigid motion with rotation vector parallel to \(E\), independently on the two sides. On such a side all material points have the same \(H\)-coordinate \(X_\pm\), so the \(n\) component of this rotation is constant. Translations add constants.
* At both radial rims \(u=0,M\), \((Z\cdot n)_u=0\). For a cylinder swept along the same axis \(E\), after an overall rigid change making this axis fixed, the matched Cartesian radial tangent at either disk rim is \(\pm E\), so this derivative vanishes. There is **no restriction** on the values \(Z(X,0)\cdot n,\ Z(X,M)\cdot n\) as functions of \(X\). In particular no equality of the two moving planar cross-sections is being assumed.

For a cylinder with an axis moving by a single common spatial rotation, first subtract this overall infinitesimal motion. The conclusion is modulo a single three-dimensional infinitesimal rigid motion. We impose neither of the above conditions on an unrelated freely moving curved lateral sector.

## Distributional Darboux equation and the complete angular spectrum

In either graph set \((U,V,\zeta)=(Z\cdot H,Z\cdot E,Z\cdot n)\). Equation (2) reads
\[
    U_X=-q'\zeta_X,\quad V_y=-h'\zeta_y,\quad
    U_y+V_X=-q'\zeta_y-h'\zeta_X .
\]
Take \(\partial_{yy}\) of the first equation, \(\partial_{XX}\) of the second, and subtract \(\partial_{Xy}\) of the third. All third derivatives cancel distributionally, leaving the pointwise continuous equation in the open graph
\[
                 h''(y)\zeta_{XX}+q''(X)\zeta_{yy}=0 .                 \tag{3}
\]
Subtract the affine function \(\ell(X)\) interpolating the two lateral constants. This represents the vertical component of an actual infinitesimal rigid motion, is killed by (3), and changes neither rim derivative. Write \(f=\zeta-\ell\), now zero at the two lateral ends.

Use the real Hilbert space \(H^1_0(I)\) with inner product \((b,c)_1=\int_I b'c'\). Define \(K\) by
\[
                  (Kb,c)_1=\int_I q''bc .
\]
This operator is compact and self-adjoint: the embedding \(H^1_0(I)\longrightarrow L^2(I)\) is compact on the finite interval and \(q''\) is bounded. No positivity of the weight and no division by it is required. The compact self-adjoint spectral theorem resolves the space into the zero eigenspace and the orthogonal closed span of all nonzero real eigenspaces. In particular there is no assumption of a uniform lower bound on \(|\mu|\).

For any unit eigenvector \(b\) of eigenvalue \(\mu\ne0\), let
\[
 v(u)=(f(\cdot,u),b)_1=\mu^{-1}\int_I q''(X) f(X,u)b(X)\,dX .
\]
The *second expression* makes \(v\) spatially \(C^2\) through the true equator from \(Z\in C^2\). It does not differentiate \(f_X\) twice in \(u\). On the two graphs write \(v_\pm(y)=v(u(y))\). Testing (3) against \(b\) and integrating once in \(X\) gives
\[
                 \mu v_\pm''=h_\pm''v_\pm,\qquad
                         v_\pm'(y_0)=0.                               \tag{4}
\]
In the zero eigenspace the same weak calculation gives \(h_\pm''(f,b)_1=0\). Indeed \(\int_I q'' f b=0\) identically in \(y\), and this identity can be differentiated distributionally. The strict nonvanishing in the open graph proves that the entire zero-eigenspace projection vanishes there. This step includes the actual flat angular plateau.

For the original four clamped edges \(v_\pm(y_0)=0\) as well. The zero Cauchy data of (4) imply \(v_\pm=0\) on every compact subinterval of \([y_0,Y)\), even on the sign producing exponential solutions. This already proves \(f=0\) on both open graphs and hence by continuity on their physical seam. The next argument is what permits arbitrary moving upper and lower arcs.

## The actual \(C^2\) condition at the equator

In the true coordinate \(u\), (4) becomes
\[
 \mu\{S'v''-S''v'\}=(S'z''-S''z')v .                                \tag{5}
\]
Set \(t=u-u_e\), \(a=S''(u_e)\ne0,\ b_0=S'''(u_e)\). The true smooth unit-speed meridian gives
\(S'=at+O(t^2),\ S''=a+b_0t+o(t),\ z'=-1+O(t^2),\ z''=O(t)\).
Write \(v=v_0+v_1t+\tfrac12v_2t^2+o(t^2)\) with \(v''=v_2+o(1)\). The constant and linear coefficients of (5) are respectively
\[
             -\mu a v_1=a v_0,\qquad
             -\mu b_0 v_1=a v_1+b_0 v_0 .
\]
The \(a v_2t\) terms cancel on the left. The two identities force \(v_1=0,\ v_0=0\). This works also at the symmetric equator \(b_0=0\); it neither presumes nor concludes that all second-order data vanish from (5) alone.

On one of the two open graphs \(h_\pm''/\mu>0\) everywhere. A nonzero value \(v_\pm(y_0)>0\), together with (4), gives \(v_\pm(y)\ge v_\pm(y_0)>0\) up to \(Y\): while positive its derivative increases from zero. Apply the same argument to \(-v_\pm\) for a negative value. This contradicts \(v(u_e)=0\). A zero initial value with zero derivative gives the zero solution. Thus this entire half is zero and \(v''(u_e)=0\) by actual \(C^2\) matching.

On the remaining half put \(d=Y-y>0\), \(w(d)=v_\pm(Y-d)\). Since \(d\) is comparable to \(t^2\), \(v=o(t^2)\) and \(v'=o(t)\) imply \(w=o(d)\), \(w'(d)=o(1)\). By (1), \(w''=a_1(d)w\) with \(|a_1(d)|\le C_\mu d^{-3/2}\). This product is integrable at zero. Twice integrating from zero is now justified with both zero endpoint data:
\[
  w(d)=\int_0^d(d-s)a_1(s)w(s)\,ds,\qquad
  \sup_{0<s\le d}|w(s)|/s\ \le 2C_\mu\sqrt d\ \sup_{0<s\le d}|w(s)|/s .
\]
The supremum is finite. For each fixed \(\mu\ne0\) it vanishes on a positive interval. Ordinary ODE uniqueness continues the zero to the entire other rim. The required interval can depend on \(\mu\) because this step establishes injectivity coefficient by coefficient, and supplies no quantitative inverse or collective spectral gap.

Thus \(f=0\) on both full graphs for every angular coefficient, with \(f(\cdot,y)\in H^1_0(I)\) giving pointwise equality by continuity in \(X\). The height of \(Z\) is the same affine \(\ell(X)\) on the entire physical slot. If \(\ell=A+B X\), subtract the physical infinitesimal rigid displacement with components \((-B F_n,0,A+B X)\). With zero \(n\) component the three equations preceding (3) reduce on each graph to the two-dimensional Killing equations, hence \(U=c_1-\omega y,\ V=c_2+\omega X\). The constants on the two graphs agree: at the physical equator \(V\) agrees for the whole nontrivial interval of \(X\), so \(\omega,c_2\) agree, and equality of \(U\) there gives \(c_1\). The original \(Z\) is one ambient infinitesimal rigid motion. An actual pointwise fixed open grip adjoining the moving upper disk pins this motion when the same marked planar cylinder arcs are swept along \(E\): if the axis is fixed, the rim displacement equals that on the corresponding generating curve of the cylinder, and the whole grip interval of the upper arc is fixed together with its \(E\)-parallel translates. A rigid motion with these data is zero. In particular four homogeneous edges of the slot already give \(Z=0\).

## What this costs the square-root path, and which boundary can actually be released

For the particular four-edge family R1100, the leading interior wave is nonzero and compactly supported at the level of positions and rim jets. One can see a nonzero exact leading direction without identifying a particular sample point: its signed quadratic flux \(\iint Z_X\cdot Z_u\), in the original angular material coordinate of R1100, is strictly negative. If its pointwise first-order Gram vanished, the preceding homogeneous-edge result would force \(Z=0\), a contradiction. The \(t\)-derivatives of the four R1100 correction functions at zero vanish. Its actual nonzero root coefficient therefore yields a pointwise linearized Gram of nonzero supremum. Along that constructed branch the supremum of the true original-relative Gram error divided by \(\sqrt{\lambda-1}\) tends to a strictly positive number. Smoothness in the square-root parameter on the compact chart justifies taking the supremum. There is no claim of a numerical uniform lower bound for arbitrary fields.

In particular, on the original moving boundaries there is no exact branch
\(F_\lambda=G_\lambda+\sqrt{\lambda-1}\,Z+o_{C^2}(\sqrt{\lambda-1})\)
with a nonzero fixed profile, where \(G_\lambda\) is the R1099 comparison in a common saturated frame. If \(Z=0\), the exact full mixed flux identity (1) of R1100 contradicts \(I'(1)>0\). More generally precompactness in \(C^2\) of these normalized displacements is impossible for an exact sequence tending to the initial phase: a limit satisfies (2) and the zero marked edges, whereas the flux and its first derivative force a nonzero gradient in the limit. This is not a quantitative rigidity estimate for the inverse, and it does not exclude strong \(C^2\) continuity without a normalized profile. In particular the unbounded sequence of inverse spectral costs as \(\mu\) tends to zero has not been bounded by an appeal to linear injectivity.

Releasing only the planar cylinder's upper and lower bending functions does not produce a nonzero differentiable start while keeping the two saturated curved lateral sectors in their independent axial rigid poses and retaining both actual rim tangents. The independent rim amplitudes in (4) were unrestricted. A design using a moving cylinder shoulder can change these hypotheses concretely by allowing the full saturated *curved* lateral sectors to change their normal-displacement traces as functions of the meridian, or by changing the actual initial two-dimensional cap to one with genuinely nonseparated coefficients. Matching those free sectors or solving the resulting new Darboux boundary problem is additional work. R1099's finite-stroke geometric bounds remain statements about its explicit original comparison, and are not inferred for any such new field.
