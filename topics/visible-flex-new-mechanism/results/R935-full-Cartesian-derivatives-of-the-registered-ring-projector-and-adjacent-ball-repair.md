# R935. The full Cartesian derivative of the registered ring projector and a repair of adjacent normal-ball contacts

The prescribed tensor on the moving annulus is $m(y)^2dy^2+D(y)^2dp^2$, with the broad-shoulder descriptor `5c34bc481cb0e49d647619d1a2c44b82974a53a7c1f94f913509ceef1daa0f04`. Both stationary disks, their marks, and the convention that the reach radius is compared to the phase-zero diameter are part of the same closed-surface construction. This calculation takes derivatives of the finite, shared two-jet realization of the R921 circumferential normalization. Every Cartesian trial rebuilds the projector on its actual modified surface. All choices of angular damping, radial shape and physical pose are evaluated using the same prescribed tensor.

## Two angular labels for one physical surface

Use $X(y,\theta)$ for the raw current Cartesian surface, $C(y)$ for its fitted arclength centroid, and $a(y)>0$ for its fitted physical dilation. Put $H=C+a(X-C)$. The positive degree-one angular primitive $A(y,\theta)$ gives $p=A(y,\theta)$. Write $\theta_p=1/A_\theta$ and $\theta_y=-A_y/A_\theta$. For a Cartesian coefficient direction $Z=\delta X$ write $\dot A,\dot C,\dot a$ at fixed raw labels. At fixed material $(y,p)$ the moving inverse angle and its two first derivatives vary by
$$
 \dot\theta=-\dot A/A_\theta,\quad
 \dot\theta_y=-[\dot A_y+A_{y\theta}\dot\theta+
     \theta_y(\dot A_\theta+A_{\theta\theta}\dot\theta)]/A_\theta,\quad
 \dot\theta_p=-\theta_p(\dot A_\theta+A_{\theta\theta}\dot\theta)/A_\theta .
$$
Thus the fixed-label position derivative is $\dot H+H_\theta\dot\theta$. For the two material tangents the derivatives are
$$
 \dot H_y+H_{y\theta}\dot\theta+
     (\dot H_\theta+H_{\theta\theta}\dot\theta)\theta_y+H_\theta\dot\theta_y,
 \qquad
 (\dot H_\theta+H_{\theta\theta}\dot\theta)\theta_p+H_\theta\dot\theta_p .
$$
The fixed raw point has material angle $p=A(y,\theta)$. At this point the same tangents are $H_y-H_\theta A_y/A_\theta$ and $H_\theta/A_\theta$. Differentiating these expressions with raw $\theta$ fixed removes every term proportional to $\dot\theta$ above; in the inverse-jet factors it leaves
$\dot\theta_y=-(\dot A_y+\theta_y\dot A_\theta)/A_\theta$ and $\dot\theta_p=-\theta_p\dot A_\theta/A_\theta$.
The target at the shifted point has the same value because it depends only on $y$. An exhaustive angular norm is invariant under this relabeling. The numerical operator includes both derivatives as distinct blocks, and computes their independent differences at the corresponding two sets of labels. Each actual acceptance rereads the candidate on the stated material grids.

For either choice let $B$ be the matrix with rows equal to the two tangents divided by $m,D$, respectively. A tangent increment $V$ in these units gives $\delta(BB^T)=VB^T+BV^T$. All three symmetric entries are included. An additional cutting-plane solve bounds the maximum eigenvalue deviation of the affine matrix at the training sites. Its supporting rows come from real unit eigendirections; their inequalities are checked again on the whole affine matrix. The resulting step is subsequently applied to the actual nonlinear surface.

## The projector derivatives need two spatial jets

The finite datum before Fourier transformation consists of the three radial jets of partial arclength, log dilation, and centroid. For $l=|X_\theta|$, $T=X_\theta/l$, set
$$
 l_y=T\cdot X_{y\theta},\qquad
 b=|X_{y\theta}-Tl_y|^2/l-T_\theta\cdot X_{yy}.
