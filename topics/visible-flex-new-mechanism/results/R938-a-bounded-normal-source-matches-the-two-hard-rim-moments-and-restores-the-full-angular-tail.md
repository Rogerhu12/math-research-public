# A bounded normal source fits the registered moments and returns one position with both complete hard rims

**Proved for a fixed rotational annulus and a specified direction field.** In the small-core run on clock 59903ff8 the best of two proper poses by harmonic energy was the one with the lower cost, $29.618$, while the subsequent spatial search selected the other pose. The global trace budget was $124.115$. The three accepted steps left relative Gram errors $.69515/.69510$; near $r=.92$ a positive target Gaussian curvature met a negative actual Gaussian curvature. A source with its own free scalar at every material point gives a different complete position on that same clock. The following construction fits both end moments at the selected angular frequencies while keeping the signed force in a prescribed window. Its remaining angular correction has an explicit uniform bound.

## Scalar amplitudes with both end values

Use the conformal cylinder $0\le y\le T,\ u\in\mathbb R/(2\pi\mathbb Z)$, $g=P(y)^2(dy^2+du^2)$, $0<p_-\le P\le p_+$, and $dA=P^2\,dy\,du$. The true registered end positions, transverse tangents and second radial derivatives specify the boundary position, the two mode moments $b_{L,k},b_{R,k}$ of $\Delta_gX$, and its two end values $f_i=P_i^{-2}(X_{yy,i}+X_{uu,i})$. Use the signed moments and harmonic end functions $\phi_{L,k},\phi_{R,k}$ of the [complete two-rim formula](R938-one-proper-rotation-and-one-material-phase-select-the-two-rim-harmonic-bending-seed-on-the-complete-annulus.md).

Fix a continuous unit field $n$ agreeing with the actual hard normals at the two ends. Take continuous real functions $m,w,d$ with $w\ge0$, $w=0$ and $mn=f_i$ at the ends. The allowable scalar window is $[m-w,m+w]$. For a proposed negative definite branch at $K>0$ and shape limit $B$, it may be chosen inside $[-B-K/B,-2\sqrt K]$. A varying window may also be restricted on a specified collar. Smooth choices in the angular variable will be used below. The datum $d$ biases the new scalar toward a current source.

Let the finitely many real Cartesian harmonic tests $\Psi_j$ represent the real/imaginary and Cartesian components of both end moments through $0\le k\le N$, with a consistent normalization for their required real vector $b$. Put $V_j=\Psi_j\cdot n$, $c=b-\int mV\,dA$. Let $S\subset\mathbb R^d$ be the orthogonal complement of all $z$ for which $z\cdot V=0$ almost everywhere on $\{w>0\}$; here $d$ in the dimension denotes the number of real tests. Define
$
 h(z)=\int w\,|z\cdot V|\,dA .
$
The attainable closed set of centered moments is exactly $\{c\in S:z\cdot c\le h(z)\ \forall z\in S\}$. Indeed it is the image of the weak-star compact unit ball of measurable real scalar functions under $a\mapsto\int w a V\,dA$; its support value is attained by ${\rm sgn}(z\cdot V)$. If $S=\{0\}$, the zero moment is the only one.

For a point in its relative interior there is $\delta>0$ with $h(z)-z\cdot c\ge\delta|z|$ on $S$. Minimize on $S$
$
 \mathcal L(z)=\int w\log\cosh(d+z\cdot V)\,dA-z\cdot c .
$
The inequality $\log\cosh x\ge|x|-\log2$ gives coercivity. The Hessian is $\int w\,{\rm sech}^2(d+z\cdot V) VV^\mathsf T dA$, positive definite on $S$. At its unique minimizer the single full angular function
$
 f=n\,[m+w\tanh(d+z\cdot V)]                                               \tag{1}
