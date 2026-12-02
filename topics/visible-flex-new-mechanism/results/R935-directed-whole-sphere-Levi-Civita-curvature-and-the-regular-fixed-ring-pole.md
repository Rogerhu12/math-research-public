# A directed whole-sphere Levi-Civita test and the regular polar completion of the actual released ring

Fix one material sphere, one time-independent recovered inverse metric, and one prescribed time family of second forms. Following the earlier Levi-Civita comparison on this material, this result gives a spatial interval test including both poles. It uses the actual finite-height initial condition of the released ring. The normative inputs are functions, or addressed finite coefficients together with rules defining functions. A finite array of positions or first derivatives does not uniquely prescribe these inputs.

## The meridian across both poles

Use the actual data $a,b,d$, static octic $p(\eta)=b+(1-b+a-d)\eta+(3d-a)\eta^2-2d\eta^3$, the retained Chebyshev columns $c_j$, positive $\epsilon,w$, and positive integer $N$. In native spherical coordinates $n=(n_1,n_2,z)$, put $\eta=z^2$, $s=(n_1^2+n_2^2)/\epsilon^2$,
$$
 V_0=\sqrt{p(\eta)}\exp\left((1-\eta)\sum_j c_j T_j(2\eta-1)/(j+1)^2\right).
$$
These are the static data and corrections of PoleGreenGrid.shape_at; take each received binary64 coefficient as its exact dyadic and record any independently given rational static data as such. The common affine matrix $A$ and the horizontal stretch squares $P_1,P_2$ are fixed, with $A$ nonsingular and $P_i>0$. For the released ring set $C=e^{2w}$, $H=C^N$,
$$
 \gamma(y)=C\left(\frac{1+y^N}{1+Hy^N}\right)^{1/N}.
$$
Then $1\le\gamma\le C$. The implementation of RingGeometry integrates $a'(t)=2(\gamma(e^{2t})-a(t))$ starting at $t=-46$, $a(-46)=C$. Its material ordinate is $s=e^{2t}a(t)$. Consequently $ds/dy=\gamma(y)$ for $y=e^{2t}\ge y_0=e^{-92}$. Extending the unaltered integrand down to zero would change $s$ at every finite $y$ by the same nonzero constant
$$
 \Delta=Cy_0-\int_0^{y_0}\gamma(v)\,dv .
$$
The inequality $1-(1+x)^{-1/N}\le x/N$ gives $0\le\Delta\le C(H-1)y_0^{N+1}/(N(N+1))$. Define $\beta(q)=2772q^5(1-q)^5$ on $[0,1]$ and zero outside it. Its integral is one. Set
$$
 h(y)=\gamma(y)+(\Delta/y_0)\beta(y/y_0),\qquad
 L(y)=\int_0^1h(uy)\,du,\qquad s=yL(y).
$$
The map $y\mapsto s$ is strictly increasing onto $[0,\infty)$, with derivative $h\ge1$. For every $y\ge y_0$ it gives **exactly** the solution of the stated finite-initial-value differential equation. For $y<y_0$ it specifies a fixed polar extension. This polynomial bump makes $h$ at least $C^4$ across its joins. On the one-sided neighborhood of zero it is analytic. This suffices for all jets used here. No exact agreement with errors in a floating DOP853 interpolant is assumed.

The true extended reference is
$$
 X=A\,\operatorname{diag}(P_1^{-1/2},P_2^{-1/2},1)
  \left(Vn_1,Vn_2,z\right),\qquad V=V_0 L(y(s))^{-1/2}.
$$
Indeed for $s>0$ the old cap multiplier was $\exp(t-\log(\sqrt{s}))=\sqrt{y/s}$; the expression using $L$ includes the poles. Smoothness there follows from $L(0)=C$, $h(0)=C>0$ and the inverse function theorem. In particular the correction is computed on the new true reference; a curvature or reach bound measured on a different material is unnecessary for this construction and cannot verify the current one.

