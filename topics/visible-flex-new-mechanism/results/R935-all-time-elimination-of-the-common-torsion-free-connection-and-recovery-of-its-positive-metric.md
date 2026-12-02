# Eliminating a common torsion-free connection from every temporal Codazzi equation

Let $M$ be an oriented surface with material coordinates fixed throughout time. Suppose $b_t$ is a continuous family of symmetric covariant two-tensors, sufficiently smooth in space for the derivatives below. A first fundamental form $g$, if it exists, is to be chosen once for the entire family. In oriented coordinates $(u^1,u^2)$ assume
$$
\det(b_{ij}(t,p))=H(p)
$$
is independent of time. Here $H$ transforms as a squared area density. Independently changing the material labels at different times would not give this problem.

## A pointwise complete elimination for Codazzi

Start with any known torsion-free connection $\nabla^0$. Write a proposed common torsion-free connection as $\nabla=\nabla^0+C$, where $C^k_{ij}=C^k_{ji}$. In any local frame use
$$
(a,h,c)=(b_{11},b_{12},b_{22}),\quad
f_k(t)=(\nabla^0_1 b_t)_{2k}-(\nabla^0_2 b_t)_{1k}.
$$
Subtracting the two derivatives for $\nabla$ cancels the terms $C^\ell_{12} b_{\ell k}$. Thus its two Codazzi equations are exactly
$$
f_1=r_1\cdot(a,h,c),\qquad f_2=r_2\cdot(a,h,c),
$$
where
$$
r_1=(-C^1_{12}, C^1_{11}-C^2_{12}, C^2_{11}),\qquad
r_2=(-C^1_{22}, C^1_{12}-C^2_{22}, C^2_{12}).
$$
Every pair of three-vectors occurs. Indeed $C^1_{12}=-r_{11}$, $C^2_{11}=r_{13}$, $C^2_{12}=r_{23}$, $C^1_{22}=-r_{21}$, $C^1_{11}=r_{12}+r_{23}$, $C^2_{22}=-r_{11}-r_{22}$, with row entries numbered from one. These identities concern a connection *difference tensor*, so using an orthonormal moving frame does not add frame-commutator terms to them. The background derivatives $f_k$ must use the actual background connection of that frame.

At each point a common torsion-free connection value exists exactly when both time functions $f_k$ belong to the span of the three time functions $a,h,c$. When these columns have rank three the connection value is unique. In an open region of constant rank, smooth data and a compatible right side give local smooth choices by solving with an invertible minor. At a rank change, compatible pointwise values alone do not establish the required differentiable continuation. If rank three is dense, any continuous common connection must be the unique continuous extension of its values there. At lower rank over an open set its remaining components may be needed to make a metric parallel. Failure of one pseudoinverse choice there does not exclude another smooth choice.

If $b_0$ is already Codazzi for $\nabla^0$ and $b_0\ne0$, then each row satisfies $r_i\cdot(a(0),h(0),c(0))=0$. The search for each row can therefore be restricted to the two-dimensional orthogonal complement of that nonzero vector. For Frobenius-orthonormal components use $(a,\sqrt 2h,c)$ and undo the off-diagonal scale before reconstructing $C$. This holds the initial second form Codazzi even when the proposed common metric changes.

## Exact time elimination for the rational determinant chart

Take $b_t=P(t)/D(t)^2$ from the rational Gauss chart, with $P$ covariant, $D>0$, $\deg P\le4d$ and $\deg D\le2d$. Examples arise by lowering the shape-operator index with the known design metric used for the chart. The resulting $b_t$ are the covariant forms held fixed in the new common-metric test. Multiplication by $D^3$ gives two left polynomials from
$$
W=D\,d^{\nabla^0}P-2\,dD\wedge P
$$
and three common design columns $DP_{11},DP_{12},DP_{22}$. Each has degree at most $6d$. If the analytic reference is already Codazzi, one may compute $W$ on $P-D^2b_0$ to remove differentiation error from a known zero. The absolute polynomial includes $D^3d^{\nabla^0}b_0$ whenever that error is under independent examination.

Pointwise these are two ordinary linear span tests on the entire real time interval. Equality of every coefficient is equivalent to equality for every time. The continuous $L^2[0,1]$ Gram products of the numerators and columns are integrated exactly in exact arithmetic by a $(6d+1)$-node Gauss--Legendre rule. Equivalently the Gram matrix of degree-$n$ Bernstein polynomials is
$$
G_{ij}=\frac{\binom ni\binom nj}{(2n+1)\binom{2n}{i+j}}.
$$
Subtracting the orthogonal projection of $W$ onto the column span gives the exact minimum *numerator* residual over all common torsion-free connection values. A nonzero orthogonal remainder prevents a common metric for these very tensor fields. When $\sup_t D\le D_+$, its $L^2$ norm divided by $D_+^3$ is also a lower bound for the corresponding unweighted physical Codazzi residual for every common connection. Floating differentiation and numerically truncated singular values do not certify a strictly positive remainder. Near a rank loss the fitted connection can be arbitrarily large. Even exact zero of the full numerator at every point only supplies the preceding pointwise Codazzi condition.

