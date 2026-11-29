# R909. A space–time enclosure of the signed rolling area from the six Cartesian jets of a closed shell

A continuous motion in the strong spatial \(C^2\) topology admits a unique full forward and backward rolling sweep on each marked crossing. This holds for the *induced* metrics of the actual Cartesian immersions. Their Christoffel symbols can be merely continuous. A uniform derivative bound for the smooth approximating flows comes from Gaussian curvature, which uses only the given two-jets. It gives uniqueness in the limit and prevents a loss of spatial derivatives in the estimate of the area ratio.

Below, bounds on ordinary Cartesian jets and their joint space–time oscillations give an explicit modulus for the signed area \(r\) of the rolling labels of R900/R904. The estimate works over every angle and every phase. It also converts true cell masses or pointwise interval observations into a uniform Gram bound. Finer enclosures shrink to the actual residual under stated convergence conditions. The fixed geometry, seed defects, registration repairs and true returns have separate costs.

## Geometry, norms and the time variable

Use the actual material torus with periodic coordinates \(x,q\) and its flat coordinate distance. The two periods may have different lengths. Write \(F_t\) for the same physical field at every evaluation and \(g=F_0^*e,\ h_t=F_t^*e\). The parameter \(t\) belongs to a compact interval. Assume \(t\mapsto F_t\) is continuous into \(C^2\) and all the \(F_t\) are immersions. No time derivative is used. The full target torus is available even when a ray exits the corresponding lip. For a covering by charts one must use the actual coordinate transitions and bound their derivatives. The present torus uses periodic translates of one chart. No normal injectivity is required for the equations on material space.

Take \(u=\partial_x,\ v=\partial_q\), \(a=|u|_g,\ w=\Omega_g(u,v)/a,\ D=aw,\ T_0=u/a\). Here \(J\) is positive rotation and \(\Omega(U,V)=\langle JU,V\rangle\). In this frame let \(\omega_i=\langle\nabla_iT_0,JT_0\rangle\) and write \(\omega=\omega_x\). Use the same adapted frame at a target label for its own metric. Let \(L\) be an upper bound on the coordinate length of either sweep, and \(a_*\ge\sup a\).

The actual seed below lies at the identical material label on a rim \(x=x_0\), with the oriented plane isometry \(P_0\) sending the angular unit vector of \(g\) to that of \(h_t\). This includes the identity on a common open collar. A different identified seed loop requires its actual position, frame and angular-connection moduli in place of the seed estimates below. Throughout, the raw target label and parallel isometry are defined by
\[
                     Y_x=Pu,\qquad \nabla_xP=0 .
\]
The actual relative signed area is \(r=\Omega_h(Y_x,Y_q)/D\). In particular the time variable labels independent target metrics relative to one true \(g\). A second fitted metric or a phase-dependent relabelling in \(g\) would change the data of this estimate.

## A chart bound for both flows without differentiating a Christoffel symbol

For a smooth pair of fields fix the source path and vary only the initial target position and the initial frame angle. Put \(\zeta=\delta Y\) and \(\nabla_\delta P=bJ_hP\). Torsion freeness and curvature give the intrinsic variational equations
\[
             \nabla_x\zeta=bJ_hPu,\qquad b_x=-K_h\Omega_h(Pu,\zeta).
\tag{1}
\]
They are the homogeneous target-state variation of the rolling equations of R900. For any constant \(\lambda>0\) and \(Z=(\zeta,b/\lambda)\), differentiating \(|Z|^2\) gives
\[
  \big| (|Z|^2)' \big|
    =2\big|a(\lambda-K_h/\lambda)\langle\zeta,J_h PT_0\rangle(b/\lambda)\big|
    \le a|\lambda-K_h/\lambda|\,|Z|^2.
\]
Thus the norm of the intrinsic derivative between any two ends of the path is at most
\[
          E=\exp\{\tfrac12La_* (\lambda+K_*/\lambda)\},\qquad
          K_*\ge\sup |K_h|,\ |K_g|.
\tag{2}
\]
The same bound applies when the integration direction is reversed, since the estimate used the absolute value of the energy derivative. Compactness, the true speed bound and periodicity make the smooth flows complete over this crossing.

