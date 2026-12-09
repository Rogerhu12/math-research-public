# Total mean curvature and area along a registered torus deformation

Let $F_t$ be a closed oriented regular immersion whose spatial derivatives through order two vary piecewise continuously differentiably in time. Use $B_{ij}=N\cdot F_{ij}$, $S=g_t^{-1}B$, $H=\operatorname{tr}(S)/2$, $K=\det S$, $M_t=\int H\,dA_t$, and $A_t=\int dA_t$. The regularity assumption here is stronger than the topic's continuity requirement in time. It applies to smooth segments of proposed deformations. A general continuous path need not satisfy the variation estimates below without additional justification.

## An error bound for one common metric

Use the fixed registered material coordinates. The symmetric contravariant tensor density 
$$P_t=\sqrt{\det g_t}\,[2H g_t^{-1}-g_t^{-1}B g_t^{-1}]$$
satisfies $4\dot M_t=\int P_t:\dot g_t\,dz$. Indeed the tangential velocity gives a divergence by Codazzi and closedness. For a normal velocity $fN$, $\dot g_t=-2fB$ and the contraction is $-4Kf\,dA_t$. Independently $\dot H=(\Delta f+f\operatorname{tr} S^2)/2$ and $\dot{dA}=-2Hf\,dA$, which integrates to $\dot M=-\int Kf\,dA$ with this sign convention. The first variation of area is $\dot A=-2\int Hf\,dA$.

For a single positive tensor $h$ with $(1-\epsilon)h\preceq g_t\preceq(1+\epsilon)h$, integrate the preceding identity by parts in time against $g_t-h$. The nuclear norm is denoted by $\|\cdot\|_*$. With the fixed initial metric in the following integrand, put
$$C=\int\left(\sum_{t\in\{0,1\}}\|g_0^{1/2}P_tg_0^{1/2}\|_*+
\int_0^1\|g_0^{1/2}\partial_tP_tg_0^{1/2}\|_*dt\right) dz.$$
The spectral norm of $h^{-1/2}(g_t-h)h^{-1/2}$ is at most $\epsilon$. Since $h\preceq g_0/(1-\epsilon)$, the two-sided matrix ideal inequality gives
$\|h^{1/2}P h^{1/2}\|_*\le\|g_0^{1/2}P g_0^{1/2}\|_* /(1-\epsilon)$. The same estimate applies to $\partial_tP_t$. Therefore
$$4|M_1-M_0|\le \epsilon C/(1-\epsilon).$$
When $C+4|M_1-M_0|>0$, this gives $\epsilon\ge4|M_1-M_0|/(C+4|M_1-M_0|)$. In particular, a piecewise smooth exact isometric path has constant total mean curvature. Estimating a total variation from samples gives a lower estimate for that variation, whereas the displayed error obstruction requires a certified upper bound for $C$.

## Two adjustable physical quantities

For a regular parallel surface $F+dN$ with positive offset Jacobian, Gauss–Bonnet on the torus gives
$$A(d)=A-2dM,\qquad M(d)=M.$$
Indeed, for principal curvatures $k_i$, the principal multipliers in the tangent plane are $1-dk_i$. The adjusted curvatures are $k_i/(1-dk_i)$ and the area changes by their tangent multipliers' product. Integrate and use $\int K\,dA=0$. Under a subsequent similarity by $s>0$, area and total mean curvature acquire factors $s^2$ and $s$. Thus $s_t=M_0/M_t$ and $d_t=(A_t-A_0/s_t^2)/(2M_t)$ simultaneously give the initial values whenever $M_t$ has the same nonzero sign as $M_0$, the offsets are regular and embedded, and the chosen material parametrization is sufficiently smooth. In particular the map $F+dN$ itself may only be $C^1$ on a $C^2$ material surface.

The implemented physical alternative leaves the original registration intact. At each selected time take world points $c_i$ and actual sampled normals $n_i$. Define $w_i(x)$ proportional to $\exp((x\cdot c_i-|c_i|^2/2)/h^2)$ and normalize their sum to one. Put $V(x)=\sum w_i n_i$. Write $\bar c=\sum w_i c_i$. For world directions $a,b$ the exact derivatives are
$$DV[a]=h^{-2}\sum_i w_i(n_i-V)((c_i-\bar c)\cdot a),$$
$$D^2V[a,b]=h^{-4}\sum_i w_i(n_i-V)((c_i-\bar c)\cdot a)((c_i-\bar c)\cdot b).$$
The covariance form and Cauchy–Schwarz with the range bound on variance give $\|DV\|\le\operatorname{diam}(c)\max_i|n_i|/(2h^2)$. Consequently $x\mapsto sx+aV(x)$ is a globally invertible smooth map when $s>0$ and $|a|\operatorname{Lip}V<s$. Convex interpolation of the complete maps over the actual time intervals preserves this strict inequality with the interpolated coefficient $s$. A global lower Lipschitz bound gives injectivity and properness; the Jacobian is invertible throughout, so the map is onto.

The code solves the two integral equations on each observed surface, using the actual six derivatives of $(F+dV(F))$ and $s=M_0/M(d)$. The scalar equation is $s^2 A(d)=A_0$. Unbracketed roots and independent quadrature discrepancies are reported explicitly. Interpolated numerical parameters define a physical family even if a continuum integral equality is not certified. True material-motion and diameter enclosures use the authentic endpoint boxes from [the directed twelve-layer proof](R940-both-monotone-inverse-shears-transfer-complete-directed-physical-torus-jets-through-all-later-world-layers.md). The actual Gram against the retained common tensor, focal curvatures and both rolling tests determine whether the physical trial is useful. Neither global integral substitutes for the tensor equation.
