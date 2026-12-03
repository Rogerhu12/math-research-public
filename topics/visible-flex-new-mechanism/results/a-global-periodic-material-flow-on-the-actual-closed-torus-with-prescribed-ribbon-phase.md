# A periodic material flow on the actual closed torus that extends every true ribbon phase

Fix any width \(3/50\le w\le11/100\) from the [wider closed-torus theorem](a-continuum-of-wider-closed-tori-with-the-exact-ribbon-and-full-diameter-control.md). Use the genuine \(C^1\) signed curvature of the certified closed Hermite core, the corrected analytic entropy potential, and a smooth cutoff flat at both ends of each shoulder. The closed surface \(M\) has its induced metric \(g\). The protected ribbon is \(P(s,u)=\gamma(s)+uB(s)\), \(s\bmod L,\ |u|\le i=3/200\). On it \(g=(1+u^2)\,ds^2+du^2\).

There is a period-one family of diffeomorphisms \(\Phi_h\) of this actual closed surface, continuous in \(C^2\), satisfying
\[
 \Phi_h(P(s,u))=P(s+Lh,u)\qquad (|u|\le i).
\]
In particular the certified material displacement for the specified phase is realized on an entire closed motion. The construction below supplies a scalar test for its full metric error, including both sides of every cut and all times. The new error bound has not been evaluated on this surface. An isometry and the required post-graft reach ratio are still open.

## Constructing an admissible transverse coordinate on this input

The two framed edges have certified absolute linking number two. Consequently the genuine core is essential in \(M\). The two outer boundaries of the shoulder are parallel copies of the core, since they and the core lie in the same embedded graph annulus. Their exterior is a connected annulus in the actual analytic entropy torus. On that annulus solve the harmonic Dirichlet problem \(H=0\) at the positive true outer rim and \(H=1\) at the negative true outer rim. This is an existence argument on a known analytic surface with \(C^2\) rims. It requires no identification of a polygonal cut with either physical rim. [Framing proof and actual run](the-genuine-framed-ribbon-has-linking-number-two-and-an-essential-core.md)

Here \(dH\) has no zeros. The maximum principle and boundary point lemma give a nonzero normal derivative at every boundary point. Interior zeros, if any, have negative index for \(\nabla H\) by the local harmonic expansion in an isothermal chart. There can be only finitely many, by compactness, the boundary estimate and interior isolation. The tangent field obtained by rotating \(\nabla H\) by a quarter turn is nonzero and tangent on each boundary. Reflect this field across both circles to the double. It is continuous there and nonzero on the seams. On the resulting torus each interior zero occurs twice with its original index, while the total index is zero. Thus there are no zeros. Equivalently conformal uniformization takes the condenser to a round annulus with radial harmonic measure. Every intermediate level is a single circle. For example, the gradient flow of \(H\), divided by its squared length, carries one regular circle to the next on compact interior strips. A level sufficiently near either boundary is one circle by the boundary derivative.

In each outer collar on the analytic surface write \(x\ge0\) for the distance in true ruling-coordinate \(u\) from that rim towards the exterior, \(x=u-w\) at the positive rim and \(x=-u-w\) at the negative rim. The analytic-root graph exists a little past each rim by strict tube injectivity, positive vertical derivative, compactness and the inverse-function theorem. The \(x\)-curves have positive inward component in the exterior annulus. Put \(y=H\) at the positive rim and \(y=1-H\) at the negative rim. The boundary estimate gives \(y_x>0\). Use a common narrow range \(0\le y\le y_1<1/2\) at both ends and write \(x=x(s,y)\). Take \(c>\sup x_y\) there. Choose a smooth nondecreasing \(\zeta(y)\) equal to zero near zero and one on a neighborhood of \(y_1\). Set
\[
 q(s,y)=(1-\zeta(y))x(s,y)+\zeta(y)cy .
\]
Since \(x(s,0)=0,\ cy\ge x(s,y)\) and \(x_y>0\), one has \(q_y>0\). Define a circle-valued function \(f\), with period \(T=2w+c\), by \(f=u\) on both entire shoulders and the protected ribbon. Extend by \(f=w+q\) in the positive exterior collar, by \(f=T-w-q\) in the negative exterior collar, and by \(f=w+cH\) in the middle. At the negative rim the lift \(T+u\) agrees with \(T-w-x\). At the two middle interfaces the definitions agree on open neighborhoods. For the transition region where \(\zeta\) varies, \(q_y>0\) and both its end values are independent of \(s\). Its level curves are therefore circles parametrized by the old \(s\). This gives a primitive submersion on the whole torus with connected fibers. The middle cylinder and each entire shoulder have the same property.

