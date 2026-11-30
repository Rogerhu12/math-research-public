# R1157. A bounded-curvature full-width limit has a sharp asymptotic transverse constraint at the actual R1154 station

Keep the fixed smooth initial R1151 metric $g$ on a two-sided collar of the material outgoing circle at $l_*=3.11/2$. R1154 gives true finite-frequency closed spatial jets and a signed radius-one product on a band of width $c/(1+N)$. This result identifies a specific obstruction to continuing **that sequence of circle data** on a fixed radial width while taking the complete relative metric error to zero. The obstruction occurs at one angular station of the middle comparison phase. It does not exclude a different nonplanar limiting trace, an individual finite-frequency continuation, or a given tolerance for a single fixed field.

## 1. Trace estimate at zero normal curvature, including a weak limit

Let an oriented smooth metric be given near an interior curve. Suppose $F$ is a locally $C^{1,1}$ isometric immersion, and along the curve there is a smooth arclength trace $C(s)$ and a smooth unit vector $W(s)$ in its tangent plane perpendicular to $T=C_s$. Smoothness here can be reduced to the differentiability used in the pointwise Taylor expansions below. Put $n=T\times W$. At a marked point, suppose
$$
                   C_{ss}\cdot n=0,\qquad V=W_s\cdot n .
$$
Then, with the curvature of the actual metric at that point,
$$
                              V^2\le -K.                         \tag{1}
$$
In particular there can be no such zero in a strictly positive curvature region. For a genuine twice continuously differentiable immersion the ordinary pointwise Gauss equation gives equality. The inequality in (1) needs no trace value for the transverse second derivative of a merely $C^{1,1}$ field.

Choose adapted material coordinates $(x,y)$ with $y=0$ the marked curve, $x=s-s_*$ the true angular arclength there, and $\partial_yF=W$ along the curve. One may equally choose $-W$ since (1) is quadratic. In the R1151 coordinates, $p=g_{sl}$ and $m=-\sqrt{g_{ll}-p^2}$ on the curve; use the local smooth map $(s,l)=(s_*+x-(p/m)y,\,l_*+y/m)$ with $p,m$ evaluated at $s_*+x$. This makes the two coordinate tangents orthonormal on the curve. A reversal of the transverse choice only changes the sign used for $V$ below.

In space take the constant vector $e=n(s_*)$ and $Y=(F-F(s_*,0))\cdot e$, using the marked point as the coordinate origin. The linear jet of $Y$ at the origin vanishes. The data on $y=0$ give
$$
      Y(x,0)=o(x^2),\qquad Y_y(x,0)=Vx+o(|x|).
$$
There is a local Hessian bound on $Y$. The $C^{1,1}$ Gauss equation gives, almost everywhere,
$$
    \det(\nabla_g^2Y)=K\,\det(g_{ij})\,(e\cdot n_F)^2 .         \tag{2}
$$
For clarity, the tangential part of $F_{ij}$ is $\Gamma_{ij}^aF_a$ a.e. by differentiating the smooth prescribed metric. In a smooth material orthonormal frame the induced spatial frame is Lipschitz. Its tangential connection equals the smooth Levi-Civita connection. Exterior differentiation of $e_i\cdot de_j$ gives $de_i\wedge de_j$ distributionally, by mollification or the product rule for Lipschitz frames. The tangential component of this identity is the Gauss equation, with the $L^\infty$ products of normal coefficients. This justifies (2) at this regularity; no differentiability of the spatial second derivatives is used.

Take the quadratic blow-ups $Y_\rho(x,y)=Y(\rho x,\rho y)/\rho^2$. On every fixed compact subset of the plane the scaled fields have uniformly bounded Hessian and bounded value and gradient. A diagonal subsequence converges locally in $C^1$ to $H$ on $\mathbb R^2$ with globally bounded Hessian, say $|D^2H|\le M$. The whole plane in this argument uses the two-sided open material collar before blow-up; its radius can be arbitrarily small but fixed for the limiting field. The determinant of an ordinary two-dimensional Hessian passes to the limit in distributions through local strong convergence of the gradient and weak-star convergence of its derivatives. For instance one may use its divergence representation as a column of the Hessian times first derivatives. Replacing $\nabla^2_gY$ in (2) by the ordinary Hessian costs $o(1)$ uniformly on each scaled compact set: the Christoffel symbols are bounded and $DY=O(\rho)$ there. The metric determinant at the origin is one and its spatial normal is $\pm e$. Consequently
$$
     \det D^2H=K_*:=K(s_*),\qquad H(x,0)=0,\qquad
                        H_y(x,0)=Vx \quad (x\in\mathbb R).      \tag{3}
