# Transporting a whole material sleeve by the moving cap frame

**已证明。** Let \((s,u)\) be a regular annular material chart, with \(u\) periodic and a hard disk ending at \(s=b\). Write \(x=s-b\). Let \(F_0(s,u)\) be a true \(C^2\) initial immersion extending across the boundary, and let \(H_t\) be the given moving hard disk. On the hard side \(H_t\) and \(F_0\) have the same first fundamental form on an open collar up to the boundary, and \(H_0=F_0\). Use consistently oriented normals. Assume the boundary functions below are \(C^2\) in \(u\), with continuous time dependence in those norms. The helicoidal hard disks satisfy this condition by their explicit analytic charts and the smoothness of their complete boundary frames.

At \(s=b\) let \(L_t(u)\in SO(3)\) carry both tangent vectors of \(F_0\) to those of \(H_t\) and carry the oriented normal accordingly. This is a single-valued periodic rotation because the two regular tangent pairs have the same Gram matrix. Form the boundary vector
\[
 D_t=H_{t,ss}(b,u)-L_t F_{0,ss}(b,u).
\]
The tangential parts agree under \(L_t\), since the tangential Christoffel coefficients are determined by the common metric and its first derivatives. Hence \(D_t\) is normal to \(H_t\). Differentiating the identity \(H_{t,s}(b,u)=L_t F_{0,s}(b,u)\) in \(u\) proves
\[
 (L_t)_u F_{0,s}(b,u)=H_{t,su}(b,u)-L_t F_{0,su}(b,u),
\]
also a normal vector. These two facts use the whole circle and the agreement of the actual metric through first order.

