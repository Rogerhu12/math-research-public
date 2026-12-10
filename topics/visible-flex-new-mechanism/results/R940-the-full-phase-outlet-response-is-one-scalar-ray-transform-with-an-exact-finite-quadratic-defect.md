# One scalar ray transform describes the entire phase response of a flat outlet

**Proved.** The [finite prescription theorem](R940-one-common-material-strip-controls-the-real-outlet-frames-and-all-finite-free-jets-at-distinct-phases.md) has a precise continuous-phase qualification. Here the input outlet is the actual nonparallel developable of the exterior collars, the entering position is held fixed, and the whole additional strip has **Euclidean base metric**. One common metric change is allowed. At each outlet label the two tangential responses satisfy
$$
 \partial_j\alpha=j\,\partial_j\beta,\qquad j=M/N .
$$
The derivative is along phase at fixed transverse material label, expressed in the moving orthonormal frame. The constraint even survives uniform limits in the distributional sense. Conversely, on a sufficiently small regular window the linear responses are dense among smooth pairs obeying this constraint in each finite differentiability norm. We also give the exact defect for finite changes.

## Integration on one actual ruling

Use $0\le s\le b$ on the flat base strip. Write $e_1=Y_s$, $e_2=Y_w$, and $L,M,N$ for the entries of its second form. Work where $N\ne0$. Along the ruling ending at $(b,w)$ put $j=M/N$ at the endpoint,
$$
 D=\partial_s-j\partial_w,\qquad x(s)=w+(b-s)j .
$$
The ruling construction gives $M/N=j$ along the line $(s,x(s))$. In differentiating in the surrounding chart below, $j$ is a **fixed number**, not the varying slope function. Both $e_1,e_2$ are constant along this line. In particular $Y_{Dw}=Y_{DD}=0$ there. Moreover $\partial_w Y_{DD}=0$ there, since the metric is Euclidean and
$$
 Y_{DD}=N\big(M/N-j\big)^2\mathcal N .
$$
Smoothness on this interior analytic sector suffices.

Let $V$ be any position difference, or a position variation, zero on the entering slice. Write $\alpha=e_1\cdot V,\ \beta=e_2\cdot V$, and
$$
 H_{ab}=\tfrac12(Y_a\cdot V_b+Y_b\cdot V_a).
$$
No equation for the new shape is needed for the next identity. For a fixed phase define
$$
 P_H(w,j)=\int_0^b H(D,D)(s,w+(b-s)j)\,ds .
$$
On the actual outgoing ray the two transverse data are
$$
 \alpha-j\beta=P_H,\qquad \beta=-\partial_j P_H,
$$
where the partial derivative holds the field $H$ fixed. Indeed $D(\alpha-j\beta)=H(D,D)+Y_{DD}\cdot V$. For $q=\partial_w(\alpha-j\beta)$ with $j$ held constant, the double zero above gives $Dq=\partial_w H(D,D)$ on the ray. Both starting values vanish. Also $q=Y_D\cdot V_w$ and $D\beta=2H(D,\partial_w)-q$ on the ray. Integrating this last expression gives
$$
 \beta=\int_0^b \big(2H(D,\partial_w)-(b-s)\partial_w H(D,D)\big)(s,x(s))\,ds,
$$
which is the claimed derivative with its sign.

## What survives in the full phase interval

For a common first metric variation, $H=\dot g/2$ is the **same field at all phases**. Thus one scalar $P=P_H$ evaluated at the actual labels and slopes gives
$$
 \beta=-P_j,\qquad \alpha=P-jP_j .
$$
This proves the displayed condition wherever phase can be parametrized by $j$. In the original phase $\lambda$ it is $\alpha_\lambda=j\beta_\lambda$. No higher normal-derivative estimate is needed to pass to the uniform closure: test this equality against smooth functions compactly supported inside the slope interval and integrate by parts. For example $\alpha=j,\ \beta=0$ cannot be approximated uniformly there, even though the values at any finite set can be met. A uniformly bounded interpolation statement giving convergence for all continuous pairs is impossible for this linear operator.

The general identity also holds without linearizing the physical change. Suppose $\widehat Y_\lambda$ is another family on the strip, agreeing on the entrance, with a single changed metric $\widehat g$. With $V_\lambda=\widehat Y_\lambda-Y_\lambda$ one has
$$
 H_\lambda=(\widehat g-g)/2-(dV_\lambda)^T dV_\lambda/2 .
$$
At fixed $w$ differentiate the identities along a differentiable phase path. The total derivative of the ray slope cancels from $\alpha_\lambda-j\beta_\lambda$, giving exactly
$$
 \alpha_\lambda-j\beta_\lambda
 =-\frac12\left.\partial_\lambda\right|_{w,j}
 \int_0^b |(\partial_s-j\partial_w)V_\lambda(s,w+(b-s)j)|^2\,ds .
$$
The right side holds the ray fixed first and then inserts the actual slope. In particular the compatibility defect is quadratic in the variation under simultaneous smallness of its spatial derivatives and their phase derivatives. The identity is not an exact zero constraint on a finite change.

## Density for the scalar variable, using the actual permitted strip

Choose a closed rectangle in $(w,j)$ inside the attained window where $j\ne0$, all rays stay in the same regular analytic chart, and the fixed mask $p=a^4d^4$ is strictly positive throughout the sampled transverse interval. Such rectangles exist by nonzero phase derivative, after shortening the flat strip if needed. The allowed actual metric variations in the finite prescription theorem have only $H_{ww}=R=p(w)s^3(b-s)^3Q(s,w)$ with polynomial $Q$. Hence
$$
 P=j^2\int_0^b R(s,w+(b-s)j)\,ds .
$$
For each integer $n\ge0$ and each $0<\tau<b$, the integral without $j^2$ approximates $(w+\tau j)^n$ in any fixed $C^k$ norm. First use a smooth unit-mass pulse concentrated at $s=b-\tau$ times the $n$-th power of the sampled transverse argument. Its support is away from the time endpoints. Divide this input on the sampled compact box by $p(w)s^3(b-s)^3$ with zero extension in $s$ near the ends, and approximate the resulting smooth function including derivatives by polynomials. One may use tensor-product Bernstein approximation on a slightly larger box: derivatives of each fixed order are weighted finite differences of the smooth data, converging uniformly by the integral formula for those differences and concentration of the Bernstein weights. Substitution in the integral costs only bounded powers of $b-s$. Thus all approximating directions are actual perturbation directions in the one metric strip. No independent choice at different phases has been made.

For each $n$ take $n+1$ distinct $\tau$; the Vandermonde matrix gives every homogeneous polynomial of degree $n$ in $w,j$. Polynomial density and $j\ne0$ give density of $P$ in every fixed finite norm. Given a smooth compatible pair, take $P=\alpha-j\beta$, so $P_j=-\beta$. Approximating this scalar in $C^{k+1}$ approximates the pair in $C^k$. This proves the converse density assertion. The coefficient sizes and admissible nonlinear step lengths are not uniform, and the argument does not give a fixed-metric refinement of a closed solution.

Thus a second response mechanism that can hit the missing phase direction, or a boundary value problem respecting this exact quadratic defect, is needed for arbitrary continuous matching. A flat strip with a finer list of independently prescribed poses alone does not supply it.
