# What transported offsets can do on a rotating roll

Let \(p\) range over an open planar material patch, \(\phi\) over an open interval, \(c=(\cos\phi,-\sin\phi)\), \(d=(\sin\phi,\cos\phi)\), \(s=c\cdot p\), \(y=d\cdot p\). Take a unit-speed planar directrix \(\Gamma(s)\) in the \(xz\)-plane. Write \(T'=-\kappa N,\ N'=\kappa T\), with \(N=(T_z,0,-T_x)\) and \(E=(0,1,0)\). The developed cylinder is \(F_\phi=\Gamma(s)+yE\). Its material orthonormal frame is the linear isometry \(O_\phi\) given by \(O_\phi(c,0)=T,\ O_\phi(d,0)=E,\ O_\phi(0,0,1)=N\). The conclusions below are local. They concern a continuum of distinct angles, spatially \(C^2\) positions, and an exact common metric. They give no one-ppm obstruction for a general free complement.

## A time-dependent normal height

Allow an arbitrary scalar \(h_\phi(p)\) at every phase and take \(X_\phi=F_\phi+h_\phi N(s)\). On every open patch where each point samples \(\kappa(c\cdot p)\ne0\) at some phase, an exact common metric is necessarily the developed Euclidean metric \(I\). Every phase then has \(h_y=0\) and
\[
 h_s^2+(1+\kappa(s)h)^2=1 .
\]
This last condition is also sufficient. It describes real alternative unit-speed directrices, with no imposed equality between heights at different phases.

Indeed the pointwise metric is
\[
 G_\phi=I+dh_\phi\otimes dh_\phi+
 \big((1+\kappa h_\phi)^2-1\big)c\otimes c .
\]
Put \(H=g-I\), \(q=d^THd\). Wherever \(q>0\), the \(d\)-column and the determinant give
\[
 dh_\phi=\pm Hd/\sqrt q,\qquad (1+\kappa h_\phi)^2=1+\det H/q.
\]
On any open set with \(H\) invertible one may choose an open range of phases with \(q>0\); the sign of the height derivative can be chosen locally for each such phase. Thus \(Hd/\sqrt{d^THd}\) is closed in \(p\) for every such \(d\). After multiplication by \(2q^{3/2}\) its curl is cubic homogeneous in \(d\), so all four coefficients vanish.

For completeness, diagonalize \(H=\left(\begin{smallmatrix}A&C\\ C&B\end{smallmatrix}\right)\) at the point by an orthogonal change of planar coordinates, \(C=0\) there. Subscripts are spatial partial derivatives. The four equations are
\[
 A_2=2C_1,\quad B_1=2C_2,\quad B A_1=2A B_1,\quad A B_2=2B A_2 .
\]
For \(P=\sqrt[3]{\det H}\,H^{-1}\), using the real signed cube root, these say \( \partial_kP^{ij}=\delta_k^i b^j+\delta_k^j b^i\) for some vector \(b\) at the point. This tensor identity holds in the original planar orthonormal coordinates as well. In particular \(P^{11}\) depends only on the first coordinate and \(P^{22}\) only on the second; \(2P^{12}_1=P^{22}_2\), \(2P^{12}_2=P^{11}_1\). Commutation of weak mixed derivatives gives \((P^{11})_{11}=(P^{22})_{22}\), a constant on a small rectangle. Integration yields
\[
 P=P_0+b_0p^T+pb_0^T+kpp^T
\]
with constant symmetric \(P_0\), vector \(b_0\) and scalar \(k\). This argument needs only \(H\in C^1\) and works for indefinite \(H\).

