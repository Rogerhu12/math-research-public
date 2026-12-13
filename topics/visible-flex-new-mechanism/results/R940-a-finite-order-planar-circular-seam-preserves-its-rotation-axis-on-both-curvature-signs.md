# A finite-order planar circular seam preserves the spatial rotation axis

Let a one-sided material collar have metric \(du^2+j(u)^2d\theta^2\), \(u\ge0\), with \(j>0\) smooth. Its rim is a true plane circle of radius \(j(0)\), developed once with the arclength clock, and the whole tangent plane there is the circle's plane. Write \(\epsilon=j'(0)=\pm1\). Suppose the curvature \(K=-j''/j\) has a first nonzero finite-order jet \(k_0u^n\), \(k_0\ne0\). For a smooth isometric immersion up to that rim, on an entire positive-width collar the material rotations are the actual spatial rotations about the original perpendicular axis through the rim center. Moreover \(n=2m-3\), \(m\ge2\) an integer, and the sign of \(k_0\) is \(\epsilon\).

For the sign and parity tests, \(C^{n+6}\) regularity suffices. For an allowed birth \(n=2m-3\), the symmetry assertion only requires a \(C^{m+4}\) immersion on the one-sided collar. The assertion applies to either side by measuring \(u\) into that side. In particular the actual surface cannot change its axis by adding a term flat in the transverse variable, even when no analyticity of the immersion is assumed. The finite order and the stated smoothness matter; this leaves the infinitely flat and lower-regularity cases open.

### A singular height equation with a regular principal coefficient

Put the rim in the horizontal plane. The height \(H\) satisfies \(H=H_u=0\) at \(u=0\). The [circular seam calculation](R940-a-planar-circular-seam-forces-angular-frequency-to-diverge-on-any-outward-saddle-collar.md) gives, for its first nonzero transverse coefficient \(H=u^m f(\theta)+O(u^{m+1})\),
\[
      K=\frac{\epsilon}{j(0)}m^2(m-1)f(\theta)^2 u^{2m-3}
                                      +O(u^{2m-2}).
\]
Only this first coefficient will be used. If every height coefficient through a possible leading order vanished identically, Taylor's theorem applied also to its angular derivatives would make the height determinant of higher order than \(K\). More explicitly, if they vanish through order \(q\) and \(H\in C^{q+2}\), then the radial, angular, and mixed Hessian entries are respectively \(O(u^{q-1})\), \(O(u^q)\), and \(O(u^q)\). Thus the determinant is \(O(u^{2q-1})\). Taking \(q=\lfloor(n+3)/2\rfloor\) excludes that alternative. At a point where the first coefficient is nonzero the displayed leading power determines the parity and sign. It then forces \(f^2\) to be one fixed positive number on the whole connected rim, so \(f\) is constant.