$$

Take a nonnegative smooth compactly supported probability density $\chi$ on the line and set $\chi_R(x)=R^{-1}\chi(x/R)$, $C_\chi=\int|\chi'|$. The Hessian bound and (3) imply globally
$$
 |H_x(x,y)|\le M|y|,\qquad |H(x,y)-Vxy|\le M y^2/2 .
$$
In distributions,
$$
 \det D^2H=\partial_x(H_xH_{yy})-\tfrac12\partial_{yy}(H_x^2).
$$
This identity follows first for smooth fields and then by mollification, using local convergence of the second derivatives in finite $L^p$. With $B_R(y)=\int\chi_R H_x^2\,dx$, it gives
$$
 |B_R''(y)+2K_*|\le 2C_\chi M^2 |y|/R .
$$
Indeed the only horizontal boundary term involves $\int\chi_R' H_x H_{yy}$. We have $B_R(0)=B_R'(0)=0$ from $0\le B_R\le M^2y^2$ and the locally bounded weak second derivative. Integrating twice therefore gives
$$
 |B_R(y)+K_*y^2|\le C_\chi M^2 |y|^3/(3R).
$$
Also integrating the second trace estimate by parts yields
$$
 \left|\int\chi_R H_x\,dx-Vy\right|\le C_\chi M y^2/(2R).
$$
At $y=1$, Jensen's inequality for this probability measure and passage to $R\to\infty$ prove (1). Oscillation of $H_{yy}$ on the original line may be unrestricted; no weak limit was evaluated pointwise there.

## 2. What compactness genuinely gives for full closed competitors

Here is a sufficient set of hypotheses for applying the preceding statement to an approximately isometric sequence. On the same closed material sphere suppose $F_j$ are $C^2$ embeddings and their relative Gram errors against the same initial metric tend to zero uniformly. Suppose the reach of the physical images is at least a fixed $r>0$, and translations are anchored. Only a neighborhood of the marked circle needs the reference metric to be smooth for the local argument. Assume the curve positions and frame normals of interest converge uniformly on this material circle, as they do in R1154. This setup allows the material second derivatives of the approximate fields to be large; reach does not by itself bound the Christoffel symbols in their varied metrics.

The sequence has a uniformly convergent subsequence by its uniform material Lipschitz bound and the position anchor. Let the limit be $F$. Distances for the actual induced metrics converge relatively to those for $g$ by the two length inequalities on every material path. At sufficiently close material points $a,b$ with $d_g(a,b)=d$, the realizations satisfy the local chord comparison in the limit
$$
       2r\sin(d/(2r))\le |F(b)-F(a)|\le d.                    \tag{4}
$$
For the lower estimate, a shortest intrinsic geodesic of the closed embedded $C^2$ image has world curvature at most $1/r$, the normal curvature bound from reach. Over a length $D_j<\pi r$, project its unit tangent onto the tangent at its midpoint. The projected integral is at least $2r\sin(D_j/(2r))$. The geodesic is a true minimizer in the varied metric, whose length $D_j$ converges to $d$. This avoids replacing a material reference geodesic by a geodesic of $F_j$. At this step closedness and the all-path metric comparison provide the minimizing curve. For a local open competitor alone, the analogous argument requires actual minimizing paths contained in the compared neighborhood, or an independent fixed-coordinate $W^{2,\infty}$ compactness hypothesis.

Formula (4) also provides $C^{1,1}$ regularity of the limit. For points at parameters $-h,0,h$ of a small unit-speed minimizing $g$-geodesic, each half chord is at most $h$ and the full chord is at least $2r\sin(h/r)$. The parallelogram identity bounds the squared second difference by $4h^2-4r^2\sin^2(h/r)=O(h^4)$. Bounded Christoffel symbols and the uniform local Lipschitz bound for $F$ transfer this estimate to straight coordinate increments in a fixed smaller chart. The $O(h^2)$ second-difference bound gives local $W^{2,\infty}$: take the distributional limit of centered differences in each of the coordinate and diagonal directions, then polarize. The resulting representative is $C^{1,1}$. Taking the small-chord limit in (4) proves $(DF)^{\mathsf T}DF=g$ pointwise there and local immersion.

