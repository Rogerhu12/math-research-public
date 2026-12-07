# R526. Radial metric controls detect all but the axial Jacobi field on either genuine threefold polar cap

Let $v=|X-O|^2/2$ be the exact ungripped R484 Dirichlet cap attached to either end of the locked R516 physical trial. Use the curvature row
$$
 N=W^{-3/2}F,\qquad W=2v-|\nabla v|_g^2,\qquad
 F=\det_g(\nabla^2 v-g)-K_g W .
$$
Write the analytic rotational metric as $g=w^2(d\tau^2+d\theta^2)$. Fix **any open radial subannulus** within the corresponding connected genuine polar disk. Let $\zeta$ be a reflection-even, $2\pi/3$-periodic solution of the homogeneous interior adjoint equation $N_v^*\zeta=0$ that is regular through the pole. Pair the derivative in the conformal metric direction $\delta\log w=\gamma(\tau)$ at fixed scalar $v$ against $\zeta\,dA_g$. Then
$$
 \int \zeta\,\delta_g N[\gamma]\,dA_g=0
 \quad\hbox{for every }\gamma\in C_c^\infty(\text{chosen radial interval})
 \quad\Longleftrightarrow\quad
 \zeta=d\,(X-O)\cdot e_z\quad\hbox{on the polar disk}
$$
for a real constant $d$. This is a statement at the actual nonaxisymmetric polar inputs. Compact support keeps the metric unchanged near the cut and near the pole. The controls can be tested on two disjoint positive caps while keeping the negative-band metric fixed.

## The true cubic at each pole

Use the outward cap time $\tau\le0$, with $\tau=0$ at its cut. Set $\rho=\sqrt{1-u^2}$, $Q=\rho(1+a)$, $P=\rho b$, $A=a^\circ(0)$, and use the cosine/sine coefficients at angular frequencies $3j$. In the genuine [signed polar receipt](../notes/2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json), the interval named $\mathrm{a1}$ encloses $A_1$, including the nonlinear difference from the scalar trace $T_1$; this follows from its [enclosing source](../notes/2026-12-06-e68bc6c3-R487-low-schur-signed-final-polar-sources.mjs). The south and north lower endpoints, respectively, exceed .00116 and .000137. Their full curvature-input norms are below .001195 and .000142. [R514](R514-two-complete-radial-borders-at-the-physically-locked-point.md) gives the genuine R484 chart on the complex $c$-disk of radius .04. There the normalized trace norm is below .0013, and the near-identity graph in [R484](R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md) bounds $\|A\|<.003$. Cauchy's inequality in the Wiener space bounds the entire change of $A$ at the unique real lock by $.003|c_*|/(.04-|c_*|)<7\,10^{-12}$. Thus on the locked caps we may use
$$
 A_{1,S}>.00115,\quad A_{1,N}>.000136,\qquad
 \|A_S\|<.00125,\quad\|A_N\|<.00015 .
$$

For the following estimate use the Volterra equations of [R478](R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md). Put $e=k/\rho^2-1$, $\lambda=u(2+e)$,
$$
 G=(b^2+(1+e)a^2)/(1+a)-ea,\qquad p_1=a_1+b_1,\quad m_1=a_1-b_1 .
$$
The exact coefficient satisfies $.9997<u\le1$; $e=0$ on the southern cap. On the northern cap the explicit formula $e=\beta x^2/(\alpha+\beta x^2)$ and $x'=ux$ give $|e(\tau)|<.000022e^{1.9994\tau}$. On either cap $\int_{-\infty}^0 (2-\lambda)<.001$. Indeed $\rho(0)^2<.00034$, $\rho'/\rho=u(1+e)>.9996$, and $2-\lambda=2\rho^2/(1+u)-ue$.

Use the R478 norm $T=\|a_0\|+\|p\|+\|m\|$, taking each coefficient history with weight $e^{-3\tau/4}$. For $n\in3\mathbb N$ the backwards forced multiplier is bounded by $(n-.9997)/(n-2-.75)\le8.002$; each occurrence of the forward $m$ kernel costs at most one, and the mean kernel costs less than .364. Thus
$$
 T_{\rm new}\le2\|A\|+11\|G\| .
