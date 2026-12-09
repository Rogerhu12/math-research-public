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

## Numerical result and directed marked-motion bounds on the fourteen-layer torus

Run 48277098467, job 148209610495, used the two accepted physical steps from 48274102493. Independent interval propagation of both true marks through the two additional layers gives $D_0<9.53870442$, $\delta_{\rm mat}>2.92001606$, $\delta_{\rm mat}-0.3D_0>0.05840474$, and $\delta_{\rm E}>1.15352769$. These are directed bounds for the actual fourteen-layer surface.

The full material quadrature on 3108 sites at 303 phases measured initial $(A,M)=(238.7492463,117.7869779)$. Their observed ranges were $[238.0183371,244.8682159]$ and $[116.1320362,118.8882698]$. An independent coarser quadrature differed by up to $0.12442$ and $0.10497$. A scalar root was found in the proposed interval at 294 of the 303 times. The full candidate left an area span near $1.002$ and a mean-curvature span below $9\cdot10^{-14}$ on the optimizing quadrature. On the independent quadrature the corresponding spans were $1.0031$ and $0.2011$. Neither continuum invariant is certified.

At full weight the new log-spectrum peak was $0.19046$, the focal ratio was $1.02831$ and the global material lower bound fell below $0.3D_0$. At weight $1/128$ the selected physical tests gave a focal ratio of $0.99961$ and a log peak of $0.1467764$, compared with $0.1467012$ on the parent. None of eight positive mixtures improved the geometry-first full-tensor criterion. Artifact 16269487646, 5633 bytes, SHA-256 `4b8652b8b4d99e162566b42940dc3dcaccb09c65cb1afaec1f6c406399498b3d`. The original host 48276805119 stopped at source import before the scientific calculation; the successful host restored the existing module's topic working directory.

## Independent world-vector coefficients

The next input uses $V(x)=\sum_j w_j(x)v_j$ with all three components of each $v_j$ free at every selected physical time knot. For a scalar weight $b=w_j$ and fixed vector $v$, the variation $b(F)v$ gives
$$\dot B_{il}=(N\cdot v)\,[D^2b(T_i,T_l)+B_{il}\,Db(N)],\qquad
\dot g_{il}=(T_i\cdot v)Db(T_l)+(T_l\cdot v)Db(T_i).$$
Indeed the tangential part of $F_{il}$ cancels against the differentiated normal. The mixed coordinate derivatives of the normalized exponential weights have the centered covariance formula in the previous section. Thus the calculations use the actual spatial Hessians of the globally defined fields.

In a time knot with center and vector diameters $D_c,D_v$, the global Lipschitz bound for the update is $D_cD_v/(4h^2)$ by the covariance identity. Every point displacement belongs to the convex hull of the vectors. At the two endpoints, the differences of displacements on a single chord are bounded by the corresponding $D_v$. Consequently the true diameter upper bound grows by at most $D_{v,0}$, and the material-motion and image-motion lower bounds each lose at most $(D_{v,0}+D_{v,1})/2$. The bounds hold for the entire closed surface even though the metric and rolling optimization uses finite sampling.

## A globally Lipschitz extension of the normal for exact local integral adjustment

Let $S$ be a compact oriented embedded $C^2$ closed surface of reach at least $R>0$. Write $v$ for its signed distance, oriented so that $\nabla v=N$ on $S$. In $|v|<R$ set $V=(1-|v|/R)\nabla v$ and put $V=0$ outside. This continuous field is globally $1/R$-Lipschitz. Away from $v=0$ in the tube, its normal derivative has norm $1/R$. The tangent and normal directions are invariant for $DV$. Each tangential eigenvalue has modulus at most $(1-|v|/R)/(R-|v|)=1/R$ by the parallel-surface curvature formula. The two smooth sides meet continuously at $v=0$, giving the same Lipschitz bound locally there. On each straight line, every connected component inside the open tube has this bound, and at any finite tube endpoint $V$ tends to zero. Splitting at the component endpoints proves the bound along the whole line, including lines with infinitely many such intervals. This construction avoids choosing a continuation across a cut locus.

