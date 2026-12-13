# Uniform short-time material heat flow for the nearly isometric thick spheres

**Proved.** Fix a smooth closed Riemannian two-sphere $(M,g)$ and a lower bound $R>0$ for reach. Let $Y:M\to\mathbb R^3$ be a smooth embedding with this bound and squared-speed error $E(Y)\le .00018$ relative to $g$. There are constants $t_0>0,C<\infty$ depending only on $g,R$ with the following properties. There is a smooth motion $U(\cdot,t)$ on $0\le t\le t_0$ with $U(\cdot,0)=Y$, each map a diffeomorphism onto the **same image**, and
$$
  E(U_t)\le E(Y)+Ct,\qquad \|U_t-Y\|_\infty\le C\sqrt t.                \tag{1}
$$
Here $U_t$ in norms designates the map at time $t$. In fixed smooth charts the gradient satisfies at positive times
$$
 |DU_t(x)-DU_t(y)|\le C\left(|x-y|/\sqrt t\right)^{1/10}
                       \quad (|x-y|\le\sqrt t).                        \tag{2}
$$
There is no dependence on derivatives of curvature or on second derivatives of the original parametrization. The construction respects simultaneous isometries of domain and range and is continuous in the smooth topology for smooth input families. In particular, for $Y_j\to X$ uniformly with $X$ of class $C^1$, whenever $t_j\downarrow0$ and $\|Y_j-X\|_\infty=o(\sqrt{t_j})$,
$$
                          U^{(j)}_{t_j}\longrightarrow X\quad\text{in }C^1. \tag{3}
$$

## Equation and two barriers