For explicit chart constants fix \(U,H,\beta>0\) such that, at every material point and phase,
\[
        |F_i|\le U,\qquad |F_{ij}|\le H,\qquad
        |F_x\times F_q|\ge\beta.
\]
Bounds for each Cartesian vector are Euclidean. Let
\[
 \ell=\beta/U,\quad \sigma=\beta/(\sqrt2 U),\quad
 O=\sqrt2 H/\ell,\quad D_* = U^2 .
\]
For either physical metric its radial speed, angular speed and transverse length are at least \(\ell\); the least coordinate singular value of \(dF\) is at least \(\sigma\). One can always use \(a_*=U,\ K_*=2H^2/\beta^2\); sharper certified actual bounds are advantageous. With \(T=F_x/|F_x|\) at that physical point and \(n=(F_x\times F_q)/|F_x\times F_q|\), the connection form is \(\omega_i=F_{xi}\cdot(n\times T)/|F_x|\). Hence \(|\omega_i|\le H/\ell,\ |\omega|_{\rm flat}\le O\) for the entire one-form. In this paragraph the last norm means the full pair of coordinate components.

Write the full state as \((y,\theta)\) on a lift, with \(\theta\) the angle of \(PT_0\) in the target's adapted frame. In a variation of initial target state with fixed source and metrics the scalar in (1) is
\(b=\delta\theta+\omega_h(\delta y)\). Conversely, \(\delta\theta=b-\omega_h(\delta y)\). The factors converting the Euclidean coordinate norm to the intrinsic scaled norm and back are bounded respectively by
\[
  C_{\rm in}=\sqrt2 U+(1+O)/\lambda,\qquad
  C_{\rm out}=\lambda+(1+O)/\sigma .
\]
Indeed \(|\zeta|_h\le\sqrt2 U|\delta y|\), \(|\delta y|\le|\zeta|_h/\sigma\), and \(|\omega_h(\delta y)|\le O|\delta y|\). Thus
\[
                  C_{\rm flow}=C_{\rm out} E C_{\rm in}
\tag{3}
\]
bounds the coordinate derivative, in either direction and for *every* initial state. This estimate uses the true spin-connection bound to convert the target-state angle. Replacing the covariant scalar by the coordinate angle derivative would discard a term at both ends of every crossing.

In the target adapted frame the coordinates-to-components matrix and the chart ODE are
\[
 L_h=\begin{pmatrix}a_h&m_h\\0&w_h\end{pmatrix},\qquad
 m_h=F_q\cdot F_x/|F_x|,\qquad
 y'=a L_h^{-1}(\cos\theta,\sin\theta)^T,\qquad
 \theta'=\omega_g(u)-\omega_h(y').
\tag{4}
\]
All target coefficients on the right are at \(y\). For merely \(C^2\) Cartesian fields these right sides \(V\) are continuous. Smooth each *Cartesian field* by spatial convolution in periodic coordinates. A compact continuous family converges uniformly in the spatial two-jets, retaining any slightly relaxed upper and lower immersion bounds. In particular its induced connections converge uniformly, and its Gaussian curvatures converge uniformly by the extrinsic Gauss formula. The smooth flows have common bounds (2)–(3), with slightly relaxed constants tending to the stated ones.