For a fully directed implementation of the derivatives, write $d_j(q)=\gamma^{(j)}(q)/j!$. Put $a(y)=(1+y^N)(1+Hy^N)$ and $b(y)=(1-H)y^{N-1}$. The identity $a\gamma'=b\gamma$ determines $d_{j+1}$ from $d_0,\ldots,d_j$ by an ordinary Taylor product and division by $(j+1)a$. For the smooth contribution to $L^{(j)}/j!$ integrate $u^j d_j(uy)$ over $0\le u\le1$. The coefficient of $v^k$ in its Taylor expansion about a panel center $u_0$ is
$$
 \sum_{\ell=0}^{\min(j,k)}
 {j\choose\ell}u_0^{j-\ell}{j+k-\ell\choose k-\ell}d_{j+k-\ell}(u_0y)y^{k-\ell}.
$$
Integrate the constant, quadratic and quartic terms on the centered panel, and enclose the order-six remainder by evaluating its coefficient over the entire panel and multiplying by the integral of $v^6$. Odd polynomial terms integrate to zero. For $\Delta/y_0$ integrate $-y_0(1-u)\gamma'(uy_0)$ in the same way, avoiding subtraction of nearly equal constants. The bump contribution to $L$ below $y_0$ is $(\Delta/y_0)2772\sum_{i=0}^5(-1)^i{5\choose i}(y/y_0)^{5+i}/(6+i)$; above it is $\Delta/y$. Across a join take the union of the one-sided derivative enclosures. In particular one can bound its $j$-th divided derivative on the outer subcase by $\Delta/y_0^{j+1}$, even in a material box containing the pole. The source uses the nonnegative correction and $\max\beta=2772/1024<3$ to enclose each inverse root by $s/(C+3\Delta/y_0)\le y\le s$. Bisection with the directed integral and the inverse Lipschitz constant one gives an enclosure at any narrower scale justified by the quadrature. The inverse derivatives come from the Taylor inverse of $yL(y)$; its first derivative lies in $[1,C+3\Delta/y_0]$. There is no division by $s$ or the round polar radius. More panels, precision and root subdivisions tighten these bounds when needed.

## One metric and its entire second-form family

Use the two oriented maps on $[-1,1]^2$
$$
 n_\pm(u,v)=\frac{(2u,\ \pm2v,\ \pm(1-u^2-v^2))}{1+u^2+v^2}.
$$
The disks $u^2+v^2\le1$ inside these squares cover the two closed hemispheres, and the full squares provide overlap. Their round metric is $r=4(1+u^2+v^2)^{-2}I$. All material definitions on overlaps must be the same intrinsic functions, pulled back by these maps. Let $E=(X_u,X_v)$, $S=E^TE$, $n_X=(X_u\times X_v)/\sqrt{\det S}$ and $B_{ij}=n_X\cdot X_{ij}$.

The real harmonic coefficients of the recovered metric define six scalar functions $f_k$ evaluated at a **fixed, specified** round argument $\zeta(n)$. Let $C_k$ be the same six constant ambient symmetric basis matrices as used in the Galerkin problem. In regular coordinates the recovered contravariant tensor and covariant metric are
$$
 G=S^{-1} E^T\!\left(I+\sum_k f_k(\zeta) C_k\right)E S^{-1},\qquad g=G^{-1}.
$$
To see this, write $E=QV$ in any orthonormal frame of the tangent plane. Then $G=V^{-1}[I+\sum f_kQ^TC_kQ]V^{-T}$. This equality removes the rotating polar frame entirely. A scalar harmonic can be evaluated everywhere as its normalized radial polynomial in $\zeta_3$ times $\mathrm{Re}(\zeta_1+i\zeta_2)^m$ or its imaginary part. The included recurrence reproduces exactly the analytical constants of Scalars/radial, including the nonzero-frequency factor $\sqrt2$. If constants are defined as archived rounded dyadics instead, the exact dyadic ambient matrix can be passed directly to the interval operator.

Likewise specify globally single-valued ambient matrices $\mathcal L_k(n)$ at the temporal Bernstein coefficients. Their tangent trace-free restriction is
$$
 M=S^{-1}E^T\mathcal L(t)E-\tfrac12\operatorname{tr}(S^{-1}E^T\mathcal L(t)E)I,\qquad
 T=\frac{(1-\det M/4)I+M}{D},\qquad D=1+\det M/4 .
