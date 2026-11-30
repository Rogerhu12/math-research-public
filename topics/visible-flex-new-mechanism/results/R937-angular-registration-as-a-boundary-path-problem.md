# Angular registration as a boundary path problem

Fix a regular physical annulus with its two complete hard open collars, its radial foliation, and a target rotation metric. The pointwise convex set is the one in [Convex angular registration](R937-convex-angular-registration-and-a-one-dimensional-twist-condition.md). We eliminate the scalar potential from the global feasibility condition by testing oriented curves. We also give a one-parameter shooting construction for the relaxed shear constraint on every starting ray.

## 1. The cost of an oriented segment

In the existing coordinates $(t,\theta)$ let
$$
v=\sqrt G,\quad \mu=\sqrt{E-F^2/G},\quad b=-F/G,\qquad
g=m^2\,dt^2+D^2(d\alpha+c\,dt)^2 .
$$
We keep the radial label $t$. Write $p=\theta+f(t,\theta)$ for the lifted target angle of a physical point. Thus $f$ is a single-valued periodic function, with boundary data 0 and $2\pi n$ after fixing one Dehn integer $n$. Both collar maps are the prescribed identity on the circle. We assume equality to the prescribed metric there. Denote the compact free cylinder, cut at the inner edges of those collars, by $A$.

Fix $0<\eta<1$. Put $a=1/(1+\eta)$, $d=1/(1-\eta)$, $k=m/\mu$. If $k^2\notin[a,d]$ anywhere, the pointwise Schur test already fails. Otherwise use the compact convex set of pairs $(x,y)$
$$
 \sqrt a\le x\le\sqrt d,\quad
 a y^2\le(k^2-a)(x^2-a),\quad
 d y^2\le(d-k^2)(d-x^2).
$$
Here $x=D p_\theta/v$ and $y=D(p_t+c+b p_\theta)/\mu$. At $k^2=a$ or $d$ the allowed set is the full horizontal segment with $y=0$. This includes the actual degeneracies. For a tangent vector $(T,Q)$ define a continuous positively homogeneous oriented cost
$$
 L_z(T,Q)=\max_{(x,y)}\left[\frac vD(Q-bT)x+\frac\mu D T y\right]-Q-cT.                 \tag{1}
$$
Indeed $df(T,Q)$ equals the bracket minus $Q+cT$ for the pair attached to $df$. The allowed pairs vary continuously as compact sets, including at the two degeneracies, by the displayed inequalities and the explicit upper envelope for $|y|$. On the compact annulus all these covectors are uniformly bounded.

There is an elementary evaluation of the maximum. Set $M=v(Q-bT)/D$, $N=|\mu T/D|$, $c_1=\sqrt{(k^2-a)/a}$, $c_2=\sqrt{(d-k^2)/d}$ and $x_*=\sqrt{ad}/k$. The two pieces of the objective are $Mx+Nc_1\sqrt{x^2-a}$ on $[\sqrt a,x_*]$ and $Mx+Nc_2\sqrt{d-x^2}$ on $[x_*,\sqrt d]$. Evaluate the endpoints and junction. When $M<-Nc_1$, also test $x=\sqrt a(-M)/\sqrt{M^2-N^2c_1^2}$ if it is in the first interval. When $M>0$, test $x=\sqrt d M/\sqrt{M^2+N^2c_2^2}$ if it is in the second. These are all the possible interior maxima by differentiation. At either degeneracy take the endpoints of the horizontal segment directly. The cost may be negative on an oriented segment.

## 2. All paths characterize the optimum

Let $h=0$ on the lower circle of $\partial A$ and $h=2\pi n$ on the upper. A degree-one angular registration of class $W^{1,\infty}$ with $\eta$ relative error almost everywhere exists exactly when every oriented piecewise $C^1$ curve $\gamma$ joining any two boundary points satisfies
$$
 h(\gamma(1))-h(\gamma(0))\le\int L_{\gamma}(\dot\gamma).                              \tag{2}
$$
Both endpoints may be on the same boundary. Neighborhoods of interior cycles and paths with arbitrary winding must be allowed. The circle coordinate is periodic in (1); the globally defined one-form $d\theta$ in that formula integrates around every winding. The datum $2\pi n$ is the difference of the *periodic correction* between the two physical rims.

For necessity, an admissible Lipschitz potential satisfies $df\le L$ almost everywhere. To obtain (2) even on exceptional curves, extend locally across the hard boundaries with the prescribed maps. Smooth the periodic potential on a neighborhood of a compact curve. Continuity of the convex covector sets and the convolution identity for weak derivatives give $df_\epsilon(T,Q)\le L(T,Q)+o(1)|(T,Q)|$. Integrate, then take the uniform limit. The same argument in interior charts, moving an edge path slightly into the free annulus, suffices without extension.

