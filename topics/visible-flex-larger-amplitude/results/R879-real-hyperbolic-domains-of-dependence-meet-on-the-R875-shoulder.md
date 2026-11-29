# R879. The actual rigid angular data propagate through the shallow negative-curvature R875 shoulder

On the R875 metric the shoulder has no R874 elliptic bridge. Nevertheless two genuine hyperbolic domains of dependence from its prescribed rigid ends have common limiting material points. Each end determines the surface on its own domain even when the competing immersion has only spatial \(C^2\) regularity. Consequently no nonzero R875 phase with those end data is an exact isometry. This conclusion uses neither a constraint on the time parametrization nor either prescribed interior cap map.

## Characteristics on the real open shoulder

On the upper angular graph take \(s\in(-S,S),\ S=3.75\) with midpoint 0 and use the positive axial shoulder \(X_0(s,u)=(q+d j,B+p)\). Here \(\kappa(s)=-.04S'_5(|s|/S)/S\), \(U=1-\kappa d\), \(g=U^2ds^2+du^2\) and \(K=-U_{uu}/U=\kappa\alpha'\cos\alpha/U\). Work on \(J=(.01,.58)\) of true radial arclength. The turn has length \(.38\pi/2+10^{-6}>.596\), and on all of \(J\) the angular speed is exactly \(1/.38\), with \(\cos\alpha>0\). Throughout either angular half \(0<|s|<S\), \(K<0\). The two principal directions are the coordinate directions. Up to simultaneous reversal of the normal their second-form entries satisfy
\[
                   b_{ss}=U\kappa\cos\alpha,\quad b_{su}=0,\quad b_{uu}=\alpha'.
\]
For example, the planar part of \(X_{ss}\) normal to \(q'\) is \(U\kappa j\), and \(N=\cos\alpha\,j-\sin\alpha\,e_y\) or its negative. Directly \(X_{uu}=\alpha'(\cos\alpha\,j-\sin\alpha\,e_y)\). The reference asymptotic lines therefore obey
\[
                    |du/ds|=\sqrt{U|\kappa|\cos\alpha/\alpha'}.
\]
Since \(|\kappa|\le .04(1.875)/3.75=.02\) and \(d<.387\), this is at most \(v(s)=\sqrt{.38(1.008)|\kappa(s)|}\). The signed speed can vanish only in the limiting angular seam, outside the open half. The total angular travel bound from any true outer rigid collar to the middle is
\[
 \int_0^S v(s)\,ds
 \le\sqrt{.38(1.008) S\int_0^S|\kappa|\,ds}
 =\sqrt{.38(1.008)(3.75)(.04)}<.240.
\]
It is essential to justify that the unknown immersion shares the reference field in a protected region. Using the reference asymptotes alone would not establish this.

## A local \(C^2\) hyperbolic comparison in material coordinates

Suppose \(X\) is a \(C^2\) exact immersion of the same metric and \(X_*=X_0+T\) is a fixed reference translation. Near a point where their two-jets agree, pick a constant spatial unit vector \(e\) close to the common normal and put \(z=e\cdot X,\ z_*=e\cdot X_*\). We may assume \(z_{uu}\ne0\) and \(1-|\nabla_g z|^2>0\) throughout a neighborhood, for both maps. The same is true for three linearly independent choices of \(e\) from this open set. The normal component of the material Hessian is \(\nabla_g^2 z=(e\cdot N)b\). The Gauss equation at \(C^2\) holds pointwise: the moving-frame identity for the \(C^1\) tangent frame gives it distributionally, and both sides are continuous since the induced metric is the specified smooth metric. Hence
\[
 \det\nabla_g^2 z=K U^2(1-z_s^2/U^2-z_u^2).
\]
Here \((\nabla_g^2 z)_{uu}=z_{uu}\); in the other two entries subtract \(c=(U_u/U)z_s\) from \(z_{su}\) and \(b=(U_s/U)z_s-UU_u z_u\) from \(z_{ss}\). These formulas are valid on compact subrectangles of either strictly negative-curvature half.

Use the partial Legendre variables \((s,\eta)=(s,z_u)\) and \(w(s,\eta)=z(s,u)-u\eta\). Both the change and its inverse are \(C^1\). Direct differentiation gives
\[
 u=-w_\eta,\qquad z_s=w_s,\qquad w_{\eta\eta}=-1/z_{uu},\quad
 w_{s\eta}=z_{su}/z_{uu},\qquad w_{ss}=z_{ss}-z_{su}^2/z_{uu}.
\]
In particular \(w\) is \(C^2\). Dividing the determinant identity by \(z_{uu}\) gives the equation
\[
 w_{ss}+2c w_{s\eta}+ A w_{\eta\eta}=b,\qquad
 A=c^2+K U^2(1-w_s^2/U^2-\eta^2).
\]
On the right and in the coefficients evaluate \(g,K,U\) at \((s,-w_\eta)\), replacing \(z_s,z_u\) by \(w_s,\eta\). This dependence on the first jet alone is the regularity gain needed for uniqueness: the leading coefficients of the equation for any competing \(C^2\) height are \(C^1\). Moreover \(c^2-A>0\), with a positive lower bound on a sufficiently small compact neighborhood. These statements apply to the actual competitor and to the reference. Construct \(w_*\) on its own local coordinates and compare the two at the same \((s,\eta)\), on an open common image.

The difference \(v=w-w_*\) satisfies a linear equation with the leading coefficients of \(w\) and bounded first-order terms. Indeed subtract the two equations, and evaluate differences of \(A,b,c\) by the first-jet mean value formula, multiplying them by bounded second derivatives of \(w_*\). The coefficients in that formula stay in the smooth range after shrinking the neighborhood. The two distinct characteristic speeds are \(\lambda_\pm=c\pm\sqrt{c^2-A}\) and are \(C^1\) in \((s,\eta)\). To see uniqueness directly, introduce \(p_\pm=v_s+\lambda_\pm v_\eta\). Applying \(\partial_s+\lambda_\mp\partial_\eta\) to \(p_\pm\) and using the equation gives a linear combination of \(p_+,p_-\) with bounded coefficients; solving for \(v_s,v_\eta\) only divides by the separated speeds. Integrate these two transport inequalities along their genuine characteristics. On any sufficiently small truncated cone whose lateral boundaries sweep inward faster than either characteristic and with zero initial \(v,Dv\), the supremum of \(|p_+|+|p_-|\) is bounded by a constant times its time integral. Gronwall gives \(v=Dv=0\) in the cone. This proof uses \(C^2\) heights, so all displayed derivatives exist and no extra smoothness of the immersion has been assumed. Zero Cauchy heights and first derivatives transform to zero Cauchy data for the difference on the same initial \(\eta\) interval, since \(z_u=z_{*,u}\) there. Inverting \(u=-w_\eta\) returns equality in the original material coordinates.

At a point of existing agreement the material speeds corresponding to the transformed equation are the two reference asymptotic slopes. Explicitly slopes \(\lambda\) in \((s,\eta)\) pull back to \((\lambda-z_{su})/z_{uu}\) by differentiation of \(\eta=z_u\). The two roots then satisfy
\[
 b^*_{uu}\,(du/ds)^2+2b^*_{su}\,(du/ds)+b^*_{ss}=0 .
\]
For verification, \(z_{uu}=(e\cdot N)b^*_{uu}\), \(z_{su}-c=(e\cdot N)b^*_{su}\), and \((e\cdot N)^2=1-|dz|_g^2\). Thus the slopes are exactly the two entries computed above. Strict inequalities between reference slopes and a proposed material boundary speed persist on a sufficiently small new neighborhood by continuity of the actual coefficients and jets. Equivalently, transform such a moving boundary using \(\eta=z_u(s,u)\); its derivative is \(z_{su}+z_{uu}(du/ds)\), so strict cone containment is invariant, with the two sides exchanged if \(z_{uu}<0\). Applying the comparison to three independent \(e\)'s in small common cones establishes equality of the position vector there.

## A protected strip through each angular half

Choose \(s_b\in(0,S)\) sufficiently near \(S\) that a neighborhood of \(s_b\) has \(q_x>3.73\), as exists since \(q_x(S)>3.747\). Use the end data \(X=X_0+T_+\) there on the whole original radial interval. For travel toward smaller \(s\) write \(\tau=s_b-s\) and set
\[
 b_0(\tau)=\int_0^\tau[v(s_b-r)+.001]\,dr,\qquad
 J_\tau=(.01+b_0(\tau),\ .58-b_0(\tau)).
\]
The bound above gives \(b_0<.244\). Hence every slice contains the same material interval \((.255,.335)\). The two lateral boundaries sweep strictly inward relative to the allowed reference characteristic velocities throughout, including on any compact interval \(0\le\tau\le s_b-\varepsilon\).

Here is a precise continuation argument. On that compact truncated time interval take the first end time of agreement on all preceding closed slices. At an interior point of its last slice, both two-jets agree by continuity from the open region of agreement; the local strictly hyperbolic Cauchy comparison extends equality forward from a subinterval of that slice. At either of its two ends the same equality of the two-jets holds by the one-sided limit. There is a positive margin between the speed of the inward lateral boundary and both local reference speeds. Use a small neighborhood and a slightly smaller margin, so the candidate speeds in the partially transformed local equation remain within the margin. Zero initial data on the segment on the inside of the end therefore give a forward cone whose outside edge sweeps inward more slowly than the specified lateral boundary. Every nearby point of the next prescribed slices on the inside of that boundary is covered by this cone or an interior comparison. This can also be seen using subintervals ending successively closer to the edge and continuity at the edge. The three independent height comparisons hold on a common smaller neighborhood. Compactness of the slice gives a finite cover and a positive advance, contradicting a first stopping time. Starting agreement is supplied by the actual open rigid collar. It follows that \(X=X_0+T_+\) throughout this domain down to every \(s=\varepsilon>0\). No hyperbolic comparison through \(s=0\) is involved.

Reflect the identical construction on the left, using \(T_-\). For any \(u\in(.255,.335)\) the two one-sided material limits at \(s=0\) give
\[
                    X_0(0,u)+T_+=X(0,u)=X_0(0,u)+T_- .
\]
Thus \(T_+=T_-\). In R875 their horizontal difference is \(2D_a\), where \(D_a=\int_{\mathrm{one\ port}}(1-\cos(aP))\,dx>0\) at every \(t>0\). This excludes exact extension at each such phase even before requiring any prescribed field on the other shoulder or the two caps.

More generally the same proof applies on a strictly hyperbolic radial interval \((u_0,u_1)\) if the integrated one-sided speed bound from each rigid end to the common material limit is less than \((u_1-u_0)/2\) on the same interval. It is the nonempty overlap of the protected material intervals that forces the end translations to agree. A wider true angular characteristic budget, different end data, or an input whose negative-curvature topology differs requires a separate analysis. No quantitative exclusion at a relative Gram tolerance \(10^{-6}\) follows from this exact comparison: the argument uses the curvature and first derivatives of the identical prescribed smooth metric in the differential equation. The solved-subset, all-chord and macro-image results of R875 remain valid.