## Normalizing the flow on each leaf

Give the torus the orientation for which \(*df\) evaluates positively on increasing \(s\) on the true ribbon. Put
\[
 Q=|df|_g^2,\qquad \beta=*df,\qquad
 A(t)=\int_{f=t}\beta>0,\qquad \eta=\beta/A(f).
\]
The normalized tangent vector field is specified by \(df(V)=0,\ \eta(V)=1\). Its flow has exact period one on every leaf since \(\int_{f=t}\eta=1\). On the protected ribbon \(Q=1,\ \beta=\sqrt{1+u^2}\,ds,\ A=L\sqrt{1+u^2}\). Thus \(V=L\partial_s\) there, including all the material marks used in the displacement proof.

The regularity needs a separate argument. A general \(C^2\) immersed surface and \(C^2\) transverse function only ensure a \(C^1\) vector field by this formula. For the present core the Frenet equations with \(\kappa\in C^1\) give \(T,N,B\in C^2\). The column \(P(s,u)+zN(s)\) has continuous \(\partial_s^a\partial_u^b\partial_z^d\) for \(a\le2\) and all \(b,d\). The centered entropy-kernel equation for the chosen shoulder, with its smooth flat cutoffs and a positive vertical derivative, consequently gives a height having continuous \(\partial_s^a\partial_u^b\) for \(a\le2\) and all \(b\). This follows by implicit differentiation, first any number of times in \(u\), then up to twice in \(s\). In a neighborhood of each new root the vertical cutoff is identically one. The flat ends ensure these derivatives agree with the true ribbon and the analytic-root graph across both joins. The same mixed regularity holds when the normal graph is extended beyond each outer rim. In the exterior transition where \(\zeta\) varies, \(H\) is interior harmonic on an analytic surface, hence smooth. Its composition with the true collar and the inversion in \(y\) have the same mixed regularity by \(y_x>0\). Right at a rim we use \(q=x\), so no high derivative of the Dirichlet solution at the \(C^2\) boundary is needed.

Thus the shoulder and the exterior transition admit a whole-leaf chart \(Y(s,t)\), \(t=f\), with continuous \(\partial_s^a\partial_t^bY\) for \(a\le2\) and all \(b\). Local whole-leaf charts in the middle can be taken smooth using the regular harmonic foliation. Write \(E=Y_s^2,\ F=Y_s\cdot Y_t,\ G=Y_t^2,\ D=\sqrt{EG-F^2}>0\), where the square of a vector denotes its squared length. Then
\[
 \beta=(E\,ds+F\,dt)/D,\qquad
 p(s,t)=\frac1{A(t)}\int_0^s E(\sigma,t)/D(\sigma,t)\,d\sigma
 \quad\bmod 1 .
\]
The density \(E/D\) has one continuous \(s\)-derivative and all needed \(t\)-derivatives, including the second. Since \(p_s>0\), \((s,t)\leftrightarrow(p,t)\) is \(C^2\), with \(p_{ss}\) using just one \(s\)-derivative of that density. The flow is \(p\mapsto p+h\) at fixed \(t\) in these charts. Different origins on a leaf change the angle only by a function of \(t\) and define the same physical map. Where the exterior chart overlaps the analytic middle, both define the same normalized flow by the intrinsic integral. Translation, the \(C^2\) chart changes and compactness give continuity in \(h\) in \(C^2\). These conclusions are for the chosen flat-ended shoulders or other graphs satisfying the indicated mixed regularity.

## Exact distortion on all leaves and all phases