Convolve in ambient space with a nonnegative smooth kernel supported in a ball of radius $\sigma$. The resulting $V_\sigma$ has $|V_\sigma|\le1$, $\operatorname{Lip}V_\sigma\le1/R$, and $|V_\sigma-N|\le\sigma/R$ on $S$. For a compact family continuous in the $C^2$ topology with the same reach lower bound and orientation, the original fields depend continuously on time. Inside the tube this follows from continuous nearest-point projection (use uniqueness and subsequences); at its boundary the prefactor tends to zero. Convolution yields continuous dependence in every fixed spatial derivative.

For $Y=s(F+aV_\sigma(F))$, every $s>0$ and $|a|<R$ give a global ambient diffeomorphism. At $(s,a)=(1,0)$ the Jacobian of $(A,M)$ has first column $(2A,M)$ and second column $(-2\int Hf\,dA,-\int Kf\,dA)$, where $f=N\cdot V_\sigma$. On an oriented torus $\int K\,dA=0$ and $|f-1|\le\sigma/R$, hence
$$\det J\ge2M^2-2(\sigma/R)\left(A\int|K|\,dA+|M|\int|H|\,dA\right).$$
When $|M|$ is bounded away from zero in a compact family, choose $\sigma$ small enough for a uniform positive lower bound. The parameter-dependent inverse function theorem then permits all sufficiently small continuous perturbations of the two target integrals simultaneously through actual $C^2$ embeddings. Prescribing an unchanged target at an endpoint returns the identity there on this local branch. This statement uses only time continuity for the correction; the necessity of constant $M$ cited in the first section has the stated additional time regularity. No numerical size of this inverse-function neighborhood has yet been certified for the selected fourteen-layer torus.

## Actual unconstrained-coefficient attempt and restricted smooth directions

Run 48278178414, job 148213361357, tested the derivative on the actual fourteen-layer torus. The maximum finite-difference discrepancies were $4.34\cdot10^{-12}$ for the focal response, $3.04\cdot10^{-10}$ for ordinary rolling, $2.32\cdot10^{-10}$ for opposite rolling, and $4.52\cdot10^{-12}$ for a registered metric ray. The unrestricted space had 4488 physical vector entries and 75 common-tensor entries. The working system contained 3030 metric rows, 1818 focal rows, 606 of each rolling type and 120 common-tensor-independent rows across pairs of times. HiGHS reached its 360-second time limit without returning a primal direction. No world update was made. The unchanged shape with a sufficiently large metric epigraph is feasible, so this run supplies no infeasibility claim. Artifact 16271126588 has SHA-256 `9071a3b8cba22369a7afa63e8da6c10562bea2c75e769e57eca7fd6e905f30a9` (800 bytes).

For a change $b(F)v$, let $P$ denote the Euclidean tangent projection and $S^w$ the Weingarten map in its tangent plane, extended by zero in the normal direction. At a registered quadrature site the area derivative divided by its current area density is $v\cdot P\nabla b$. The derivative of the total-mean-curvature density divided by area density is
$$
v\cdot\left[ (H I-S^w)P\nabla b+
  \tfrac12\{\operatorname{tr}_T D^2 b+2H\,Db(N)\}N\right].
$$
This follows by differentiating $H=\operatorname{tr}(g^{-1}B)/2$ with the preceding full second-form and first-form loads. It gives the derivative of the sampled quantity itself, which can differ from the continuum integral of $-K b(N\cdot v)$. The next solve uses the full registered log-spectral integral and both sampled integral derivatives. Smooth directions are obtained from the inverse of a positive spatial and temporal smoothing matrix on near-active constraint rows. All original inequalities are retained in the reduced parameter solve, and every proposed displacement is retained as a coefficient checkpoint.