The real incidence frame also survives, even without a derivative bound on the approximate metric coefficients. The two signed normal balls of radius $r$ give
$$
 |n_j(s)\cdot(F_j(b)-F_j(s,0))|
                    \le |F_j(b)-F_j(s,0)|^2/(2r)
$$
at every point of the compared circle and any other material point of the closed sheet. Passing to the limit and differentiating the resulting inequality at $b=(s,0)$ places the limiting normal perpendicular to both tangents of $F$. We already know the limiting position trace and hence its angular tangent. The fixed metric then gives $\partial_lF=pT\pm |m|W$, with fixed transverse sign locally by immersion and continuity. In the adapted coordinates of §1 this gives exactly $W$ or $-W$. Thus its prescribed smooth trace and its angular derivative used in (1) are legitimate. Neither weak convergence of normals' derivatives on a single line nor a trace for the unknown radial second derivative is required.

The same conclusion follows for a sequence of exact isometric immersions on a fixed two-sided local band with uniformly bounded second form and with the indicated position and frame convergence: the actual fixed smooth $g$ and its Gauss formula then give a material $W^{2,\infty}$ bound there directly. Passing to a locally shrinking band before forming a limit would not justify (3) or (4).

## 3. Substitution of the actual R1154 middle data

Use the R1154 relaxed middle phase in which its comparison clock is $\pi/2$. In the angular arclength of the physical affine ellipse,
$$
 U=-kv A\sqrt2\cos(4\pi s/P),\qquad
 d=\arctan(U/k),\qquad V=-d_s,\qquad v=\tan(.272)h_0/\det L_h .
$$
At $s=P/8$ the limiting planar curve has $C_{ss}\cdot n=U=0$. Its limiting transverse frame has
$$
            |W_s\cdot n|=|V|=A\,v(s)\sqrt2\,4\pi/P>.30 .        \tag{5}
$$
To justify the stated lower bound on the actual normalization, (1) of R1154 gives $v_{\max}/v_{\min}=1.003/.997$ and $k_{\max}/k_{\min}<1.020$. For the latter use the cube of $1.003/.997$ from the planar curvature, multiplied by $\sqrt{(1+v_{\max}^2)/(1+v_{\min}^2)}$ with $v_{\min}>.277$ and $v_{\max}/v_{\min}=1.003/.997$, $v_{\max}<.282$. The half-period oscillation $f=\sqrt2\cos(4\pi s/P)$ has unweighted mean square one. Jensen's inequality with normalized weight $k\,ds$ gives
$$
 \frac{\int k\sqrt{1+A^2v^2 f^2}}{\int k}
 \le \sqrt{1+A^2v_{\max}^2\,k_{\max}/k_{\min}} .
$$
The required left side equals the weighted average of $\sqrt{1+v^2}$, strictly above $\sqrt{1+v_{\min}^2}$. Thus $A>(v_{\min}/v_{\max})\sqrt{k_{\min}/k_{\max}}>.983$. Finally $4\pi/P\ge 2/(2.541\cdot1.003)>.784$, which proves (5). R1154 used $k,\ v$ of this actual ellipse, and its corrected finite curves and spatial frames converge uniformly to this same comparison. The intrinsic negative curvature at this material station satisfies $0<\sqrt{-K_*}<.0002$. The strict gap in (1) is therefore over three orders of magnitude in the unsquared quantities.

It follows that this specific sequence, as $N\to\infty$, cannot be extended to closed surfaces with a common positive reach and vanishing uniform relative Gram error on the same closed material sphere. It also cannot have exact extensions with uniformly bounded shape on a common positive two-sided band around the selected material circle. The proof does not presume a time derivative. It already applies at the one specified middle phase. It gives no explicit $10^{-6}$ obstruction for any particular finite $N$. In particular it is compatible with the exact circle jets, subunit shape operator, signed unit tube and positive, frequency-dependent width in R1154. A genuine nonplanar limiting trace satisfying $|W_s\cdot n|\le\sqrt{-K_*}$ on its asymptotic labels, or a different continuation of a single finite control, is outside the contradiction. Those are distinct nonlinear boundary problems for the unchanged metric.
