# A regularized characteristic ray and full-period material angle in the R924 bridge

Write the fixed metric in material distance and angle as $ds^2+D(s)^2d\phi^2$. Set $U=D_s$, $K=-D_{ss}/D$. Write $k,\omega,a$ for the two diagonal and one mixed entries in the symmetric matrix $H=\bigl(\begin{smallmatrix}k&\omega\\\omega&a\end{smallmatrix}\bigr)$ of the second form in the oriented unit frame. In particular $k$ is the meridional entry and $a$ the circular entry. The target equations in the notation of the registered Darboux ray are
$$
ka-\omega^2=K,\qquad k_\phi=D\omega_s+2U\omega,\qquad
\omega_\phi=Da_s+U(a-k).
$$
This construction acts on the actual $47/40$ shoulder carrying the two retained Enneper collars. Its starting data are the full 32 coefficients of the independent positive-principal-ray measurement in run 46335007763. Endpoint, curvature and reach measurements after a change of ray belong to the changed world.

## 1. Repair at a characteristic

Differentiating the first equation in $\phi$ on a smooth piece gives $M=a\omega_s-2\omega a_s=0$ wherever $k=0$. For any real $h(s)$ use
$$
\tilde k=k,\quad \tilde\omega=\omega+kh,\quad \tilde a=a+2\omega h+kh^2 .
$$
This is congruence by the determinant-one upper triangular matrix $\left(\begin{smallmatrix}1&h\\0&1\end{smallmatrix}\right)$. It preserves the Gauss equation and the entire zero set of $k$. At every zero where the radial derivatives exist, expansion and $K_s=a k_s-2\omega\omega_s$ give
$$
\tilde M=M+K_s h-4\omega^2h_s.
$$
At a negative $K$ zero of $k$, prescribe $h=0,\ h_s=M/(4\omega^2)$. If $K=0,\ K_s\ne0$, prescribe $h=-M/K_s,\ h_s=0$. At a zero with $K=K_s=0$ this transformation leaves $M$ fixed. An incompatible value there requires a different ray. A zero of order $m>1$ requires additional vanishing to divide a smooth function by $k$ to order $m$.

For finitely many mutually separated interior zeros the prescribed jets can be realized on disjoint intervals using any smooth compact bump which is one near the origin. Shrink those intervals inside the open bridge. In the negative-curvature case $h=O(d)$ in support of half-width $d$. In the second case $h=O(1)$ but both $k,\omega=O(d)$. In both cases the change of $H$ tends uniformly to zero. The changed radial frame solves the same skew-matrix transport with $\tilde\omega$ in place of $\omega$. The relative rotation error is bounded by the integral of the changed angular velocity and the position error by $L$ times that bound. These estimates apply when ray data are smooth on the affected intervals. They require checking the one-sided data separately at a material splice. Compact support keeps both prescribed open collars.

## 2. Restore full end position and frame

On any interior open interval of the old or repaired ray with $k\ne0$, $k,\omega$ can be freely varied in a sufficiently small neighbourhood. Set $a=(K+\omega^2)/k$ there. Use variations with compact support in the interval, away from the characteristic repairs. Write $T,B,N$ for the physical frame with $T_s=kN,\ B_s=\omega N,\ X_s=T$. A unit impulse in $\omega$ or $k$ generates an infinitesimal rotation of the remaining arc around $T$ or $-B$ through $X(s)$, respectively. For the endpoint pair $(X(L),F(L))$, a constant covector on translations and rotations with spatial components $f,m$ therefore annihilates every variation only when
$$
W(s)=m+(X(L)-X(s))\times f
$$
is perpendicular to both $T$ and $B$ throughout this interval. Thus $W=\lambda N$. Differentiating and taking the scalar product with $T$ gives $\lambda k=0$, since $W_s=-T\times f$. Hence $T\times f=0$ throughout. The unit tangent varies wherever $k\ne0$, so $f=m=0$. Smooth cutoff impulses span all six endpoint directions. Six fixed smooth variations with invertible endpoint derivative exist, by finite dimensionality of the range.

