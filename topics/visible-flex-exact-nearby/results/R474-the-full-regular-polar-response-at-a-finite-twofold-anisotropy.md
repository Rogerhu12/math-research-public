# R474. The full regular polar response at a finite twofold anisotropy

**Proved.** A smooth rotational metric which is strictly positive at its regular pole admits an actual local twofold polar-cap chart about any fixed strictly positive quadratic with the correct determinant. The chart prescribes the entire mean-free angular normal curvature and returns the mixed curvature and the mean. Shrinking the cut gives the linear response below on all even angular modes. Its preconditioned inverse in the absolute Fourier norm is less than $1.205$ at every normalized pole anisotropy $|d|\le .08$. This covers both limiting tensors suggested by the archived 18-mode trial. It supplies the regular-cap condition at a nonumbilic pole. The cap in this result has positive curvature at its center. Matching both such caps through the intervening mixed-type sphere and inserting a flat grip at a nonumbilic pole remain distinct problems.

## The genuine finite-radius cap and its limit

Use circumferential radius $r=w$, the meridian oriented outward from the pole, $u=w_s$, $\rho=(1-u^2)^{1/2}$, $k=w^2K$, $Q=w\,\mathrm{II}(e_\theta,e_\theta)$ and $P=w\,\mathrm{II}(e_s,e_\theta)$. Choose the sign of the local normal to give a positive second form. Let $K_0=K(0)>0$ and $H_0=\sqrt{K_0}$. On the unit Cartesian disk put
$$
 h=\sqrt{1+d^2},\qquad
 v_0(x,y)=\tfrac12((h-d)x^2+(h+d)y^2).
$$
At a cut $r=R$ rescale the material coordinates by $R$ and the polar height by $H_0R^2$, fixing its additive constant. In these coordinates $g(R\,\cdot)=I+O(R^2)$ with its requisite fixed derivatives, the physical gradient of the height is $O(R)$, and the normalized Darboux equation tends to $\det D^2v=1$. Indeed the exact equation is $\det_g\nabla_g^2z=K(1-|\nabla_g z|^2)$; its coefficients, their derivatives on bounded sets and the Christoffel terms converge on the closed unit disk, the latter at order $R^2$ after the rescaling. At $R=0$ the Dirichlet solution for the boundary trace of $v_0$ is exactly $v_0$. Its Dirichlet linearization is
$$
 L=(h+d)\partial_{xx}+(h-d)\partial_{yy}.
$$
It is strictly elliptic. The Dirichlet inverse on the *fixed* disk and the ordinary implicit-function theorem in $C^{m,\alpha}$, with $m\ge4$, give actual positive solutions for all boundary heights $v_0+f$ in one neighborhood as $R\downarrow0$. The solutions and their boundary response are continuously differentiable jointly in the parameter and boundary data. For smooth input they are smooth at the center in Cartesian coordinates. Reflection in both axes follows by local uniqueness. Developing $g-dz^2$ on the simply connected disk gives the true isometric immersion, embedded for small $R$ as its development is $C^1$-close to the unit planar disk after scaling. There is no terminal Robin condition in this argument.

Write $q=Q/\rho$ and $p=P/\rho$. The limiting positive quadratic has
$$
 q_0=h+d\cos2\theta,\qquad p_0=d\sin2\theta,\qquad
 s_0=h-d\cos2\theta .
$$
Here $s=(P^2+k)/(Q\rho)$ denotes the normalized meridian second form. In an orientation pointing toward the pole, reverse the sign of $p$ to use an outward chart. The ratio $\rho/R\to H_0$ follows from $(u^2)_r=-2rK$. The finite-radius curvature rows are smooth functions of the boundary two-jet and the metric, and tend in the stated fixed norms to the Euclidean directional Hessians.

## The complete elliptic transmission

For even $f=\sum_{n=2,4,\ldots} f_n\cos n\theta$ let $H_f$ be its regular $L$-harmonic extension to the unit disk. Put $t=d/(1+h)$. The increasing-radius **conormal** derivative of $H_f$ is
$$
 T_d f=\sum_{n=2,4,\ldots}n\frac{1-t^n}{1+t^n} f_n\cos n\theta .