## Which common connections can come from an immersion?

Use the convention
$$
R^\nabla(U,V)W=\nabla_U\nabla_VW-\nabla_V\nabla_UW-\nabla_{[U,V]}W,\qquad
\epsilon=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
Suppose first a global smooth torsion-free $\nabla$ satisfies all the Codazzi equations. A compatible common metric $g$ for the Gauss equation is a positive definite parallel symmetric form satisfying in each oriented coordinate frame
$$
R^\nabla(\partial_1,\partial_2)=H\,g^{-1}\epsilon . \tag{1}
$$
To check the sign, the flat ambient derivative for a true immersion obeys
$$
D_U dF(V)=dF(\nabla_U V)+b_t(U,V)n,\qquad D_U n=-dF(S_tU),\quad S_t=g^{-1}b_t .
$$
The tangent part of its commutator gives $R^\nabla(U,V)W=b_t(V,W)S_tU-b_t(U,W)S_tV$. The matrix with entries $b_{1k}b_{2j}-b_{2k}b_{1j}$ is exactly $H\epsilon_{kj}$, proving (1). In particular for $g=I,b=I$, the curvature operator sends $e_2$ to $e_1$. The equation is invariant under an oriented change of coordinates; $R_{12}$ gains one area factor and a conjugation, and $H$ gains the squared area factor.

On $H\ne0$ the contravariant metric is forced by this particular connection:
$$
g^{-1}=-R_{12}^\nabla\epsilon/H .
$$
It must be symmetric positive definite and parallel. Symmetry alone is equivalent here to $\operatorname{tr}R_{12}=0$ and does not imply either positivity or parallelism. At $H=0$ equation (1) requires the *entire* curvature operator $R_{12}=0$. No division by $H$ is appropriate there.

A global form of the test avoids every parabolic division. In a region where $H\ne0$ compute the forced positive initial $g(p_*)$. Transport it along all paths using $\nabla$. A single parallel positive metric on the connected surface results exactly when the linear holonomy at $p_*$ preserves this initial inner product. More explicitly, for parallel transport $L_\gamma:T_{p_*}M\to T_pM$ the candidate is $g_p(v,w)=g_{p_*}(L_\gamma^{-1}v,L_\gamma^{-1}w)$. Invariance under all loops is precisely independence of the path. The construction is smooth with a smooth connection, stays positive, and is necessary for any parallel metric with that initial value. Simple connectivity does not make a general curved tangent connection have trivial holonomy. Its holonomy need only preserve this positive form. Once transported, check (1) on the *entire* surface. It need not follow from checking only at the initial point. If $H$ vanishes identically the test instead starts with an arbitrary positive invariant inner product and requires $R^\nabla=0$ everywhere. On a sphere with a smooth positive common metric, this last case is excluded by Gauss--Bonnet.

For the resulting metric, torsion-freeness and parallelism give its Levi-Civita connection. For each $t$ define a metric connection on $TM\oplus\mathbb R$ by
$$
\overline\nabla^t_U(V,s)=(\nabla_UV-s S_tU,\ U(s)+b_t(U,V)).
$$
The computed Gauss and Codazzi identities are exactly flatness of this connection, as follows by expanding its tangent and normal commutators. The solder form $\omega(U)=(U,0)$ is covariantly closed: its tangent exterior derivative is the torsion of $\nabla$ and its normal exterior derivative is the antisymmetric part of $b_t$. On the simply connected sphere a flat connection has trivial parallel-transport holonomy. A global oriented parallel identification with $\mathbb R^3$ turns $\omega$ into a closed vector-valued one-form. Its periods vanish, so integration after fixing a position gives a global immersion $F_t$ with first form $g$ and second form $b_t$. Its differential is injective by positivity of $g$. The normalized construction varies continuously in $t$ by continuous dependence for parallel transport and integration in local charts. On a nonsimply connected material, the rotational holonomy of this ambient connection and the translational periods of the developed solder form must both be trivial to give such a single-valued frame and position. These are different holonomy conditions from preservation of a positive inner product by the original tangent connection.

When the recovered $g$ differs from the input design metric, the initial immersion for this new family also comes from the reconstruction. Its diameter and its registered motion must be measured with that actual initial position. The common-connection elimination does not establish embedding, reach, macro displacement, or a change of the unmarked image.

## A differential metricity test through regular and analytic curvature zeros

Fix a known background metric $g_0$ with its orientation. The connection $\nabla$ in this test is the proposed common torsion-free connection. In a positively oriented $g_0$-orthonormal frame $e_1,e_2$ put $h=\det_{g_0} b_0$ and define the contravariant tensor $Q$ by the matrix $-R^\nabla(e_1,e_2)\epsilon$. These definitions agree under frame rotation, since the change has determinant one and commutes with $\epsilon$. Thus $h$ is a scalar and $Q$ is globally defined even before it is known to be symmetric. The absolute Gauss equation is $Q=h g^{-1}$. Any positive parallel solution necessarily satisfies
$$
Q=Q^T,\qquad h\nabla Q-dh\otimes Q=0.
$$
Here $\nabla Q$ means the covariant derivative with the candidate connection acting on both contravariant indices. In background orthonormal coordinates it equals $\nabla^0_i Q+C_i Q+Q C_i^T$. This test has no division by the curvature density.