$$
The partial second radial derivative uses $[T\cdot X_{yy}]_0^\theta+\int_0^\theta b$. The corresponding centroid numerator uses the period integral of $X_{yy}l+2X_y l_y+Xb-X_\theta(T\cdot X_{yy})$. These are the $C^2$ identities established in the circumferential-arclength supplement. In the present implementation the integration rule, radial partition, retained Fourier orders, and damping parameters are fixed along the derivative. On each group of Cartesian basis columns all input six-jets are affine in the coefficient. All scalar products in these formulas admit their bilinear complex extensions. At positive real speed the square root has a single holomorphic branch in a neighborhood of the current real jet. Its first derivative is the ordinary real derivative. Taking a complex step in these finite, pre-transform quantities supplies the coefficient derivative up to the explicit finite complex-step and rounding errors. The real derivative is extracted **before** applying the real FFT. The same radial Hermite operation is linear in its six endpoint data. At the hard edges the explicitly imposed coefficients have zero derivative. Independent two-sided real perturbations rebuild the whole fitted table and physical inverse. Their signed errors are reported by block before any update can use this Jacobian.

At fixed raw labels the position increment is
$$
 \dot H=(1-a)\dot C+aZ+\dot a(X-C).
$$
Differentiate this identity twice in $y,\theta$ using the same tables. This requires $Z$ and $X$ through order two. Let $t_i=H_i$, let $n$ be the unit normal, and let $v$ be a real principal direction of unit length in the induced metric. For the directional normal curvature $k$ one obtains
$$
 \dot k=n\cdot(\dot H_{vv}-\Gamma^i_{vv}\dot H_i)
            -2k\,t_v\cdot\dot H_v .
$$
Indeed, differentiating $n\cdot t_i=0$ expresses $\dot n\cdot H_{vv}$ as $-\Gamma^i_{vv}n\cdot\dot H_i$. Differentiating the squared-length denominator gives the second term. This form uses no third derivatives of a surface with only two continuous derivatives. For a repeated principal curvature it is the derivative of the normal curvature of the selected direction. The independent real perturbations use that same direction and its true changing metric denominator. The point for a curvature row follows $p=A_q(y,\theta)$, while the final closed-surface tests also sample at fixed material angles. The derivative of $0.03 D_{\rm image} k$ includes the changing length of the selected phase-zero diameter chord. The tests retain differences when a different diameter pair becomes active. A selected sampled-chord derivative is not by itself a certified derivative or upper bound for the continuum diameter.

The two orders of each selected normal-ball pair and the separated vertex and face supports use their actual fixed-material position and tangent derivatives. All spatial basis columns have radial support on a proper set of knot intervals. Angular dependence becomes global under the partial arclength integral. The assembled operator preserves the full angular derivative block of each active radial basis and the ordered source, target, sign, and phase of each physical row. The fitted coefficient field, its two phase mirrors, and the static cap registrations remain a single closed physical object throughout.

## Direct finite response at an adjacent negative ball pair

Suppose two distinct material points on the same movable sheet have positions $P,Q$ at a fixed phase, with source unit normal $n$, actual diameter radius $\tau$, and ball sign $s=\pm1$. Write $d=Q-P$ and $g=|d|^2-2s\tau n\cdot d$. A smooth interior correction can hold the position and both tangents of $P$ exactly and displace $Q$ by $hn$. Then the squared clearance at this pair for the old radius is
$$
 g+2h(n\cdot d-s\tau)+h^2 .
$$
To reach a desired $g_1>g$, put $j=n\cdot d-s\tau$ and take
$$
 h=\operatorname{sign}(j)
    \frac{g_1-g}{\sqrt{j^2+g_1-g}+|j|},
$$
choosing the positive sign when $j=0$. For a nonzero short material separation $v$, let $h_P$ be the positive definite induced Gram matrix at the source. The covector $e=h_Pv/\sqrt{v^T h_Pv}$ has unit dual norm and $e\cdot v>0$. Use a scalar function $\sigma^2(1-\exp[-(e\cdot z)^2/(2\sigma^2)])$ times two compact $C^2$ windows in the material differences $z$ from $P$. The function and its gradient vanish at $P$, and its value at $Q$ is positive when both points lie strictly inside the windows. Divide $h$ by that measured value to obtain the physical amplitude along $n$. Reflection and the current phase rotation transport the world direction back to the actual upper-sheet controls. Multiple such pairs are combined only with disjoint material supports. An optional amplitude reduction has the corresponding quadratic response with $h$ scaled by the same factor.

