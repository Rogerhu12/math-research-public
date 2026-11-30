# Quantitative area moments in harmonic coordinates on a marked annulus

Let $g=m(t)^2dt^2+D(t)^2(d\theta+c(t)dt)^2$ on an annulus, with positive $m,D$ and its two ends labelled. Write
$$
 B=\int m/D\,dt,\qquad u_g=B^{-1}\int_{t_-}^t m/D\,dt,\qquad
 \alpha_g=\theta+\int_{t_-}^t c\,dt,\qquad
 R=\frac{\max D}{(\int_0^1 D(t(u))^2\,du)^{1/2}} .
$$
The angular coordinate has period $2\pi$. Let $h$ be an arbitrary positive smooth metric on the same topological annulus. The argument uses energy minimizers in $H^1$ and extends to uniformly positive Lipschitz metrics. Let $u_h$ minimize scalar Dirichlet energy with traces $0,1$. Let $d\alpha_h$ minimize energy among closed forms of period $2\pi$ on the chosen oriented generator; only the circle-valued primitive up to a phase is used. With the orientation $du_g\wedge d\alpha_g>0$, one may equivalently set $d\alpha_h=2\pi *_hdu_h/C_h$, where $C_h$ is the capacity. Indeed this form has period $2\pi$ by the boundary flux formula, and its inner product with every exact gradient reduces by Stokes to a boundary integral of the tangential derivative of the constant trace of $u_h$. Reversing the generator conjugates the moments below.

For a bounded Lipschitz real or complex function $f$ and any nonzero integer $n$, set
$$
 I_{h,n}(f)=A_h^{-1}\int f(u_h)e^{in\alpha_h}\,dA_h .
$$
Its modulus is independent of the chosen cut and the origin of angle. If a diffeomorphism preserving the ends pulls $h$ between $(1-\eta)g$ and $(1+\eta)g$ for $0\le\eta<1$, then
$$
 (1-\eta)|I_{h,n}(f)|
 \le \eta\|f\|_\infty+R\frac{\eta}{\sqrt{1-\eta^2}}
 \left(\frac{\operatorname{Lip}(f)}{\pi}
       +|n|\|f\|_\infty\max(1,B/\pi)\right).                 \tag{1}
$$
In particular a strictly computed moment exceeding the right side after division by $1-\eta$ excludes this tolerance for every such registration of the specified physical annulus. The angular markings may impose further conditions. No angular parametrization is assumed for the comparison map.

## Energy displacement

Use the pullback and orient its generator consistently. On the Hilbert space of square-integrable covectors with the $g$ energy inner product, the $h$ energy is represented by a bounded positive self-adjoint multiplication operator $A$ with $k^{-1}I\le A\le kI$, $k=\sqrt{(1+\eta)/(1-\eta)}$. This follows by diagonalizing the two tangent metrics at each point and including the area density. Let $e$ minimize $g$ energy in an affine class of covectors and let $e+d$ minimize $h$ energy in that class. Orthogonality gives $e\perp d$ and $\langle A(e+d),d\rangle=0$. For $w=d/\|d\|$, put $a=\langle Aw,w\rangle$. The operator inequality $(A-k^{-1}I)(kI-A)\ge0$ gives $\|Aw-aw\|^2\le(k-a)(a-k^{-1})$. Thus
$$
 \frac{\|d\|}{\|e\|}\le \frac{\sqrt{(k-a)(a-k^{-1})}}a
 \le (k-k^{-1})/2 =: s=\eta/\sqrt{1-\eta^2}.
$$
The last inequality follows by expanding $( (k+k^{-1})a-2 )^2\ge0$. For the Dirichlet class the variations are gradients of zero-trace functions. For the angular class the variations are gradients of arbitrary single-valued functions, including variations with nonconstant trace. The two reference energies are $C_g=2\pi/B$ and $E_{\alpha,g}=2\pi B$.

## From energy to an area moment

In $(u,\alpha)=(u_g,\alpha_g)$ the target metric and its energy are
$$
 g=D^2(B^2du^2+d\alpha^2),\qquad
 E_g(w)=\int_0^1\int_0^{2\pi}(B^{-1}|w_u|^2+B|w_\alpha|^2)\,d\alpha\,du.
