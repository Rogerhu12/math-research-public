# R893. A larger stationary shoulder and a diameter bound on the entire closed shell

## 1. A new fixed material outside the active annulus

Retain the R877 material on the entire active part, both Cartesian hard boundary registrations, the three marked bottom labels and the fixed plane of the top rim. Write \(R_b,Z_t,c,H\) for the exact binary constants RB, ZTOP, ROUNDING and MARK_HEIGHT of the R851 source, \(R_i=R_b+.001\) as evaluated there, and choose \(S=1/8\). The new stationary shoulder is
$$
X(\theta,\phi)=r e_r+z e_z,\quad r=R_i+S\sin\theta+2c\sqrt{\sin\theta},\qquad
z=Z_t-S(1-\cos\theta)-c\int_0^\theta\sqrt{\sin v}\,dv,\quad 0\le\theta\le\pi .
$$
The top flat annulus runs from \(R_b\) to \(R_i\). The bottom disk has fixed material Cartesian coordinates \((x,y)\), \(r\le R_i\), and height \(z_b-h(x,y)\), with \(z_b=z(\pi)\). The function \(h\) is the original sum of three \(H(1-|(x,y)-p_i|^2/r_i^2)_+^{5/2}\), with the same centers \((.11,.02),(-.15,.06),(.04,-.19)\) and radii \(.020,.024,.028\). These disks stay fixed throughout the family. Only their overall height changes from R851. They mark a held disk of diameter at least 1.5.

In increasing meridian arclength \(\sigma\), set \(e_\phi=(-\sin\phi,\cos\phi,0)\), \(T=\cos\theta\,e_r-\sin\theta\,e_z\) and \(n=\sin\theta\,e_r+\cos\theta\,e_z\). The metric is \(d\sigma^2+r(\sigma)^2 d\phi^2\). The six jets are
$$
(X,T,r e_\phi,-n/L,\cos\theta\,e_\phi,-r e_r),\qquad L=S+c/\sqrt{\sin\theta}.
$$
At the two ends \(1/L=0\), \(T=\pm e_r\). These are exactly the planar jets in continued arclength (decreasing radius on the bottom). The angular and mixed jets agree at every marked angle. In particular the curvature of a meridian tends to zero. The outward normal and signed curvatures are \(n,-1/L,-\sin\theta/r\). A chart through each seam is regular in arclength; \(\theta\) itself is used only away from the seam. The top flat annulus extends the stationary hard seam of the active field, whose actual six traces must agree. The bottom disk has metric \(I+Dh\otimes Dh\), as before its translation. This is one fixed global metric for all phases, with a newly chosen shoulder metric and the original entire active metric. No old whole-shell geometry or mixed contact is inherited from the smaller shoulder.

## 2. Both orders and both signs on the stationary set

Subtract \(S n\) on the shoulder. The resulting profile has radius \(R_i+2c\sqrt{\sin\theta}\), height \(Z_t-S-c\int_0^\theta\sqrt{\sin v}\,dv\), and radial slope \(dr/dz=-\cot\theta\), decreasing as \(z\) increases. Filling horizontal disks and using the two endpoint faces gives a compact convex body \(K\). The unmarked rotational surface and its planar ends are on \(\partial(K+\overline B_S)\). At a boundary point \(p\) the center \(p-Sn\) belongs to \(K\), and the outer tangent plane supports the whole parallel body. Consequently for any other unmarked point \(q\) both inequalities \(2\tau|\langle n_p,q-p\rangle|\le |q-p|^2\) hold at \(\tau=.12<S\). One can choose either point as source.

For the bottom graph, each Hessian has eigenvalues \(-5H b^{3/2}/r_i^2\) and \(5H\sqrt b(3-4b)/r_i^2\), \(b=(1-|x-p_i|^2/r_i^2)_+\) on the support. Its value and the first two derivatives vanish on the support rim. The supports are disjoint and \(|\sqrt b(3-4b)|\le1\), so the full planar Hessian norm is \(<.314\). Taylor's inequality gives \(2|\langle n_p,q-p\rangle|\le .314\,|q-p|^2\) in both orders for all graph points. Finally every altered label has radius \(<.223\), while the top annulus and shoulder have radius at least \(R_b>1.01999\). Their horizontal separation alone exceeds \(2\tau\). This proves the two ball inequalities on the whole stationary piece, including every label inside the bumps and both seams. Its curvatures have absolute value below 8. It does not control contacts with arbitrary active annular points.