Only the selected ordered clearance at the old radius has this exact response. The trial can move a diameter endpoint, change principal curvatures between the two rings, or worsen a different ball. The implementation therefore recomputes the actual phase-zero diameter, full registered separation, the curvatures, and the two signed ordered ball minima on each validation sample. Success of the differential check or a sampled geometric gate confers no continuous isometry or reach certificate.

## Conditioning the nearly redundant Cartesian directions

For the undamped continuous arclength and circumference projector, the projected ring itself has arclength centroid $C$. Holding its parametrized output fixed to first order therefore gives $\delta C=0$. Differentiating the formula for its dilated position at a fixed final angle gives the necessary raw variation
$$
 Z=b(y)(X-C)+f(y,\theta)X_\theta,\qquad f(y,0)=0.
$$
Conversely, a positive uniform dilation about $C$ and any degree-one reparametrization fixing the angular anchor leave this exact output unchanged. Differentiating their orbits gives every such direction for differentiable variations with sufficient regularity. A uniform angular shift preserves the angular anchor only when the shift itself is zero. Its independent effect on the labeled output is retained.

The numerical projector uses finite quadrature, retained Fourier modes, a radial interpolant and optional damping. Its complete derivative is used to determine the actual response of every basis column. We retain the unpenalized proposals and add a softly conditioned least-squares proposal. At a sampled raw circle set $l=|X_\theta|$, $T=X_\theta/l$, $Q=(I-TT^T)(X-C)$. For a Cartesian displacement $Z$ this proposal adds quadratic costs on
$$
 \widehat b=\frac{\int Q\cdot Z\,dl}{\int |Q|^2\,dl},
 \qquad
 \widehat f(\theta)-\widehat f(0),\qquad
 \widehat f=\frac{T\cdot[Z-\widehat b(X-C)]}{l}.
$$
The implementation computes these linear functionals by a common positive angular quadrature and weights each cost by the corresponding projection fraction. For the displayed ideal kernel directions these functionals recover the dilation and anchored tangential coefficients. A uniform angular displacement remains free. No displacement obtained by multiplying a merely $C^1$ tangent field is inserted into the $C^2$ model. The proposal still uses the full original Cartesian spline space, undergoes the same nonlinear registered-surface reconstruction and competes under the same three physical and metric evaluations.

## A second step in the actual material coordinates

A separate branch starts at a projected surface and adds the same clamped Cartesian spline field *after* the angular registration. At fixed final material points the normalized two-row tangent matrix is now exactly affine, $A=B+P(q)$. This is the postregistered full-step model of [the R935 finite-Cartesian result](R935-a-finite-Cartesian-full-step-after-freezing-the-material-chart.md). Let $U=(BB^T)^{-1/2}B$, so $UU^T=I$. For $0\le\eta<1$ the conditions
$$
   AA^T\preceq(1+\eta)I,\qquad
   \operatorname{Sym}(AU^T)\succeq\sqrt{1-\eta}\,I
$$
imply $(1-\eta)I\preceq AA^T$. Indeed for unit $v$, $v^TAU^Tv\le|A^Tv|\,|U^Tv|=|A^Tv|$. At a fixed scalar $\eta_0<1$, putting $a=\sqrt{1-\eta_0}$ gives the affine upper bound $\sqrt{1-\eta}\le a+(\eta_0-\eta)/(2a)$. Thus the maximum of the following two sitewise convex functions of the spline coefficients is a sufficient relative Gram tolerance whenever its reported value lies below one:
$$
   \lambda_{\max}(AA^T)-1,\qquad
   \eta_0+2a\bigl(a-\lambda_{\min}(\operatorname{Sym}(AU^T))\bigr).
$$
The solver separates upper and lower supports in their extremal real eigendirections. It keeps both the trial giving the best sufficient envelope and the trial giving the best directly measured Gram on the full training sites. For each returned field it recomputes the actual Cartesian surface tangents independently of the affine matrix and measures the difference. Actual acceptance also uses the older signed ball pair, diameter, both registered-image directions, curvature, and the validation grids. This branch and the rebuilt-projector branch use the same frozen tensor. They produce different surface candidates because they apply their spatial corrections on opposite sides of the angular registration.
