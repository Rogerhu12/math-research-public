# One metric for any finite number of positive disks with almost all Cauchy data prescribed

**Proved.** On a suitably small cap, the cost of matching the boundary data of $N$ given collars can be reduced from functions to at most
$$
                         (N-1)(N-2)/2
$$
scalars in a neighborhood of explicit models. The cost is zero for two. The exterior collars must already be actual immersions with the indicated common metric jets and projected winding. This is a local statement with hypotheses on rescaled data. The common metric is adjusted inside the disk, with **all its available boundary jets fixed**. It is the same for all $N$ patches. There is no uniform estimate in $N$.

## Models and data

Let $D$ be the unit disk with the two coordinate reflections. Use invariant tensors and separately even scalar functions. Take $\kappa>0$ and pairwise distinct $a_i>0$, $1\le i\le N$. Put
$$
 B_i=\operatorname{diag}(a_i,\kappa/a_i),\quad Q_i=-x^t B_i x/2,\quad
 h_*=dQ_1\otimes dQ_1,\quad C_i=\operatorname{cof}B_i,\quad
 L_i=C_i:D^2 .
$$
One can use any fixed smooth symmetric $h_*$ with
$$
 \mathcal R h_*=\kappa,\qquad
 \mathcal Rh=\partial_{12}h_{12}-(\partial_{11}h_{22}+\partial_{22}h_{11})/2 ,
$$
since $\mathcal R(dw\otimes dw)=\det D^2w$. In particular any fixed convex combination of the model graph increments works.

Fix integer $s\ge3$. Give $h$ close to $h_*$ in $H^{s+2}(D)$ and for each $i$ give the height and outward Euclidean normal derivative on $\partial D$ close to the corresponding pair for $Q_i$ in $H^{s+3/2}\times H^{s+1/2}$. Put $\tau=\delta^2$ small and positive. In units in which material radius is one, seek immersions
$$
 (Y_i,\delta w_i),\qquad g=I+\tau(h+H),\qquad H\in H^{s+2}_0(D).
$$
Returning to physical radius $\delta$ multiplies all positions by $\delta$ and permits arbitrary constant translations. In particular physical principal curvatures tend to the signed eigenvalues of $-B_i$ as all data and $\tau$ tend to their models. Thus any strict focal margin of this list persists. These model choices are motivated by the [actual polar jets](./R940-exact-isometries-at-both-poles-for-the-actual-metrics-of-the-118-interval-path-and-five-cubic-spheres.md). The higher Sobolev hypothesis here is separate. We do not assume the piecewise cubics already satisfy it.

For arbitrary such data we can prescribe all heights and allow an addition to the vector of normal derivatives in the following explicit space $E$. It consists of
$$
                 (p_i\,\nu^t C_i\nu)_i\big|_{\partial D},
 \qquad L_i p_i=0,\qquad D^2\sum_i p_i=0,
$$
where the $p_i$ are even polynomials. The dimension of $E$ is $N+(N-1)(N-2)/2$. The construction below specifies a locally smooth choice of the correction and of the solutions. If the prescribed data come from compatible exterior collars as detailed below, it suffices to check just the $(N-1)(N-2)/2$ nonconstant coordinates of this correction for zero.

## A split linear inverse with no loss of Sobolev order

With the sign convenient here the equations are
$$
 \Phi_i=\frac{K(g)}{\tau}(1-\tau |dw_i|_g^2)
                        -\det_g\nabla^2_g w_i=0.
$$
Division is removable at zero by the coordinate curvature formula, with value $\mathcal R(h+H)$ for the divided curvature. Sobolev multiplication gives a smooth map to $H^s(D)^N$. At $(0,h_*,0,Q)$ its derivative in $(H,w)$ is
$$
                  M(H,u)_i=\mathcal RH+L_i u_i .
