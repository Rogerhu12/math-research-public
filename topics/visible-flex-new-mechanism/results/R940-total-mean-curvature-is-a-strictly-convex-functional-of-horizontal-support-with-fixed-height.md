# Total mean curvature and the time dependence of horizontal support

For the actual horizontally convex mirrored sphere there is an explicit global necessary invariant. It shows why an affine physical support path is too restrictive for an exact smooth isometric motion. It also gives two concrete scalar equations for a nonlinear physical continuation.

This result uses $z'(u)>0$ on the open upper cap, regular poles, and a horizontal mirror waist. Its isometric-motion consequence assumes a time-differentiable material isometry. In particular it applies to the smooth time-dependent area-potential construction under its regular-flow hypotheses. It does not assert an obstruction to every possible merely continuous choice of isometries.

## The complete physical integral

Write
$$
 X=h\,n+h_a\,d+z\,e_z,\qquad
 \rho=h+h_{aa}>0,\qquad
 w=(z_u^2+h_u^2)^{1/2},\qquad
 \beta=\arctan(h_u/z_u).
$$
The outward normal on the upper cap is
$$
 N=(z_u n-h_u e_z)/w.
$$
Use the convention $\mathrm{II}_{ij}=-N\cdot X_{ij}$. Then
$$
 \begin{gathered}
 g_{aa}=\rho^2,\quad g_{au}=\rho h_{ua},\quad
 \det g=\rho^2w^2,\\
 \mathrm{II}_{aa}=\rho z_u/w,\quad
 \mathrm{II}_{au}=0,\quad
 \mathrm{II}_{uu}=-w\beta_u.
 \end{gathered}
$$
Consequently
$$
 (\kappa_1+\kappa_2)dA
  =\left(z_u+h_{ua}\beta_a-\rho\beta_u\right)\,da\,du.
$$
Angular integration by parts gives
$$
 \int h_{ua}\beta_a\,da=-\int h_{uaa}\beta\,da,
$$
and $\rho_u=h_u+h_{uaa}$. Hence the angularly integrated last two terms are
$$
 -\partial_u\int\rho\beta\,da+\int h_u\beta\,da.
$$
The boundary term vanishes. At the waist $h_u=0$, so $\beta=0$. At a regular pole $\rho\to0$ and $|\beta|\le\pi/2$. With $z(0)=0$ and $z(1)=H$, the **entire mirrored closed sphere** satisfies
$$
 \boxed{\mathcal M[h]
  :=\int_M\frac{\kappa_1+\kappa_2}{2}\,dA
  =2\pi H+\int_0^1\int_0^{2\pi}
          h_u\arctan(h_u/z_u)\,da\,du.}
$$
The factor two from the reflected cap cancels the factor one half in mean curvature. No surface strip or extra cylindrical piece is being omitted.

## Strict convexity and its precise consequence

For fixed $b>0$,
$$
 \frac{d^2}{dq^2}\bigl(q\arctan(q/b)\bigr)
    =\frac{2b^3}{(b^2+q^2)^2}>0.
$$
Thus $\mathcal M$ is strictly convex in $h_u$ when the height function is fixed. For $h_t=(1-t)h_0+th_1$,
$$
 \frac{d^2}{dt^2}\mathcal M[h_t]
 =\int\frac{2z_u^3\,(\partial_u(h_1-h_0))^2}
                {(z_u^2+h_{t,u}^2)^2}\,da\,du.
$$
This is positive unless $\partial_u(h_1-h_0)=0$ throughout the cap. Equality means the support difference is independent of $u$. A regular pole allows only its first angular harmonics, corresponding to a whole-surface horizontal translation. In the implemented class the pole projection is fixed, so equality requires $h_1=h_0$.

The smooth Schläfli variation identity makes $\mathcal M$ constant under a time-differentiable isometric motion of a closed surface. Tangential changes of material coordinates do not change the integral. Therefore a nonconstant affine support path in this fixed-height class cannot be such an exact motion. The necessary condition concerns the complete physical surface, even though its material scalar coordinate is allowed to vary with time.

The strictness requires the stated positive height derivative. An open horizontal planar annulus has $z_u=0$ and contributes the function $\pi|h_u|/2$. The strict-convexity conclusion cannot be extended to that region by the same argument.