The inverse function theorem now restores sufficiently small endpoint errors by six coefficients, while retaining the hard open portions, all repaired zeros and any prior strict principal-value margin. This is a local assertion about the endpoint map. A small measured pose error alone gives no certified numerical attraction radius or exact solution of that shooting system. In particular the original binary 32-vector was never an exact endpoint certificate.

## 3. Prescribe both angular connection entries along the ray

Let $y=\phi-\pi/2$, $R(y)=\left(\begin{smallmatrix}\cos y&-\sin y\\\sin y&\cos y\end{smallmatrix}\right)$. This angular congruence alone gives the complete matching Enneper second form on each hard radial collar. Write $H$ for the repaired ray and define
$$
c_1=D\omega_s+2(U-1)\omega,\quad c_2=Da_s+(U-1)(a-k),\quad
J=a c_1-2\omega c_2,\quad d=4\omega^2+a^2+k^2 .
$$
The exact identity $J=D M+2(U-1)k\omega$ shows why the characteristic condition suffices for smooth division by a simple zero. The original positive eigenvalue and the invertible shear ensure $d>0$. Set
$$
w=(2\omega c_1+a c_2)/d,\quad
u=(a(J/k)+kc_1)/(2d),\quad v=(-2\omega(J/k)+kc_2)/d .
$$
At an interior simple zero the quotient takes $J_s/k_s$. These formulas solve $2ku+2\omega w=c_1,\ kv+aw=c_2$. With $G=\left(\begin{smallmatrix}u&v\\w&-u\end{smallmatrix}\right)$ and $Q(s,y)=\exp(f(s,y)G(s))R(y)$, the fully periodic field $\mathcal H=Q^THQ$ therefore satisfies both Codazzi equations on the selected ray and satisfies Gauss at every angle. Here
$$
 f(s,y)=\frac{\sin y}{1+\lambda(s)(1-\cos y)},\qquad
 \lambda(s)=\|G(s)\|_F^2/(2e^2)
$$
for any $e>0$. Indeed $f_y(s,0)=1$ and $\max_y|f|=(1+2\lambda)^{-1/2}$. The spectral norm of $\mathcal H$ is at most $\exp(2e)\|H\|$. This is an actual nontruncated analytic angular law. The narrow angular changes permitted by this bound still need numerical resolution. On each full hard collar $c_1=c_2=0$ and $G=0$. Regularity of $J/k$, matching traces at every radial splice and the finite principal margin must be verified for the selected input. The lemma does not assume that the R924 fixed metric is analytic across its piece boundaries.

Radial Darboux transport of $\mathcal H$ gives the true selected ray. Differentiation of that transport with respect to $y$ and the moving-frame compatibility equations give the prescribed angular frame derivative along the entire ray, by uniqueness of linear ordinary differential equations from the hard collar. In particular $X_\phi=DB$, since differentiation in $s$ gives the same derivative as $(DB)_s$, and the left endpoint data agree. Hence all three metric entries hold along this ray under the exact compatibility, regularity and transport hypotheses. This argument proves no positive angular width of exact isometry. Off the ray the two complete Codazzi integrals, Cartesian metric, both boundary frames and all ordered shell contacts still enter the actual full-period solve.

## 4. Actual finite input and its observations

The public implementation locates simple roots on the stored original metric cells and checks possible grazing minima separately. It records unclosed tests, actual one-sided derivative differences, signed defects at located zeros, and corrections to the pose. It uses the same material, both actual hard collars and complete marked shell as the positive-principal Volterra run. Finite interpolation or angular capping at a splice remains part of the measured input. The formal removability and exact endpoint conclusions in §§2–3 are not assigned to a sampled root, a numerical fit, or an interpolated shell.