Choose a scalar \(f(x)\) with \(f(0)=f'(0)=0,\ f''(0)=1\). On the free side define
\[
 Y=H_t(b,u)+L_t(u)[F_0(s,u)-F_0(b,u)] + f(x)D_t(u).
\]
This gives the same position and all five first and second material derivatives as \(H_t\) at every point of the rim. In particular, the mixed derivative agrees by the differentiated identity above, and the two pure angular derivatives follow by differentiating the common boundary trace. At time zero, \(L_0=I,\ D_0=0\), so the entire sleeve is precisely \(F_0\).

For a quantitative length comparison let \(P=(F_{0,s},F_{0,u})\), \(P_b=P(b,u)\), \(W=(D_t,(L_t)_uF_{0,s}(b,u))\), and \(E=(f'D_t,(L_t)_u[F_0-F_0(b,u)]+ f(D_t)_u)\). These are matrices with spatial column vectors. Their exact identity on the whole free sleeve is
\[
 I_Y-I_0=(L_tP)^TE+E^T(L_tP)+E^TE .
\]
There is cancellation \( (L_tP_b)^TW=0\). Suppose on \(|x|\le d\) we have
\[
 \|P-P_b\|\le k|x|,\quad
 \|E-xW\|\le m x^2,\quad
 \|W\|\le w,\quad\|P\|\le p,\quad\lambda_{\min}(I_0)\ge g_->0 .
\]
With operator norms, the relative error is then at most
\[
 \|I_0^{-1/2}(I_Y-I_0)I_0^{-1/2}\|
 \le {x^2\over g_-}\,[\,2kw+2pm+(w+dm)^2\,] .
\]
Indeed substitute \(E=xW+(E-xW)\) and use the cancellation in the two mixed terms. All five constants admit local bounds on a compact rim. The first follows from the initial \(C^2\) field. For the second, subtract \(xF_{0,s}(b,u)\) from the initial displacement with remainder at most \(\tfrac12x^2\sup|F_{0,ss}|\). The scalar requirements \(|f'(x)-x|\le c_1x^2,\ |f(x)|\le c_2x^2\) hold, for instance, for \(f(x)=x^2/[2(1+x^2/\sigma^2)]\). A sufficiently narrow common sleeve stays immersed by this estimate and compactness. It gives no curvature or diameter bounds on an arbitrary subsequent join.

If an existing whole candidate \(X_t\) already agrees to second order at the same hard rim, a smooth cutoff can taper \(Y-X_t\) to zero beyond a chosen width. The resulting physical map is \(C^2\) across both edges, leaves all original hard labels in place, and keeps the initial surface when \(X_0=F_0\). A cutoff that is one near the rim realizes the full quadratic estimate there. Where the cutoff changes, the term \((Y-X_t)d\chi\) belongs to the real derivative and a separate comparison is required. The same is true of curvature and contact of nonadjacent points, even at a finite accepted amplitude. [Explicit helicoidal hard pieces](R939-two-screw-pitches-change-the-complete-second-forms-of-open-spindle-caps-while-preserving-their-one-spherical-metric.md)

## A positive width with both ordered balls

For the fourth helicoidal family both original hard disks have uniform two-sided ball radius greater than 0.78673530. Take any \(0<r<0.78673530\), including the current target 0.716. For either disk the complete disk together with a sufficiently narrow positive width of the new sleeve satisfies both ordered ball tests throughout the full time interval. The assertion is uniform in time. When the transferred sleeve is tapered as above, the same conclusion holds provided the sewn family remains continuous in \(C^2\) and keeps those hard two-jets. [Whole-disk radius](R939-the-eight-helicoidal-spindle-disks-keep-their-common-spherical-metric-and-two-sided-balls-throughout-every-pitch-history.md)

Here are the details of the extension. Choose \(r_1>r\) below the proven uniform hard-disk radius. At every cap point the strict bound on both absolute principal curvatures holds with \(B<1/r\), uniformly in time. Continuity through the exact two-jet of the rim gives the same strict inequality with a possibly larger \(B<1/r\) on a fixed narrow free neighborhood. Suppose that every width \(d_j\downarrow0\) admits times \(t_j\) and two distinct material points in the cap and its \(d_j\)-sleeve that violate an ordered inequality. Pass to limits on the compact cap and compact time interval. If the limiting positions are different, the cap's \(r_1\) bound gives a strict \(r\)-margin at least \((1-r/r_1)|\Delta X|^2\), a contradiction by continuity. If the limiting positions coincide, the cap is an embedding, so both labels converge to the same label at the limiting time. A common immersed local chart, extended through the boundary, contains both for large \(j\). In the tangent graph at the first point the gradient vanishes there and its norm tends uniformly to zero along the segment between the projected points. Its Hessian has operator norm at most \(B(1+o(1))<1/r\), by the true bound on the shape operator and compact \(C^2\) chart control. Taylor's estimate gives \(2r|N\cdot\Delta X|\le rB(1+o(1))|\Delta X|^2<|\Delta X|^2\), the required contradiction. The same local charts and the injective cap exclude self-overlap on a sufficiently small sleeve by the same compactness argument.

This argument proves a positive common width but does not assign its value. For a pair with points in two different cap pieces, or a point further down the free bridge, it yields no separation estimate.

## Transfer by a moving exact frame on the whole sleeve

Suppose that the two hard maps also have explicit continuations \(H_0,H_t\) with one marked metric on a regular donor strip, and that this metric need not agree there with the original free surface \(F_0\). Choose the actual rotation \(L_t(s,u)\) taking the two differential columns and the oriented normal of \(H_0\) to those of \(H_t\) at every donor point. A common change of material variables may then be applied to these maps and to \(L_t\). The identity \(dH_t=L_t\,dH_0\) remains valid after pullback. In particular a tapering radial parameter need not be inverted to find the spatial rotation. The same statement holds with different sphere isometries on the two occurrences of one underlying spherical metric.

Set
\[
 E=F_0-H_0,\qquad Y_t=H_t+L_tE,\qquad V_i=L_t^T(\partial_i L_t)E .
\]
Then \(dY_t=L_t(dF_0+V)\) everywhere. If \(I_0=(dF_0)^TdF_0\) and \(c=\|V I_0^{-1/2}\|\), its complete relative metric error is at most \(2c+c^2\). This follows because \(dF_0 I_0^{-1/2}\) has orthonormal columns. More precisely, its signed relative tensor is the sum of the two mixed products between those columns and \(V I_0^{-1/2}\), plus the square of the latter. The bound requires no estimate of the derivative of \(F_0-H_0\). Initial identity \(H_t=H_0,L_t=I\) at time zero gives \(Y_0=F_0\) everywhere. Wherever the old free material agrees with \(H_0\) through order two, the new transfer agrees with \(H_t\) through order two. For a \(C^2\) initial surface matching two jets at the rim, Taylor gives \(E=o(x^2)\) uniformly on compact parameter and time sets. A bounded one-sided third radial derivative upgrades this to \(E=O(x^3)\). With bounded \(dL_t\) and regular \(F_0\), the corresponding relative metric error has the same order.

On the regular donor strip the angular velocity in any material direction also has an intrinsic formula. Let the common donor metric be \(g_H\), and let \(b_t,b_0\) denote the normal-valued second forms identified via \(L_t\) and consistently oriented unit normals. The skew matrix \(\Omega_i=L_t^T\partial_i L_t\) carries each tangent column of \(H_0\) to a normal vector with scalar coefficient \((b_t-b_0)_{ij}\). This follows by differentiating \(H_{t,j}=L_t H_{0,j}\); the tangential Christoffel terms cancel. Skew symmetry determines the action on the normal, so \(\|\Omega(v)\|=\|(b_t-b_0)(v,\cdot)\|_{g_H^{-1}}\). Thus the physical strain of the transfer is controlled by the displacement \(E\) and the difference between the true donor shape operators. This last simplification is taken before any singular pullback. Curvature still uses the real second derivatives \(Y_{t,ij}=H_{t,ij}+L_t E_{ij}+L_{t,i}E_j+L_{t,j}E_i+L_{t,ij}E\).