$$
Assume the positive sheet $D>0$, $G$ positive, and $\mathcal L(0)=0$ or zero tangent trace-free restriction there. For each time $b=T^TBT$ is a covariant symmetric form. The characteristic polynomial of the trace-free two-by-two $M$ shows $\det T=1$, so $\det b=\det B$, including where $B$ is singular or zero. All derivatives must be taken from the same fields. Directed de Casteljau evaluations on each full closed temporal interval include every time and their spatial first jets.

In the regular coordinate basis let $\Gamma^k_{ij}$ be the genuine Christoffel symbols of $g$, $R_{1212}=g(\partial_1,R(\partial_1,\partial_2)\partial_2)$ with $R_{12}=[\nabla_1,\nabla_2]$, and
$$
 c_a=\partial_1 b_{2a}-\partial_2 b_{1a}
          -\Gamma^k_{1a} b_{2k}+\Gamma^k_{2a}b_{1k}.
$$
For the metric Gauss-Weingarten connection the exact squared skew curvature per unit **round** area is
$$
 f^2=\frac{(R_{1212}-\det B)^2/\det g + c^T G c}{\det r}.
$$
Indeed $R_{1212}=K_g\det g$, the normal curvature coefficient per coordinate area is $(K_g-\det b/\det g)\sqrt{\det g}$, and the other two coefficients have combined squared norm $c^TGc$. A skew $3$-matrix has operator norm equal to the length of its axial vector. The inputs for this formula require order three in $X$, order two in the metric weights and order one in the ambient generators. Mixed material curvature introduces no singular division. The round solder bounds $m,M$ are valid when $g-m^2r$ and $M^2r-g$ are positive definite throughout. Two strict Sylvester minors per sign suffice. The implementation computes the Christoffel symbols from that very same $g$ and differentiates them at order one. A changing time family of fitted metrics would not satisfy this calculation.

On a complete space-time cover let all speed tests pass, $f<f_*$ and $f_*<1/4$. The earlier double-polar rotation gauge and sphere Hodge results apply with $q=15\pi(M/m)f_*$. When $q<1$ they construct actual positions whose three bilinear relative Gram errors against their *actual initial position* are bounded by $4q/(1-q)^2$. In particular $q\le\varepsilon/(1+\sqrt{1+\varepsilon})^2$ suffices. This uses the same metric and material functions at every refinement; it does not verify a diameter, labelled displacement, unmarked shape change, global embedding or reach. The bump above supplies a concrete regularity choice only for the true reference meridian.

## What must be fixed from an incoming cylindrical archive

The earlier affine/shared-metric checkpoints supply the harmonic coefficients and values in an actual isothermal computation over a finite cylinder. The archived $M,dM$ are nodal and the code UniformRing.inverse uses separately interpolated $w,w_x,w_\phi$. Those latter two arrays are not generally derivatives of the interpolant of $w$. Neither an infinite cylindrical chart nor a uniquely prescribed off-node Cayley field follows from these arrays.

There is a concrete way to freeze the remaining material functions once. Retain the interpolation specification of the physical coordinate spline to_r (knots and common dyadic ordinates), the *value* cardinal quintic spline for the forward complex correction $w$, its zero-mode coefficient and angular/stretch constants. Use the single exact not-a-knot spline described below. On a compact inner band prove $d\,\mathrm{to\_r}/dx>0$ by interval polynomial differentiation and invert this one-dimensional monotone spline to obtain $x(r_{\rm nat})$, $r_{\rm nat}=\operatorname{atanh}z$. In UniformRing's forward map use the explicit complex asymptote plus the frozen mean times $x$ and the value spline $w(x,\phi)$. Differentiate that function itself. This reproduces its prescribed core argument geometrically; agreeing up to floating inversion residuals with saved labels is a separate measurable check. No two-dimensional elliptic Cauchy integration is needed.

On a fixed annular collar strictly inside the available recovered coordinate domain, blend the forward real height with $r_{\rm nat}$ and its continuous periodic phase correction to $\phi$ with zero. The original ellipse phase correction and the complex spline corrections are explicit periodic functions. For $\zeta$ apply $(\operatorname{sech}h\cos p,\operatorname{sech}h\sin p,\tanh h)$ to the resulting height and lifted angle. Use a cutoff equal to one on the preserved inner band, zero on an open polar neighborhood, and with at least four matching derivatives. Then $\zeta(n)=n$ on that polar neighborhood; its frame-invariant derivatives there are exactly those of the native charts. If a diffeomorphic uniformizing chart is also claimed, its local Jacobian and degree require proof. The formula defining $G$ as a material tensor field only needs the scalar pullbacks to be smooth. The blended fields and their derivatives in the transition zone must themselves be evaluated; equality at the last stored ring does not certify a collar.

