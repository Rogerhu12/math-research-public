# A pressure magnification has at most one line of each characteristic direction

**Proved.** Use the surface, pressure equation and local domination of the [localized deficit estimate](./R940-a-local-quadratic-bound-for-the-saddle-deficit-around-mutually-dominating-pressures.md). In particular the reach lower bound is one, and both signs dominate a fixed positive fraction of $\mu=\mu_++\mu_-$ on a relatively open patch. Take a $\mu$-typical point $x$ there. Consider **any** sequence of magnifications satisfying (5) there with $p=2$, and any limit $\nu$ of the magnified position pressures with the indicated normalization. Such sequences exist at almost every point in question.

Write the two pressure proportions at $x$ as $\alpha,\beta>0$, $\alpha+\beta=1$. The two unoriented pressure directions at $x$ are perpendicular by the [rolling-center orthogonality estimate](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md). Use them as axes. Then $\nu$ is the sum of at most two constant multiples of length on full lines, **at most one line of each direction**
$$
                   (\sqrt\alpha,\sqrt\beta),\quad
                   (\sqrt\alpha,-\sqrt\beta).
$$
At least one coefficient is positive. We do not assert uniqueness of a line over different sequences or rectifiability of the original pressure.

## The wave equation

Use $\nu_j,\sigma_j,\nu,\sigma$ of the localized estimate, passing to a further subsequence to obtain $\sigma$ if necessary. All measures are on the tangent plane in the limit and $\nu(B_R(0))\le C(1+R)^2$. In addition to the differentiation there, take $x$ to be a differentiation point for the bounded conditional second-moment matrices of each signed direction measure relative to $\mu$. They equal $\alpha e_1\otimes e_1$ and $\beta e_2\otimes e_2$ at $x$, since the signs have common position measure type and their conditional product is supported on perpendicular pairs. The moments can be taken in ambient coordinates.

Test the scalar equation (2) there with $r_j^2 f((y-x)/r_j)$ for smooth compactly supported ambient $f$, and divide by $m_j$. The normal derivative term and the value measure vanish in the limit. By the growth and differentiation conditions,
$$
                         \alpha\partial_{11}\nu-\beta\partial_{22}\nu=0.
                                                                         \tag{1}
$$
In coordinates along the two indicated line directions this is the mixed derivative equation. Thus $\nu$ is the sum of two nonnegative parallel families, each equal to length along the lines times a measure in the transverse coordinate.

Here are details on this last assertion. After the linear coordinate change, tests of product form with both factors of integral zero are mixed derivatives of compactly supported products and are killed. Subtract from each factor its integral times a fixed smooth probability density. Expanding gives the measure as $ds\,d\rho(t)+dt\,d\tau(s)$ with locally finite signed measures, using projections weighted by the fixed densities. Products determine the measure. The singular parts are nonnegative by restricting to null cylinders, and the two absolutely continuous densities have sum nonnegative at almost every pair. Their essential infima are finite below and have nonnegative sum. Transferring a constant Lebesgue density from one to the other makes both nonnegative. Converting to arclength and perpendicular transverse coordinates preserves the stated form. In particular each transverse measure satisfies
$$
                    \rho([-R,R])\le C(1+R),                             \tag{2}
$$
by testing the physical disk of radius $2R$ for $R\ge1$.

## Two nonnegative measures with prescribed second derivatives

We construct, in some orthonormal coordinates on the tangent plane, nonnegative Radon measures $d_1,d_2$ with
$$
        d_i\le C\sigma,\qquad
                  \partial_{22}d_1+\partial_{11}d_2=2\,dz.              \tag{3}
$$
Their axes need not be identified for this argument. In particular, for **each** line direction a nonnegative weighted sum of $d_1,d_2$ has a prescribed nonzero transverse second derivative after taking long averages.

Write the surface as a tangent graph $f$ at $x$ with $f(0)=0$ and use
$$
   u_j(z)=f(r_j z)/r_j^2,\quad v_j=\nabla u_j,\quad
   A_j=D^2 u_j,\quad G_j=I+r_j^2 v_j\otimes v_j,\quad
   B_j=\frac{G_j^{-1/2}A_j G_j^{-1/2}}{\sqrt{1+r_j^2|v_j|^2}} .
