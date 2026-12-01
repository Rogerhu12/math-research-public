# A positive scalar integrating factor for a prescribed spatial rotation on a closed material sphere

Let $X$ be an oriented reference immersion of a connected sphere $M$ into $\mathbb R^3$, with $g=dX^\top dX$ and area $A$. Let $R:M\to SO(3)$ be one prescribed spatial rotation field, and $\omega=R\,dX$. A scalar multiplier will be common to both material directions at each point. In the spin transformation of Crane, Pinkall and Schröder, a quaternion determines both the rotation and the conformal scale. Their Dirac equation solves for the quaternion with a prescribed scalar change of mean-curvature half-density. The question here fixes the rotation, allows one real positive multiplier and minimizes the differential closure error over the entire closed material sphere. A quaternion lifting $R$ is unnecessary. The earlier full latitude spinors in [R726](R726-closed-spinor-fourier-and-complete-common-metric-residuals.md) prescribe a single angular derivative. The exact-part reconstruction of a general spatial one-form is given in the [rotated-differential result](R940B-the-exact-part-of-a-rotated-material-differential-and-its-whole-sphere-error.md).

Primary source for the conformal spin transformation and its discrete surface reconstruction: [K. Crane, U. Pinkall and P. Schröder, *Spin transformations of discrete surfaces*, Sections 3–6](https://multires.caltech.edu/pubs/SpinXForm.pdf).

## 1. The weak scalar problem

In a positively oriented $g$-orthonormal frame $E_1,E_2$ set $a=\omega(E_1)$, $b=\omega(E_2)$, $N=a\times b$, and $f=*_g d\omega$. Define $\nu=\langle f,N\rangle$ and the one-form $\alpha$ by
$$
 \alpha(E_1)=-\langle f,b\rangle,\qquad
 \alpha(E_2)=\langle f,a\rangle.
$$
Equivalently $\alpha(v)=-\langle f,\omega(Jv)\rangle$ for the positive quarter turn $J$. Thus $\alpha,\nu$ are global, including at chart seams and at the poles. In any positively oriented chart $(u,v)$ one has $f=[(\partial_u R)X_v-(\partial_v R)X_u]/\sqrt{\det g}$. The mixed second derivative of $X$ cancels. No derivative of $\alpha$ is needed to assemble the following quadratic form. For any real scalar $\ell\in H^1(M)$,
$$
 *_g d(\ell\omega)=\ell f+d\ell(E_1)b-d\ell(E_2)a,\qquad
 Q(\ell)=\|d(\ell\omega)\|_{L^2(g)}^2
 =\int_M(|d\ell-\ell\alpha|_g^2+\nu^2\ell^2)\,dA_g .
$$
The identity follows by resolving the vector into the orthonormal basis $a,b,N$, first for a differentiable scalar and then by density. It applies to $C^1$ rotations and a $C^2$ regular immersion.

Assume $X,R$ are $C^{2,\gamma}$ for some $0<\gamma<1$. The least value $\sigma$ of $Q(\ell)/\|\ell\|_2^2$ has a unique positive minimizing eigenfunction $\lambda$ normalized by $\int\lambda^2=A$. Indeed bounded $Q$ on the $L^2$ unit sphere bounds the $H^1$ norm by the triangle inequality. Weak compactness in $H^1$, strong compactness in $L^2$ and weak lower semicontinuity give a minimizer. The form is unchanged on taking absolute values. Polarization gives its weak eigenvalue equation. Under the stated regularity the weak operator is $-\Delta_g+|\alpha|^2+\nu^2+\operatorname{div}_g(\alpha^\sharp)$, with bounded Hölder potential. Elliptic regularity and the strong maximum principle for a nonnegative solution give a strictly positive $C^{2,\gamma}$ ground state. For the use of the maximum principle one can add a nonnegative constant to the potential minus the eigenvalue so that the nonnegative minimizer is a supersolution of an operator with nonnegative potential. On the compact sphere $\min\lambda>0$. If $\tilde\lambda$ is another eigenfunction at the same eigenvalue, the two scalar equations give $\operatorname{div}(\lambda^2\nabla(\tilde\lambda/\lambda))=0$. Testing against the ratio shows it is constant. The chosen normalization and sign determine $\lambda$.

## 2. The closed case and the error in the projected position

The following statements are equivalent:

1. $\sigma=0$.
2. $\nu=0$ and $\alpha$ is exact.
3. There is a positive multiplier with $dY=\lambda\omega$ for a single immersion $Y:M\to\mathbb R^3$.

In the third statement the multiplier can be rescaled to the chosen normalization. At zero energy $d\log\lambda=\alpha$ and $\nu=0$. Conversely if $\alpha=dh$ and $\nu=0$, then $\ell=e^h$ has zero energy. On the sphere each component of a closed one-form is exact, giving $Y$ unique up to translation for the normalized factor. Its metric is $\lambda^2g$ so its two singular values are everywhere $\lambda>0$. On a surface of positive genus the periods of all three one-forms must additionally vanish to recover a global position. Positivity gives an immersion. Embedding, both ordered normal balls and the movement of corresponding physical labels are separate properties.

Write $m=\min_M\lambda$, $L=\max_M\lambda$ for a closed solution. Under one free constant spatial dilation $Y\mapsto cY$, $c>0$, the best whole-surface relative spectral error against $g$ is
$$
 \min_{c>0}\max_M |c^2\lambda^2-1|
 =\frac{L^2-m^2}{L^2+m^2}
 =\tanh(\operatorname{osc}_M\log\lambda).
$$
The extreme errors balance at $c^2=2/(L^2+m^2)$. Exact agreement with the target by this dilation requires a constant multiplier. A per-time choice used for a candidate must give a path continuous in $C^2$ and preserve any specified initial position. The expression uses the complete spatial range of $\lambda$.

For $\sigma\ge0$ take the $g$-orthogonal $L^2$ projection of $\lambda\omega$ onto exact one-forms componentwise, writing the result $dY$. Let $\gamma_1>0$ be the first positive scalar eigenvalue of $-\Delta_g$. With the Hilbert–Schmidt pointwise norm on three-component one-forms,
$$
 \|dY-\lambda\omega\|_2^2\le A\sigma/\gamma_1,\qquad
 \frac1A\int_M |dY^\top dY-\lambda^2g|_{g,\mathrm{op}}\,dA_g
 \le 2\sqrt{2\sigma/\gamma_1}.
$$
Indeed each residual is coexact because $H^1_{\rm dR}(S^2)=0$. Write it $*d\psi$ with $\int\psi=0$. Its curl agrees up to sign with $\Delta_g\psi$. Expanding in the scalar Laplacian eigenfunctions gives $\|d\psi\|_2^2\le\|\Delta_g\psi\|_2^2/\gamma_1$. Sum over the three ambient components and use $Q(\lambda)=A\sigma$. For the metric bound take differences of products, use Cauchy–Schwarz, $\|\lambda\omega\|_2^2=2A$, and contractivity of the orthogonal projection. These establish a mean bound; a maximum bound requires, for example, the existing full-point curl/divergence reconstruction on the round material atlas with its actual metric comparisons. The regularity assumptions give a $C^2$ projected position by the scalar Poisson equations. Neither the mean estimate nor positivity of the projected rank at sampled points proves a global embedded path.

## 3. Varying the physical rotation and retaining the measured position

For a differentiable path of rotation fields with the same reference $g$, let $\dot\alpha,\dot\nu$ be computed from $\dot R,d\dot R$. In particular $\dot f=*_g d(\dot R\,dX)$ and $\dot N$ must enter $\dot\nu$. Define
$$
 B(v,w)=\int_M\big[\langle dv-v\alpha,dw-w\alpha\rangle+\nu^2vw\big]\,dA_g.
$$
Its derivative $\dot B$ uses only these first rotation derivatives: its first two terms are $-\langle v\dot\alpha,dw-w\alpha\rangle-\langle dv-v\alpha,w\dot\alpha\rangle$, and the remaining term is $2\nu\dot\nu\,vw$. A simple first eigenvalue gives
$$
 \dot\sigma=\dot B(\lambda,\lambda)/A,\qquad
 (B-\sigma\langle\cdot,\cdot\rangle)(\dot\lambda,v)
 =-\dot B(\lambda,v)+\dot\sigma\langle\lambda,v\rangle,\qquad
 \langle\dot\lambda,\lambda\rangle=0 .
$$
Here the inner products without pointwise subscripts are in $L^2(g)$. The second equation on the orthogonal complement is uniquely solvable by the positive gap to the second eigenvalue. The equations follow by differentiating the weak problem and its normalization; alternatively the bordered equations have invertible derivative there, which gives differentiability for a $C^1$ path of the forms in operator norm $H^1\to H^{-1}$. For $R(0)=I$, the normalized factor at that time is one, and mean-aligned Hodge recovery gives the actual $X$. A constant spatial rotation has the same property up to the corresponding constant rigid pose.

A finite positive quadrature and a shared scalar basis give small mass and closure matrices by the same bilinear form. A restricted or discretized first eigenvector can change sign and a nearly repeated discrete eigenvalue can make its derivative ill-conditioned. Its Rayleigh value under a floating-point quadrature is a diagnostic. A globally positive scalar trial is available, for example, by a convex combination of positive, constant-summing spatial weights with coefficients bounded away from zero, or by exponentiating a smooth fitted log-scale and renormalizing its actual integral. Such a change requires evaluating the changed form. The spatial model should recover a single global position in a smooth material basis, allowing an additional unconstrained Cartesian correction and matching its initial position exactly in a fixed-initial branch. Its displacement, both spatial derivatives, each principal curvature and each material comparator then belong to that same position; changing the rotation without applying the spatial recovery gives no candidate. A computation may test jointly a range of temporal rotations, spatial positions and labelled movement. An independent all-time metric, diameter, image separation and reach result still needs its own estimates.

## 4. The full curvature of an integrable scale and a convex finite scale fit

There is a simultaneous principal-curvature condition for the same prescribed rotation. In an arbitrary material chart let $X_i=\partial_i X$, $R_i=\partial_iR$, $N_X$ be the consistently oriented normal and $n=RN_X$. Define the symmetric form
$$
 C_{ij}=\left\langle n,\ R X_{ij}+\tfrac12(R_iX_j+R_jX_i)\right\rangle,\qquad
 k_R=\|g^{-1/2}C\,g^{-1/2}\|_{\rm op}.
$$
The normal projection removes the inhomogeneous second-coordinate-change terms, so $C$ and $k_R$ have intrinsic meanings for the given rotation. Whenever $Y_i=\lambda R X_i$ is integrable with $\lambda>0$, direct differentiation gives $n_Y=n$, $g_Y=\lambda^2g$ and $II_Y=\lambda C$. Indeed derivatives of $\lambda$ multiply tangent vectors and have zero normal component. Consequently **both** absolute principal curvatures are at most $1/\tau$ exactly when $\lambda\ge\tau k_R$ pointwise. In particular a fixed rotation admitting an exactly integrable conformal scale within a relative metric tolerance $0\le\eta<1$ must satisfy $\tau k_R\le\sqrt{1+\eta}$ at every point. When a constant dilation is free it is the final scaled multiplier that enters all these inequalities. A contact elsewhere can still reduce reach. A projected position whose differential differs from $\lambda R\,dX$ must use its own second derivatives and normal.

Thus one can minimize the convex quadratic $Q(\ell)$ with the simultaneous linear inequalities
$$
    \max\{\sqrt{1-\eta},\,\tau k_R\}\le\ell\le\sqrt{1+\eta}.
$$
For a fixed scalar basis these inequalities on finitely many actual material labels are affine constraints. Zero continuous curl and the full-domain inequalities give the asserted metric and local curvature conditions. A nonzero numerical minimum over a finite basis and at finite points supplies no obstruction to other rotations or to the original geometric problem.

For position recovery with a finite basis, the integrable first- and second-derivative targets are
$$
 P_i=\ell R X_i,\qquad
 H_{ij}=\ell\big[R X_{ij}+\tfrac12(R_iX_j+R_jX_i)\big]
       +\tfrac12(\ell_iR X_j+\ell_jR X_i).
$$
These are evaluated in the original coordinates, including the scale's two spatial first derivatives. The symmetric targets exist even when the form has nonzero curl. A shared Cartesian position fit can use all five derivative targets, the full previous position, distributed material loads and measured ordered normal partners. Only the fitted position is differentiated to assess its actual metric, normal and curvature. Across a fixed regular seam the quantities are read through one material chart or transformed with their actual derivative rules.

## 5. Free tangent phase for a given oriented normal and two global scalar potentials

The [R758 annular construction](R758-full-depth-symplectic-gauss-disks-and-one-normal-compatibility-equation.md) starts with a signed area-preserving Gauss map. The [R935 phase equations](R935-recovering-the-tangent-phase-of-a-prescribed-Gauss-map.md) treat a fixed metric, the phase on the entire annulus and its periods. Here we retain the conformal structure, allow the local scale and the tangent phase to adjust together and use the topology of the complete sphere. Conformal recovery from a prescribed Gauss map is a classical question. See [D. A. Hoffman and R. Osserman, *The Gauss Map of Surfaces in R³ and R⁴*, 1985](https://doi.org/10.1112/plms/s3-50.1.27). The formulas below give a real global Hodge computation, a two-by-two residual and a curvature comparison for a measured field. They use neither division by mean curvature nor inversion of the Gauss map.

Continue with $N=R N_X$ of Section 4. For a positively oriented material orthonormal frame $E_1,E_2$ let $a_0=dX(E_1)$, $b_0=dX(E_2)$, $a=Ra_0$, $b=Rb_0$. The connection one-forms are $\gamma=b_0\cdot da_0$ and $\gamma_N=b\cdot da$. Their difference is the global one-form
$$
 \zeta=\gamma-\gamma_N=-b\cdot(dR)a_0 .
$$
Rotating the local material frame adds the same phase derivative to both connections. The construction does not assume a global tangent frame. Two smooth rotations lifting the same $N_X$ to the same $N$ differ by a rotation about $N$; its circle-valued relative phase lifts to a real function on the sphere.

Take the Hodge star with $*\theta^1=\theta^2$ in the oriented orthonormal coframe. Since the sphere has no harmonic one-forms, the scalar functions $\psi,u$ of mean zero such that
$$
             \zeta=d\psi-*du
$$
exist and are unique. Equivalently solve the two ordinary weak Poisson equations with right-hand sides $\int\langle\zeta,dv\rangle$ and $-\int\langle\zeta,*dv\rangle$ on mean-zero tests $v$. Orthogonality of exact and coexact forms proves these equations. For $C^{2,\gamma}$ rotation and immersion the data in the gauge-invariant expression for $\zeta$ are $C^{1,\gamma}$ and the potentials are $C^{2,\gamma}$. The weak decomposition itself needs only an $L^2$ one-form. Changing the chosen lift through $\operatorname{Rot}_N(\chi)R$ sends $\zeta$ to $\zeta-d\chi$ and changes $\psi$ by $-\chi$ and a constant. In particular $u$ is intrinsic to $g,N$ up to its additive normalization.

Put
$$
 A_0=e^u\operatorname{Rot}_N(\psi)\,R\,dX,\qquad
 A_1=N\times A_0,\qquad
 A_c=(\cos c)A_0+(\sin c)A_1 .
$$
For every constant $c$, the tangent-plane components of $dA_c$ vanish. To verify the signs, write the rotated frame $P,T$ at phase $\psi+c$. Its connection is $\gamma_N+d\psi$. The coframe identities are $d\theta^1=\gamma\wedge\theta^2$ and $d\theta^2=-\gamma\wedge\theta^1$. Dividing the tangential terms of $d[e^u(P\theta^1+T\theta^2)]$ by $e^u$ gives, in the $P,T$ components,
$$
 du\wedge\theta^1+(\gamma-\gamma_N-d\psi)\wedge\theta^2,\qquad
 du\wedge\theta^2-(\gamma-\gamma_N-d\psi)\wedge\theta^1 .
$$
Both vanish by the Hodge decomposition. Conversely these two scalar equations force that decomposition for the log-scale and the chosen phase. The usual signed structure identity $d\gamma=-K_g\,dA_g$ follows either from the Levi-Civita connection or by differentiating the normal and the two orthonormal vectors in the ambient space. In the same convention $d\gamma_N=-N^*(dA_{\mathbb S^2})$. Hence $\Delta_g u=K_g-J_N$, where $J_N\,dA_g=N^*(dA_{\mathbb S^2})$ and $\Delta=\operatorname{div}\nabla$. These identities hold distributionally at the regularity above. In particular the scale is fixed by the signed Gauss area and the full material structure up to a single constant.

Define two continuous real functions $h_j=N\cdot *_g dA_j$ for $j=0,1$. They can be read from first derivatives of $N$ alone once $A_j$ are known, via $h_j=-\langle dN(E_1),A_j(E_2)\rangle+\langle dN(E_2),A_j(E_1)\rangle$. Let
$$
       S_{ij}=\int_M h_i h_j\,dA_g,\qquad i,j\in\{0,1\}.
$$
The least squared curl of this log-scale and variable phase over the remaining constant phase is exactly $\lambda_{\min}(S)$. A zero eigenvalue yields an exact global position by integrating $A_c$ for a null unit vector $(\cos c,\sin c)$. This immersion is conformal with metric $e^{2u}g$ and has normal $N$. Conversely any globally conformal immersion with this oriented normal has a global relative circle-valued phase, hence a real phase lift. The tangential equations just proved force its derivative and log-scale to agree with the obtained pair up to two constants. Its normal closure then requires that same matrix to have a null vector. Multiplying $A_c$ by a positive constant supplies the independent scale. For a zero eigenvalue, the ambiguity in the constant phase is only a sign: since $A_1=-*A_0$, the exact/coexact spectral estimate for one-forms gives
$$
 \operatorname{tr} S=\|dA_0\|_2^2+\|d^*A_0\|_2^2
 \ \ge\ \gamma_1\|A_0\|_2^2
 \ =\ 2\gamma_1\int_M e^{2u}\,dA_g>0 .
$$
To see the inequality, split each component as $dh+*dk$. Constants are the only scalar zero modes and the sphere has no harmonic one-forms. Apply the scalar eigenfunction estimate from Section 2 to each of $h,k$ and add. Thus a conformal immersion with the same normal, if it exists, is determined up to signed homothety and translation. This argument includes flat points and points where the mean curvature vanishes.

The maximum absolute principal curvature of an exactly recovered immersion equals $e^{-u}\|dN\|_{g,\mathrm{op}}$ for the normalized scale above. This is the Weingarten equation and the fact that the immersion sends $g$-unit vectors to vectors of length $e^u$. For an independent positive global dilation $c_0$, the necessary and locally sufficient conditions for metric error at most $\eta<1$ and both curvature bounds $1/\tau$ are therefore the single interval
$$
  \sup_M e^{-u}\max\{\sqrt{1-\eta},\,\tau\|dN\|_{g,\mathrm{op}}\}
  \ \le\ c_0\ \le\ \inf_M e^{-u}\sqrt{1+\eta}.
$$
This interval applies after exact normal closure. At $\eta=0$ it requires a constant log-scale; ordering of all normal balls still has to be checked on the actual position. For a positive residual, projection gives $\|dY-A_c\|_2^2\le\lambda_{\min}(S)/\gamma_1$ at the best constant phase by the same coexact estimate. Recovered polynomial or spline positions must use their own first and second derivatives. In particular a finite two-function Poisson solve leaves a tangential closure residual and a finite normal matrix alone then misses part of the actual curl. If a continuous time family is sought, choose the phase continuously or fit one smooth common position through the computed target forms. Selecting unrelated eigenvector signs at successive times does not produce a continuous family.

## 6. Smooth material windows for finite normal rotations

For each physical time the finite spherical construction of [R935, Sections 5 and 6](R935-registered-equatorial-Gauss-transport-from-the-whole-waist-to-the-folded-cap.md) lifts a zonal Hamiltonian on the normal sphere and also permits different rotations on the two sides of an inactive material band. An arbitrary smooth material window can overlap the active region. Its effect on the closed-sphere reconstruction is then computable from a scalar one-form.

Take a consistently oriented spatial frame with normal $N$, fix a world unit vector $a$, and put $q=a\cdot N$. For a smooth scalar profile $F$ on $[-1,1]$ and smooth real material function $w$, first rotate the tangent pair about $N$ by $\beta=w(F-qF')$ and then rotate the entire frame about $a$ by $\theta=wF'$. The new normal is $N'=Q_a(\theta)N$. The connection changes by
$$
           d\beta+q\,d\theta=F(q)\,dw .
$$
Indeed after the tangent-plane rotation its connection increases by $d\beta$. During the space-axis rotation the projected angular derivative is $(a\cdot N)d\theta$. This computation is regular at the poles $q=\pm1$. Differentiating the connection identity in distributions, or directly differentiating $Q_a(\theta)N$, gives
$$
      (N')^*\Omega-N^*\Omega=-F'(q)\,dq\wedge dw .
$$
In the sphere coordinates of Section 5 the updated connection source is therefore $\zeta'=\zeta-F(q)dw$. There is no need to smooth a numerically differentiated curvature measure. For composed finite rotations the one-forms add in their actual order with each $q_i=a_i\cdot N_{i-1}$ evaluated at the preceding normal. The shift in log-scale is determined by the coexact part of the sum. In particular each window satisfying $dq\wedge dw=0$ on the active region preserves signed area, and the connection change is then exact on the sphere. Starting from the reference normal, its normalized log-scale stays zero. The branch-supported examples with different constants on material components separated by an inactive band are included in the cited R935 result. A general material window incurs the displayed signed change; its values at two distinct material preimages of the same normal need not coincide.

For a finite two-potential fit in Section 5 the full curl at the best constant phase has a particularly simple decomposition even if the two tangential equations have a nonzero residual. Put $V=*_g dA_0$, $V^\top=V-(V\cdot N)N$. Differentiating $A_1=N\times A_0$ gives the tangent part of $*_g dA_1$ equal to $N\times V^\top$, since both $dN$ and $A_0$ are tangent to $N^\perp$. The squared norm of the tangential curl of $A_c$ is thus $|V^\top|^2$ for every constant $c$. The least full integrated squared curl of the fixed trial functions is exactly $\int|V^\top|^2+\lambda_{\min}(S)$ with the same measure in both terms. A positive quadrature gives the same algebraic relation for its actual samples. Neither this quadrature minimum nor the finite normal rotations prove a global metric or reach bound on a reconstructed position.


## 7. Labelled Hamiltonian motion through a regular parabolic curve

The [signed-curvature transport result](R938-conformal-transport-of-the-common-labelled-signed-curvature-measure.md) controls the conformal factor from the curvature measure. The [angular rotation-field equations](R677-second-order-rotation-field-and-tilt-cokernel-conditions.md) give first and second-order compatibility for a spatial bending. Here a smooth material motion provides a finite normal field, a spatial lift preserving the reference tangent connection, and one remaining scalar closure equation. The construction allows transport *along* the parabolic set. A common map on the target normal sphere is not required.

Take an oriented smooth part of the reference sphere, with Gauss map $n$, area form $dA$, shape operator $S=-dn$ expressed using $dX$, $Jv=n\times v$ on its tangent plane, and $\mu=n^*\Omega=K\,dA$. The following smooth constructions can be made with compact support in such parts, including on a surface with only $C^2$ regularity elsewhere. On the unchanged part use the identity. In particular the argument does not require differentiating the curvature of a $C^2$ piecewise-defined reference across its seams.

For a smooth real $h$ of compact support choose $F=K^2h$ and define $V$ by
$$
    \iota_V dA=2h\,dK+K\,dh .
$$
Then $\iota_V\mu=dF$ even at critical points of $K$. Hence $\mathcal L_V\mu=0$ and the complete material flow $\phi_t$ preserves the signed form. The expression uses no division by $K$. On a regular zero curve, $V$ is tangent to that curve and can be nonzero there. Conversely, locally at such a point let $V$ be *any* smooth field preserving $\mu$. The closed form $\iota_V\mu$ has a local potential $F$ whose differential vanishes along $K=0$. Use coordinates $(r,p)$ with $r=K$. The function $F(0,p)$ is a constant $c$ on the connected arc, and $\partial_rF(0,p)=0$. Taylor's formula with integral remainder gives $F=c+r^2h$ with smooth $h$. Dividing on $r\ne0$ and extending by continuity gives the formula for $\iota_VdA$ above. Constants on different arcs are not required to coincide. If locally $K=r^m k$ with $k$ smooth and nonzero and $r$ a defining coordinate, the analogue is $F=c+r^{m+1}h$: $\iota_VdA=((m+1)h\,dr+r\,dh)/k$. The converse follows by integrating $\partial_rF=r^m k(\iota_VdA)_r$. No regular-zero description is asserted for arbitrary singular zero sets.

Set $N(t,p)=n(\phi_t(p))$. For this autonomous flow, $\partial_t N=dN(V)$ and $N^*\Omega=\mu$. Lift the normal at *each original material label* by a spatial rotation
$$
 R(0,p)=I,\qquad \partial_tR=[W]_\times R,\qquad
 W=N\times\partial_tN+FN .
$$
Thus $Rn=N$. The scalar $F$ is evaluated on the original label and is constant on each trajectory. In any oriented reference frame rotating with $R$, let $e_2=N\times e_1$. Differentiation gives
$$
 \partial_t\langle e_2,d e_1\rangle=N\cdot dW
       =dF-\Omega(\partial_t N,dN)=dF-\iota_V\mu=0.
$$
The lift therefore preserves the actual tangent connection for the entire flow. The prescribed orthonormal tangent-valued one-form $P=R\,dX$ has zero tangential exterior derivative by the reference torsion-free equation. The normalized conformal scale in Section 5 is identically one. In particular, without solving the two Hodge potential equations, set $P_0=P$, $P_1=N\times P$, and define $c_i=N\cdot *_g dP_i$. For any spatially constant angle $\alpha$ the full curl of $P_\alpha=\cos\alpha\,P_0+\sin\alpha\,P_1$ is $N(c_0\cos\alpha+c_1\sin\alpha)$. The least squared curl is the smaller eigenvalue of the $2\times 2$ matrix $\int c_i c_j\,dA$. A zero produces an exact differential on the whole sphere and an isometric immersion by integration. For a time-dependent family the constant phase must be chosen continuously with the required time regularity and with the specified initial differential. This condition and global embedding, displacement and reach are separate from the matrix test. The same construction can be composed in time on a current normal with the same signed area, using its own current frame at the start of the next subinterval.

For the initial derivative with $\alpha=0$ write $W_T=W-Fn$. In positively oriented orthonormal coordinates at a point,
$$
  n\cdot *_g d(W\times dX)
     = \sum_{i=1}^2 \langle e_i,D_{e_i}W\rangle
     = \operatorname{div}_g W_T-(\operatorname{tr}S)F .
$$
Here $W_T=-JSV$ is regular even at $K=0$. At an invertible shape operator $\nabla_g F=KJV$ and $JSJ=-\operatorname{cof}S$ give $W_T=-S^{-1}\nabla_g F$. Thus the normal residual there is
$$
 -\operatorname{div}_g(S^{-1}\nabla_g F)-(\operatorname{tr}S)F .
$$
At a regular parabolic line the expression using $V$ supplies both the field and its weak formulation: test the divergence term by $-\int\langle\nabla_g v,W_T\rangle\,dA$ on the compact support. This form avoids differentiating an inverse singular matrix. Finite fitted normals and discrete material flows do not by themselves satisfy the connection identity for the original surface; an actual globally defined reconstructed position must supply its own two derivatives and its own full geometric measurements.