$$
The sine modes have the reciprocal ratio. To verify this, set $X=x/\sqrt{h+d}$, $Y=y/\sqrt{h-d}$. The disk becomes an ellipse of semiaxes $a,b$, with $ab=1$. Put its major axis first, using a quarter-turn if necessary. With confocal coordinates $X=c\cosh\mu\cos\theta$, $Y=c\sinh\mu\sin\theta$ its boundary has $e^{-2\mu_0}=(a-b)/(a+b)=|t|$. A cosine mode extends by $\cosh(n\mu)/\cosh(n\mu_0)$ times its angular cosine, and a sine by the corresponding $\sinh$ ratio. These are real and imaginary parts of harmonic polynomials in $X+iY$, hence regular across the focal segment. The original conormal times the unit-circle angle measure equals $\partial_\mu H_f\,d\theta$ by the Dirichlet energy change of variables; the two semiaxes have product one. All the cosine and sine frequencies used here are even, so the axis interchange preserves each of their separate subspaces and the multiplier formulas. The isotropic case follows by a limit. On the exterior ellipse, each mean-free finite-energy mode decays as $e^{-n(\mu-\mu_0)}$. Its increasing-radius conormal is exactly $-|D_\theta|f$ on both parity classes. This last assertion concerns the infinite scaled exterior and leaves its constant separately normalized.