$
has exactly the required low moments, the specified end values, and the pointwise scalar-force bounds. Conversely, any scalar with $|a|<1$ almost everywhere where $w>0$ places its centered moments in this relative interior, since every nonzero $z\in S$ has a positive strict support gap and the unit sphere of $S$ is compact. At a boundary optimum only measurable attainment follows from the closed-set statement. Failure for a specific frozen $n$ or a narrowed window does not exclude other normals of an actual carrier.

## A uniform price for every remaining angular mode

Compute all harmonics of (1) using the normalized complex Fourier convention. For $k>N$, write $\delta b_k\in\mathbb C^{2\times3}$ for the required moments less the two actual moments of its coefficient $f_k$. With $\rho=(y/T)(1-y/T)$, $\phi=(\phi_{L,k},\phi_{R,k})^\mathsf T$, and $Q_k^\rho=\int_0^T P^2\rho\phi\phi^\mathsf Tdy$, add to this force coefficient
$
 d_k(y)=\rho(y)\phi(y)^\mathsf T(Q_k^\rho)^{-1}\delta b_k .                \tag{2}
$
It vanishes at both rims and supplies exactly the missing vector pair, with $d_{-k}=\overline {d_k}$. For $kT\ge4$ and $4(p_+/p_-)^2(kT)^2 e^{-kT}\le1$,
$
 \sup_y |d_k(y)|\le {11k\over p_-^2}\|\delta b_k\|_{\rm F}.                \tag{3}
$
For the diagonal of $Q_k^\rho$ integrate over $0\le y\le1/k$ at the corresponding end. Here $1-y/T\ge3/4$, and $\phi_{L,k}\ge e^{-ky}(1-e^{-6})$. Since $\int_0^1 t e^{-2t}dt=(1-3e^{-2})/4$, that diagonal exceeds $p_-^2/(10Tk^2)$. The off-diagonal is at most $1.01p_+^2T e^{-kT}/6$, by the two exponential bounds on $\phi$ and $\int\rho\,dy=T/6$. It is less than half the stated diagonal lower bound. Thus $\|(Q_k^\rho)^{-1}\|\le20Tk^2/p_-^2$, and $\rho|\phi|_2\le\sqrt2/[(1-e^{-8})e\,kT]$. This gives (3). A finite number of lower modes that fail its hypotheses use their own positive $2\times2$ matrix. For a cutoff beyond them the full real correction has pointwise magnitude at most $22p_-^{-2}\sum_{k>N} k\|\delta b_k\|_{\rm F}$.

Solve each Dirichlet equation $X_k''-k^2X_k=P^2(f_k+d_k)$ with the original registered boundary positions, taking $d_k=0$ on the fitted modes. Both transverse derivatives follow by Green's identity and both second radial traces by the equation. The full angular and mixed derivatives at each rim are therefore those of the original data. For angularly smooth end data and input functions with uniformly bounded angular derivatives of each needed order, the moment residuals have rapid decay. More generally, if the uncorrected Dirichlet solution is $C^2$, the displayed weighted summability already gives a $C^2$ correction: the zero-end Green solution of a forcing $g_k$ has $\|X_k\|_\infty\le\|g_k\|_\infty/k^2$ and $\|X_k'\|_\infty\le C\|g_k\|_\infty/k$ for $kT\ge4$, by integrating its kernel and first derivative. The equation bounds $X_k''$, hence all second-derivative series of the correction converge absolutely. In this application $g_k=P^2d_k$.

Equation (3) measures how much the force of this actual clamped position may leave the chosen normal line or its scalar interval. It applies to the computed full source of a given fit; increasing $N$ while changing the fit requires a fresh tail bound. When the direction field has been chosen from a previous world, the produced position has its own tangent plane. Its three Gram entries, true principal curvatures, embedding and all ordered normal balls must still be checked there. Exact tangent orthogonality and trace one are sufficient for the fixed metric on a complete sphere by the [whole-position identity](R940C-a-scalar-normal-force-for-the-full-physical-position-on-the-fixed-material-sphere.md).