Fix one phase with \(\kappa\ne0,\ q>0\) on a smaller rectangle. Such a phase exists because nonzero curvature persists on an angle interval and a nonzero quadratic form has only finitely many zero directions there. Write \(D=\det P,\ Q=c^TPc\). Then \(Q\) depends only on \(s\), while \(D(s,y)\) is at most quadratic in \(y\). Direct two-dimensional inversion gives \(H=P^{-1}/D,\ q=Q/D^2,\ \det H/q=1/(DQ)\), with \(Q>0\). Differentiate the second height identity along \(y\) at fixed \(s\) and square, using \(h_y^2=q\):
\[
 D_y^2=4\kappa(s)^2Q^2 D(DQ+1).
\]
A quadratic \(D\) with nonzero leading coefficient gives different degrees on the two sides. So does a nonconstant linear \(D\). Thus \(D\) is constant in \(y\) and \(DQ+1=0\). This forces \(1+\kappa h=0\) identically on the segment, contrary to \(h_y^2=q>0\). This excludes every invertible \(H\) in the stated region.

If \(H\) has rank one, choose a phase with \(q>0,\ \kappa\ne0\). Since the invertible case has been excluded in a neighborhood, \(\det H=0\) there. Now \((1+\kappa h)^2=1\), so \(h=0\) or \(h=-2/\kappa(s)\) locally. Either gives \(h_y=0\), again a contradiction. Thus \(H=0\), proving the claim. This conclusion does not apply to a subpatch staying in an open straight portion at every phase.

## A fixed three-component displacement in the transported material frame

Instead take \(X_\phi=F_\phi+O_\phi(U_h,U_3)\), with all three components free in \(p\) but fixed in phase. On a connected small patch with \(U_3\ne0\) sampling a curved interval, every exact common metric in this class has
\[
 \kappa(s)=\frac{K}{1+\gamma^2s^2},\qquad
 U_3=-\frac{2}{K+2\gamma},\qquad U_h=\gamma U_3 p
\]
throughout the sampled phase window, for constants \(K\ne0,\gamma\). Conversely these expressions give a full exact family with common metric \((1+\gamma U_3)^2 I\). For the displayed solution this scalar cannot vanish since \(K\ne0\). The denominator \(K+2\gamma=0\) cannot give a finite nonzero height. When \(\gamma=0\) one obtains the opposite sheet of a circular cylinder at normal displacement \(-2/K\).

To see the necessity set \(A=(I,0)^T+dU\) (the derivative of \(p\mapsto (p+U_h,U_3)\)) and \(V=(U_3c,-U_h\cdot c)\). Then \(O_\phi^T dX_\phi=A+\kappa V\otimes c\). Its Gram difference from \(A^TA\) vanishes on \((d,d)\). Since \(d\) sweeps an interval, the common Gram must equal \(A^TA\) in every direction. For \(\kappa\ne0\), the mixed equation says \(c^TMd=0\) for \(M=U_3(I+dU_h)-U_h\otimes dU_3\). It follows that \(M=\lambda I\), including vanishing skew part. The remaining equation gives
\[
 2\lambda+\kappa(s)\big(U_3^2+(U_h\cdot c)^2\big)=0 .
\]
The derivative of \(U_h/U_3\) is a scalar matrix. On a rectangle its diagonal entries depend on different coordinates, hence both are one constant \(\gamma\). Write \(U_h/U_3=b+\gamma p\); then \(\lambda=U_3(1+\gamma U_3)\). The function \(-2/U_3-2\gamma=\kappa(s)(1+(b\cdot c+\gamma s)^2)\) is constant on material lines perpendicular to each \(c\) in the nonzero curvature interval. Consequently it is a local constant \(K\). Keeping \(s\) fixed and varying \(c\) in a small open interval gives \(b=0\), the stated profile and the height. The resulting nonzero \(K\) prevents a crossing to \(\kappa=0\) anywhere in that point's sampled connected phase window, by continuity. If \(U_3\equiv0\) on an open curved-sampling patch, the remaining condition is \(\kappa^2(U_h\cdot c)^2=0\), forcing \(U_h=0\). No classification of an entirely flat window is needed for either result.

The [closed gated body](R940-one-connected-material-saddle-and-a-transverse-shear-reach-every-cylindrical-winding-of-a-thick-closed-rolling-world.md) has a genuinely free exterior and a rolled metric on its specified material disk. A normal-only completion on a curved-sampling open patch can supply another developed sheet, but cannot create a nonflat common metric there. A frozen co-rotated offset has the more restrictive directrix profile above. Further physical completions can vary tangential and normal components together, or change the initial directrix or the material projection.