For either allowed sign and sufficiently small \(u>0\) one has \(1-j'^2>0\): its derivative is \(2jj'K\), and its zero at 0 has order \(2m-2\) and positive leading coefficient. Choose the sign of the smooth axisymmetric solution
\[
                 H_0(u)=\pm\int_0^u\sqrt{1-j'(v)^2}\,dv
\]
to agree with \(f\). Its leading coefficient has exactly the required magnitude by the same height determinant. Set \(y=H-H_0\) and write
\[
 U=H_{\theta\theta}+jj'H_u,\qquad
 C=H_{0,uu}/U,\qquad M=(y_{u\theta}-(j'/j)y_\theta)/U .
\]
Subtract the two height Gauss equations
\[
 H_{uu}U-(H_{u\theta}-(j'/j)H_\theta)^2
                 =Kj^2(1-H_u^2-H_\theta^2/j^2).
\]
Division by \(U\ne0\) for \(u>0\) yields
\[
  y_{uu}+C y_{\theta\theta}+D y_u-M y_{u\theta}+L y_\theta=0,
 \quad
 D=jj'C+Kj^2(H_u+H_{0,u})/U,\quad
 L=(j'/j)M+K H_\theta/U.                                      \tag{1}
\]
The leading term of \(U\) is \(j(0)\epsilon m f\,u^{m-1}\). In particular \(uC,uD,M,uL\) extend at least \(C^2\) to the rim under the stated finite regularity. To check division, \(H_{\theta\theta},H_u,y_{u\theta},y_\theta\) are at least \(C^{m+2}\) and all numerator terms in \(U,MU\) vanish through order \(m-2\). After removing \(u^{m-1}\), the resulting nonzero denominator has at least three continuous derivatives. Using \(K=u^{2m-3}k(u)\) in the last terms of \(D,L\) gives the same regularity there. In particular
\[
     uC(0)=\frac{m-1}{j(0)\epsilon},\qquad uD(0)=m-1 .
\]

### The negative-curvature side

Set \(t=\sqrt u\), \(Y(t,\theta)=y(t^2,\theta)\). Multiplying (1) by \(4u\) gives
\[
 Y_{tt}+4uC\,Y_{\theta\theta}+\frac{2uD-1}{t}Y_t
                    -2tM Y_{t\theta}+4uL Y_\theta=0.                    \tag{2}
\]
For \(\epsilon=-1\), \(q=-4uC\) is positive and bounded away from zero. The numerator of the damping coefficient tends to \(2m-3>0\). Multiply (2) by \(Y_t\) and integrate around the full circle. For the energy \(E=\int(Y_t^2+qY_\theta^2)\), the spatial second derivatives cancel after integration by parts. The mixed term integrates as a derivative of \(Y_t^2\) in \(\theta\), with bounded coefficient derivative. The damping has favorable sign. All other terms are bounded by a uniform constant times \(E\), using the first derivatives of \(q\). Hence \(E'\le C_1 E\) for \(t>0\). Both traces in \(E\) vanish at zero. Letting the starting time decrease to zero gives \(Y=0\).

### The positive-curvature side

For \(\epsilon=1\) put \(d=2m-2\) and instead form \(Y(x,\theta)=y(|x|^2,\theta)\) on a ball in \(\mathbb R^d\) times a short angular interval. The radial Laplacian supplies precisely the singular coefficient of (2). The resulting equation is
\[
 \Delta_xY+4uC\,Y_{\theta\theta}-2M\sum_i x_iY_{x_i\theta}
 +2\frac{uD-(m-1)}{u}x\cdot\nabla_xY+4uL Y_\theta=0,\qquad
                          u=|x|^2 .                                     \tag{3}
\]
The drift is bounded and the equation extends across \(x=0\). At the axis the principal matrix is \(\operatorname{diag}(I_d,4(m-1)/j(0))\). The factored denominators give \(C^3\) principal coefficients, hence locally Lipschitz second derivatives as in the original continuation theorem. The matrix is uniformly elliptic in a small chart, including the axis.

Here the solution is radial in \(x\), and \(Y(0,\theta)\) is zero throughout the angular interval. These two facts suffice even at finite regularity. Suppose it is nonzero near an axis point. By strong unique continuation it cannot vanish to infinite order there. Thus, writing \(I(r)=\int_{B_r}|Y|^2\) in all \(d+1\) coordinates centered at that point, there are \(r_i\downarrow0\) and a finite constant \(C_2\) such that \(I(2r_i)\le C_2 I(r_i)\). Otherwise the dyadic inequality with each arbitrarily large factor would give infinite-order vanishing. Dilate by \(r_i\) and normalize to unit \(L^2\) norm on the unit ball. Interior elliptic compactness gives a locally uniformly convergent subsequence on the ball of radius \(3/2\); the scaled lower-order coefficients tend to zero. The limit has unit norm on the unit ball, solves the constant-coefficient elliptic equation given by the above positive diagonal matrix, is radial in \(x\), and is zero on the angular axis. For the unique continuation theorem see N. Aronszajn, *A unique continuation theorem for solutions of elliptic partial differential equations or inequalities of second order*, J. Math. Pures Appl. 36 (1957), 235–249. [Original paper](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf)

This limit is real analytic. Its expansion near the center is \(\sum_{\ell\ge0}|x|^{2\ell}a_\ell(\theta)\) by rotational invariance. Its equation gives \(2(\ell+1)(2\ell+d)a_{\ell+1}=-[4(m-1)/j(0)]a_\ell''\). The axis trace sets \(a_0=0\), hence all coefficients vanish. This contradicts its unit norm. Thus \(Y=0\) near each axis point. Compactness of the rim gives a full collar.

Finally the horizontal projection metric of either branch is \(j'^2du^2+j^2d\theta^2\), with \(j'\ne0\) near the rim. In the planar coordinates \((j\cos\theta,j\sin\theta)\) the projection is a Euclidean local isometry and therefore one fixed planar rigid motion on the connected collar. Its boundary data fix the center and angular orientation. Together with \(H=H_0\) this gives the asserted physical rotation axis.