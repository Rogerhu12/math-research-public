# Exact material reparametrization at both fixed physical rims

Session Astra-visible-flex-3f95e8ce-20261129. The construction applies to a literal finite joining field such as the complete gentle/native bridge or its two-boundary Hermite counterpart. Its prescribed rotational target $g=e(s)\,ds^2+g_0(s)\,du^2$ is kept fixed.

## A global map that preserves the physical family

Use $t=s/L$ in the joining strip and let $B_i$ be its open clamped quintic B-spline basis after the first and last three controls have been omitted. For any stored binary64 numbers $c_{ij}$ define, exactly,

$$b(s,w)=\sum_{i,j} B_i(t)c_{ij}\frac{\sin(3jw)}{3j},\qquad \Phi(s,w)=(s,w+b(s,w)).$$

The quotient by $3j$ in this formula is rational division of the stored number. The basis is nonnegative and its sum is at most one. If $C=\max_i\sum_j|c_{ij}|<1$, then $1+b_w\ge1-C>0$ on the complete strip. Each angular map has degree one on the periodic circle and is therefore a global diffeomorphism. The basis omissions give $b=b_s=b_{ss}=0$ at both boundary circles, including every angular derivative needed for two-jet matching. The resulting $\Phi$ and its inverse have the identity two-jet there. The map is $C^4$ and commutes with the threefold periodicity and reflection. The whole patch maps onto itself.

For any genuine reference joining field $F(s,w)$ set $Y=F\circ\Phi^{-1}$. For each phase apply the same angular material translation and ambient placement that were applied to the old reference. Its joining image as a point set is exactly the old joining image at that phase, and both rim jets remain those of the old field. All other physical pieces, including the actual held set, retain their original material parametrization. Consequently the complete family's images, Euclidean and held Hausdorff distances, diameter, embeddedness, support, actual curvature and reach are unchanged whenever these have been established for the source. This implication makes no shape assertion beyond what was paid on that source.

## Actual metric and an invariant of this angular change

Write $V=F_s$, $U=F_w$, and $E=|V|^2$, $F_c=V\cdot U$, $G=|U|^2$. At the new material point $(s,w+b)$ the actual Cartesian first derivatives of $Y$ are

$$Y_u=U/(1+b_w),\qquad Y_s=V-b_sU/(1+b_w).$$

Thus the complete normalized Gram matrix can be evaluated on the original parameter domain without inversion, since the new target depends only on the unchanged $s$. There is an independent check at prescribed new material coordinates by inverting the increasing angle and evaluating the original $F$ jets directly there.

The scalar $E-F_c^2/G$ is invariant at a material pair identified by $\Phi$: it is the squared norm of the component of $V$ orthogonal to $U$. If the relative operator discrepancy of $Y$ is at most $\epsilon$, then $(1-\epsilon)e\le E-F_c^2/G\le(1+\epsilon)e$. Indeed, minimize the squared norm of $Y_s+vY_u$ over real $v$, using the corresponding diagonal target inequality for the lower estimate and $v=0$ for the upper estimate. This gives a pointwise diagnostic of what a pure angular reparametrization can remove.

To eliminate the mixed and angular components exactly at a particular point one would require

$$b_s=F_c/\sqrt{Gg_0},\qquad b_w=\sqrt{G/g_0}-1.$$

These two quantities need not be the derivatives of one periodic function. The implementation first fits them in the specified scalar spline and Fourier space. It then seeks minimax updates using the true derivative of the new Gram eigenvalues; each accepted candidate is judged from the actual nonlinear pair $(Y_s,Y_u)$ above on two independent physical-parameter grids. The complete source field and frozen target stay fixed. Every saved candidate includes the original Cartesian coefficients, the true angular-map coefficient array and the exact row-sum check. Its two-grid evidence is an observation, while its global change-of-variables and preservation of all physical geometry are exact implications. The separate final material-grid check computes the inverse and reevaluates the source rather than treating a linearized target improvement as a new field.

Source: `scripts/3f95_short_arc_material_angular_map.py`.

## Moving both material coordinates

On the normalized universal cover $(t,w)$ let $\Phi(t,w)=(t+a(t,w),w+b(t,w))$, with $a$ a cosine series in $3jw$ and $b$ a sine series, both in the same quintic radial space with three omitted end controls. The $a$ coefficients use divisor $\max(1,3j)$ and the $b$ coefficients divisor $3j$. Include $j=0$ only for $a$. Both displacements and their derivatives through order two vanish at the rims. Extend by zero outside $0\le t\le1$. A uniform matrix infinity-norm bound $\|D(\Phi-\mathrm{id})\|_\infty\le C<1$ on the cover gives a global bijection: for every target $y$, $x\mapsto y-(\Phi(x)-x)$ is a contraction of $\mathbb R^2$. Its derivative is everywhere invertible, and periodicity descends the $C^2$ diffeomorphism to the annulus. The exterior is fixed, so the entire closed joining strip maps onto itself. Subtracting $b$ in the angle respects reflection because $b$ is odd, and $a$ is even.

