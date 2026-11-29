# R881. A shared rotating meridian flow for the complete signed normal tube

For a closed immersed surface of the R857 architecture there is a larger family of ambient fields with the same degree and monotonicity argument. A single scalar function of the **world point** can rotate the selected outward direction through either side of the radius in its meridian plane. Positivity on every incident normal gives a one-dimensional open interval at each world point. The interval test is both necessary and sufficient for existence of one smooth rotation word on the compact tube, even before injectivity of the normal parametrization is known.

## 1. Coordinates and the physical three-dimensional vector

Fix a physical phase. Use true cylindrical coordinates \((R,\tau,Z)\), with \(Z\) measured from the same vertical origin as in R857, and its actual source-angle function \(\beta(\tau)\). For other data the center functions can be specified first, but then clearance and degree must be established for that same material surface and center. In the R857 coordinates set
\[
 h(\tau)=\tan\beta(\tau),\quad R_c=1.5\cos\beta(\tau),\quad
 x=R-R_c,\qquad y=Z-Rh(\tau),\qquad \rho^2=x^2+y^2 .
\]
The world longitude at every use is that of the actual signed offset point, not of its unshifted source. At fixed \(\tau\), the physical vectors corresponding to increments \(dx,dy\) are \(e_R+h e_z,e_z\). For one real function \(\omega(\tau,x,y)\) define
\[
 p=x-\omega y,\qquad q=y+\omega x,\qquad
 V_\omega=p(e_R+h e_z)+q e_z .                                    \tag{1}
\]
Thus \(d\tau/dt=0\), \(dx/dt=p,\ dy/dt=q\), and
\[
 {d\over dt}(\rho^2/2)=xp+yq=\rho^2,\qquad
 \dot\rho=\rho,\qquad \dot\vartheta=\omega,\quad
 \vartheta=\arg(x+iy).                                               \tag{2}
\]
This holds for any smooth word, of either sign and arbitrary finite size. Conversely any meridional physical vector with component pair \((P,Q)\) satisfying \(xP+yQ>0\) is a positive multiple of (1) for a unique scalar. Multiply \((P,Q)\) by \(\rho^2/(xP+yQ)\) and take \(\omega=(xQ-yP)/(xP+yQ)\). These are all strictly outward directions in the actual meridian coordinates.

For the R857 diagonal family \((P,Q)=(x,\Lambda y)\), the exact conversion is
\[
 \omega_\Lambda={(\Lambda-1)xy\over x^2+\Lambda y^2},\qquad
 V_{\omega_\Lambda}={x^2+y^2\over x^2+\Lambda y^2}\,X_\Lambda .
                                                                         \tag{3}
\]
For positive \(\Lambda\), its multiplying factor is between \(\min(1,1/\Lambda)\) and \(\max(1,1/\Lambda)\), even for spatially varying weight. In particular \(\omega_{16}=15xy/(x^2+16y^2)\). R868's \(n\cdot X_{16}>.0064\) on both extended R866 cores and all four full sleeves at \(|d|\le .1422\) therefore gives \(n\cdot V_{\omega_{16}}>.0004\) there, and the normalized signed margin is identical to that of \(X_{16}\). This assertion uses R868's physical surfaces and its value of \(H\). A different donor, height or four Cauchy collars retain their own obligations.

For a bounded smooth ambient word extended through the abstract meridian planes, (2) gives one transverse intersection of every orbit with any fixed circle \(\rho=\rho_*>0\). We may take \(\rho_*<\inf_\tau R_c\) so that the full reference circle has \(R>0\). The orbit's angular coordinate at that intersection and its world longitude define a smooth submersion \(\Pi_\omega\) on \(R>0,\rho>0\). To construct it, first integrate the finite angular equation on the abstract signed \((x,y)\) plane between \(\log\rho\) and \(\log\rho_*\), then restrict the resulting map to the physical half-plane \(x>-R_c\). A rotated orbit need not stay in this half-plane between the two radii. No physical trajectory through the cylindrical axis is required. The quotient is single-valued on its physical domain and its kernel there is exactly \(V_\omega\). A bounded cutoff extension away from all material offsets is sufficient. Smoothness here and below means enough derivatives for these submersions and inverse maps; with \(C^k\) center functions the physical construction has their corresponding regularity.