## 3. Diameter and mixed contacts under the entire active metric gate

Let \(\ell\) be the length of an entire radial material line from its inner hard circle to the outer one. The R877 directed central length has upper endpoint \(600213171403729823859195118/2^{88}<1.94\) in its actual material return. In the original R858 binary-source exterior law, as retained by the R874 true infinite outer meridian, \(C=1/512\), \(\rho(d)=R_b-\sigma_0 d\), \(|z'(d)|=\sigma_0 W(d)\), and \(\sigma_0=\operatorname{fl}(1.02)/\operatorname{fl}(.22)<5\). On every dyadic piece \(0\le h\le1\) and \(W(d)=d^{5-2h}256^h/32\le8d^3\), since \(0<d\le C\). The outer arclength is \(\sigma_0\int_0^C\sqrt{1+W(d)^2}\,dd\le5C\sqrt{1+64C^6}<.010\). Thus \(\ell<1.95\). Assume the actual field on the whole annulus, at every material point and the phase in question, satisfies the relative Gram bound \(\eta\le10^{-6}\). Its physical radial path lengths are bounded by \(c_0=\sqrt{1+10^{-6}}\) times the corresponding material lengths. Grid peak and RMS do not establish this premise.

The original hard Enneper core of parameter radius at most \(3/4\) satisfies \(\rho^2+4z^2/3\le M^2\), \(M=57/64\), and \(|z|\le9/16\), by its explicit Cartesian formula. For two annular points at arclength \(s,t\), use their two inner endpoints or their two outer endpoints. The smaller bound is at most the average,
$$
|P-Q|\le\min(c_0(s+t)+2M,\ c_0(2\ell-s-t)+2R_b)
             \le c_0\ell+M+R_b<3.87.
$$
Two core points have distance at most \(2M\), and a core point and annular point at most \(c_0\ell+2M\). Stationary points have \(\rho<1.153,\ |z|<.872\); their total height range is below .262 because \(\int_0^\pi\sqrt{\sin v}\,dv\le\pi\). Thus their own diameter is below 2.33 and their distances to the core are below \(M+\sqrt{1.153^2+.872^2}\). For a stationary and annular point average the inner and outer bounds again to obtain
$$
\tfrac12\left(c_0\ell+M+\sqrt{1.153^2+.872^2}
+\sqrt{(R_b+1.153)^2+.262^2}\right)<3.27 .
$$
In particular \(D<3.88\), \(.03D<.1164<\tau\) and \(1.5>.2D\). Apply the premise at phase zero for the question's reference diameter, or uniformly for a bound at all phases. This controls the radius that would suffice. The full rolling inequalities, embeddedness and required image motion remain independent conditions.

The entire bottom has \(z<-.85999\); its distance to the core exceeds .29749. A point on the top annulus or side has \(\rho>1.01999,\ z<-.60999\). The unit linear functional \((4\rho-3z)/5\) gives its distance to the core at least
$$
.8(1.01999)+.6(.60999)-M\sqrt{.8^2+3(.6)^2/4}>.33 .
$$
The reverse triangle inequality therefore also gives distance \(>.2474>2\tau\) for annular arclength \(s\le .05\) under the same radial speed bound. Both orders and all relative azimuths follow. Points farther along the actual active annulus, including the moving side of the outer seam, can still enter either tangent ball. A finite field that fails the true metric premise must retain the measured mixed contacts.

## 4. Application to retained Cartesian fields

The old static meridian radius and its curvature obstruction identify the old physical input. Changing \(S\) retires that obstruction on this input. The R877 material length, its registered positive clock, the Enneper core and the R884 cone or full-blend annular positions and their material columns can be read at identical material labels and controls. Every changed stationary position, same-phase shell diameter, ordered ball contact, full opposite-image distance, rank or physical column combining old and new terms requires a new calculation. A phase uses the same stationary material tags, including its translated mark heights. A fully inserted cone still has to meet both active shoulders, all three Gram equations, all overlapping pairs and the macro-motion conditions. The estimates above give neither an isometric annulus nor an achieved value of the aligned Hausdorff separation.