For sufficiency let $d_L(x,y)$ be the infimum of costs over oriented paths from $x$ to $y$ in $A$. Set
$$
 f(y)=\inf_{x\in\partial A}\{h(x)+d_L(x,y)\}.
$$
Fixed paths to and from a boundary point provide upper and lower bounds, the latter by concatenation and (2). Short local paths in both directions have cost at most a constant times their length. Thus $f$ is Lipschitz, takes the boundary data, and satisfies $f(y)\le f(x)+d_L(x,y)$ for every interior pair. At each differentiability point, along sufficiently short straight coordinate segments in each direction this implies $df(T,Q)\le L(T,Q)$. Separation of finite-dimensional closed convex sets identifies $df$ with an allowed covector. In particular $p_\theta\ge v\sqrt a/D>0$ almost everywhere. For almost every $t$ integration gives a uniform positive lower bound on every angular difference quotient of the lift. Lipschitz continuity gives the same lower bound on every remaining circle by approximation in $t$. This gives a degree-one bi-Lipschitz fibre map and a global bi-Lipschitz registration.

For any $\eta'>\eta$ with $\eta'<1$, a $C^2$ diffeomorphism attains the enlarged bound and keeps the complete hard collars unchanged. First compress the Lipschitz correction from the free interval $[t_0,t_1]$ into $[t_0+\delta,t_1-\delta]$ by affine radial rescaling; extend it by its two constant boundary values in the freed strips. In the compressed interval its old covector is evaluated at distance $O(\delta)$ and its bounded radial component is multiplied by $1+O(\delta)$. Adjacent to the hard collars the constant correction is feasible at the enlarged tolerance by continuity from the exact hard data. Compactness, continuity of the tensors and the uniform spectral margin now put every resulting covector a uniform positive distance inside the enlarged allowed sets, for small $\delta$. Mollify periodically with radius less than $\delta/2$, continuing each constant through its actual collar. Convexity and uniform continuity preserve the enlarged constraint with positive angular derivative. The entire original hard collars still carry the exact identity and all its derivatives. This proves equality of the infima of the maximal relative error in the Lipschitz and smooth angular classes whenever the infimum is below one. It does not give exact smooth attainment at a limiting tolerance.

A single actual boundary path with a rigorously bounded cost below its boundary difference excludes the chosen integer and tolerance for this fixed shape and foliation. Summing sampled edge weights in a finite graph supplies a numerical candidate. Passing that graph alone gives no continuous sufficiency statement. Every accepted approximation still requires replay of its full metric.

## 3. A constructive endpoint correction for the shear alone

Use orthogonal material angle $\psi=\alpha+\int_{t_0}^t c$ and write $\theta=\Theta(t,\psi)$ for the physical angle. Put $q=\mu/m$, $e=v(\Theta_t-b)/m$ and $\sigma=v\Theta_\psi/D$, where the physical quantities are evaluated at $(t,\Theta)$. The actual normalized Gram entries are $q^2+e^2,e\sigma,\sigma^2$. Set $a_0=1-\eta$, $d_0=1+\eta$. Maximizing the allowed squared shear over all positive $\sigma$ gives
$$
 q^2\in[a_0,d_0],\qquad e^2\le(q^2-a_0)(d_0-q^2)/q^2 .
$$
The two determinant bounds meet at $\sigma^2=a_0d_0/q^2$. This projects the pointwise constraint and drops its angular-speed equation.

More generally take a smooth speed allowance $W(t,\theta)\ge0$, strictly positive throughout a common interior subinterval for every angle. The prescribed curves on the hard open collars obey the original drift $b$ there; take $W=0$ on the collars. Orient and lift the two hard labels so that the lower angle is $x$ and the desired upper angle is $R(x)$, a smooth degree-one increasing lift. Let $B(t,x,\lambda)$ solve
$$
 B_t=b(t,B)+\lambda W(t,B),\qquad B(t_0,x,\lambda)=x.
$$
A single smooth increasing circle family joining the two boundary lifts with $|\Theta_t-b|\le W$ exists exactly when $B(t_1,x,-1)\le R(x)\le B(t_1,x,1)$ for every $x$. Necessity follows by comparison of the scalar ODEs. For sufficiency, $B_x>0$ and
$$
 d_t(x,\lambda):=B_\lambda(t,x,\lambda)/B_x(t,x,\lambda)
    =\int_{t_0}^t W(s,B(s,x,\lambda))/B_x(s,x,\lambda)\,ds .