$$
The $g$ area is $BD^2du\,d\alpha$. A zero-trace function satisfies $\|w\|_{L^2(du\,d\alpha)}^2\le (B/\pi^2)E_g(w)$. For a periodic single-valued function with its flat mean subtracted, the corresponding constant is $1/\min(\pi^2/B,B)$, by expansion in the radial cosine and angular Fourier bases. Cauchy–Schwarz in $dA_g$, followed by $D\le\max D$, shows that $A_g^{-1}\int|w|dA_g\le R\|w\|_{L^2(du\,d\alpha)}/\sqrt{2\pi}$. Consequently the mean absolute errors under $dA_g/A_g$ in the two potentials are at most $Rs/\pi$ and $Rs\max(1,B/\pi)$. In the second statement subtract a constant from the single-valued lift of the angular difference. This constant only rotates the complex moment. Since $D$ depends only on $u$, every nonzero Fourier moment of $f(u_g)$ under $g$ area vanishes. Now $1-\eta\le dA_h/dA_g\le1+\eta$ and $|e^{inb}-e^{ina}|\le |n||b-a|$. Splitting the complex integral into the area-density change and the radial and angular potential changes proves (1).

## Using two conforming trials

The same test can be evaluated with a scalar trial $U$ of traces $0,1$ and a circle-valued trial $a$ of winding one. Fix upper bounds $E_U,E_a$ for their actual $h$ energies. Stokes gives $|\int dU\wedge da|=2\pi$. Using either trial against the minimizing member of the opposite class shows that $C_h\ge(2\pi)^2/E_a$ and that the minimum angular energy is at least $(2\pi)^2/E_U$. Pythagoras for the two minimization problems then bounds the $h$ squared errors of the trial gradients by
$$
 e_U=E_U-(2\pi)^2/E_a,\qquad e_a=E_a-(2\pi)^2/E_U .
$$
Thus (1) holds for the measured trial moment with the two occurrences of $s$ inside the radial and angular terms respectively replaced by $s+\sqrt{k e_U/C_g}$ and $s+\sqrt{k e_a/E_{\alpha,g}}$. A second bound for the respective factors is $\sqrt{k E_U/C_g-1}$ or $\sqrt{k E_a/E_{\alpha,g}-1}$, from orthogonality to the target minimizers directly. A rigorously negative radicand in either of these latter formulas already contradicts the hypothesized metric inequalities. Upper bounds for positive energies must preserve their ordering in these differences. A lower bound for the magnitude of a complex integral uses both components or a declared unit real projection. The area in its denominator needs an upper bound. Floating quadrature values for these quantities remain diagnostics until their enclosure errors are paid. The individual fixed-metric eigenvalues, reach, rigid registration gap and physical motion are separate requirements.

## Two elliptic adjoints give an actual spatial direction

The moment can be used to change the spatial surface as well as to test a proposed registration. Keep the two boundary components labelled and take a smooth real profile $f$. Put
$$
 q=f(u)e^{in\alpha},\qquad I=A^{-1}\int q\,dA_h,\qquad {\cal J}=\tfrac12|I|^2 .
$$
Here $u=u_h$ and $d\alpha=d\alpha_h$ solve the two minimizing problems above. The functional is unchanged by a common angular phase. Its value for the exact continuum fields is also unchanged by any orientation-preserving material diffeomorphism that preserves the two ends. A finite quadrature need not have this exact invariance.