The ordinary radial derivative and the two limiting physical rows are therefore
$$
 B_d f=\frac{T_d f+p_0 f'}{q_0},\qquad
 \mathcal Q_d f=f''+B_df,\qquad
 \mathcal P_d f=(B_df)'-f'.
 \tag{1}
$$
Indeed the conormal coefficients of $L$ in the polar frame are $(q_0,-p_0)$, and the two Hessian components on $r=1$ are $f''+\partial_rH_f$ and $\partial_\theta\partial_rH_f-f'$. The complete Jacobi graph on a prescribed mean-free angular input $g$ is $\mathcal P_d(\Pi\mathcal Q_d)^{-1}g$ together with $\langle\mathcal Q_d(\Pi\mathcal Q_d)^{-1}g\rangle$. Here $\Pi$ removes the constant; the input height constant is fixed too.

For the explicit bound take the full two-sided absolute Fourier norm $\|\cdot\|_{\mathcal A}$. Let $e=|t|$, $a=2e/(1-e)$ and $b=2e^2/(1-e^2)$. The Poisson kernel for $1/q_0$ and its sine companion $p_0/q_0$ give
$$
 \|1/q_0-1\|_{\mathcal A}=\|p_0/q_0\|_{\mathcal A}=a .
$$
Also $\|(T_d-|D|)f\|_{\mathcal A}\le b\||D|f\|_{\mathcal A}$. At the origin the preconditioner $Nf=f''+|D|f$ has multiplier $-n(n-1)$, so $\||D|f\|_{\mathcal A}\le\|Nf\|_{\mathcal A}$. Equation (1) yields
$$
 \|(\Pi\mathcal Q_d-N)N^{-1}\|_{\mathcal A\to\mathcal A}
 \le C_d=2a+(1+a)b.
$$
For $|d|\le .08$, $e<.04$, giving $C_d<.171$ directly, and using $e\le .08/(1+\sqrt{1+.08^2})$ gives $C_d<.16986$ and $(1-C_d)^{-1}<1.205$. This is a bound for the entire preconditioned limiting operator, including the second mode. In fixed Hölder or angular Sobolev spaces the order-two principal part of $\Pi\mathcal Q_d$ is $\partial_\theta^2$; (1) has only order-one remaining terms. The compact perturbation has index zero. A kernel element bootstraps by (1) to be smooth, hence vanishes by the absolute Fourier estimate. This gives the claimed fixed-norm isomorphism throughout this explicit anisotropy range. For every fixed positive quadratic beyond that range the Dirichlet-height chart still follows from strict ellipticity; one may also establish invertibility of the curvature chart as follows.

If $\mathcal Q_d f$ is a constant $c$, the variation $H_f$ is an $L$-harmonic function whose Euclidean Hessian obeys $\mathrm{Hess}\,H_f(e_\theta,e_\theta)=c$ at the boundary. Let $U$ be the transformed harmonic function in the ellipse, $G=U_{XX}-iU_{XY}$ its holomorphic Hessian, and $T=(-a\sin\theta,b\cos\theta)$ the transformed original unit tangent in semiaxis coordinates. The boundary condition reads $\mathrm{Re}(G(T_X+iT_Y)^2)=c$. Choose an orientation-preserving conformal disk map $\zeta\mapsto Z(\zeta)$ onto the ellipse. The analytic Jordan boundary gives an analytic extension with nonvanishing derivative at the circle, by Schwarz reflection in local analytic boundary coordinates. The tangent is a positive scalar multiple of $i\zeta Z'(\zeta)$. Thus the real part of $-\zeta^2Z'(\zeta)^2G(Z(\zeta))$ has the sign of $c$ everywhere on the boundary, while its value at zero vanishes. The mean-value property forces $c=0$. The maximum principle then gives identically vanishing real part, and the value at zero gives identically vanishing holomorphic function. Hence $U$ is affine. The axial reflections and the additive normalization eliminate the affine variations. Index zero proves the unrestricted limiting curvature-chart assertion. Continuity of the *actual* finite-radius Dirichlet response and the inverse-function theorem now give a true regular $q^\circ\mapsto(p,\langle q\rangle)$ cap chart about the fixed finite quadratic for sufficiently small positive $R$. The quantitative norm above is a limiting estimate; the permitted fixed finite $R$ and the size of its nonlinear prescribed-data ball are not assigned numerical values here.

## The first physical cut correction

For a smooth twofold pole, write
$$
 K=K_0+K_2r^2+O(r^4),\qquad
 u=1+u_2r^2+O(r^4),\qquad c=k/\rho^2=1+c_2r^2+O(r^4).
$$
Thus $u_2=-K_0/2$ and $c_2=K_2/(2K_0)$. In the outward conformal coordinate $\partial_\tau=ur\partial_r$, exact Codazzi and Gauss are
$$
 q_\tau=p_\theta+u(s-cq),\qquad
 p_\tau=s_\theta-u(1+c)p,\qquad qs-p^2=c.
$$
Set $q=q_0+r^2X+O(r^4)$, $p=p_0+r^2Y+O(r^4)$, $s=s_0+r^2Z+O(r^4)$. Smooth twofold symmetry implies $X,Z$ have only cosine indices $0,2,4$ and $Y$ only sine indices $2,4$: in Cartesian material coordinates the second form is an even smooth tensor, and its quadratic Taylor polynomial before the two polar-frame contractions has degree two. The metric and the normalizing factor are radial to the needed order. The three resulting identities are
$$
 3X=Y_\theta+Z-c_2q_0+u_2(s_0-q_0),\quad
 4Y=Z_\theta-(c_2+2u_2)p_0,\quad
 q_0Z+s_0X-2p_0Y=c_2 .
$$
Comparison of the fourth harmonics gives $Y_4=X_4=-Z_4$. The second harmonics of the first two equations give $X_2=-(c_2+2u_2)d/2$. The constant and second rows of Gauss give $4hX_0=2dY_2-c_2d^2$ and $Y_2=d(X_0-X_4)/h-u_2d$. Therefore, with $q_n,p_n$ the actual angular coefficients at radius $r$,
$$
 p_2-q_2=
 \frac{d}{2+d^2}\big[(c_2-u_2d^2)r^2-2h q_4\big]+O(r^4),
 \qquad p_4-q_4=O(r^4).
 \tag{2}
$$
All higher modes are $O(r^4)$ in each fixed smooth norm. For use at a measured cut one may replace $d$ by $q_2$, $h$ by $\sqrt{1+q_2^2}$ and $(c_2-u_2d^2)r^2$ by $c-1-(u-1)q_2^2$ in (2) with the same order of remainder.

## The two actual trial cut inputs

The [small observer](../notes/2026-12-06-e68bc6c3-twofold-polar-transmission-observer.mjs) reads the previously archived 18-mode field at $\epsilon=.665$ and $\gamma=.7960793578891888$. It evaluates the new correction without running a full nonlinear solve. These are floating observations about the stored trial.

| Outward pole at the material cut | $w$ | $q_2$ | $q_4$ | Leading outward $p_2-q_2$ in (2) | $C_d$ with the observed $q_2$ |
|---|---:|---:|---:|---:|---:|
| Start | .00822974705 | .07533425350 | $1.4230069\,10^{-6}$ | $-1.47189\,10^{-6}$ | .159391 |
| End | .01239911580 | .00853196934 | $5.7057\,10^{-10}$ | $-3.6394381\,10^{-8}$ | .017174 |

The end has the opposite material meridian orientation. This table gives the leading regular correction for comparison with its finite-cut trial. The coefficient of the $O(r^4)$ error for those two archived data sets has not been bounded here. The entire polar disk and its analytic boundary response still have to be incorporated into an effective full-sphere inverse, and the flat-grip issue at a finite nonzero twofold anisotropy is separate.