## 2. Necessary and sufficient simultaneous condition on all incident normals

Let \(F:M\to\mathbb R^3\) be a \(C^2\) oriented immersion of the compact material torus, \(n\) its consistently oriented unit normal, and \(a>0\). Set \(E(P,d)=F(P)+d n(P)\) on the **compact closed** parameter slab \(D=M\times[-a,a]\). Assume its image \(K\) avoids \(R=0\) and \(\rho=0\). At \(w\in K\), take every actual incident pair \((P,d)\in E^{-1}(w)\), including all phase-appropriate sheets that might coincide. Write \(u=n(P)\cdot(e_R(w)+h e_z)\) and \(v=n_z(P)\). The desired signed quantity is
\[
 n(P)\cdot V_\omega(w)=C(P,d)+\omega(w)B(P,d),\qquad
 C=xu+yv,\quad B=xv-yu.                                             \tag{4}
\]
Both coefficients are continuous on the entire compact parameter slab. For a single world point define
\[
 L(w)=\sup_{E(P,d)=w,\ B>0}(-C/B),\qquad
 U(w)=\inf_{E(P,d)=w,\ B<0}(-C/B)
\]
with empty bounds \(-\infty,+\infty\), respectively. The exact requirement is
\[
 C>0\quad\text{on the fiber where }B=0,\qquad L(w)<U(w).            \tag{5}
\]
In particular equality of two finite bounds is insufficient. Compactness and the \(B=0\) condition imply any finite extremum that could exclude an endpoint is attained away from \(B=0\): along a sequence approaching \(B=0\) the limiting \(C\) is strictly positive and the corresponding ratio goes toward the harmless infinity. This proves that the allowed real scalars are exactly the open interval \((L,U)\). A necessary equivalent geometric statement is that the transformed meridional normal covectors \((u,v)\), together with \((x,y)\), all lie in some common open half-plane. Normal covectors that vanish fail this test. Conversely separation by a vector \((P,Q)\) in that half-plane, followed by the positive normalization of Section 1, gives (5).

Assume (5) holds at every \(w\in K\). Pick a scalar \(c_w\) strictly inside the interval. The continuous function \(C+c_w B\) has a strictly positive minimum over the compact fiber. There is a neighborhood \(N_w\) in ambient space whose **every** incident normal still obeys this strict inequality. Otherwise a sequence of bad preimages with world images converging to \(w\) has a subsequence converging in \(D\) to a bad preimage of \(w\). Cover compact \(K\) by finitely many such neighborhoods, and take a smooth partition of unity on a neighborhood of \(K\) subordinate to this cover. The partition-weighted sum of their constants gives a single smooth \(\omega\) satisfying (4) strictly for every original pair. Extend it globally, using a cutoff equal to one near \(K\), to the abstract meridian planes used for the quotient. Periodicity in longitude follows by performing the construction on the longitude circle. The minimum signed margin is positive by compactness. Conversely any smooth feasible word gives (5) on all fibers immediately. The same argument on \([0,1]\times D\), using \((\alpha,E_\alpha(P,d))\) and the regularity of the whole family, gives one phase-dependent ambient word whenever the hypotheses hold at every phase.

If a particular smooth word, for example (3), is to remain prescribed on a closed subset \(K_0\subset K\), then at those world points that word must pass **all** incident normal inequalities. Under that hypothesis the same compactness argument gives a neighborhood of \(K_0\) where the prescribed word works. A smooth cutoff equal to one on a smaller neighborhood combines it with the previous local solution. This specifies precisely when the original positive-margin core/sleeve result can be retained while freeing the central fit. A lip normal at a world point shared with an earlier certified core cannot be discarded.

## 3. Global tube consequence

Assume the actual material surface satisfies \(|k_i|<1/a\) for both principal curvatures over its whole domain. Then \(F_d=E(\cdot,d)\) is an immersion for every \(|d|\le a\) with the original oriented normal. Assume also that \(|\deg(\Pi_0\circ F)|=1\). This degree follows from the true R857 or R866 architecture when the corresponding global axis/center avoidance and the real cap–lip winding homotopy have been paid. The degree hypothesis is stated explicitly for other data. Equation (2) gives a homotopy of quotient maps via \(t\omega,\ 0\le t\le1\), and the tube avoids the excluded sets for all \(d\). Consequently every \(\Pi_\omega\circ F_d\) has degree of absolute value one.