$$
On fixed disks these matrices and gradients are uniformly bounded, $A_j-B_j=O(r_j^2)$ and $|B_j|_{\rm op}\le1$. In these coordinates
$$
                r_j^{-2}(1+\det B_j)\,dz\rightharpoonup\sigma
$$
locally, since the area factor tends uniformly to one and orthogonal projection of the rescaled graphs tends to the identity. In particular, locally
$$
      \int (2-|B_j|^2)=O(r_j^2),\qquad
      \|\Delta u_j\|_{L^1}=O(r_j^2),\quad
      \|\Delta u_j\|_{L^2}=O(r_j),                                       \tag{4}
$$
where the matrix norm without subscript is Frobenius. Use $2-|B_j|^2\le 2(1+\det B_j)$ and $|\operatorname{tr} B_j|\le1+\det B_j$.

On any fixed disk $A_j$ is within $O(r_j)$ in $L^2$ of a constant trace-free symmetric involution. This is the harmonic approximation in the [fourth-order deficit proof](./R940-opposite-focal-pressures-have-no-common-area-part-on-a-C11-limit-surface.md) with big-O bounds. Namely, on a larger disk subtract a Poisson solution with Hessian $L^2$ norm $O(r_j)$ using (4). For the harmonic remainder $h$, the holomorphic $h_{11}-i h_{12}$ has squared modulus within $O(r_j)$ of one in $L^1$, so on interior disks the logarithm of its modulus is harmonic and $O(r_j)$ together with its gradient. The holomorphic function is therefore uniformly within $O(r_j)$ of a unit constant there. Use the normalized trace-free part of the average of $A_j$ on the unit disk as the involution, normalizing to Frobenius norm $\sqrt2$. It differs by $O(r_j)$ from the choice on any larger fixed disk, by their common approximation on the unit disk. Rotate coordinates to make this choice $J=\operatorname{diag}(1,-1)$, passing to convergent rotations and rotating the limiting measures accordingly.

The nonnegative quantities
$$
             (1-B_{j,11})/r_j^2,\qquad (1+B_{j,22})/r_j^2
$$
are locally bounded in $L^1$ since their sum is
$$
                  \frac{2-|B_j|^2+|B_j-J|^2}{2r_j^2}.
$$
Take their weak measure limits as $d_1,d_2$. Then $(A_{j,12}/r_j)$ tends weakly to zero in local $L^2$. In fact each weak limit is constant since its derivatives are the distributional limits of $\partial_2(A_{j,11}-1)/r_j$ and $\partial_1(A_{j,22}+1)/r_j$, both zero by the preceding integral bounds. The average on the unit disk vanishes by our frame choice. The same reasoning gives $(A_j-J)/r_j\rightharpoonup0$ in local $L^2$ including the diagonals.

To control any concentration of the square of this last matrix, on each fixed disk $D$ take the logarithmic Poisson potential of $1_D\Delta u_j$ as the part subtracted. Its Hessian divided by $r_j$ tends weakly to zero in $L^2$, because the source divided by $r_j$ is bounded in $L^2$ and tends to zero in $L^1$ by (4), and the Hessian operator is bounded on $L^2$. The harmonic Hessian after subtracting $J$ and dividing by $r_j$ therefore tends uniformly to zero on compact subsets of $D$. On the half disk the integral of $|A_j-J|^2/r_j^2$ has upper limit at most
$$
       C\limsup_j\int_D |\Delta u_j|^2/r_j^2
                                   \le C'\sigma(\overline D)
$$
by $|\operatorname{tr} B_j|^2\le2(1+\det B_j)$ and the $O(r_j^2)$ graph error. This proves $d_i(\tfrac12 D)\le C''\sigma(\overline D)$ with an absolute constant. It implies $d_i\le C\sigma$, for example by covering a compact set with a square mesh and using the uniform bounded overlap of the enlarged disks before taking mesh size to zero.

Finally $v_j\to Jz$ locally uniformly by the uniform Lipschitz bounds, vanishing at zero and the convergence of the derivatives. Expanding $A_j=\sqrt{1+r_j^2|v_j|^2}\, G_j^{1/2}B_jG_j^{1/2}$ gives
$$
 \frac{A_{j,11}-1}{r_j^2}\ \longrightarrow\
                 (3z_1^2+z_2^2)/2-d_1,\qquad
 \frac{A_{j,22}+1}{r_j^2}\ \longrightarrow\
                 -(z_1^2+3z_2^2)/2+d_2