$$
Thus there is a unique smooth periodic $\lambda(x)\in[-1,1]$ hitting $R(x)$, including at the limiting controls by the ordinary implicit function theorem on an open extension in $\lambda$. The derivative of $\Theta(t,x)=B(t,x,\lambda(x))$ equals
$$
 B_x(t)\left[1-\frac{d_t}{d_{t_1}}+
             \frac{d_t}{d_{t_1}}\frac{R'(x)}{B_x(t_1)}\right]>0 .
$$
The bounds on $\lambda$ and the endpoint trace therefore hold simultaneously on every circle. With $W=0$ and the compatible drift on open hard intervals the full prescribed maps there follow from ODE uniqueness. For the speed allowance obtained from the projected Gram constraint, this smooth argument applies where that allowance has the stated regularity. A smooth larger allowance gives a necessary reachability test, and a smooth smaller one gives feasible shear under the original allowance. The realized angular derivative and the full three Gram entries must be checked separately. The construction preserves each physical image and cannot remove a physical reach violation.

## 4. What the finite edge flow differentiates

For a graph with oriented physical edges $e:i\to j$, positive lengths $\ell_e$ and sampled costs $c_e(X)$ from (1), solve
$$
 T(X)=\min_{f,\tau}\ \tau,\qquad f_j-f_i-c_e(X)\le\ell_e\tau
$$
with both hard boundary values fixed. Linear-program duality writes $T$ as the maximum over $w_e\ge0$ with $\sum \ell_e w_e=1$ and zero net inflow at every free vertex, of
$$
 \sum_{v\in\partial A} h(v)\,\operatorname{inflow}_w(v)-\sum_e w_ec_e(X).
$$
Here net inflow is incoming minus outgoing edge mass. This formula applies to the specified graph and edge quadrature. When a fixed finite graph and tolerance are used on a strict pointwise Schur domain, any optimizer gives a supporting objective with variation $-\sum w_e\delta c_e$. At a unique differentiable optimizer this is the optimized derivative. With several active flows, the one-sided directional derivative is the maximum of their variations where the edge derivatives exist, by maximizing continuous differentiable functions over a fixed compact polytope. A negative derivative on just one active flow still requires a new solve on the actual trial.

For clarity, at a quadrature point fix $(T,Q)$ as in (1). Write $U=X_t,V=X_\theta$, $e_0=(U+bV)/\mu$, $M=v(Q-bT)/D$, $N=|T|\mu/D$, and denote the support maximum before subtracting $Q+cT$ by $H(M,N,k)$. At the winning smooth arc of §1, $H_M=x$, $H_N=|y|$. Both quantities can also be read at a junction. The $k$ derivative of the junction value is
$$
 -M x_*/k+N(-k+ad/k^3)/|y_*|,
 \qquad |y_*|^2=(k^2-a)(d-k^2)/k^2 .
$$
The left interior and right interior values are respectively $-\sqrt a\sqrt{M^2-N^2 c_1^2}$ and $\sqrt d\sqrt{M^2+N^2 c_2^2}$, giving their $k$ derivatives directly; the two endpoint values have zero $k$ derivative. With $A=(H_N|T|/D-H_k k/\mu)e_0$ and $B=H_M T/(Dv)$ one obtains
$$
 \delta c=(A+B V)\cdot\delta U+
 \left[bA+\frac{H_M(Q-bT)}{Dv}V+B(U+2bV)\right]\cdot\delta V .
$$
This follows from $\delta\mu=e_0\cdot(\delta U+b\delta V)$ and
$\delta b=-[V\cdot\delta U+(U+2bV)\cdot\delta V]/v^2$. It uses the actual tangents after applying the retained material map. Signed changes of the sampled costs at the same active flow test this derivative independently of changes in the graph optimizer.

If a finite graph has $T>0$, every edge carrying positive dual mass obeys $f_j-f_i-c_e=\ell_e T$. Decompose the finite conserved flow into directed boundary-to-boundary paths and directed cycles, subtracting the minimum edge mass on each extracted walk. Some path or cycle has positive violation; indeed the displayed equality telescopes along every such walk. Its geometric vertices and lifted angular increments specify a candidate curve for (2). A continuous exclusion requires upper bounds on the true oriented segment costs, or some other independent proof of the violated path inequality. The edge flow also supplies a physical shape objective when those bounds are unavailable.
