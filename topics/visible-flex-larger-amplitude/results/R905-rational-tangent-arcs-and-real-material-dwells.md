# R905. Continuous four-moment closure by rational spherical arcs and real straight dwell intervals

Run109 gives lower bounds for a quadrature covariance with a genuine protected weight at four individual nodes. This construction gives each of those directions a true positive interval of material arclength, while retaining five curved subarcs, two independently controlled nonplanar waypoints, the physical transverse radius reservation, both moving Cauchy rim positions and the complete three-dimensional endpoint displacement. For every fixed choice of its material words it defines one physical position, including between every pair of addressed material stations. Its continuous tangent covariance is an integral along that position's own arclength.

## 1. Actual turning arc and positive continuous speed

Use the corrected R895 director and the actual R901 matching endpoint frame. Let \(A,B\) be consecutive actual unit waypoint vectors, \(d=\arccos(A\cdot B)\in(0,\pi)\), \(E=(B-\cos(d)A)/\sin(d)\), \(k=\tan(d/2)>0\). Use the polynomial \(b(s)=3s^2-2s^3\) on \(0\le s\le1\) and set \(z=kb(s)\). Then
\[
 T(s)=\frac{(1-z^2)A+2zE}{1+z^2},\qquad
 \phi(s)=2\arctan z,\quad |T_s|=\phi_s=\frac{2kb'(s)}{1+z^2}.
\]
Here \(b'(s)=6s(1-s)\ge0\) everywhere. The arc data and \(k\) vary with the material and phase, but this sign never changes. The endpoint derivative \(T_s\) is zero at both ends for all these inputs. There is no differentiation across a sign choice in the reserved term \(r|T_s|\).

On each of the five actual arcs prescribe a positive Bernstein polynomial \(P_j(s)\) whose scalar coefficients are \(\exp(24\tanh(W_{jm}/24))\). The original angular/time words determine all \(W_{jm}\). Define the positive density \(h_j(s)=(1+z_j^2)P_j(s)\), normalized by **one** sum of true integrals over all five arcs times the remaining physical length \(M\). A third-degree polynomial clock with moderate large-angle motion is sufficient because \(h\) stays strictly positive even when that clock stops. For \(0\le a\le1\),
\[
 \int_0^a h_j\,ds=N\int_0^a(1+z_j^2)P_j\,ds,\quad
 \int_0^a T_jh_j\,ds=N\int_0^a[(1-z_j^2)A_j+2z_jE_j]P_j\,ds .
\]
Both right sides are polynomial primitives at their actual argument, with \(N=M/\sum_j\int_0^1(1+z_j^2)P_j\). The reserved terms are
\[
 r\int_0^a |T_s|\,ds=r\phi(a),\qquad
 r\int_0^a T|T_s|\,ds=r\{\sin\phi(a)A+[1-\cos\phi(a)]E\}.
\]
At \(a=1\) they sum to the actual original five-arc reservation \(r\sum d_j\) and \(r\sum\tan(d_j/2)(A_j+B_j)\). Thus \(r=.17\) has not been reduced. All sums and primitive evaluations refer to this very continuous function.

## 2. Real positive dwell times and complete spatial endpoint

In the local physical matching frame let the residual length and displacement after the analytic reservation be \(b_0=(M,D)\). The four anchor directions and their augmented matrix \(A_4\) are those of R901. When the hypotheses \(p\ge.72,\ \theta\le.04,\ L_c\ge.908\) hold for the actual matching data, the original safe twelve-step deformation gives four residual masses \(u=A_4^{-1}b_0\), each strictly greater than \(.0008\). In this representation these columns are the *actual* dwell directions, so no broadening matrix or additional factor of three intervenes.

To continue the endpoint allocation smoothly wherever the full six-vertex hull supplies a strict interior, one can add nonnegative dwell times at the other two waypoints. The target mass at those two vertices is \(M(x,y)\). The remaining four residence times are the real affine coefficients from \(A_4^{-1}\), with the two extra weighted columns subtracted first. On the fixed square \([0,1]^2\), integrate the weight \(\prod_{i=1}^6 (c_i/M)_+^4\) and its product with each \(c_i\), where \((a)_+=\max(a,0)\). Normalize by its integral. If the affine feasible polygon has positive area then its interior has all six \(c_i>0\), the resulting six coefficients are strictly positive and sum to exactly the target mass and spatial moment. A target in the strict interior of the complete three-dimensional hull admits strictly positive six barycentric weights: subtract a sufficiently small positive sum of all six columns, solve for the remaining interior target, then add that sum back. The full six-point matrix has rank four since \(A_4\) is invertible. Therefore its two free coordinates contain an open feasible set. Conversely, lack of interior is a genuine restriction and is reported. The integrand on the fixed square is jointly \(C^3\), including at active faces. Local differentiation up to order three may hold the integration domain fixed, since the corresponding boundary integrands vanish. The clipped polygon moments are integrals of polynomials of known degree and can be evaluated by polynomial-exact triangle integration. This also covers an interior target lying on the boundary of every apparently suitable single tetrahedron.

A smooth partition selects the four-vertex branch identically when each deformed \(u_i\ge.0007\), the full six-vertex branch when any \(u_i\le.0002\), and blends their actual positive solutions in between. A second smooth transition between the protected twelve-step and unrestricted yaw words is identically protected where the initial masses exceed .0032 and identically unrestricted when any initial four-mass is below .001. It invokes the protected recurrence only on its open positive domain. These changes concern the actual word. They make no replacement of a negative hull by a positive one. Denote the resulting nonnegative dwell base by \(u\), retaining strictly positive masses at the four original anchors. At an inactive additional waypoint its mass can vanish with the partition's first two derivatives.

Represent the continuous free moment \(\sum_j\int h_j(1,T_j)\) by \(v\) on the four true anchors and zero at the two extra vertices. Apply the positive majorant of R902 only at the four anchors, \(s_+(x)=(x+\sqrt{x^2+.01^2})/2,\ \alpha=(1+\sum_{i=1}^4s_+(v_i/u_i-1))^{-1}\), and set \(\widehat\alpha=3\alpha/4,\ c_i=u_i-\widehat\alpha v_i\). The cancellation-free expression of R902 gives \(c_i>u_i/4>.0002\) on the protected domain. The two other masses retain their original values. Traverse the actual directed curve in its genuine order: dwell at its first vertex, turn along its first arc, dwell at the next vertex, and so on through the final dwell. Each dwell has physical length \(c_i\). Each arc has speed \(r\phi_s+\widehat\alpha h_j>0\). Their exact total material length and complete endpoint displacement are
\[
 \sum_i c_i+\sum_j\int(r\phi_s+\widehat\alpha h_j)=L_c,\qquad
 \sum_i c_i t_i+\sum_j\int T_j(r\phi_s+\widehat\alpha h_j)=G_{\rm goal}.
\]
Here \(G_{\rm goal}=(-Hz,Hp,0)\) with \(H=.50\) and isometry from the material frame back to world space maps this to the actual vertical offset between the two Cauchy rims. Physical lengths and endpoint positions can therefore be computed before any surface sampling.

## 3. A single position and its true material two-jet

In each arc let \(S(s,y)\) be cumulative physical length, \(Y(s,y)\) cumulative world position, including all upstream arcs and dwells, and let \(y\) be a material angular or phase coordinate. At fixed physical arclength \(l\), solve \(S(s,y)=l\). On each compact admissible parameter set \(S_s>0\), so this defines a smooth local inverse. In one material direction \(y\),
\[
 s_l=1/S_s,\quad s_y=-S_y/S_s,\quad
 s_{yy}=-(S_{yy}+2S_{sy}s_y+S_{ss}s_y^2)/S_s .
\]
The actual spatial rows are
\[
 F=Y,\quad F_l=T,\quad F_{ll}=T_s/S_s,\quad
 F_y=Y_y+Y_s s_y,\quad F_{ly}=T_y+T_s s_y,\quad
 F_{yy}=Y_{yy}+2Y_{sy}s_y+Y_{ss}s_y^2+Y_s s_{yy}.
\]
The equality \(Y_s=S_sT\) holds identically for these primitives. In a straight segment beginning at \((a(y),Z(y))\) the definition is \(F(l,y)=Z(y)+(l-a(y))t_i(y)\). This expression retains the first and second derivatives of the actual moving dwell start and of its changing duration. A physical optimizer direction enters the same chain rule and carries the derivatives of \(M,D,\widehat\alpha,u,c,T\) and every upstream prefix. For the field material coordinate \(x\), replacing \(l\) by the original signed material clock gives \(F_{xx}=l_x^2F_{ll}+l_{xx}F_l\), \(F_{xy}=l_xF_{ly}\).

At a moving boundary \(l=a(y)\), both sides have the same position, the same true tangent \(t_i(y)\), and \(F_{ll}=0\), since the facing arc has \(T_s=0\) while \(S_s>0\). Differentiate their identity \(F(a(y),y)=Z(y)\) once and \(F_l(a(y),y)=t_i(y)\) once. These give equality of both \(F_y\) and \(F_{ly}\). A second differentiation of the position identity then gives equality of \(F_{yy}\), including the terms \(2F_{ly}a'\), \(F_{ll}(a')^2\) and \(F_la''\). The same argument uses each pair of material and phase directions. At a vanishing extra dwell both adjacent stopped arcs and the zero-length line have the same two-jet. At the initial and final central boundaries the matching collar has the same position, unit tangent and zero terminal radial acceleration. This proves the glued position is \(C^2\) wherever the rim data and selected strict interior exist. Smoothness in a phase parameter is conditional on smooth phase-dependent rim data. No differentiation through an arbitrary numerical integrator's step-sequence branch is used to claim such a phase theorem.

## 4. Physical curvature and continuous covariance

On each curved subarc \(|F_{ll}|=\phi_s/(r\phi_s+\widehat\alpha h_j)<1/r\); it vanishes on each dwell and every moving join. This is a transverse normal-curvature bound only. In the actual full arclength probability measure \(dl/L_c\), all four protected orientations have genuine masses at least \(c_i/L_c\) because the position traces physical straight intervals of those lengths. Its true mean is \(G_{\rm goal}/L_c\). The completed-square argument of R902 therefore gives, in unscaled physical coordinates,
\[
 \lambda_{\min}\left(\frac1{L_c}\int (F_l-\bar T)(F_l-\bar T)^T\,dl\right)
 \ge \frac{\min_i c_i}{L_c}\min(2,\cos^2\theta,2\sin^2\theta)
 > .0002\,2(.01999)^2>1.59\,10^{-7}.
\]
No atom in this formula is a quadrature-node surrogate. It is the pushforward by the physical tangent map of a positive interval of actual material arclength.

For a full torus the actual Cauchy and incoming tangent conditions still require verification on the material set to which the quantitative estimate is applied. Each independently reconstructed donor and Cauchy shell has its own initial metric. For each physically frozen model a separate evaluation can refine its sections and angle/time probes without changing the stored material or physical word, or the analytic five-arc primitives just defined. Complete \(g_0\)-relative Gram, full second fundamental form, contact, global reach, grip and shape distance are evaluated independently; they do not follow from a bound for tangent covariance.