$$
The R478 fixed point is in the balls $T_S\le.003,\ T_N\le.0004$. Indeed they map strictly inside themselves by the preceding inequality and the geometric series for $1/(1+a)$; the Lipschitz constants on both are $<.068$. These solutions agree with the original R478 ones by uniqueness in the weaker history norm. In the corresponding Wiener norm at fixed time,
$$
 \|G_S(\tau)\|\le.0000091 e^{1.5\tau},\qquad
 \|G_N(\tau)\|\le.00000017 e^{1.5\tau}.
$$
For the linear term $ea$ here use the decay of $e$ above, including on the northern cap.

Let $g$ denote the applicable prefactor in the last bound. The forward formula for $m_1$ gives $m_1=O(e^{1.5\tau})$ and $|m_1(0)|<g$. For frequency three the backward equation gives
$$
 p_1(\tau)=e^{-\int_\tau^0(3-\lambda)}
 \left[2A_1-m_1(0)-\int_\tau^0 e^{\int_s^0(3-\lambda)}
                  (u(s)-3)G_1(s)\,ds\right].
$$
The integral has absolute value $<4.02g$. Hence $\lim_{\tau\to-\infty}e^{-\tau}a_1(\tau)\ge e^{-.001}(2A_1-5.02g)/2$, which exceeds .0011 in the south and .00013 in the north.

