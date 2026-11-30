# R1129. Exact nonlinear shooting of the entire marked return and an embedded macroscopic ring of controlled cells

We close the second cycle left open by (6)–(9) of R1126. The old closed tube in R1126 §§1–4 is a different reference. Here every surface in a closed family has two *constant, common* characteristic speed squares. The construction has a large fixed open grip, macroscopic held displacement, and a positive reflection-allowed shape distance. The third Gram entry remains. We bound it relative to the actual initial metric of each fixed ring, and prove why simply adding cells fails the normalized thickness requirement.

## 1. A true cell with a marked return map

Use the fixed phase-zero noncircular spherical link of R1126, including a protected open small-circle arc, with \(C(s)=2n(s)\), \(|C'|=1\), circumference \(T=2\pi\). Use the actual sufficiently small positive \(b\) of R1126 §5, and put
\[
 A=C'-bn,\qquad B=bn,\qquad d=\int_0^T B,\qquad h=|d|>0 .
\]
Thus \(|A|^2=1+b^2,\ |B|^2=b^2\); the positive axial component of \(n\) proves \(d\ne0\). We need only \(C^1\) controls and \(C^1\) tangent functions. The actual fixed link has more regularity, including at its finite-order tags. Its small-circle subarc has axial coordinate \(\cos\beta>0\) and nonzero transverse radius \(\sin\beta\).

Write \(x\le y\le x+T\), with simultaneous angular period \((T,T)\). For a real \(C^1\) function \(\sigma\) periodic in each argument, zero in a fixed neighborhood of \(y=x\bmod T\), solve
\[
   X_y=Y_x=\sigma X\times Y,\qquad (X,Y)|_{y=x}=(A,B),\qquad
             F_x=X,\quad F_y=Y,\quad F(x,x)=C(x).                    \tag{1}
\]
At \(\sigma=0\) the actual position is \(F_b(x,y)=C(x)+\int_x^yB\). R1126 gives direct global existence on finite cuts and proves that this map extended across all cuts is a properly embedded cylinder, with \(F_b(x,y+T)=F_b(x,y)+d\). In particular the cross product \(A(x)\times B(y)\) has a positive minimum norm on the whole product of the two angular circles. Near zero, the full solution map is continuously Fréchet differentiable into \(C^1\) tangent fields on the compact cylinder and \(C^2\) positions. This follows by small-strip contraction of the two characteristic integral equations; in \(C^1\), differentiation of an integral gives its endpoint term and an integral of first derivatives. One can first contract in the supremum norm, solve the differentiated linear Volterra equations and then differentiate with respect to the control. Products are bounded in \(C^1\), quadratic remainders tend to zero in that norm, and only finitely many strips are needed. This argument also gives local boundedness of the corresponding operator norms.

Measure the two complete terminal tangent functions and a marked point,
\[
 \mathcal P(\sigma)=\big(X(x,x+T),Y(x,x+T),F(0,T)\big).              \tag{2}
\]
The endpoint spaces of tangent functions are the \(C^1\) maps to the spheres of radii \(\sqrt{1+b^2}\) and \(b\). Their sum has zero integral, since it is the derivative of the closed terminal trace. This defines a Banach submanifold near \((A,B)\). Indeed the derivative of the integral on the product of the spheres is onto \(\mathbb R^3\): an annihilator would have to be parallel to \(A(x)\) at every \(x\), which is impossible on the small-circle subarc. Compactly supported tangent test functions give three independent directions. The third factor in (2) is ordinary \(\mathbb R^3\). Its base value is \(C(0)+d\).

## 2. Solving the entire tangent linearization while preserving two open collars

Let \(U(x)\perp A(x),\ V(y)\perp B(y)\), with \(\int(U+V)=0\). The first two components of the derivative of (2), for a variation \(f\), are exactly
\[
 U=A\times M,\quad M(x)=\int f(x,y)B(y)\,dy,\qquad
 V=B\times N,\quad N(y)=\int f(x,y)A(x)\,dx .                       \tag{3}
\]
The integrals in this identity run over complete circles. Choose
\(M_0=-A\times U/|A|^2,\ N_0=-B\times V/|B|^2\).
One can add \(\lambda A,\mu B\) without affecting (3). We require
\[
          \int A M^T=\int N B^T=J .                                 \tag{4}
\]
For \(M_0,N_0\) the antisymmetric part of their difference is zero by \(\int(U+V)=0\): the axial vector of \(AM_0^T-M_0A^T\) is \(-A\times M_0\), and that of \(N_0B^T-BN_0^T\) is \(B\times N_0\). The symmetric part can always be repaired using \(\lambda,\mu\) supported in the fixed small-circle subarc. Here is the rank check. On that arc the values of \(B\) have a constant nonzero axial component \(b\cos\beta\) and describe an open arc of a circle of transverse radius \(b\sin\beta\). The values of \(A\) also run over an open circle about that axis, with axial component \(-b\cos\beta\) and transverse radius \(\sqrt{1+b^2\sin^2\beta}\), since the transverse projections of \(C'\) and \(n\) are perpendicular and \(|C'|=1\) there. A real quadratic form annihilating every vector on a circle of axial component \(a\ne0\) and radius \(r>0\) must be a multiple of \(v_2^2+v_3^2-(r/a)^2v_1^2\). Expand its restriction into the five harmonics \(1,\cos\varphi,\sin\varphi,\cos2\varphi,\sin2\varphi\). An open arc suffices. The two ratios \(r^2/a^2\) are different for \(A,B\). Thus a simultaneous annihilator is zero, and the integrals \(\int\lambda AA^T-\int\mu BB^T\) span all symmetric matrices. Smooth test functions on this arc and a fixed six-dimensional inverse suffice. These operations are bounded in \(C^1\).

Set \(G_A=\int AA^T,\ G_B=\int BB^T\). Both are invertible by the same subarc. For the corrected \(M,N\) an unrestricted scalar control is
\[
       f_0(x,y)=M(x)^TG_B^{-1}B(y)+A(x)^TG_A^{-1}N(y)
               -A(x)^TG_A^{-1}JG_B^{-1}B(y).                          \tag{5}
\]
Applying (4) in each integration proves (3). This is a bounded \(C^1\) operator \(S\) of \((U,V)\), taking values in scalar functions on the product torus.

It is important that the final inverse have *open unaltered collars*. Multiply (5) by a smooth periodic function \(\chi_\delta(y-x)\) supported at distance at least \(\delta\) from \(T\mathbb Z\) and equal to one at distance at least \(2\delta\). If \(P\) denotes the tangent operator (3), then on its compatible tangent space
\[
       \| I-P\chi_\delta S\|_{C^1\to C^1}\le C\delta .                \tag{6}
\]
For the lost row integral use \(v=y-x\) as integration variable. An \(x\) derivative differentiates the input integrand along \(\partial_x+\partial_y\) and differentiates the physical \(B(x+v)\); it never differentiates the cutoff. The interval has total length at most \(4\delta\). Use \(v=x-y\) for the column integral and the same bound; the outside cross products with \(A,B\) are uniformly \(C^1\). The outputs of (3), even after cutoff, satisfy exactly the tangent-plane and integral conditions, so (6) is an endomorphism estimate on the correct Banach space. Fix \(\delta\) small enough for a Neumann series to invert it. The new bounded right inverse is \(\chi_\delta S(P\chi_\delta S)^{-1}\).

The last component of (2) need not equal the marked displacement delivered by this inverse. R1126 §6 supplies three independent mark controls with both complete tangent functions identically zero. In detail, order four disjoint intervals \(I_1<J_1<I_2<J_2\) inside an unwrapped portion of the small-circle arc, and choose scalar tests on the first pair of \(I\)'s with physical \(A\) moments \(a,-a\), and on the \(J\)'s with physical \(B\) moments \(b_1,-b_1\). The scalar product of the two tested sums has zero row and column moments. In the ordered triangle for the marked initial-to-terminal displacement exactly three rectangles contribute, giving \(-a\times b_1\). Take three vector pairs whose cross products span \(\mathbb R^3\). For a given marking origin, one can order the intervals after that origin; when the tangent outputs vanish the marked displacement is constant around the full circle. Shrink the already chosen \(\delta\), if necessary, so all these products vanish on its two collars. Make the three-vector correction after (6). This proves a bounded linear right inverse for the *entire* derivative of (2), with the collars held.

Apply the ordinary Banach inverse function theorem in the range of this right inverse, a closed complemented subspace of the closed control space with the specified collars zero. In a chart of the submanifold in §1 the restricted derivative is an isomorphism. There is thus a single continuously differentiable local section through the zero control. It achieves any nearby true pair of sphere-valued tangent functions with zero integral of their sum and any nearby marked position, with control norm bounded by a constant times the size of the change. In particular for any direct spatial isometry \(g(z)=Qz+v\) near \(g_*(z)=z+d\), the section gives a cell \(U_g\) whose terminal position and tangents are precisely \(gC,QA,QB\). Prescribe the marked point \(g(C(0))\). The full terminal position equality follows by integrating \(Q(A+B)\). Both open cut collars have zero control; near either seam the field is a straight sum, with its two separated tangent functions determined by their boundary values. Thus corresponding collars are genuinely related by \(g\), with positions and both derivatives through order two, also in the material coordinates. Entrance is unchanged. At \(g_*\) the section gives exactly \(F_b\). The full finite-width \(C^2\) norm difference from \(F_b\) is at most \(C\,\mathrm{dist}(g,g_*)\) in a fixed Euclidean chart near \(g_*\). No assertion that the identity is in this neighborhood is required.


## 3. An equal-perimeter moving backbone with a fixed arc

The backbone is planar and is parametrized by a single material arclength coordinate; its SE(3) frames only prescribe the cells' *ends*. The cells themselves are genuinely three-dimensional. In a fixed plane take the convex hull of a unit disk about zero, a radius-.25 disk about \(2.75e_t\), and a radius-.30 disk about \(e_m\), where \(e_\theta=(\cos\theta,\sin\theta)\), \(m=3.82\), and \(0\le t\le\pi/2\). Its support is
\[
 h_t^0(\theta)=\max\{1,\ .25+2.75\cos(\theta-t),\
                                     .30+\cos(\theta-m)\}.
\]
Convolve on the circle with the positive smooth even unit kernel of R1126 supported in \((-10^{-6},10^{-6})\), obtaining \(h_t\). Each moving packet has half-width \(\arccos(.75/2.75)<1.296\), while the fixed one has half-width \(\arccos(.70)<.796\). The least angular separation of their centers in this time interval exceeds \(2.249\). Their supports, even after convolution, are disjoint. Hence the support is one constant plus a translate of a *fixed* moving function and a fixed second function. Their integral, the actual perimeter \(L=\int h_t\), is the same for all phases. The curvature-radius measure before convolution is at least \(.25\,d\theta\), since subtracting the support of a radius-.25 disk from each of the three disk supports still gives a support function and their maximum is again one. Thus \(h_t+h_t''\ge.25\). The complete curve \(h_te_\theta+h_t'Je_\theta\) is a smooth embedded strictly convex oval. Use its positive arclength coordinate \(z\) of period \(L\), with origin at the same stationary mark \(\theta=2.90\); write it \(\Gamma_t(z)\). This gives uniform smooth spatial bounds and smooth dependence on \(t\), including its periodic frame. The whole normal-angle arc from 2.90 to 4.94 is fixed, with its arclength coordinates fixed. Its endpoints have \(h=1,h'=0\), so their distance is \(2\sin(1.02)>1.70\). The slightly shortened open interior still contains two marks with separation exceeding 1.69.

The support error \(\|h_t-h_t^0\|_\infty\le2.75\,10^{-6}\) follows from the displayed supports' Lipschitz bound. All ovals lie in radius 3. The initial-to-final loss in the support direction \(e_0\) exceeds \(1.99999\). The endpoint diameters are also different in a rigid-motion invariant quantity. For a convex hull of finitely many disks, its diameter is the largest of \(|c_i-c_j|+r_i+r_j\), including \(i=j\); use the maximal width or the Lipschitz convex combination of the individual squared-distance upper bounds. Here the two diameters before smoothing are
\[
   \max\{4,\ .55+\sqrt{8.5625-5.5\cos m}\},\qquad
   \max\{4,\ .55+\sqrt{8.5625-5.5\sin m}\}.
\]
The elementary enclosures \(-.780<\cos3.82<-.777,\ -.629<\sin3.82<-.626\), for example by the alternating Taylor series at \(3.82-\pi\), give initial diameter greater than 4.132 and final diameter less than 4.019. Smoothing changes either diameter by at most \(5.5\,10^{-6}\). In particular the diameter decreases by more than .11. The sets in these facts can be taken to be just the oval boundaries: all support lines and diametral points touch the boundaries.

## 4. Exact SE(3) return of the entire marked curve, its jets, and both material periods

Fix an integer \(N\), eventually chosen sufficiently large once for the whole time interval. Set \(R_N=Nh/L\), and \(z_j=jL/N\), \(j\) taken modulo \(N\). Choose an oriented orthonormal frame \(Q_t(z)\in SO(3)\) carrying \(d/h\) to the unit tangent \(\Gamma_t'(z)\) and one fixed perpendicular unit vector to the fixed oriented binormal of the backbone plane. This is a *periodic* frame in \(z\), without a residual frame twist. Define poses
\[
     G_j^t(w)=R_N\Gamma_t(z_j)+Q_t(z_j)w,\qquad
                       g_j^t=(G_j^t)^{-1}G_{j+1}^t .                   \tag{7}
\]
Their relative rotation is \(I+O(N^{-1})\). Their relative translation is \(d+O(N^{-1})\), by Taylor's formula in true arclength and \(R_N L/N=h\). All constants are uniform in \(t\) for this *fixed positive* \(b\), including the fixed frame and the actual smooth ovals. For every sufficiently large \(N\) every relative isometry belongs to the *same* neighborhood of §2. Use its single section, without any phasewise change of an initial metric or of control coordinates.

On \(jT\le y-x\le(j+1)T\), set
\[
                       F^{N}_t(x,y)=G_j^t U_{g_j^t}(x,y-jT).         \tag{8}
\]
The two full boundary positions and jets agree because \(G_j^t g_j^t=G_{j+1}^t\). The \(N\)th pose agrees with the zeroth, so (8) has actual deck periods \((T,T)\) and \((0,NT)\), exactly in position and frame. It defines a strongly \(C^2\)-continuous family on one closed connected torus at fixed \(N\); one may use the same cut coordinates across all actual seams. Its complete two metric entries are \(E=1+b^2,\ G=b^2\) at every point and phase. This includes all the cells where the angular and time-dependent backbone is moving and the seam collars, not only the fixed cells. Third-entry comparisons below always use \(g_*^N=(F_0^N)^*e\), the initial field assembled by exactly the same section, not the straight-sum or circular torus metric.

Here is the global embedding and normal-radius check. The images of each unposed cell \(U_{g_j^t}\) lie in a fixed ball \(|w|\le K\), independently of \(N,j,t\), and are \(O(1/N)\)-close in \(C^2\) to the straight-sum cell. The smooth family of simple unit-speed ovals has
\[
 |\Gamma_t(z)-\Gamma_t(z')|\ \ge c_0\,\operatorname{dist}_{L}(z,z') ,
\]
with \(c_0>0\), by compactness of parameters and pairs and the nonzero unit tangent at the diagonal. Thus center separation of cells with cyclic index difference \(k\le N/2\) is at least \(c_0hk\). In particular any two surface points in cells more than a fixed \(M\) apart have chord longer than 2, after choosing \(M\) so \(c_0hM>2K+2\).

For the remaining cells take a window of \(2M+5\) consecutive cells centered near the first point, and unpose with the central \(G_j^t\). In the shared lifted material coordinates, the full window is uniformly \(C^2\)-close to the corresponding window on the properly embedded straight-sum cylinder. Indeed for fixed \(M\) a product of at most \(M+3\) relative poses differs from the same product of translations by \(d\) or \(-d\) by \(O_M(N^{-1})\); the individual cell fields and all their spatial derivatives through order two satisfy this same bound on compact cell coordinates. The comparison extends across each seam through the matching open collars. On a slightly smaller fixed window the reference normal map \((x,y,\eta)\mapsto F_b+\eta\nu_b\) is an injective immersion for all sufficiently small \(|\eta|\). One direct proof uses the invertible derivative at \(\eta=0\) in finitely many material charts and a lower bound for separation of the remaining pairs in the larger compact window; take the window on the angular circle so its first period is not identified twice. After shrinking the radius, compact local inverse neighborhoods stay injective under \(C^1\)-small changes of the normal map (use a fixed center derivative and a small convex coordinate box). The separated pairs retain a strictly positive separation. The reference has a positive immersion margin, so \(C^2\) convergence of positions gives the required \(C^1\) convergence of both signed normal maps. The larger window gives a true open margin at each transverse end of the smaller one. This proves a common \(r_b>0\), independent of \(N,t\) for sufficiently large \(N\), for both signs and all pairs in the remaining range. Decrease \(r_b\) below \(1/2\) to exclude the far range as well. Global injectivity of the normal map, including at zero, proves embedding; for any nearer point, existence of a nearest foot on the compact surface and orthogonality at that foot give uniqueness from this same normal map. Thus \(\operatorname{reach}(F_t^N)\ge r_b\) with the stated *absolute*, rather than normalized, bound.

## 5. Whole-image displacement, fixed open grip and the common metric

Uniformly in phase, the Hausdorff distance between \(F_t^N(M)\) and the center oval \(R_N\Gamma_t\) is at most \(K+h\). Every cell lies within \(K\) of its station. Every oval point has arclength at most \(h\) to a station, which is within \(K\) of a point of its cell. The actual sphere group may include all reflections. For any bounded sets the diameter difference has absolute value at most twice their Hausdorff distance, and applying a rigid motion does not change diameter. Consequently
\[
 \begin{split}
 D_0^N&\le 6R_N+2(K+h),\\
 d_H(F_0^N(M),F_{\pi/2}^N(M))&>1.99999R_N-2(K+h),\\
 \inf_{S\in E(3)}d_H(SF_0^N(M),F_{\pi/2}^N(M))
                               &\ge .055R_N-2(K+h).
 \end{split}
\]
The second line follows from the support loss in one fixed world direction. These are statements about entire images, not label displacements. The entire collection of consecutive open cell interiors with both stations in a slightly shortened fixed arc of §3 is stationary pointwise, as are the intervening seams and open collars. Both poses are fixed, so the unique section gives the same physical field. This contains a connected open grip, extending across the intermediate seams, with diameter greater than \(1.68R_N-2K-O(h)\) for all sufficiently large \(N\); approximate the two fixed marks of §3 by interior stationary stations at distance at most \(h\) each. Therefore the normalized true held and grip distances exceed .2, and the full Euclidean quotient distance is positive, at one and the same sufficiently large \(N\).

The uniform Gram defect has an explicit dependence on which quantity is fixed. Put \(m_b=A(x)\cdot B(y)\) for a single unposed reference cell and \(\gamma_b=\min |A(x)\times B(y)|>0\). Since the lengths are invariant and rotations preserve scalar products, on each cell
\[
 |F^N_{t,x}\cdot F^N_{t,y}-m_b|\le C_b/N,\qquad
 |F^N_{t,x}\cdot F^N_{t,y}-F^N_{0,x}\cdot F^N_{0,y}|\le 2C_b/N .
\]
Here \(y\) can be read modulo \(T\) in \(m_b\). For sufficiently large \(N\), the determinant of the actual initial Gram matrix is at least \(\gamma_b^2/2\). Its trace is \(1+2b^2\). Hence the whole relative two-by-two operator error for the *single* true \(g_*^N\) is at most \(4C_b(1+2b^2)/(\gamma_b^2 N)\), uniformly in all points and phases. This is a full nonlinear estimate for (8), not just an infinitesimal error formula.

The same construction exposes a genuine thickness cost. At a point of the small-circle arc of its entrance, the cell's true unit-speed material curve \(C(s)\) has normal curvature of magnitude \(k_\circ/2>0\), with \(k_\circ\) the unit-sphere geodesic curvature there. Indeed its tangent plane is spanned by \(n,T\), and \(C''\cdot(\pm n\times T)=\pm k_\circ/2\). Every assembled cell has precisely these second jets along its entrance. Therefore \(\operatorname{reach}(F_t^N)\le2/k_\circ\), independently of \(N\), by the local signed-normal-ball inequality, or by the bound for either principal curvature of a surface of positive reach. On the other hand \(D_0^N>4R_N-2(K+h)\). Thus for fixed \(b\) the normalized reach tends to zero at least as fast as \(O_b(1/N)\). The positive absolute lower bound in §4 and this upper bound are consistent. Changing \(N\) selects a new true initial metric and ring, and does not refine a fixed solution.

In particular this construction achieves exact end-function return and pose closure, normalized held and grip, and two characteristic metric entries for a genuine finite motion. It does not prove the remaining mixed entry at tolerance \(10^{-6}\) with the required normalized thickness, or convergence of that mixed entry on one fixed ring at all. The normal control used to close the ring must still be found in conjunction with the fixed-mixed-metric constraint for that same ring. The fully noncircular starting metric of R1126 (10) is a separate reference. Neither its closed beginning nor its numerical geometric constants have been silently assigned to (8).