Use the flow of Ben Andrews and Anthony Carapetis, [A Heat Flow for Diffeomorphisms of Flat Tori](https://arxiv.org/abs/1609.08317), 2016, Proposition 2, at four times the speed, between $M$ and the smooth surface $S=Y(M)$ with its own metric:
$$
  \partial_t U=a\,\mathrm{tr}_g\nabla dU,\qquad a=4/(\lambda+\mu)^2 ,
$$
where $\lambda,\mu$ are the two singular values. The flat result motivates the equation. We give the bounded-curvature and uniform regularization estimates needed here. Smooth local existence is the ordinary strictly parabolic one, see Anthony Carapetis, [Geometric Flows of Diffeomorphisms](https://a.carapetis.com/math-files/thesis.pdf), 2017, Proposition 6.1.5 and the local system theorem there. Work on the open jets with both speeds in $(.9,1.1)$, where the coefficient is smooth since $(\lambda+\mu)^2=|dU|^2+2\sqrt{\det_g U^*e}$. One can equivalently pull $S$ back by $Y$ and solve for a self-map with the target metric $Y^*e$.

At a first extremal contact of $\lambda$ with a simple eigenvalue, use normal coordinates in both metrics and singular bases. Write $u^\alpha_{ij}$ for covariant second derivatives. At the contact $u^1_{11}=u^1_{12}=0$ since $\lambda$ is stationary. Set $p=u^1_{22},q=u^2_{11},b=u^2_{12}$. Then
$$
 (\partial_t-a\Delta_g)\lambda
        =\frac{a\lambda}{\mu^2-\lambda^2}\big(q^2+(p+b)^2\big)+O_{g,R}(1). \tag{4}
$$
Indeed for a matrix increment $V$ at the diagonal matrix, the second derivative of the first singular value is
$$
 \frac{\lambda(V_{12}^2+V_{21}^2)+2\mu V_{12}V_{21}}{\lambda^2-\mu^2},
$$
by differentiating the two eigenvalues of the Gram matrix. The derivative of $a$ contributes $-2abp/(\lambda+\mu)$, giving (4). Commuting the traced covariant second derivative of $dU$ with the derivative of the tension introduces only contractions of the two curvature tensors with one or three first derivatives. They are uniformly bounded because $|K_S|\le R^{-2}$. If both speeds coincide at an upper or lower barrier, the derivative of the entire pullback tensor vanishes there by testing every direction. The symmetry of the two derivative indices then gives $\nabla dU=0$ by the formula for Christoffel symbols. Apply the scalar calculation to squared length in any fixed unit direction extended parallel on radial geodesics at the point, whose traced second covariant derivative there is zero. Only the bounded curvature term remains. Thus in the squared-speed barriers $1\pm(E(Y)+Ct)$ a sufficiently large $C$ excludes first contact, initially adding an arbitrarily small margin and then removing it. Choose $t_0$ small enough that the error remains below $.00024$. The maps stay local diffeomorphisms of degree one in absolute value and hence are diffeomorphisms.

In ambient coordinates the equation reads
$$
                  \partial_t U=a\Delta_g U+F,\qquad |F|\le C ,
$$
because the normal part of the ambient Hessian is given by the second fundamental form of $S$. Mollify $Y$ in a finite atlas on scale $\delta=\sqrt t$ with a fixed partition of unity. The result $Y_\delta$ differs by $O(\delta)$ with second derivatives $O(1/\delta)$ by the uniform Lipschitz estimate. The scalar maximum principle for each component of $U-Y_\delta$ gives the second part of (1).

## A small-coefficient estimate independent of the higher target geometry

At any point choose a normal chart of $g$ so small, uniformly, that the ambient equation there is
$$
   (\partial_t-\Delta)U=f,\qquad |f|\le .0005 |D^2U|+C_g(R) .           \tag{5}
$$
Use Euclidean full tensor norms. In fact the bound $.00024$ gives $|a-1|\le .00024/(1-.00024)$, which costs at most $\sqrt2$ times this number in contraction, with the remaining room for the chart error. Write $Q_r=B_r\times(-r^2,0]$ relative to any interior space-time point and $J(r)=\|D^2U\|_{L^2(Q_r)}$ using Lebesgue measure.

First $J(r)\le C r$ if $Q_{2r}$ lies in the chart and time range. Subtract the value at the center, multiply by a smooth space-time cutoff supported in $Q_{2r}$ equal to one on $Q_r$, and apply the constant heat estimate
$$
                \|D^2v\|_2\le\|(\partial_t-\Delta)v\|_2 .
$$
For a function of zero initial value and compact spatial support this follows by squaring, integration by parts, and $\|D^2v\|_2=\|\Delta v\|_2$. The same estimate holds for the zero-initial heat potential of any $L^2$ forcing by approximation. The oscillation of $U$ on $Q_{2r}$ is $O(r)$ by the preceding mollification argument restarted at intermediate times and the spatial Lipschitz bound. Thus the cutoff terms, with one spatial derivative costing $O(r^{-1})$ and a time derivative or two spatial derivatives costing $O(r^{-2})$, have $L^2$ norm $O(r)$. In (5) the cutoff times $D^2U$ is the Hessian of the cutoff product up to such terms. Absorption gives the estimate.

Let $w$ be the zero-initial Euclidean heat potential of $f$ restricted to $Q_r$ and extended by zero in space. Then $\|D^2w\|_2\le .0005J(r)+Cr^2$, and $D^2(U-w)$ is caloric inside $Q_r$. For any caloric vector $Z$ on this cylinder and $\theta=.01$,
$$
       \sup_{Q_{\theta r}}|Z|\le 22 r^{-2}\|Z\|_{L^2(Q_r)} .
$$
Here are explicit constants. Center a backward cylinder of radius $b=.9r$ at the point of evaluation. Multiply by the spatial cutoff $(1-|x|^4/b^4)_+^2$ and a time cutoff rising linearly from zero to one in the earlier half of this cylinder. In the heat representation integrate the term with $\nabla Z$ by parts. The absolute scalar weight on $Z$ is bounded by the sum of the heat kernel times the time derivative bound $2/b^2$ on that earlier half, the kernel times $32|x|^2/b^4$, and twice the gradient of the kernel in norm times $8|x|^3/b^4$. Using the planar Gaussian and the maxima of $z e^{-z},z^2e^{-z}$ gives a sum below $10/b^4$. The asserted bound follows since $10\sqrt\pi/.9^2<22$. The cutoffs have no boundary derivative mass in the spatial Laplacian. Hence
$$
 J(\theta r)\le [.0005+22\sqrt\pi\,\theta^2(1+.0005)] J(r)+Cr^2
              \le .005 J(r)+Cr^2 .
$$
As $.005<\theta^{1.1}$, iteration and monotonicity give $J(b)\le C r(b/r)^{1.1}$ for $0<b<r$, taking $r$ a small fixed multiple of the square root of time. The same bound holds for $\|\partial_t U\|_{L^2(Q_b)}$ by (5).

For clarity, the mean square oscillation of $DU$ on $Q_b$ is at most
$$
     C b^{-2}\big(J(b)^2+\|\partial_t U\|_{L^2(Q_b)}^2\big).
$$
Use spatial Poincaré relative to a smooth spatial average of radius $b$ on each slice. Differentiate this average of the gradient in time and integrate by parts in space, costing $C b^{-2}$ times the spatial $L^2$ norm of $\partial_t U$ on the slice. Time Poincaré gives the claimed estimate. It is $O((b/r)^{.2})$. The same bounds hold on comparable cylinders nearby, taking a slightly smaller starting radius. Thus means of $DU$ on successive half-size cylinders differ by $O((b/r)^{.1})$. Summing to the point and comparing the means at two points via a common larger cylinder proves (2), also with parabolic time distance in a positive time slab.

This prevents breakdown before $t_0$. For each individual smooth target the coefficient and lower order terms now have parabolic Hölder bounds away from time zero. Interior parabolic Schauder estimates and differentiation give bounds through all spatial orders on smaller positive time slabs, allowing restart. Only this continuation step uses higher bounds depending on the individual target. Uniqueness and continuous dependence for smooth families follow also by subtracting the self-map equations in charts. On compact subintervals of existence their linearization has scalar uniformly parabolic principal part and smooth lower terms. The linear parabolic initial-value isomorphism in Hölder spaces and the implicit function theorem on short overlapping intervals give dependence on the smooth metric $Y^*e$, followed by differentiation for higher orders. This also gives equivariance by uniqueness.

Finally smooth the fixed $C^1$ map $X$ at scale $\delta_j=\sqrt{t_j}$ with even kernels. The uniform error is $o(\delta_j)$ and second derivatives are $o(1/\delta_j)$ by continuity of the gradient. The same ambient comparison gives $\|U^{(j)}_{t_j}-X\|_\infty=o(\delta_j)$. Estimate (2) converts this to gradient convergence by taking difference quotients at distance $\epsilon\delta_j$, first letting $j\to\infty$ with $\epsilon$ fixed and then sending $\epsilon$ to zero. This proves (3).