Use $z=R e^{i\theta}$, $R=e^\tau$, near each regular pole. Both explicit metrics have $w/R\to w_0>0$ and $\rho/w\to H_0>0$. Their conformal factors in these Cartesian coordinates are positive analytic functions of $R^2$. This follows either from the R478 sphere and explicit northern clock or from the regular analytic radial equations for $w/R$ and $u$. The true positive caps are on a definite Monge–Ampère branch with $W>0$. In a smaller coordinate disk the logarithm of the positive Hessian determinant is uniformly elliptic and concave in the sign-adjusted Hessian; interior regularity and differentiation give smoothness, followed by analytic elliptic regularity. The same regularity applies to the linear local adjoint. [Morrey, interior analytic regularity](https://www.jstor.org/stable/2372830)

The pole symmetries and regularity give
$$
 v=v_0+v_2 R^2+\beta_3\Re z^3+O(R^4).
$$
Since $Q=-wC/\sqrt W$, $C=(v_{\theta\theta}+uv_\tau)/w^2-1$, the coefficient of $R\cos3\theta$ in $a=Q/\rho-1$ is $6\beta_3/(H_0 w_0^2\sqrt{W(0)})$. No nonconstant mode of $1/\sqrt W$ can enter at first degree. The [short rational checker](../notes/2026-12-07-e68bc6c3-R526-cubic-pole-price.py) checks the receipt endpoints, both invariant balls, and the last two lower bounds. The strictly positive limit just obtained proves that $\beta_3\ne0$ at **each** actual cap.

## The local metric functional and the axial direction

Write $p=v_\tau,\ a=v_\theta$, and use $S,M,C$ for the orthonormal components of $B=\nabla^2v-g$, in the radial and angular frame. Under $\delta\log w=\gamma$ at fixed conformal coordinates one has $\delta u=\gamma'$ and $\delta k=-\gamma''$. Differentiate the determinant and the gradient term at $F=0$:
$$
 w^2\delta_gN=
 \frac{\gamma''}{\sqrt W}+
 \frac{p(S-C)+2aM}{W^{3/2}}\gamma'
 -\frac{2w^2(S+C)+4kv}{W^{3/2}}\gamma .
$$
Thus annihilation on a radial interval means the following analytic function of $\tau$ vanishes there, and hence all the way down to the pole:
$$
 \mathcal P_\zeta=
 \partial_\tau^2\left\langle\frac{\zeta}{\sqrt W}\right\rangle-
 \partial_\tau\left\langle\zeta\,\frac{p(S-C)+2aM}{W^{3/2}}\right\rangle-
 \left\langle\zeta\,\frac{2w^2(S+C)+4kv}{W^{3/2}}\right\rangle .
$$
Both scalar multipliers in the last two terms extend smoothly in the Cartesian coordinates and vanish at the pole. For the first of them use the vector $V=w\partial_s$, where $s$ is outward arclength; $V=R\partial_R$ is smooth. Its numerator is $2B(V,\nabla v)-dv(V)\operatorname{tr}_g B$. For the last numerator use $k=w^2K_g$.

Let $r=|X-O|=\sqrt{2v}$, $n=(X-O)/r$, and let $n_z=n\cdot e_z$ be the coordinate on the **radial development sphere**. The polar axis height $\zeta_z=r n_z$ is a Jacobi field by translation of $O$. Its polar value is $\pm r(0)\ne0$. The off-solution curvature identities for $\bar g=(g-dr^2)/r^2$ in [R483](R483-a-scalar-border-that-vanishes-by-the-axial-kazdan-warner-identity.md) imply
$$
 N\,(r n_z)\,dA_g=-(K_{\bar g}-1)n_z\,dA_{\bar g}.
$$
When taking a variation at fixed $v$, hold the test $n_z$ at its base value. The base metric $\bar g$ is the developed unit sphere metric. The formal adjoint of its linearized Gauss curvature annihilates $n_z$, since $\nabla^2 n_z=-n_z\bar g$ and $\Delta n_z=-2n_z$. Applying this identity to a compactly supported metric variation shows $\mathcal P_{\zeta_z}=0$.

## The first nonzero mean of a regular even Jacobi field

Subtract a multiple of $\zeta_z$ to give the adjoint field value zero at the pole. At an exact cap the normalized Jacobi operator is formally self-adjoint by [R476](R476-a-globally-self-adjoint-centered-potential-jacobi-operator-with-fixed-turning-circles.md). At $z=0$ its principal part is a nonzero constant times $4\partial_z\partial_{\bar z}$. If the remaining analytic solution is nonzero, its first homogeneous term is harmonic. Reflection and $2\pi/3$-rotation symmetry make it a nonzero multiple of $\Re z^{3j}$ for some $j\ge1$.

The degree-one part of the principal matrix acts, up to a nonzero real constant, as
$$
 \beta_3\big(\bar z\,\partial_z^2+z\,\partial_{\bar z}^2\big).
$$
Indeed all invariant scalar factors have zero first derivative at the pole, the radial conformal factor is even, and the degree-one Hessian is that of $\beta_3\Re z^3$. Taking the two-dimensional cofactor reverses the traceless Hessian with a nonzero factor.

In the homogeneous Taylor recurrence, a principal coefficient of degree $\ell>0$, followed by inversion of the Euclidean Laplacian on the monomial particular solution, increases total degree by $\ell$. It changes angular frequency by at most $\ell+2$. A first-order coefficient of degree $\ell$ costs $\ell+1$ degrees and changes frequency by at most $\ell+1$. A zeroth-order coefficient costs $\ell+2$ for a change of at most $\ell$. Each free harmonic introduced by the inversion starts at the degree equal to its absolute frequency. To reach frequency zero from the first frequency $3j$ at total degree at most $4j$ requires the maximal rate of three frequency units per gained degree. Only $j$ successive degree-one principal factors decreasing positive frequency by three can achieve it. Every freely added harmonic of higher degree reaches its first mean strictly later.

On $z^p\bar z^q$ the decreasing step uses $\bar z\partial_z^2$. Its particular Laplace inverse is a fixed nonzero multiple of $p z^{p-1}\bar z^{q+2}/[4(q+2)]$. Each step has $p>1$. The successive exponents are $(3j-h,2h)$; the terminal monomial at $h=j$ is $|z|^{4j}$. The conjugate chain has the same real coefficient by reflection. Therefore the first angular mean has degree $4j$ and a nonzero leading coefficient $d_j$.

Multiplication of $\zeta$ by an analytic scalar of degree $\ell$ changes frequency by at most $\ell$. Consequently a positive-degree term of any scalar multiplier cannot contribute to the first possible mean at degree $4j$. At this degree the first multiplier in $\mathcal P_\zeta$ therefore contributes only its constant $1/\sqrt{W(0)}$; the other two vanish at the pole. Since $\partial_\tau=R\partial_R$,
$$
 \mathcal P_\zeta=(4j)^2d_j R^{4j}/\sqrt{W(0)}+O(R^{4j+1}).
$$
This contradicts annihilation. The converse was proved by the static curvature identity. Reflection-even symmetry is essential: an odd field paired with radial metric variations on this reflection-symmetric cap has zero angular integral.

## Consequence for finite obstructions

For any finite-dimensional space of regular homogeneous adjoint fields on a cap, radial controls supported in the chosen subannulus span the full dual after restriction to the quotient by the axial direction (or by its intersection with the space). This is ordinary finite-dimensional duality applied to the annihilator just computed. In particular finitely many smooth radial bumps suffice for that quotient. When two separate regular caps are available, annihilation by all controls on both forces the restrictions to be individual multiples of their axial fields. Their two coefficients, any border forcing in the annulus, and the true transmission conditions must still be analyzed in the global Jacobi system. Before applying this mechanism after grip implantation one must transfer the selected response to the modified cap. No lower singular value for the selected columns or nonlinear neighborhood is asserted here.

## Dimension of the remaining regular adjoint space at the full ring

Use the R517 ungripped annulus with its two actual raw cap graphs. Include all the southern radial controls just described as independent physical metric columns, preserving the outer annular metric. Take annihilators in the full material weak formulation whose homogeneous middle evolution has the R508 critical traces. Write $\ell$ for the vector of multipliers of the scalar **output** rows. In R517 these rows fix the center and one material amplitude. An additional scalar differential phase row increases their number by one. The radial cap controls keep the cut metric, the annular trace in these two rows, and the physical negative-band optical data fixed.

The map from such adjoint annihilators into $\mathbb R^{1+\dim\ell}$ given by
$$
          (\zeta,\ell)\longmapsto
          \big(\zeta_{\mathrm{south\ cap}}(0),\,\ell\big)
$$
is injective. It suffices to prove that the kernel of this displayed map vanishes. In that kernel the scalar row multipliers are zero, so there are no center boundary sources, amplitude jump or phase source. Solve the homogeneous adjoint Dirichlet equation on the genuine south cap as in the cap Schur elimination. At its old cut the relation between the cap adjoint trace and annular test is multiplication by the nonzero factor $m=D_{\rm bridge}/D_{\rm cap}$. The remaining difference between the raw conormal and $m$ times the natural one acts tangentially; its adjoint is $-\partial_\theta(\beta\,\cdot)$. These are the actual [R519 cut conventions](R519-the-raw-polar-interface-as-a-relative-perturbation-of-the-complete-positive-cap.md). Pairing interior metric sources with this homogeneous cap adjoint therefore gives exactly the annihilation condition of the present result.

The polar value being zero, the cap adjoint vanishes. The annular trace and its conormal at this same cut are zero as well. Extend the annular solution by zero into a short continuation of its uniformly elliptic cut collar. The zero trace and conormal give the weak equation across the cut; the annular coefficients may be extended locally with their ellipticity and Lipschitz regularity. Elliptic unique continuation then forces the solution to vanish throughout the open south positive region (apply it on compact subannuli). Its two critical traces on the first turning circle vanish. Uniqueness of the complete homogeneous critical Cauchy evolution in [R508](R508-the-full-middle-scattering-on-critical-traces-and-both-polar-reflection-errors.md) propagates zero to the northern turn. Finally, the whole north positive cap has zero turning Dirichlet value. Its homogeneous adjoint vanishes because the natural zero-turn problem is coercive and the R519/R520 raw perturbation on that space has relative bound below one. This final step uses the positive cap Dirichlet problem and does not require elliptic continuation across a degenerate turn.

There are at most three remaining independent regular adjoint obstructions for the two-row formulation, and at most four if the scalar phase row is also imposed. This dimension bound is independent of the angular cutoff. It neither supplies the missing evaluations of these few directions nor a norm for the controls realizing the finite-dimensional range. It addresses the true positive polar inputs before implantation of the fixed open grips.