Convert each true nodal endomorphism to its ambient lift $QM_kQ^T$ using its corresponding physical tangent frame. Specify one periodic, at least $C^2$ interpolant of these values on the preserved cylinder and a fixed smooth cutoff extending it by zero on an open polar neighborhood. For example one can blend the local polynomial of a node and its neighbor with a scalar step having four vanishing endpoint derivatives, applying the one-dimensional interpolations successively and using wrapped angular stencils. Where the cutoff is one this prescription interpolates the values including both half-open seam copies by periodicity. Extend each last radial stencil only to the declared exterior collar before cutting off. Project using $S^{-1}E^T(\cdot)E$ as above. Its differentiated values must be checked against the incoming derivative array; that comparison has no authority to replace the derivatives of the specified field. In the neighborhoods with zero $M$ the entire genuine $K_g$ and Codazzi of $B$ for the recovered $g$ still enter the bound. Replacing $\zeta$ or this extension on an *already* specified core defines a different candidate. If the original finite archive has no polar prescription, record this as completion of a previously unspecified global input, then freeze it together with $G$, coefficients, cutoffs, lifts, basis normalization and all source hashes for every subsequent spatial or temporal refinement.

The companion pure module implements the polar meridian and harmonic fields, the coordinate tensor operator, interval time evaluation and a full two-square-by-time subdivision. Its provider must use a single specified global argument and ambient lift, with matching transition data. Only a complete cover of all boxes can discharge the directed tests. No global curvature or Gram conclusion follows for the pending affine calculation until its actual state, full collar data and numerical directions have been processed.

## Restoring one actual periodic field and one actual $C^2$ cubic

The companion freeze/restore module supplies the concrete provider. A producer calls snapshot on the already constructed UniformRing, reference and finite time seed. It saves the original native abscissas and ordinates, the second-derivative guess, value cardinal spline, mean, primitive grid, emitted affine matrix and $QM_iQ^T$. The true azimuthal period is $2\pi$; stored angular sampling abscissas are individually decoded from dyadics and the last stencil wraps with a genuine period. For the quintic B-spline of the complex coordinate correction the basis is the centered cardinal function $120^{-1}\sum_{j=0}^6(-1)^j{6\choose j}(u+3-j)_+^5$ on the actual grid. Its periodic tensor product is $C^4$. It is differentiated as a function. Before applying any bending test, address this new snapshot and associate it with the same affine input, time seed and $G$ checkpoint. The analytic certified reconstruction can be compared at the archived grid with the separately rounded numerical construction.

Treating independent floating cubic coefficients from the numerical spline as exact may introduce derivative or value jumps at the nodes. Instead let $x_i,y_i$ be the common strictly increasing knots and recorded original native ordinates of the not-a-knot interpolation. Set $h_i=x_{i+1}-x_i$, $d_i=(y_{i+1}-y_i)/h_i$. At each interior node the exact shared second derivatives solve
$$
 h_{i-1}m_{i-1}+2(h_{i-1}+h_i)m_i+h_i m_{i+1}=6(d_i-d_{i-1}).
$$
The not-a-knot endpoint requires $m_0=m_1+(h_0/h_1)(m_1-m_2)$; the other endpoint is its reversal. After elimination the first row has diagonal $3h_0+2h_1+h_0^2/h_1$ and other entry $h_1-h_0^2/h_1$. The last row has reversed lengths. All rows have strictly positive diagonal dominance margins $\delta_i$. For a proposed interior vector $q$ the arithmetic can be entirely rational for the estimate $\|q-m\|_\infty\le\max_i|(Aq-r)_i|/\delta_i$: select an index where the absolute error is maximal. Strict dominance also proves existence and uniqueness. The endpoint values are then enclosed from their exact relations. No inversion of a dense floating matrix enters the reconstruction.

