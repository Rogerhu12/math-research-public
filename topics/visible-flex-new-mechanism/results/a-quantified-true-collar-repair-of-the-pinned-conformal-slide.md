# Gluing a pinned conformal annulus into a genuine marked sliding torus

Suppose a \(C^k\) embedded torus, \(k\ge3\), contains the genuine parametrized ribbon \(P(s,u)=\gamma(s)+uB(s)\), with period \(L\) in arclength \(s\), on \(|u|\le w\). Let \(y=\operatorname{arsinh}u\); its metric is \(\cosh^2y\,(ds^2+dy^2)\). All claims below also apply with enough separate regularity for the listed coordinate maps. Cut the surface along \(u=0\). Write \(H\) for its harmonic measure with boundary values 0 and 1, \(C>0\) for capacity, \(c=C/L\), \(T=1/c\). Fix the signs of the rotated harmonic conjugate and the transverse variable so the conformal chart \(W=(p,H/c)\) has the prescribed orientations and \(p\in\mathbb R/L\mathbb Z\). If necessary use the reflected transverse parametrization \(P(s,-\sinh y)\) consistently below. The pinned harmonic annulus theorem supplies a degree-one diffeomorphism onto the flat cylinder; here we may instead assume this chart as data. In these physical coordinates the metric is
\[
  g=\Lambda(p,z)(dp^2+dz^2),\qquad \Lambda(W(x))=c^2/|dH(x)|_g^2 .
\]

The constant-\(H\) translations need not glue along the original material rim when their two traces disagree. Assume the following explicit correction is nonsingular. Choose \(0<e_0<e_1<\min(\operatorname{arsinh} w,T/2)\), and a smooth scalar shear \(\sigma(y)\), constant close to each end. On the central cylinder start with \(C_b(s,y)=(s+\sigma(y),y)\) as a map of flat cylinders. On each end, choose a real degree-one lift \(C_j(s,y)\) of
\[
 W\bigl(P(s,\sinh(y-jT))\bigr),\qquad j\in\{0,1\};
\]
the second coordinate needs no lifting. These functions are defined on the one-sided end strips \(0\le y\le e_1\) and \(T-e_1\le y\le T\). Choose cutoffs \(\chi_j\) equal to one within \(e_0\) of the respective rim and zero outside \(e_1\). Define the explicit periodic-equivariant correction
\[
        C(s,y)=C_b(s,y)+\sum_{j=0,1}\chi_j(y)(C_j(s,y)-C_b(s,y)).
\]
The subtracted functions are periodic in \(s\), so the cylinder map is well defined, and the second coordinate stays in \([0,T]\) by convexity. Require its oriented Jacobian to be positive throughout the compact cylinder (with chosen orientations) and its two boundary restrictions to be degree-one diffeomorphisms onto their corresponding rims. Then \(C\) is a diffeomorphism. Indeed it is a proper local diffeomorphism of manifolds with boundary, maps each boundary component bijectively, takes its interior to the interior, and so is a covering of degree one. The local boundary statement uses the nonsingular derivative and the matched interior side.

Set \(X=W^{-1}C\). On the end collars \(X(s,y)\) is the actual \(P(s,\sinh(y-jT))\), including all available derivatives. Consequently it descends across \(y=0,T\) to a marked parametrization of the smooth physical torus. For \(y\mapsto y+T\) the two one-sided germ coordinates are the same signed material coordinate on the original ribbon. The maps \(X_t(s,y)=X(s+t,y)\) thus form a continuous family of genuine embeddings with exactly the prescribed material displacement on the protected subribbon \(|u|\le\sinh e_0\). The protected width must contain the actual labels used in any material inequality. The construction also permits using a genuine ribbon wider than the selected marked one.

For its metric let \(J(s,y)=DC(s,y)\), \(\lambda(s,y)=\Lambda(C(s,y))>0\). On each horizontal leaf set
\[
 q(y)=\sup_{s,t}|\log\lambda(s+t,y)-\log\lambda(s,y)|,\qquad
 e(y)=\frac{\sup_{s,t}\|J(s+t,y)-J(s,y)\|}{\inf_s\sigma_{\min}(J(s,y))}.
\]
Use the same real cylindrical coordinates on both ends when evaluating these derivatives. For all translations and all base vectors, the eigenvalues of \(g_0^{-1/2}g_tg_0^{-1/2}\) lie between
\[
 [e^{q(y)}(1+e(y))^2]^{-1}\quad\hbox{and}\quad e^{q(y)}(1+e(y))^2.
\]
Indeed \(g_t=\lambda(s+t,y)J(s+t,y)^TJ(s+t,y)\). The differential in orthonormalized input and output is conjugate, up to orthogonal matrices, to \(\sqrt{\lambda(s+t,y)/\lambda(s,y)} J(s+t,y)J(s,y)^{-1}\). Its norm is at most \(e^{q/2}(1+e)\); interchanging the two points bounds its inverse. On exact physical collars the actual relative metric is identically one, independently of these upper bounds, because the true metric is independent of \(s\). In the central part \(J\) is constant on each leaf, so the sharp bound there is given by the conformal-factor variation alone. In the two transition collars the displayed formula can be evaluated on the explicit correction. For example \(\sup_y(e^{q(y)}(1+e(y))^2-1)\) is a whole metric defect upper, with the exact collars assigned zero.

This gives an actual smooth slide with a quantitative defect whenever the stated correction and estimates are verified on a smooth carrier. If all three pulled-back metric coefficients are independent of \(s\), the slide is exactly isometric. The correction does not improve large leafwise variation on the central region, and a piecewise linear positive chart alone gives neither a true smooth ribbon nor its conformal coordinate derivatives. Noncongruence of the image requires an additional mechanism, such as the four-mark true helical patch on a strictly thick invariant carrier.