The derivative controls of a quintic scalar spline with complete controls $d_i$, including the six omitted zero controls, are $5(d_{i+1}-d_i)/(T_{i+6}-T_{i+1})$, where the $T_i$ are its literal binary64 clamped knots. The nonnegative quartic B-spline partition bounds each radial derivative by the largest absolute angular control sum of these derivative controls. The angular derivative is bounded by the largest sum of the absolute original coefficients times their frequencies. Taking the larger of the two row sums proves the required $C$ on the whole continuous cylinder by exact rational arithmetic on the finite archive.

Write $A=L a$, $x=1+A_s$, $y=A_w$, $z=b_s$ and $p=1+b_w$. The determinant $d=xp-yz$ is positive. At the new material point $(s+A,w+b)$ the actual derivatives are
$$Y_s=(pV-zU)/d,\qquad Y_u=(xU-yV)/d.$$
The comparison target is the same previously frozen target evaluated at the real new depth $s+A$. The Jacobian and its inverse are evaluated nonlinearly. Both the least-squares and the smaller minimax trial solver may use an interpolated one-dimensional target to propose an update. The acceptance data for each entire small grid are then recomputed from the original fixed-target evaluator at every new radial argument. Only a strict decrease on both such true grids is accepted. Larger tensor-grid interpolation and their explicitly reevaluated peak neighborhoods are reported separately. The source is `scripts/3f95_short_arc_material_full_map.py`. Neither observation supplies a continuum Gram bound by itself.

The two-coordinate consumer now also fixes one material-site list before taking a step: it keeps the original common grid's 36 largest errors and a 12-by-9 background probe. For each accepted chart it solves $\Phi(t,w)=(T,W)$ at exactly these same stored material labels by projected contraction, bounds the coordinate error by the fixed-point residual divided by $1-\|D(\Phi-I)\|_\infty$, and independently re-evaluates the source field's physical derivatives at the inverse coordinates. The target comes from the original fixed common-grid entries at $(T,W)$, with a SHA of the material sites printed for every result. The two wider exact-target grids compare corresponding physical sites and report that convention explicitly. The upper bound on inverse-coordinate error uses the global displacement-derivative certificate; the resulting Gram samples are numerical observations. Source commit `a23105c17ebf132653457859819939fc9421dffd`.

## Simultaneous material and physical correction

The angular chart may now vary together with all original free Cartesian coefficients. Let $V=X_s$, $U=X_w$, $h=1+b_w$, $u'=U/h$, $v'=V-b_su'$. For a proposed physical change $(\dot V,\dot U)$ and angular chart change $(\dot b_s,\dot b_w)$ one has
$$
\dot u'=\frac{\dot U-u'\dot b_w}{h},\qquad
\dot v'=\dot V-b_s\dot u'-u'\dot b_s.
$$
Thus a frozen-metric spectral or normalized-frame covector $(p,q)$ on $(v',u')$ gives the raw Cartesian covectors $(p,Q)$ and the two scalar material covectors $(-p\cdot u',-Q\cdot u')$ with $Q=(q-b_sp)/h$. This chain rule includes both columns at the very same physical state. A feasible linear combination can exist even if the best step in either coordinate subspace separately stalls. The global inverse proof and the true identity two-jets still use the stored exact angular coefficients. When the Cartesian coefficients change, the original image changes: every accepted joint step re-evaluates actual physical principal curvature, support, radius, mixed diameter and area on both physical grids, the true transformed area on both material observers, and both signed spectral branches of the nonlinear fixed metric. A zero Cartesian increment retains the original physical image exactly.

[The coupled solver](../scripts/3f95_short_arc_material_coupled_shape.py) archives $(x,c)$ together along with the original metric and placement identities. It uses a damped old physical band matrix and diagonal material column scaling only as a positive projection norm. The true violations and derivatives above determine the cuts and unchanged target. The included complex-step check distinguishes physical and chart directions. An independent four-point real derivative test gave $-0.4113550082746053$ against the formula $-0.4113550082747796$, absolute difference below $1.8\cdot10^{-13}$. The underlying scientific run still has to evaluate an actual bridge. Set `ASTRA_FIXED_MATERIAL_ANGULAR_STEPS=4` and `ASTRA_FIXED_MATERIAL_COUPLED_STEPS=4`; output is in its own `coupled-shape` directory. Source `4280685255cd13448efa66a5e6d27ee5ab3fe3ff`.

