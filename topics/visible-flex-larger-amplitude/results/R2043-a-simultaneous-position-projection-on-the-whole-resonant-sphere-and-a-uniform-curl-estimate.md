# A simultaneous position projection on the whole resonant sphere and a uniform curl estimate

**Status.** Two complete nonlinear fits use the actual initial metric and marked waist of [R2082](R2082-four-successive-orders-at-one-initial-metric-and-fixed-marked-coordinates.md). The seventeen-knot fit lowers the worst measured spectral defect of the assembled reference from 45.7740 to 27.4383 ppm on the same 69-time check. The theorem below gives an independent sufficient condition for recovering actual positions from a formal metric realization, with control of the first two position derivatives. Its continuous curl bounds have yet to be certified for these fitted motions.

## Physical input and the two projections

Recover the four original highest-order spatial sections and the seventeen-knot state of [R2039](R2039-weaving-four-higher-order-resonant-sections-into-continuous-closed-motions.md). At the four original positive quarter times set the secondary 172-field coefficients to zero, so the reference at these phases again uses the saved high-order sections. Keep the original analytic initial position and $g_0$ throughout. All independent reads evaluate the full Cartesian position on both the cap and shoulder.

Use the unit round material sphere with the R2035 colatitude and azimuth. Write $A$ for the $2\times3$ matrix of world derivatives in an orthonormal frame on this sphere. The target matrix is $G=g_0$ in this same frame. Put $S=G^{1/2}$ and $C=SA$. For $A$ of rank two, set
$$
 A_* = S(CC^T)^{-1/2} C .
$$
Then $A_*A_*^T=G$. Moreover $A_*$ minimizes $|B-A|_F$ among all $BB^T=G$. Indeed $B=SQ$ with $QQ^T=I$ and the only nonconstant part of the squared objective is $-2\operatorname{tr}(C Q^T)$, maximized in the corresponding inner product by the row polar factor of $C$. This is a pointwise step. A position function requires a global differential.

Project $A_*-A$ in the complete sampled space-time Dirichlet norm onto differentials of Cartesian corrections. Every temporal coefficient is a natural cubic spline with zero initial value. Each spatial mode is a cubic spline in $\cos^2\theta$ times $\sin^p\theta$ times the azimuthal sine or cosine of frequency $m$. Use odd cosines for $x$, odd sines for $y$, and even cosines with an additional factor $\cos\theta$ for $z$. Set $p=\min(m,3)$ for odd modes and $p=\min(m,4)$ for even modes. The exceptional large modes have at least third-order vanishing on the pole, enough for spatial $C^2$. Reflection across the waist extends all components with the required parity. Across the cap join use the one R2035 material coordinate. The azimuthal Fourier transform diagonalizes the angular integrations and leaves one small radial Gram system per mode. A single rank-one constraint fixes the $x$ coordinate at the marked waist angle for every time coefficient. The temporal normal equation is joint across all the fitted times. Search along a projected conjugate direction, accepting a decrease in the true nearest-frame energy. Each accepted state is already an actual position on the entire material sphere.

| Knots / maximum angular mode / updates | Fitted times | Independent times, first / second | Maximum actual spectral error, ppm | Corresponding seed, ppm |
| --- | ---: | --- | --- | --- |
| $9/19/20$ | 19 | 19 / 37 | 42.9395 / 45.2126 | 44.2680 / 45.1933 |
| $17/31/30$ | 35 | 35 / 69 | 22.3253 / 27.4383 | 40.1505 / 45.7740 |

Both first projection orthogonality discrepancies divided by projected energy were below $2.75\cdot10^{-16}$; the largest initial mark-equation residual was $1.33\cdot10^{-22}$. In the two fits the sampled nearest-frame energies went from $7.11559\cdot10^{-12}$ to $5.77405\cdot10^{-12}$ and from $7.43824\cdot10^{-12}$ to $2.66780\cdot10^{-12}$. The finer spatial test used 70 cap nodes, 111 shoulder nodes, the near-pole test and 220 angles. In the second fit the 69-time peak occurs at $15/68$. At times $1/4,1/2,3/4,1$ the respective measured maxima are $4.0718,2.6550,1.9414,6.5569$ ppm. On this grid the largest absolute principal curvature is $3.01190$ and the least weighted inward support at radius $.33055$ is $.13120$. Whole-domain geometry and the spatial and temporal metric refinements required by the problem remain outstanding.

## An absolute curl bound for recovery on this material sphere

Let $\sigma$ be the unit round metric. Suppose $\alpha:TS^2\longrightarrow\mathbb R^3$ is a global vector-valued one-form of class $C^1$, with $\alpha^T\alpha=g_0$. No global tangent trivialization is needed. Set $f=*d\alpha$ componentwise and suppose $f\in C^1$. With the nonnegative scalar Laplacian $\Delta=\delta d$ and the usual oriented Hodge star, take
$$
  T=-*d\Delta^{-1}f,\qquad dF=\alpha-T .