This explains a restriction of the two-endpoint physical-support trial space. The previously proved embedded moving spheres and their reach and displacement bounds remain valid geometric objects. This theorem does not supply a numerical lower error bound for a single approximate common metric.

## Two scalar physical corrections

The scalar pole value in the area-potential model equals the upper-cap area divided by $2\pi$. Define
$$
 F_1(h)=\frac1{2\pi}\int\rho w\,da\,du,\qquad
 F_2(h)=\frac{\mathcal M[h]}{2\pi}.
$$
Their differentials for a true support variation $b$ are
$$
 \begin{split}
 dF_1[b]&=\frac1{2\pi}\int
       \left((b+b_{aa})w+\rho\,\frac{h_u b_u}{w}\right)\,da\,du,\\
 dF_2[b]&=\frac1{2\pi}\int
       \left(\arctan\frac{h_u}{z_u}
                  +\frac{h_u z_u}{z_u^2+h_u^2}\right)b_u\,da\,du.
 \end{split}
$$
Take two support variations $b_1,b_2$ which vanish with their required endpoint jets. For a provisional support $h^{\rm base}_t$, solve
$$
 h_t=h^{\rm base}_t+\lambda_1(t)b_1+\lambda_2(t)b_2,\qquad
 F_1(h_t)=A,\quad F_2(h_t)=S
$$
with shared scalar targets $A,S$. Wherever the actual $2\times2$ derivative matrix
$$
 J=(dF_i[b_j])_{i,j=1,2}
$$
is invertible, the implicit function theorem supplies a genuine nonlinear time path. The two variations and a validated root branch must be chosen on the actual surface.

For numerical continuation let $B$ be the two-column coefficient matrix and $D_hF$ the two functional gradients. The exact derivative of the corrected physical coefficients is
$$
 dh=\left(I-BJ^{-1}D_hF\right)\,dh^{\rm base}
       +BJ^{-1}\binom{dA}{dS}.
$$
This derivative can be composed with the complete Cartesian Hessian and geometry Jacobians. Its extra contribution has rank at most two. The common tensor equations and every geometric condition still have to be solved and checked for this corrected physical family. Enforcing the two global integrals is a necessary reduction and does not by itself make the motion isometric.

## Extension to finite polynomial time bases

The same obstruction applies to any finite-degree polynomial physical support path with the following mild endpoint control. Write
$$
 h_{t,u}=p_0+\sum_{j=1}^m t^j p_j.
$$
Assume $z_u>0$ almost everywhere, $p_0,z_u$ are integrable, and every time-varying coefficient $p_j/z_u$ is bounded. The implemented clamped pole fields satisfy this condition. Their varying $h_u$ coefficients vanish quadratically at the pole, while $z_u$ vanishes linearly.

The formula for $\mathcal M$ defines a real-analytic function of every real $t$, even outside the interval where the polynomial surface remains embedded or horizontally convex. This analytic extension only uses the scalar integral. Near any real $t_0$, a sufficiently small complex disk makes
$$
 |\operatorname{Im}p(t,a,u)|<z_u(a,u)/2.
$$
The principal branch of $\arctan(p/z_u)$ is holomorphic and uniformly bounded in this strip. The integrand is dominated by a constant multiple of $|p_0|+z_u$, which is integrable. Integration therefore preserves holomorphy locally.

If $\mathcal M$ were constant on a nonempty time interval, it would be constant on the entire real line. For its highest nonzero coefficient $p_m$, dominated convergence instead gives
$$
 \lim_{|t|\to\infty}
 \frac{\mathcal M[h_t]}{|t|^m}
 =\frac{\pi}{2}\int |p_m|\,da\,du>0.
$$
Indeed $p\arctan(p/z_u)$ behaves as $\pi|p|/2$, and the normalized integrand is dominated by the integrable sum of the coefficient magnitudes. This contradicts constancy.

The argument applies on each nonempty interval of a finite piecewise-polynomial time basis. Thus increasing the finite polynomial degree of the physical support does not remove the exact-motion obstruction in this class. It remains subject to the stated Schläfli time-regularity hypothesis. It does not give a specified finite-error lower bound or forbid polynomial approximation of a genuinely nonlinear motion to a chosen positive tolerance. The implicit two-functional correction above changes the physical path itself and supplies the required nonlinear time dependence wherever its root branch is regular.