$$
First clamp all $u_i$ to zero value and zero normal derivative. The range is exactly the orthogonal complement, by ordinary integral pairing, of the polynomial tuples defining $E$. The inverse on this range can be chosen bounded and linear.

Necessity follows by integration by parts. Write $\lambda_i=\sqrt\kappa/a_i$ and $z_i=x_1+\mathrm i\lambda_i x_2$. By the elementary two-dimensional harmonic polynomial basis after a diagonal scaling, each homogeneous term of $p_i$ has the form $c_{ik}\Re z_i^{2k}$. The $N$ constants are arbitrary. In degree $2k>0$ the sum must vanish, which has rank $\min(N,k+1)$ on the $N$ coefficients by the Vandermonde matrix in $\lambda_i^2$. Thus only $1\le k\le N-2$ can contribute in addition to constants, giving the count above. The map to boundary data is injective by positivity of $\nu^t C_i\nu$ and Dirichlet uniqueness.

Here are details proving sufficiency in the stated spaces.

1. For each right side $f_i$ eliminate its normal traces of orders $0,\ldots,s-1$ by subtracting $L_i u_i$ with clamped $u_i$. In normal coordinates the coefficient of the next required jet of order $j+2$ is $\nu^t C_i\nu>0$ and all other terms at order $j$ involve only previously chosen normal jets and their tangential derivatives. The resulting traces have orders $H^{s-j-1/2}$. The usual bounded right inverse of the full Sobolev trace on the smooth disk realizes these jets in $H^{s+2}$. Average under the two mirrors. The remainder belongs to $H^s_0$ and still satisfies the necessary conditions.
2. Put $m=2N+1$. Remove all polynomial moments of degrees less than $m$ from this remainder by subtracting $M$ of smooth compactly supported fields. Indeed the annihilator of the resulting finite dimensional moment map on test fields is exactly the polynomial tuples above, by distributional integration by parts in each unknown. It suffices to test even tuples since the moment data have the mirror symmetry. Averaging test fields acts on the tensor slots by tensor pullback. Choose once and for all a linear inverse on this finite image.
3. Each new remainder $r$ is a sum $\sum_{|\alpha|=m}\partial^\alpha b_\alpha$ with $b_\alpha\in H^{s+m}_0$ depending boundedly and linearly on $r$. To see this, use the supported Bogovskiĭ divergence inverse on the disk with a smooth unit mass weight $\theta$ supported in a smaller disk. The support and order bounds are those of M. Costabel and A. McIntosh, [On Bogovskiĭ and regularized Poincaré integral operators for de Rham complexes on Lipschitz domains](https://arxiv.org/abs/0808.2614), Math. Z. 265 (2010), Corollary 3.4 and Proposition 4.1, using zero extension on the smooth disk. The moment assertion needed to iterate follows directly by testing the inverse on a vector polynomial $P$. Its pairing is
$$
 -\int_D r(y)\int_D\theta(a)\int_0^1
       (y-a)\cdot P(a+t(y-a))\,dt\,da\,dy .
$$
For $P=\nabla q$ this gives the divergence identity at mean zero. For general $P$ the inner integral is polynomial in $y$ of degree at most $\deg P+1$. Each use therefore loses at most one vanishing moment order. Apply the inverse to each scalar component in turn, $m$ times.
4. In real homogeneous symbols, with $\partial$ represented by $\xi$, each $\xi^\alpha e_i$ of degree $m$ is $M(\xi)$ applied to a polynomial vector of degree $m-2$. Indeed choose
$$
 P=A\prod_{j\ne i}L_j(\xi),\qquad P\equiv \xi^\alpha\pmod {L_i}.
$$
The multiplier on $A$ is coprime to the irreducible positive definite quadratic $L_i$, so is injective modulo $L_i$. The degree-three and degree-$m$ homogeneous quotients both have dimension two. This proves existence. Represent $P$ by $\mathcal R(\xi)$ on three polynomial tensor slots since those symbols span all quadratics. Take the other slots to be $(\mathbf 1_{j=i}\xi^\alpha-P)/L_j$. Applying these constant coefficient operators to $b_\alpha$ yields fields in $H^{s+2}_0$. Sum over all terms and average over the mirrors. The order gain is precisely two.

This proves the claimed inverse. To remove the remaining polynomial pairings, allow zero boundary value and a normal derivative in $E$ and use a bounded trace extension. Green's identity gives precisely the Gram matrix of the defining vectors of $E$ in boundary $L^2$. It is positive definite. Now lift the prescribed data, and restrict the homogeneous variables including the finite correction to the closed image of the constructed right inverse. The derivative there is an isomorphism. The implicit function theorem gives the asserted exact solutions.

## Development, the missing constants and matching

The positive metrics $\gamma_i=g-\tau dw_i\otimes dw_i$ are flat by the [graph identity](./R940-actual-isometric-polar-disks-with-a-prescribed-boundary-curve-of-the-Gauss-image.md). Simply connected planar development gives $Y_i$ whose differentials can be chosen close to $I$, so each projected disk is embedded by the segment test. All choices can be made smoothly near the base data by integrating the connection of the positive square root coframe followed by the rotated coframe. Mirror symmetry follows on setting the phase and origin at the center. The scaled second fundamental form in physical units tends to $-B_i$ since the normalized graph height is $\delta w_i$.

Suppose now the data come from immersions on an exterior collar in the same coordinates with common first form agreeing to order two at the circle with $I+\tau h$. Use their actual scaled heights and normal derivatives. Suppose each horizontal projection is locally regular and its positively oriented boundary has plane turning number one in the orientation of the projected chart. Assume the covariant Hessian of each exterior height on tangents to the circle is negative in these coordinates. Then if the nonconstant correction coordinates vanish, the entire correction vanishes.

Indeed for each $i$ consider, for any extension of the given height pair,
$$
 J_i=\int_D \frac{K(\gamma_i)}{\tau}\,dA_{\gamma_i}
     =\int_D \frac{\Phi_i}{(1-\tau |dw_i|_g^2)^{3/2}}\,dA_g .
$$
For $\tau>0$ this depends only on the metric one-jet and height one-jet along the circle. By Gauss–Bonnet the first expression is determined by boundary geodesic curvature. In the connection difference
$$
 \Gamma(\gamma)^k_{ab}-\Gamma(g)^k_{ab}
       =-\tau (\nabla^\gamma w)^k(\nabla^2_g w)_{ab}
$$
only the tangential-tangential entry is used in boundary acceleration, and it is determined by the data. The turning assumption and planar exterior projection therefore give $J_i=0$ for the original boundary data. For the corrected ones the solution has $J_i=0$ by flatness. These identities hold with the **same** adjusted metric. Vary only the normal derivative by $b\,\nu^t C_i\nu$, keeping all other data fixed, using any fixed bounded lift. The second formula is smooth through $\tau=0$. At the model its derivative in $b$ is $\int_{\partial D}(\nu^t C_i\nu)^2\,ds>0$ by integration of $L_i$. It stays positive nearby. Thus the two zeros agree. This removes every constant coordinate.

With both height traces matched, the mixed and tangential Hessians agree, and the Darboux determinant fixes the remaining Hessian by the nonzero tangential coefficient. So the two $\gamma_i$ first jets also agree across the circle. The horizontal development and its derivative match after one plane rigid placement per pose. In fact the coframe of a planar local isometry is parallel, so agreement at one point propagates around the circle. Second derivatives then agree by the connection formula. This gives a spatial $C^2$ join. There is no assertion here of global separation from distant parts of an arbitrary exterior.

For $N=5$ the six remaining coordinates come in degrees two, four and six with dimensions three, two and one. For $N=17$ there are 120 remaining coordinates. Obtaining the indicated collar data for the global problem, or controlling a time continuum, requires further work.