## Exact positive angular controls using the entire measured frequency range

For each free quintic radial control $i$, keep positive even material samples $h_{ij}$ on the $N$ equally spaced arguments $\theta_j=2\pi j/N$, where $\theta=3w$. The physical shape supplies four arrays at the Greville radius. The first two are regularized $|X_w|$ and its reciprocal. The other two use the physical shear $F/G$. An ideally orthogonal relabeling obeys $u_s=(F/G)u_w$. The logarithmic derivative $\log u_w$ therefore evolves along its characteristics with source $\partial_w(F/G)$. The code takes simple radial trapezoidal integrals of this source from either rim and exponentiates them to obtain two positive design arrays. The only object taken forward is the literal stored positive table in the new chart.

Set $m_i=N^{-1}\sum_j h_{ij}$ and define
$$
P_i(\theta)=\sum_{j=0}^{N-1}\frac{h_{ij}}{m_i}
\left|\frac1N\sum_{k=0}^{N-1}e^{ik(\theta-\theta_j)}\right|^2 .
$$
Every kernel is nonnegative. The sum of the kernels is one by discrete Fourier orthogonality. The mean of each kernel is $1/N$. Thus $P_i\ge\min_j h_{ij}/m_i>0$ and its mean equals one. Its normalized primitive defines a smooth degree-one material map $A_i$ with $dA_i/dw=P_i(3w)$. Even data give an odd primitive after fixing $A_i(0)=0$. In the cosine basis, the positive-harmonic derivative coefficients are $2(1-k/N)\widehat h_{i,k}/\widehat h_{i,0}$, $1\le k<N$, including the upper wrapped harmonics. The $N=16$ synthetic identity between this Fourier formula and the direct nonnegative square was independently tested at 833 angles, with maximum absolute difference $7.33\cdot 10^{-15}$.

At each of the retained radial controls the chart is a convex combination of the original single-control angular map and its four new primitives. Each row's binary weights are checked as rational numbers to sum to at most one. The six clamped exterior controls remain identity. The nonnegative radial B-splines are a partition of unity. Hence the entire two-variable chart has a strictly positive angular derivative everywhere and its derivative lower bound is the smallest of the certified original bound and all normalized positive sample minima. Both rim two-jets remain identical. $N=1024$ makes all angular modes through physical frequency 3069 available with 92 new scalar weights for 24 radial spans. Only the accepted change in the actual nonlinear fixed metric counts. The paired archive contains the original $x$, original low-frequency angular coordinates, the positive sampled arrays and the controls. The scientific receiver has yet to run this branch. [Full positive material atoms](../scripts/3f95_short_arc_material_positive_atoms.py)

## A physical correction beyond the current angular Fourier space

Let $R=g^{-1/2}(I_X-g)g^{-1/2}$ and $S=g^{-1/2}\mathrm{II}_Xg^{-1/2}$ at the current true bridge. If the physical field is varied by $\dot X=\psi n$, then $\dot I=-2\psi\,\mathrm{II}_X$. This follows from $\langle X_i,n_j\rangle=-\langle X_{ij},n\rangle$; the derivatives of $\psi$ disappear from the metric differential. Thus $\psi=\langle R,S\rangle/(2(\lVert S\rVert^2+.16))$ is one regularized local metric proposal. The two signed Rayleigh branches separately give $\psi=\lambda(q^TSq)/(2((q^TSq)^2+.64))$. The script measures all six true jets and the original frozen metric at 35 Greville rings. It samples four angular profiles, limits the proposed normal distance smoothly, and retains only genuinely new frequencies above the old free-spline cutoff. For example $M=30$ and $N=512$ retain harmonics 31 through 256, multiplied by one of three fixed smooth spectral filters.

The resulting finite Cartesian fields have their own stored, binary quintic-spline/Fourier coefficients. Their six derivatives come from this same finite position including the Cartesian frame derivatives, and they omit the first and last three radial control blocks. They therefore meet the exact original port two-jets. The formula for $\dot I$ only suggests the profiles; every nonlinear trial uses the actual deformed surface, original fixed metric and physical geometry gates. The producer archives the full atom bank once, each accepted field binds its SHA and its four actual amplitudes. Run `ASTRA_FIXED_PROPAGATION_STEPS=6 ASTRA_FIXED_PROPAGATION_STYLE=normal` for the new bank alone, or choose `combined` to include the earlier physical inlet waves. The normal-source script and joint optimizer were committed as `defa2ae7` and `92b1ca46`. No finite-field improvement is asserted before a scientific run. [Physical normal bank](../scripts/3f95_short_arc_normal_metric_atoms.py)