Suppose those two identities hold and $Q/h$ is positive definite at one point where $h\ne0$. On the open set $h\ne0$, $G=Q/h$ is parallel. Each of the following hypotheses is sufficient to get a single smooth positive definite parallel $G$ on the whole connected surface.

1. All zeros of $h$ are regular, and the data are smooth. At a zero the differential identity gives $dh\otimes Q=0$, so $Q=0$. In local coordinates $(y,h)$ each component of $Q$ is $h$ times a smooth function: use the integral of its derivative in the $h$ direction along the coordinate segment. These local tensor quotients coincide with $Q/h$ off the zero locus and hence glue uniquely. By continuity $\nabla G=0$ everywhere. Parallel transport from the given positive point preserves positivity. If there are no zeros the direct quotient already gives the result.
2. The background, $h$ and $\nabla$ are real analytic and $h$ is not identically zero. Then $Q$ is analytic. On a small open neighborhood with $h\ne0$ the positive parallel metric inverse $G=Q/h$ is analytic. To extend this section in a convex analytic coordinate patch meeting its known open domain, choose a point $q$ in the intersection. Transport $G(q)$ along coordinate line segments from $q$. Linear ODE dependence gives an analytic section on the patch. It agrees with the old $G$ on a neighborhood of $q$, since that field was already parallel. The analytic identities $Q=hG$ and $\nabla G=0$ therefore hold throughout the patch. On every overlap uniqueness follows from the density of $h\ne0$, where $G=Q/h$. Propagation through coordinate patches along paths gives a single positive parallel section on the connected surface. No multiplicity calculation at the parabolic locus enters this argument.

Under either hypothesis, $g=G^{-1}$ is the common positive metric, equation (1) holds globally, and all intrinsic connection holonomies preserve $g$. This establishes sufficiency for the metric part of the reconstruction once the full common Codazzi equations have been solved. A fitted numerical connection obtained by rank-dependent truncation need not have this regularity. For a general smooth connection with higher-order zeros, the preceding parallel-transport test remains available. A small measured division-free residual near $h=0$ is not itself a quantitative bound on metric error; the exact criterion and the finite diagnostic have different hypotheses.

## Global recovery by one coercive linear elliptic equation

A second construction for a specified smooth torsion-free connection works through arbitrary zero sets of a smooth $h$ on a connected compact surface. Assume $h$ is not identically zero. Use background $g_0$ norms and volume, and let $\mathcal D$ denote differentiation by the candidate connection on contravariant symmetric two-tensors. Define
$$
\mathscr E(G)=\|\mathcal DG\|_{L^2}^2+\|hG-Q\|_{L^2}^2 .
$$
The antisymmetric part of $Q$ adds a fixed nonnegative constant for symmetric $G$. Minimization over symmetric $H^1$ sections gives the linear equation
$$
(\mathcal D^*\mathcal D+h^2)G=h\,\operatorname{sym}Q .
$$
The underlying real principal symbol is $|\xi|_{g_0}^2$ times the identity on symmetric tensors, including where $h=0$.

Here is the coercivity argument. The difference between $\mathcal D$ and background covariant differentiation is a bounded zero-order operator. If $\|\mathcal DG\|_2^2+\|hG\|_2^2$ failed to bound the squared $H^1$ norm from below, there would be a sequence of unit $H^1$ norm with both terms tending to zero. Compactness gives a subsequence converging strongly in $L^2$ and weakly in $H^1$. Its limit is weakly parallel and $hG=0$. A weakly parallel section is smooth by elliptic regularity for $\mathcal D^*\mathcal D$ and is determined by one value on a connected surface. On a nonempty open set $h\ne0$, the limit vanishes. Hence the strong $L^2$ limit is zero. The bounded zero-order difference now forces the background derivative norms to tend to zero as well, contradicting unit $H^1$ norm. Existence and uniqueness of the minimizer follow from the coercive bilinear form, and smooth data give a smooth solution.

The selected connection has a common positive metric satisfying its Gauss equation exactly when this minimizer has zero energy and is positive definite at one point. At zero energy it is parallel, hence positive definite everywhere, and $hG=Q$ yields the global Gauss equation without any division by $h$. Conversely a metric inverse gives zero energy and is the unique minimizer. Exact recovery by this equation needs neither regular curvature zeros nor spatial analyticity. It uses only the curvature of the fitted connection in its right hand side. Restricting the minimization to a nested dense sequence of smooth Galerkin spaces gives convergence in $H^1$ by coercivity and best approximation. A truncated least-squares residual gives an upper bound for the unrestricted minimum, with discretization and quadrature checked separately. The $L^2$ norm of the antisymmetric part of $Q$ is an independent lower bound for the square root of the minimum. Pointwise projection of $\operatorname{sym}Q$ onto the cone $h$ times the positive semidefinite tensors gives a further algebraic lower bound when positivity is imposed. None of these tests discards the separate time-span condition for Codazzi or the need to select a smooth connection on a rank-deficient locus.