Write $H=h^{-1}$, use column covectors, and define real scalar fields
$$
 c_u=A^{-1}\Re(\overline I f'(u)e^{in\alpha}),\qquad
 c_\alpha=A^{-1}\Re(\overline I\,in q),\qquad
 b=(2A)^{-1}\Re(\overline I(q-I)).
$$
The first adjoint $p_u$ has zero trace at both ends and satisfies
$$
 \int dp_u^{\mathsf T}H\,dv\,dA_h=\int c_u v\,dA_h
$$
for every zero-trace test $v$. The second has an arbitrary fixed constant and satisfies the same equation with $p_\alpha,c_\alpha$ for every single-valued test function. Its Neumann compatibility is exact:
$$
 \int c_\alpha\,dA_h=\Re(\overline I\,in I)=0 .
$$
Consequently its constant has no effect on the direction below.

For a variation $\dot h$, differentiating the two minimizing equations gives
$$
 a_h(\dot u,v)=-\int dv^{\mathsf T}\dot{\mathsf A}\,du\,dx,\qquad
 a_h(\dot\alpha,v)=-\int dv^{\mathsf T}\dot{\mathsf A}\,d\alpha\,dx ,
$$
where $\mathsf A=\sqrt{\det h}\,H$ and
$$
 \dot{\mathsf A}=\sqrt{\det h}
 \left[\tfrac12\operatorname{tr}(H\dot h)\,H-H\dot h H\right].
$$
The angular variation is single-valued and has zero change of period. Differentiating the area-normalized integral, including its denominator, gives
$$
 \dot{\cal J}
 =\int(c_u\dot u+c_\alpha\dot\alpha+b\,\operatorname{tr}(H\dot h))\,dA_h.
$$
For $j\in\{u,\alpha\}$ put $z_j=H\,dj$ and $v_j=H\,dp_j$. Using the adjoint equations therefore yields the symmetric tensor
$$
 {\cal S}
 =bH+\sum_{j=u,\alpha}
 \left[\operatorname{sym}(v_jz_j^{\mathsf T})
       -\tfrac12(dp_j^{\mathsf T}z_j)H\right],
 \qquad
 \dot{\cal J}=\int{\cal S}:\dot h\,dA_h.                 \tag{2}
$$
This establishes the sign and the area-normalization term directly. A sum of moment squares with fixed nonnegative weights uses the corresponding weighted sums of the two right-hand sides and of $b$; it does not need a separate stiffness matrix for each moment.

For a true Cartesian displacement $Z$ of an immersion $X$, the metric variation is
$\dot h_{ij}=X_i\cdot Z_j+Z_i\cdot X_j$. Thus (2) gives
$$
 D{\cal J}(X)[Z]=2\int{\cal S}_{ij}X_i\cdot Z_j\,dA_h.
$$
In the retained Cartesian dictionary $Z=\sum_\ell b_\ell a_\ell$, the three components of each coefficient gradient are obtained from $2\int{\cal S}_{ij}X_i\,\partial_jb_\ell\,dA_h$. These fields can be clamped on both hard open collars. A negative derivative is a direction for this integral, not a guarantee about the maximum relative Gram error, reach or held-image motion. Actual finite spatial trials retain those separate tests on the original fixed metric.

The source r937_normalized_harmonic_area_moments_and_two_spatial_adjoints.py assembles the current physical stiffness once and reuses its Dirichlet and pinned Neumann factorizations. If it receives the already saved primal and conjugate fields, it normalizes the conjugate to period $2\pi$ and checks their stationarity on that same physical stiffness; an old field from another physical shape is not silently substituted. Its discrete moments use globally bounded sine and cosine radial profiles, so overshoot of a finite-element scalar does not impose an unproved maximum principle. Both adjoints and the Cartesian contractions use the same physical quadrature. The source itself is not a claim that a new spatial trial has run or that a directed moment enclosure has been completed. Those results belong to their actual public scientific run.


## A nonnegative integral for both trial errors

Orient the coordinates $(t,\phi)$ from the lower to the upper boundary and in the positive angular direction. Put $\rho=|X_t\times X_\phi|$, $N=(X_t\times X_\phi)/\rho$ and $W_b=b_tX_\phi-b_\phi X_t$. For a continuous piecewise smooth scalar trial $U$ with boundary values $0,1$ in that order, and an angular trial $a$ with period $2\pi$, integration on the annulus gives $\int dU\wedge da=2\pi$. Indeed $da$ is a global closed form, so the boundary integral of $U\,da$ has only the upper circle contribution. Interior edges cancel for conforming trials. Hence every spatially constant $\lambda>0$ gives
$$
 G_\lambda=\int\frac{|W_U+\lambda N\times W_a|^2}{\rho}\,dt\,d\phi
 = E_U+\lambda^2E_a-4\pi\lambda .
$$
In fact $W_U\cdot(N\times W_a)/\rho=-(U_t a_\phi-U_\phi a_t)$. With $C_h$ the exact capacity, subtract the two true minimal energies. The remainder is
$$
 G_\lambda=(E_U-C_h)+\lambda^2\left(E_a-\frac{(2\pi)^2}{C_h}\right)
       +\left(\sqrt{C_h}-\lambda\,\frac{2\pi}{\sqrt{C_h}}\right)^2 .
$$
Thus an upper enclosure of the single positive integral supplies both gap bounds in the trial-moment test, one directly and the other after division by $\lambda^2$. For exact trial energies the minimizing constants for $G_\lambda$ and $G_\lambda/\lambda^2$ are respectively $2\pi/E_a$ and $E_U/(2\pi)$. Different globally constant positive values can be used for the two bounds. Choosing or rounding a positive rational value from a preliminary computation leaves the identity valid. Assigning different values on different cells would discard the boundary identity used here. When the trial forms are close to scaled conjugates, enclosing the squared residual on each cell avoids cancellation between two large independently enclosed energies. A certified upper bound requires coverage of the entire annulus.
