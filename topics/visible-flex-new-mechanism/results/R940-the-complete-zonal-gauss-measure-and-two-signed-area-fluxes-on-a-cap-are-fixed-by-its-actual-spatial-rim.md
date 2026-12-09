# The normal-height distribution of signed Gaussian curvature on the cap

For an oriented $C^2$ disk immersion $X$, choose a world unit vector $e$, a continuous normal $N$, and a positive orientation of the material boundary $\Gamma$. Let $\sigma=\pm1$ compare the material normal with $N$. Use $S=-dN$ and $H=\mathrm{tr}(S)/2$. Writing $v=e\cdot N$, the constant, linear and quadratic coefficients of the vector area of $X+dN$ give
$$
\int v\,dA=\frac{\sigma}2\oint (X\times dX)\cdot e,\qquad
\int Hv\,dA=-\frac{\sigma}2\oint (N\times dX)\cdot e,\qquad
\int Kv\,dA=\frac{\sigma}2\oint (N\times dN)\cdot e.
$$
The identities follow by applying Stokes to the position curve and its small normal offsets. The coefficient argument also follows directly from the vector-valued exterior products of $dX,dN$ and requires only continuous second derivatives of $X$. An immersion and an oriented normal suffice.

The third identity is one member of an entire measure equality. Assume the boundary normal avoids both $e$ and $-e$, as on the actual Gamma20 rim, and let $d\phi=(N\times dN)\cdot e/(1-v^2)$ on that boundary. With $d_N$ the degree of the Gauss map at the north pole using the material orientation,
$$
\int f(v)K\,dA=\sigma\left[2\pi d_N\int_{-1}^1 f(t)\,dt-
\oint_\Gamma\left(\int_{-1}^{v} f(t)\,dt\right)d\phi\right].
$$
One proof takes the spherical primitive $-(\int_{-1}^{v}f)\,d\phi$ on the complement of the north pole and restores the entire spherical integral once for each signed covering. Smooth approximation, or the degree formula for pullbacks of two-forms, extends the equality across critical normal values. The signed measure is therefore absolutely continuous in $t$ with density $\sigma[2\pi d_N-\oint_{v\ge t}d\phi]$. Setting $f=1$ and using the warped disk identity $\int KdA=2\pi(1-C'(L))$ determines $d_N$. The positive and negative masses of this one-dimensional measure separately give lower bounds on the positive and negative curvature budgets of any compatible cap.

For each Legendre polynomial $P_j$ of positive degree the boundary expression has no polar denominators:
$$
\int P_j(v)K\,dA=\frac{\sigma}{j(j+1)}
\oint P_j'(v)(N\times dN)\cdot e .
$$
This follows from $\int_v^1 P_j(t)dt=(1-v^2)P_j'(v)/[j(j+1)]$. In isotropic coordinates with conformal factor $\rho=\rho_0e^w$, the curvature density is especially simple, $K\rho^2=K_0\rho_0^2-\Delta w$. The implementation differentiates the two vector-area fluxes and twelve curvature modes on the saved full Cartesian pole-frame state. The constraints use the actual spatial rim and its measured normal for their right-hand sides. They act in addition to the local signed-connection, Gauss, diameter and entire pole-return equations. [Source](../scripts/r940_impose_the_full_signed_area_and_mean_curvature_fluxes_and_the_zonal_gauss_measure_of_the_actual_rim_on_its_regular_pole_world_return.py)