$$
Each component of $f$ has zero mean by Stokes, $dT=d\alpha$, and $H^1(S^2)=0$. Hence the formula defines a single Cartesian position up to translation. Put the Euclidean operator norm on a one-form and the supremum over two unit inputs on its covariant derivative. Then
$$
 \|T\|_\infty\le\|f\|_\infty,\qquad
 \|\nabla T\|_\infty\le\|\nabla f\|_\infty .
$$
In fact the zero-mean Green kernel, up to an additive constant, is $-(4\pi)^{-1}\log(1-p\cdot y)$. Its radial derivative satisfies the Green equation off the pole, with unit mass from the small-circle flux. For any fixed unit directional derivative at $p$, its absolute integral is
$$
  {1\over4\pi}\int_0^{2\pi}|\cos\phi|\,d\phi
        \int_0^\pi\cot(\theta/2)\sin\theta\,d\theta=1 .
$$
Dualize against each Euclidean unit vector to get the first claim without summing over three components. For a unit tangent $v$ at $p$, the rotational Killing vector $K(y)=(p\times v)\times y$ satisfies $K(p)=v$, $\nabla K(p)=0$, $\sup|K|\le1$. The operator taking $f$ to $T$ commutes with these rotations. Thus at $p$, $\nabla_vT=\mathcal L_K T=-*d\Delta^{-1}(Kf)$. The first estimate proves the second. The same formulas apply phase by phase under uniform spatial continuity of the data and their indicated derivatives. They give $F\in C^2$.

In particular, if $g_0\ge m\sigma$ and $\epsilon=\|f\|_\infty/\sqrt m<1$, then $F$ is an immersion and
$$
 \|(dF)^TdF-g_0\|_{g_0,\infty}\le2\epsilon+\epsilon^2 .
$$
This follows by expanding the Gram product about $\alpha$ in a $g_0$-orthonormal frame. The second-derivative error from $\nabla\alpha$ is bounded by $\|\nabla f\|_\infty$. Curl alone does not certify a complete normal tube.

For the three physical mirror symmetries the Hodge recovery commutes with the joint domain and target actions, including reflections. Take the zero-mean position, so the pole has zero $x$ coordinate. If the integral of $\alpha_x$ on the standard pole-to-mark meridian differs from a prescribed mark $b$ by at most $e$, the recovered mark error is at most $e+(\pi/2)\|f\|_\infty$. Adding the required constant times the first spherical harmonic $\sin\theta\cos q$ in the $x$ component fixes both antipodal marks. This costs at most that same amount in each of the round first and second derivative norms. The finite Galerkin scheme above imposes the mark directly. It does not substitute the finite projected energy for the theorem's uniform curl hypotheses.

## Reproduction

Run 48814019358, jobs 150084723439 and 150084724103. Extract `projection.py` through `PROJECTION_SOURCE` in the [frozen workflow](https://github.com/Rogerhu12/math-research-public/blob/51135c932afa19cc6d1c1db0d915f1b9d91ab4a6/.github/workflows/larger-6b811939-common-gram-rotation-projection-in-space-and-time.yml). Removing the ten YAML block-indent spaces gives 10054 bytes, SHA-256 `e0a0a4d10d897367a7166c729fbb65fff3e609f274dc296563fb13d952247273`. Restore the R2035 source bundle 16535445664 and the R2039 seventeen-knot archive 16536486918 as in the workflow. Use `SECTION=0 WORD=0 PART=waist LEVEL=0` or `LEVEL=1` with the stated interpreter and dependency pins. Both original budgets completed.

| Level | Artifact, ZIP bytes and SHA-256 | State, bytes and SHA-256 | Report, bytes and SHA-256 |
| ---: | --- | --- | --- |
| 0 | 16538105363, 41700, `83c41ec5e6559dc7b4eba47f7dfd9056e04ccdf5c2b2d501b2bc8ae347d761ed` | 32268, `bbf3cb1e74277e95e0a14965b94354eabfa087d9c39881403b0331e60010de99` | 27534, `2ddd39f71dfba09fca8833fcce2ad03796bdaa54785ea02b0ad1f931ed116e5b` |
| 1 | 16538790671, 161957, `440607cabbf943fea664b65a3e48757c902a386f6b15e02a9f2e2ddd59984afb` | 148472, `951a7c0d1a62ae20c393c8832292d0f347dab0a4c0a8b8fa8642ee4bae41c26a` | 49347, `55acf25833de5c47fd30d9d7d27cfa38c7a9b00cc51847370d6215e178cd44cf` |