On a segment and $t=(x-x_i)/h_i$, write $p(t)=y_i+bt+ct^2+dt^3$ with $b=y_{i+1}-y_i-h_i^2(2m_i+m_{i+1})/6$, $c=h_i^2m_i/2$, $d=h_i^2(m_{i+1}-m_i)/6$. The three Bernstein coefficients of $dp/dx$ are $(b,b+c,b+2c+3d)/h_i$. Positive lower bounds allow certified local inversion using the common node ordinates. The code intersects box-specific interval Newton steps with the segment, differentiates the inverse, and takes the union over all possibly touched adjacent segments. Only the value and derivatives through order two of this exact $C^2$ argument are needed. Third derivatives of a piecewise cubic may jump; one-sided enclosures of third derivatives are not used to claim global $C^3$ smoothness. The original knots use the same integration input and numerical convention, without repeating the original integral: the native ordinates are exactly the original indicated linspace construction, while its computed accumulated coordinate knots come from the PPoly archive.

For the blend in the actual implementation use $r_{\rm nat}^2$ with fixed $0<r_{\rm in}<r_{\rm out}$. The cutoff is one for $|r_{\rm nat}|\le r_{\rm in}$ and zero for $|r_{\rm nat}|\ge r_{\rm out}$. The endpoint-flat step is $S(t)=t^6\sum_{j=0}^5{5+j\choose j}(1-t)^j$ on $[0,1]$, extended constantly; the identities $S(0)=0$, $S(1)=1$, $S'(t)=2772t^5(1-t)^5$ give matching five derivatives at both joins. The same cutoff multiplies the ambient time controls. Its hard polar branch is evaluated before any logarithmic height or longitude. On the other boxes a continuous lift of longitude exists on either of the two Cartesian axis neighborhoods; changing the lift by $2\pi$ leaves every resulting material tensor unchanged. The native map is the source's ellipse asymptote, the frozen centered cardinal interpolant and the linear mean mode. The temporal control interpolant selects a local seven-node degree-six polynomial at each knot, blends it with its neighbor by $S$, and takes tensor products in the two parameters. Therefore value and first five derivatives agree at inter-interval and periodic seams, and its extension to an exterior meridian stencil has the same jets there. Each entry is then pulled back and cut off on the same native sphere. Multiplication by $\chi$ and differentiation are both enclosed. A sufficiently narrow interval across an original data knot may have two formulae; the code includes the union of all applicable enclosures.

For actual use, verify with directed labels which incoming core samples are protected and record the two chosen collar radii. Explicitly compare the interpolated value and derivative residuals on this core. A numerical first derivative independently interpolated or obtained from a finite difference is not an input jet to the certificate. Insufficient monotonicity, insufficient cap-inversion accuracy, an uncovered interpolation seam, indistinguishably small metric or denominator, and exhausted atlas subdivisions are unresolved. The fixed global provider supplies the missing fields; acceptance still depends on the real nonempty affine input, the candidate being tested and completion of the entire directed cover.


### The exact polar three-jet is already decisive for some inputs

For integer $N\ge2$, $\gamma'(0)=0$. The fixed bump vanishes to order five at zero. Thus $h(0)=C,\ h'(0)=0$ and $L(y(s))^{-1/2}=e^{-w}+O(s^2)$. In regular stereographic coordinates $(u,v)$ at either pole $s=O(u^2+v^2)$ and the two horizontal components of $n$ vanish linearly. The full three-jet of each horizontal coordinate of $X$ therefore equals that obtained from $V=e^{-w}V_0$ at the pole. The vertical component before the common affine transformation is exactly $z$, and the constant linear transformation preserves the three-jet equality. This remains true for both signs independently of the finite-initialization deficit above. The actual native-argument and zero-generator polar neighborhoods have $\zeta=n$ and $b=B$ at every time. Consequently both exact polar values of $R_{1212}-\det B$, the two Codazzi components, the complete curvature norm and both solder minors can be enclosed from the one fixed set of coefficients, without even a single cap-ODE integration or a two-dimensional chart inversion. The function both_poles does this. A directed polar lower curvature bound in excess of the requested budget rules out use of that particular sufficient budget on this candidate. Passing both poles checks only two points; the full atlas remains necessary.