For a fixed ray let \(\Phi_n(x,s,z)\) be the smooth two-ended coordinate propagator from a state \(z\) at \(s\). If \(z(s)\) is any \(C^1\) solution of the limiting continuous ODE, the endpoint identity
\[
 \frac{d}{ds}\Phi_n(x,s,z(s))
       =D_z\Phi_n(x,s,z(s))\,[z'(s)-V_n(s,z(s))]
\tag{5}
\]
holds for forward and backward times, using lifts along the curve. Existence of the limit solution follows, for example, from uniform speed bounds and compactness along a subsequence of smooth solutions with the given initial states. Integrating (5) shows that *any* limiting solution with that initial state is within \(C_{\rm flow} L\|V-V_n\|_\infty+o(1)\) of the same smooth flow. This proves uniqueness and uniform convergence. Formula (3) passes to a Lipschitz bound in the initial coordinate state for the limiting flow. The same argument for a piecewise \(C^1\) approximate trajectory bounds the endpoint discrepancy by \(C_{\rm flow}\) times its initial distance plus \(C_{\rm flow}\int|z'-V(s,z)|\,ds\), in the chosen lifted chart. This is a stability statement for these induced rolling equations. General continuous vector fields have no such uniform smooth-flow estimate.

## Explicit increments from physical first and second derivatives

Let \(\nu_j(d,e)\) bound the Euclidean variation of each order-\(j\) Cartesian derivative, \(j=1,2\), at material coordinates within flat distance \(d\) and phases within \(e\). Use joint nondecreasing bounds vanishing at \((0,0)\), over the whole true field, including the initially represented surface. With one phase fixed, one may use its sharper spatial bounds. The following table gives absolute increments from \(u_1=\nu_1(d,e)\), \(u_2=\nu_2(d,e)\). Each expression is a function of these arguments. A subscript on \({\cal D},{\cal N},\ldots\) below never denotes spatial differentiation.
\[
\begin{array}{ll}
 {\cal D}=2Uu_1 &\text{area density } |F_x\times F_q|,\\
 {\cal N}=4Uu_1/\beta &\text{surface unit normal},\\
 {\cal T}=2u_1/\ell &\text{either }F_i/|F_i|,\\
 {\cal W}={\cal D}/\ell+D_*u_1/\ell^2 &\text{transverse length }w,\\
 {\cal P}=u_1+U{\cal T} &\text{component }m=F_q\cdot T,\\
 {\cal L}=u_1+{\cal P}+{\cal W} &\text{matrix }L_h,\\
 {\cal V}=({\cal P}+{\cal W}+u_1)/\ell
                 &\text{unit angular components }(m,w)/|F_q|,\\
 {\cal O}=(u_2+H({\cal N}+{\cal T}))/\ell+Hu_1/\ell^2
                 &\text{each connection component and angular rim turn},\\
 {\cal K}=4H(u_2+H{\cal N})/\beta^2+4H^2{\cal D}/\beta^3
                 &\text{Gaussian curvature}.
\end{array}                                                       \tag{6}
\]
For example the first line follows by expanding the difference of cross products. Unit normalization costs at most twice the raw vector difference divided by the positive denominator floor. The matrix increment implies \(\|\Delta L^{-1}\|\le {\cal L}/\sigma^2\). The unit angular components use \(\sqrt{m^2+w^2}=|F_q|\); in comparing \((m,w)/|F_q|\) the denominator difference accordingly costs only \(u_1/\ell\). The rim turn per unit \(q\) is \(k_{\rm rim}=F_{qq}\cdot(n\times F_q/|F_q|)/|F_q|\), with the same increment formula \({\cal O}\). The physical second form coefficients have differences at most \(u_2+H{\cal N}\). Expand their determinant for \(\Delta K\) and use the derivative bound \(2/\beta^3\) for the reciprocal squared area density. Every expression in (6) vanishes for zero increments.

At a fixed source ray compare \(t,t'\), retaining the true reference source. In (4) at the *same chart state* put \(u_j=\nu_j(0,e)\), \(e=|t-t'|\). The change of \(V\) is bounded by
\[
        B_t=(1+O)a_*{\cal L}/\sigma^2
                    + a_*\sqrt2{\cal O}/\sigma .
\]
For the angular seed angle \(\theta_0\) the target angular-unit components have positive second component. The difference of their angle in this upper half circle is bounded by \((\pi/2){\cal V}\) by the chord formula. The source contribution cancels; the target rim has the identical prescribed label at the two phases. Applying (5) with the two true metrics, by smooth approximation as above, gives the actual target positional and lifted-frame state drift
\[
           \Lambda_t(e)= C_{\rm flow}
                    [(\pi/2){\cal V}+ L B_t] .
\tag{7}
\]
This comparison uses elapsed parameter distance only in the supplied two-jet moduli; a motion with arbitrarily slow or irregular time parametrization is allowed.

## The angular derivative and its closed space–time system

In the raw target rolling frame \(T=PT_0,\ J_hT\), let
\[
  A=Y_q-Pv=pT+zJ_hT,\qquad \nabla_qP=bJ_hP,\qquad
  X=(p,z,b/\lambda),\qquad r=1+z/w .
\]
For smooth fields the true commutator system of R900 is
\[
 p'=\omega z,\qquad z'= a\lambda X_3-\omega p,\qquad
 X_3'= -a K_h(Y)z/\lambda - D\,[K_h(Y)-K_g]/\lambda .
\tag{8}
\]
Indeed \(\nabla_x A=bJ_hPu\), \(\nabla_xT=\omega J_hT\), and
\(b'=K_g D-K_h(Y)(D+az)\). This derivation fixes all signs for reversed as well as forward crossings, with \(x\) still the original oriented coordinate. The skew \(p,z\) block drops from the squared norm. The homogeneous evolution in (8) therefore has bound (2) for every subinterval in either direction.

The true initial data for the angular-matching seed are particularly simple. Let \(\ell_q=|F_q|\), and \(\widehat v_g\) denote the two components of the angular unit vector of \(g\) in its adapted frame. Then
\[
       (p_0,z_0)=(\ell_{q,h}-\ell_{q,g})\,\widehat v_g,\qquad
       b_0=k_{{\rm rim},h}-k_{{\rm rim},g}.                            \tag{9}
\]
For the second identity differentiate \(P_0\widehat v_g=\widehat v_h\) along the actual seed, keeping the rotations of both normalized rim tangents. For the smooth approximants in (5), \(Y_n,\theta_n\) already converge uniformly; data (9) and the coefficients of (8) then also converge uniformly by the actual two-jet convergence. Uniform dependence for the linear system gives \(X_n\to X\). Consequently \(Y_{n,q}=P_nv+A_n\) converges uniformly in coordinates, and so does
\[
 \theta_{n,q}=b_n-\omega_{h_n}(Y_{n,q})+\omega_{g_n}(v).
\]
Together with (4), integration of coordinate derivatives on rectangles proves that the limiting state is \(C^1\) in its two spatial labels, with continuous dependence on time in this topology. Its derivatives satisfy precisely (8) and (9), including at any previously introduced spatial patch boundary where the physical field is \(C^2\). At exact \(A=0\), \(dY=P\) in these coordinates. Since the two metric frames and the state are \(C^1\), this gives \(Y\in C^2\). An approximate raw sweep need only be \(C^1\); a required \(C^2\) final registration needs its own representation and error.

Let \(S_0\) bound \(|X_0|\) globally. Formula (9), for example, permits
\[
 S_0=\sqrt{(2U)^2+(2H/(\ell\lambda))^2},\qquad
 X_* = E\,[S_0+2 L D_*K_*/\lambda].
\tag{10}
\]
Integral variation of constants in (8) gives \(\sup|X|\le X_*\). One may insert smaller actual seed bounds and smaller actual bounds on \(D|K_h(Y)-K_g|\). In particular \(|Y_q|_{\rm flat}\le (U+X_*)/\sigma=:\Lambda_q\). This is an estimate for the *rolling label*, evaluated at its real target coordinates, even if it has not been shown globally one-to-one. For source rays at angles separated by \(d_q\) and phases separated by \(e\), at the same \(x\) their target coordinate separation is at most
\[
                   d_Y=\Lambda_q d_q+\Lambda_t(e).                    \tag{11}
\]
Periodic angles are compared on appropriate lifts or by the shorter material path. If the bound exceeds the diameter of the target torus, the global two-jet oscillations still apply.

Use superscripts \(g,h,b\) on the functions of (6) to indicate their input increments
\[
  u_j^g=\nu_j(d_q,0),\qquad u_j^h=\nu_j(d_Y,e),\qquad
  u_j^b=\nu_j(d_q,e).
\]
These three estimates have different arguments: the reference source remains at its own label, the target curvature lies at the rolling label, and the target seed is at the unrolled material rim. The following quantities control seed, matrix and forcing differences:
\[
\begin{split}
 S_\Delta &=
    u_1^b+u_1^g+2U{\cal V}^g
                 +({\cal O}^b+{\cal O}^g)/\lambda,\\
 M_\Delta &={\cal O}^g+\lambda u_1^g
                 +(K_* u_1^g+a_*{\cal K}^h)/\lambda,\\
 f_\Delta &= [\,2K_*{\cal D}^g
                   +D_*({\cal K}^h+{\cal K}^g)\,]/\lambda,\\
 X_\Delta &= E[\,S_\Delta+L(M_\Delta X_*+ f_\Delta)\,] .
\end{split}                                                            \tag{12}
\]
For the first line take the difference in (9), with \(|\ell_{q,h}-\ell_{q,g}|\le 2U\). The skew \(p,z\) block of the coefficient difference has operator norm \(|\Delta\omega|\). The other two entries have absolute differences at most \(\lambda|\Delta a|\) and \((K_*|\Delta a|+a_*|\Delta K_h(Y)|)/\lambda\). This proves the second line. The third expands the final source in (8). Apply the homogeneous evolution bound in (2) to one of the two systems forced by the data differences. This proves \(|\Delta X|\le X_\Delta\) uniformly at the same radial coordinate.

Changing the radial label by \(d_x\) with \(q,t\) fixed costs at most \(X_*(a_*\lambda+H/\ell)d_x\) for the single numerator \(z\), by (8). Denote by \({\cal W}^x\) the width increment of (6) using \(\nu_j(d_x,0)\). Combining the quotient estimates for \(1+z/w\) gives the following whole space–time oscillation bound:
\[
 \boxed{\ 
   {\cal M}(d_x,d_q,e)=
       \frac{X_\Delta+X_*(a_*\lambda+H/\ell)d_x}{\ell}
            +\frac{X_*({\cal W}^g+{\cal W}^x)}{\ell^2},
  \quad
  |r(x,q,t)-r(x',q',t')|\le{\cal M}(d_x,d_q,e).
       \ }                                                             \tag{13}
\]
The pair must belong to the same marked sweep; splitting at real chart boundaries or at its seam is allowed. The geometric constants in (2), (3) and (10) can be large. Each multiplies a difference or a shrinking coordinate width in (13); none produces a fixed positive error as \(d_x,d_q,e\to0\). A common control for chart states at all angles is also available. In addition to (7) one has
\[
  |Y_q|_{\rm flat}\le\Lambda_q,\qquad
  |\theta_q|\le\lambda X_*+O\Lambda_q+H/\ell .
\tag{14}
\]
Thus true target label and frame gaps on either joining circle can be enclosed from finitely many real angular and time observations, with the moduli from both sweeps if they are compared. Positive gaps below a tolerance still require a real repair of the map and its two rim collars.

## From true observations to a full Gram estimate

For each spatial rectangle \(C\), let \(t_j\) cover the time interval with distance to a representative at most \(e\). Write \(m_C=\int_C D\,dx\,dq>0\) for the true reference mass and
\[
 B_C(t_j)=\int_C [r(x,q,t_j)-1]D(x,q)\,dx\,dq .
\]
Suppose \(\widehat B_{Cj}\) and \(\widehat m_C\) have genuine absolute error bounds \(\epsilon_{Cj}\), \(\delta_C\) with \(\widehat m_C-\delta_C>0\). For side lengths \(d_x(C),d_q(C)\) one then has
\[
 \eta=\sup |r-1|
 \ \le\ 
 \max_{C,j}\left\{\frac{|\widehat B_{Cj}|+\epsilon_{Cj}}
                            {\widehat m_C-\delta_C}
                  +{\cal M}(d_x(C),d_q(C),e)\right\}.                 \tag{15}
\]
Take the weighted spatial average at the representative time and compare every point and its actual phase directly with the integration labels by (13). Alternatively take a genuine interval for the signed ratio at one point of each space–time box; the corresponding bound is its maximum absolute discrepancy from one plus (13). In either case the spatial means, endpoints and phase cover refer to the same *rolled* map. Integrating the area on the unregistered source or on a separately fitted registration computes a different quantity.

With \(\eta\) from (15), use the true \(g\) to bound the incoming mixed error \(z_{\rm in}=\sup |p_0|/w(x,q)\) and
\[
 k_{\rm turn}=\sup_{x,q}\frac{\int_{\min(x,x_0)}^{\max(x,x_0)}
                                      |\omega|w\,ds}{w(x,q)} .
\]
The radial Gram error vanishes on the raw sweep, and \((wc)'=\omega z\) with \(c=p/w\). Hence \(|c|\le z_{\rm in}+k_{\rm turn}\eta=:C_*\). The full raw relative operator is bounded by
\[
  \epsilon_{\rm raw}
  =\tfrac12\left(V+\sqrt{V^2+4C_*^2}\right),\qquad
          V=2\eta+\eta^2+C_*^2 .                                     \tag{16}
\]
This is R904 applied with a space–time bound. The same exact nonconstant field remains the reference at every phase. Matching a target tolerance after smoothing or collar gluing requires including the final label correction. For example let \(U_C\) bound the coordinate norm of \(dY\), \(s_C\) the coordinate norm of \(d\widetilde Y-dY\) and \(d_C\) the positional difference of the actual maps on a whole patch. In common periodic coordinates \(\|h\|\le 2U^2\) and a safe bound on its operator increment is \(4U\nu_1(d_C,0)\) for a fixed phase. Expanding the pullback difference at the two labels gives
\[
 \|g^{-1/2}(\widetilde Y^*h-Y^*h)g^{-1/2}\|_{\rm op}
 \ \le\ \sigma^{-2}
       [\,2U^2(2U_Cs_C+s_C^2)+4U\nu_1(d_C,0)U_C^2\,].              \tag{17}
\]
For example \(U_C\le a_*/\sigma+\Lambda_q\). Add (17) to (16) on the regions actually corrected; use the true pullback directly elsewhere if sharper. The sorted lifts, genuine \(C^2\) welds to both ends, both full periods, no folds and degree one belong to the actual final map. If \(\epsilon_{\rm raw}+\epsilon_{\rm repair}<1\) then the approximate final map is locally nonsingular. A \(C^1\) map of the compact connected torus with this nonsingularity is a covering, and a proved degree of absolute value one makes it a global diffeomorphism (of class \(C^2\) when the represented map is \(C^2\)). For an exact sweep with \(A=0\), matched complete real state on a whole overlap and identity data on the two physically common collars, uniqueness in (5) and the previous regularity result give the exact local \(C^2\) isometry as in R900. A material diffeomorphism preserves the physical image and its reach at each phase. The actual physical family must provide the diameter, fixed grip, two whole-image motion conditions and normal tube itself.

## Enclosing the inputs and integration error

The preceding inequalities can be used when only interval enclosures for the actual Cartesian formulas are available. On a compact space–time covering, bound each Cartesian first or second derivative component on a full box and its padded neighbors. Differences between the appropriate box ranges give nondecreasing majorants \(\nu_j\) (with a Euclidean vector bound), after taking account of the torus seams and every physical interpolation knot. A convergent range enclosure of the actual jointly continuous derivatives on shrinking boxes gives moduli tending to zero. When no rigorous time range for a chosen physical root or join is supplied, finite neighboring time samples do not supply that range. In particular a chosen convex area root must be on its actual regular branch throughout each box, or else treated by another verified continuous construction. The raw coordinates have the ODE residual bound after (5), which makes residual control possible without interval evaluation of any third spatial derivative.

More explicitly, let \(\bar y,\bar\theta\) be a piecewise \(C^1\) approximate trajectory with coordinate error enclosure \(d_0\) at the seed and chart-residual integral at most \(\epsilon_V\) against the true coefficients (4) along this approximate trajectory. Then \(|(Y,\theta)-(\bar y,\bar\theta)|\le C_{\rm flow}(d_0+\epsilon_V)=:\delta_Y\). For an approximate solution \(\bar X\) of (8) evaluated with the exact source but target curvature \(K_h(\bar y)\), let \(\epsilon_X\) enclose the integrated norm of its own residual and \(\delta_{X,0}\) its seed error. Put \(\bar X_*=\sup|\bar X|\), and \(k_\delta={\cal K}(\nu_1(\delta_Y,0),\nu_2(\delta_Y,0))\). The true system differs from these coefficients by at most \(a_* k_\delta/\lambda\) in the matrix and \(D_* k_\delta/\lambda\) in the forcing. Consequently
\[
 \sup|X-\bar X|
 \le E[\,\delta_{X,0}+\epsilon_X+
                 L (a_*\bar X_*+D_*) k_\delta/\lambda\,].              \tag{18}
\]
If the approximate integrator itself uses only enclosures for the source or for the target metric at \(\bar y\), their stated residual errors enter \(\epsilon_V,\epsilon_X\). Divide the \(z\)-error by the actual width floor and include the width enclosure error when forming the pointwise ratio. Piecewise interpolation and quadrature errors on each spatial integral must be included in \(\epsilon_{Cj},\delta_C\). The universal lower bound \(m_C\ge\beta\,|C|\) can also replace a denominator estimate. For convergence of (15) it suffices that \(\max\epsilon_{Cj}/m_C\to0\) and \(\max\delta_C/m_C\to0\) as both spatial and time boxes shrink. An absolute per-cell tolerance independent of cell area does not imply this property. With the stated accuracy, (13), (15) and (18) have no positive discretization floor; the actual residual, true seed and any real map repair can still have nonzero limits.

## Constants on the explicit closed elliptical tube

The original reference in R906 is the tube of radius \(1/4\) around \(\gamma(u)=(3\cos u,2\sin u,0)\), with \(q\) centerline arclength and \(x\) the tube angle. With the inward plane unit normal and constant binormal its metric is
\[
         a=1/4,\quad m=0,\quad
         w=1-\tfrac14\kappa(q)\cos x,\quad \omega_x=0 .
\]
The ellipse curvature is \(6/(4+5\sin^2u)^{3/2}\); its arclength derivative has absolute value at most \(45/64\). Hence \(13/16\le w\le19/16,\ 13/64\le D\le19/64\). Gaussian curvature and its first coordinate derivatives obey
\[
 K=-\frac{\kappa\cos x}{(1/4)(1-\kappa\cos x/4)},\qquad
 |K|\le48/13,\quad |K_x|\le768/169,\quad |K_q|\le720/169 .
\]
These estimates use the actual arclength, so there is no parameter-to-arclength factor left in \(K_q\). Each half of either R906 marked band has coordinate width \(5\pi/48<1/3\). For \(\lambda=2\), (2) then gives \(E<1.18\). One can take \(U=1.2,\ H=1.1,\ \beta=.2\) for the uniform coordinate conversions: \(|F_{xx}|=1/4,\ |F_{xq}|\le(1/4)(3/4)\), and
\(|F_{qq}|\le(1/4)(45/64)+(19/16)(3/4)<1.1\). With the true curvature and speed in (2), (3) gives \(C_{\rm flow}<750\). No candidate outside this specified geometry inherits that numerical bound.

For this unchanged reference the six-jet moduli can even be made elementary rather than given as interval inputs. Let \(W=4+5\sin^2u\ge4\), so \(du/dq=W^{-1/2}\). Differentiating \(\kappa_q=-45\sin(2u) W^{-3}\) gives
\[
 |\kappa_{qq}|
 \le 90 W^{-7/2}+675 W^{-9/2}<2.1 .
\]
The ambient Frenet frame has \(t_q=\kappa n,\ n_q=-\kappa t\), and \(|t|=|n|=1\). Since \(F_q=wt\),
\[
 \begin{split}
 |F_{xxx}|&\le1/4,\quad |F_{xxq}|\le(1/4)(3/4),\\
 |F_{xqq}|&\le (1/4)[45/64+(3/4)^2],\\
 |F_{qqq}|&\le (1/4)(2.1)+ 2(1/4)(45/64)(3/4)
                       +(19/16)[45/64+(3/4)^2]<2.35 .
 \end{split}
\]
Thus \(\nu_1(d,0)=\sqrt2(1.1)d,\ \nu_2(d,0)=\sqrt2(2.35)d\) are legitimate Lipschitz majorants for this physical initial surface. At phase zero compared with itself the actual seed and all forcing in (8) vanish, so \(X=0\) and \(r=1\) exactly, including both rims. The nontrivial physical pulses of R906 instead have their own two-jet/time moduli, and calibration at finitely many masses still requires (15) and genuine collar and frame returns. For the two independent complete Run107 physical inputs neither this paper nor the ellipse computation assigns an unmeasured \(\beta,\nu_j\) or a small rolling residual to their frozen words. Their same-initial-field Gram, curvature, normal pairs and whole-image evidence retain their actual separate status.