By (4), \(V_\omega\) is transverse to each \(F_d(M)\). The composition with the submersion is therefore a local diffeomorphism between compact connected tori, hence a covering. Its degree makes it a one-sheeted covering. On any fixed quotient fiber the unique actual point \(Y(d)\) moves differentiably along one abstract meridian orbit while always remaining at a physical world location. Write \(Y'(d)=t'(d)V_\omega\). The change of material point contributes a tangent of \(F_d\), so \(n\cdot Y'(d)=1\). Thus \(t'=1/(n\cdot V_\omega)>0\). Since \(\rho\) is strictly increasing along that orbit, distinct signed offsets give distinct points. The normal map is injective on the whole open tube. In particular \(F\) is embedded and nearest points at distance below \(a\) are unique. The full Euclidean reach is at least \(a\).

A finite computer table of (4) at several offsets or angular stations does not supply (5) and the principal-curvature enclosure on the continuous slab. This theorem gives the strongest pointwise interval test within the family of meridional ambient fields having strictly increasing \(\rho\). It does not assert that every surface of a given reach admits such a field.

## 4. A real smooth closed surface strictly beyond diagonal positive weighting

Use the ordinary meridian plane with \(h=0,R_c=1.5,Z_c=0\). Let \(u\) be a circle parameter, \(k=1/5,\omega=6,r_0=1/4\), and set
\[
 r(u)=r_0 e^{k\sin u},\qquad
 \theta(u)=u-\pi+\omega k\sin u,\qquad
 (x(u),y(u))=r(u)(\cos\theta(u),\sin\theta(u)).
\]
Revolve \((R_c+x,y)\) through all true world longitudes. This is an explicit smooth embedded torus: the map \((r,\theta)\mapsto(r,\theta-\omega\log(r/r_0))\) is a diffeomorphism of the punctured meridian plane, and on the curve its angular coordinate is just \(u-\pi\). The signed plane normal pointing outward is \(N=(r\theta' e_r-r'e_\theta)/|c'|\), where \(c=(x,y)\). Since \(\theta'=1+\omega r'/r\),
\[
 N\cdot (I+\omega J)c={r^2\over|c'|},\qquad
 N\cdot(I+\omega J)(c+dN)={r^2\over|c'|}+d,\quad J(x,y)=(-y,x).
\]
The same normal is the Euclidean unit normal of the surface of revolution in its meridian plane. At \(u=\pi\), \(x=r_0>0,y=0,\theta'=1-\omega k=-1/5\). Therefore \(N\cdot(x,\Lambda y)=x N_x<0\) at this actual surface point for every finite positive diagonal choice, including any smooth variable \(\Lambda\). The rotating field has positive margin there and on the entire signed tube of a definite radius.

For explicit estimates, \(r>.20,\ r<.31\), \(.2\ge|r'/r|\), and \(|\theta'|\le2.2\). Hence \(|c'|/r\le\sqrt{.2^2+2.2^2}<2.21\) and the rotating signed margin exceeds \(.20/2.21-|d|\). Also, with \(v=r'/r\), \(v^2+(1+6v)^2\ge1/37\), so \(|c'|\ge r/\sqrt{37}\). From \(|r''|/r\le.24,\ |\theta''|\le1.2\), the polar second derivative gives \(|c''|\le7.16r\). The plane curvature is at most \(7.16(37)/r<1325\). The other principal curvature is bounded by \(1/(1.5-.31)<1\). Take \(a=1/2000\); all the curvature, signed positivity, axis and central-circle clearance requirements now hold. At \(d=0\) the quotient by (1) sends the meridian to its actual \(u-\pi\) angle and keeps its world longitude, so its degree has absolute value one. This example verifies a strict improvement for a genuine closed surface at all signed offsets in the stated nonzero tube. Its radius and topology furnish the example; the visible-amplitude target still requires the corresponding estimates for its own moving surface.

For a finite candidate a single shared word of world longitude, meridian coordinates and physical phase can be optimized directly in (4). The diagonal core baseline (3) can be retained as an explicit term. Both signs of \(B\), actual offsets, real piece/meridian extrema, independent shape-operator estimates and any center/degree debt should appear in its conclusions. Choosing unrelated values at separate material parameters would not implement the global field proved here.