With the convention \(d(*df)=(\Delta_gf)dA_g\), put \(q_0=\Delta_gf/Q\) and \(b=q_0-A'/A\). Since \(df\wedge\beta=Q\,dA_g\),
\[
 d\eta=b\,df\wedge\eta,\qquad
 A'(t)/A(t)=\int_{f=t}q_0\,\eta .
\]
The second identity follows by Stokes' formula on two neighboring leaves. In particular \(b\) has zero leaf mean. Cartan's identity gives \(\mathcal L_V\eta=-b\,df\) and \(\mathcal L_Vdf=0\). Define \(B_h(x)=\int_0^h b(\Phi_j x)\,dj\). Then
\[
 \Phi_h^*\eta=\eta-B_h\,df,\qquad
 g=Q^{-1}\big(df^2+A^2\eta^2\big).
\]
The two eigenvalues of \(g^{-1}\Phi_h^*g\) at \(x\) are exactly
\[
 \frac{Q(x)}{Q(\Phi_h x)}
 \exp\!\left(\pm 2\operatorname{arsinh}(|A(f(x))B_h(x)|/2)\right).
\]
Indeed the two covectors \((df,A\eta)\) transform by a unit triangular shear, hence the squared singular values above before the scalar ratio. For every \(0\le h\le1\),
\[
 |B_h|\le h(1-h)\operatorname{osc}_{f=t}q_0 .
\]
For \(0<h<1\), write the integral of the mean-subtracted function on the traversed arc as \(h(1-h)\) times the difference of its normalized means on that arc and its complement. Thus the absolute logarithms of both eigenvalues are bounded by the leaf oscillation of \(\log Q\) plus \(2\operatorname{arsinh}(A h(1-h)\operatorname{osc}q_0/2)\). If the resulting supremum over all phases in the requested interval is \(\le\log(1+10^{-6})\), the full relative operator metric error is at most \(10^{-6}\). Exact isometry for all phases is equivalent to \(Q\) and \(q_0\) each being constant on every leaf. For necessity the determinant gives invariance of \(Q\), and the vanishing shear for all \(h\) gives \(b=0\) by differentiation. The converse follows from the formula.

There is a lower-derivative implementation in any \(Y(s,t)\) chart. Put
\[
 C(s,t)=F/(D A)-p_t,\qquad \eta=dp+C\,dt,\qquad Q=E/D^2 .
\]
For the two actual positions \(x=(p,t)\) and \(x_h=(p+h,t)\) one has \(-B_h=C(x_h)-C(x)\). In particular the maximum absolute log-eigenvalue at that position and time is exactly
\[
 |\log Q(x_h)-\log Q(x)|
 +2\operatorname{arsinh}\!\left(A(t)|C(x_h)-C(x)|/2\right).
\]
It is independent of the leaf origins. This representation needs first derivatives of \(g\) in the \(t\) direction through the cumulative integral, and no differentiated curvature, normal geodesic fan or discrete phase identification.

## Physical conclusions and remaining tests

Take \(F_h=F_0\circ\Phi_h\) for the embedding of the selected actual torus. Its image is fixed and its material labels realize the certified entire ribbon phase. The genuine material witness divided by the global diameter upper is \(>0.30007409\). On the two known rigid helical plateaux its restricted motion is the exact pair of screws for every intermediate phase in the stipulated interval. The [five transported marks theorem](five-transported-marks-on-two-screws-separate-moving-registered-images.md) applies there. The [actual five-mark certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/46982317842) separates the endpoints and provides four affinely independent marks. Its five centers have \(|u|=3/400\), whereas all material witnesses in both determinant components of the [actual full-orthogonal displacement certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/46925676845) have \(|u|=3/200\). Choose the support disks with transverse radii below \(3/400\). Since the true-band flow preserves \(u\), these insertions avoid the material witnesses throughout the motion. Insert the marks after constructing the unmarked flow and transport each insertion by its own screw. The result is a closed embedded family continuous in \(C^2\) with noncongruent endpoint images and the required material lower bound. Choose the perturbation size \(\varepsilon\) so that \(D_{\rm upper}+2\varepsilon\) is still strictly below the material lower bound divided by \(0.3\). The witnesses at the two endpoints then have their original physical positions. On each rigidly transported replacement disk the new induced metric equals its own initial induced metric at every time. Elsewhere the full distortion is exactly that of the unmarked flow. Small localized insertions yield some positive uniform reach by compact \(C^2\) embeddedness and stability. This argument does not establish reach divided by diameter of at least \(0.1\), or the distortion threshold on this present metric.

For a constructive optimization on the actual surface the exterior height and the transverse coordinate are independent variables. Keep both unchanged on the protected ribbon. For an admissible reference leaf chart \((s,v)\) as above, one may perturb its height and set \(t=f=v+\psi(s,v)\) with periodic \(\psi\) vanishing near the protected ribbon and \(f_v>0\). Writing \(a=-f_s/f_v,\ d=1/f_v\), the covariant coefficients after inverting \(t=f\) are \(E=E_0+2aF_0+a^2G_0,\ F=d(F_0+aG_0),\ G=d^2G_0\), evaluated at the true inverse \(v(s,t)\). The density and shear expressions apply directly to these physical coefficients, with the height evaluated on the deformed surface. Compactly supported smooth full-exterior normal deformations can also be included on the analytic part. The exterior is free to change its initial metric during this search. Each retained candidate then has one fixed initial metric for its all-time comparison. The older harmonic collar elimination computes the conformal chart for a given Dirichlet problem. Here the transverse coordinate can be changed, agrees exactly on all true marks, and its leafwise shear enters the precise all-time Gram. Neither the old material-phase grid nor its harmonic coordinates supply these physical functions.