$$
in distributions, with functions denoting their Lebesgue densities. Equality of the mixed fourth derivatives gives the second assertion of (3).

## Long averages detect a single line

Choose a nonzero parallel family from (1), with unit direction $e$ and perpendicular $n$. Write $s=e\cdot z,t=n\cdot z$. This part of $\nu$ is $ds\,d\rho(t)$ with $\rho\ne0$. The other family is transverse, possibly zero. Denote $\rho([t_0-b,t_0+b])$ by $\rho_b$ for $t_0\in\operatorname{supp}\rho$.

We claim that for $0<b\le1$ and $R\ge1$,
$$
 \frac{1}{R}\,\sigma\{|s|\le R,\ |t-t_0|\le b\}
         \le \frac{C b^3}{\rho_b}
              \sum_{k\ge0} c_k\big[L_k\rho_{L_k b}
                                   +C_{t_0} L_k^2 b(1+L_k b)\big],
             \qquad L_k=16\cdot32^k .                                 \tag{5}
$$
Constants can depend on the two directions, the measures and the magnification. Cover the rectangle by disks of radius $2b$ centered on $(s_i,t_0)$ at spacing $b$, with $|s_i|\le R+2b$. Each disk has $\nu$ mass at least $c b\rho_b$. Use (6) of the localized estimate at these centers. For the parallel contribution, summing masses in disks of radius $L_k b$ gives at most $C R L_k \rho_{L_k b}$. For the transverse contribution any one transverse line meets at most $C L_k$ such disks and contributes length at most $C L_k^2 b$ in total, by the fixed angle. Its transverse parameter must be bounded by $R+|t_0|+C L_k b+C$. Thus (2) bounds the sum of its family's contributions by $C_{t_0} R L_k^2 b(1+L_k b)$. This gives (5).

In particular the right side is finite for fixed $b,t_0$, by the faster than geometric decay of $c_k$. The same proof with any fixed larger $b$ gives an $O(R)$ bound on each fixed strip of transverse coordinates in a compact interval. For $\rho$-almost every $t_0$ there are $b_j\downarrow0$ for which
$$
           \rho_{b_j}\ge c(t_0)b_j,\qquad
           \rho_{L b_j}\le C(t_0)L^2\rho_{b_j}\qquad(L\ge1).            \tag{6}
$$
Indeed differentiation of length relative to $\rho$ gives the first inequality for all sufficiently small $b$. Take approximate records of $\rho_b/b^2$ from larger to smaller radii on a fixed bounded interval of radii. For larger radii use (2). Thus (5) is $O_{t_0}(b_j^3)$ on this sequence uniformly for $R\ge1$.

Let $\phi$ be a smooth nonnegative function of integral one supported in $(-1,1)$. Average the measures $d_i$ in $s$ with weight $\phi(s/R)/R$ and extract a common subsequential weak limit on compact transverse intervals as $R\to\infty$. This is possible by (3) and the strip bounds. Denote the resulting measures by $D_i$. Testing the distributional identity of (3) against $\phi(s/R)\psi(t)/R$ gives
$$
                 \partial_{tt}(n_2^2 D_1+n_1^2 D_2)=2\,dt .
$$
All derivatives hitting the longitudinal factor disappear by the $O(R)$ bound. The nonnegative measure in parentheses therefore has polynomial density $t^2+c_1t+c_0$. At every $t_0$ as in (6), the mass of $(t_0-b_j,t_0+b_j)$ is $O_{t_0}(b_j^3)$ by (5) and (3). Its continuous density vanishes at $t_0$. A nonnegative monic quadratic on the whole real line has at most one zero. Thus $\rho$ is supported at a single point. Apply the argument to each nonzero family, proving the assertion.

The nonzero second derivative in (3) is essential here. The wave equation alone would allow arbitrary parallel measures, including transverse singular continuous measures. This result only describes magnifications with the stated growth, and does not yet produce an isolated pressure arc to which the conservation laws can be applied.
