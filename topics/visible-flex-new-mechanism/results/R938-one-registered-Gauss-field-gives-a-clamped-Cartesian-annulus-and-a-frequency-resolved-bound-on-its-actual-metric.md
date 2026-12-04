# One registered Gauss field gives one clamped Cartesian annulus and an explicit bound on its actual metric

**Proved construction.** For the [complete family of registered normal directions on the repaired smaller-core material](R938-a-complete-family-of-Gauss-directions-joins-both-true-rims-on-the-repaired-smaller-core-metric.md), an interior angular phase fixes the actual tangent frames on both ends. The remaining vector curl supplies one Neumann problem. Its Fourier coefficients control the metric of an explicit Cartesian position with *all six true end jets*. The construction applies to an arbitrary smooth rotational annulus meeting the same hypotheses. A curvature sign corrected in a Gauss map does not by itself make this metric bound small.

## Fixing the full receiving frame with one interior phase

Use $g=P(y)^2(du^2+dy^2)$, ordered positive coordinates $(u,y)$ and the outward normal as in the [complete Gauss chart](R938-a-complete-family-of-Gauss-directions-joins-both-true-rims-on-the-repaired-smaller-core-metric.md). Put $t=-P_s$, where $ds=P\,dy$. Write $u=c(y)+J(y,\Theta)$, $J=\int_0^\Theta j(y,\sigma)d\sigma$, with $Z_y|_\Theta=t_yj$, $\langle Z\rangle_\Theta=t$. Let $b=(1-Z^2)^{1/2}$ and use the positive orthonormal sphere frame $e_\Theta,e_Z$ in increasing longitude and increasing height. If $U$ denotes the parallel identification of the material tangent plane with $N^\perp$ fixed by the true left frame, then writing
$$
 e=U(P^{-1}\partial_u)=\cos\phi\,e_\Theta+\sin\phi\,e_Z,\qquad
 T_1=U(P^{-1}\partial_y)=-\sin\phi\,e_\Theta+\cos\phi\,e_Z
$$
gives $d\phi=t\,du-Z\,d\Theta$. This follows either by projecting the two frame derivatives or directly from the spin connections $-P_s\,du$ and $Z\,d\Theta$. With $W_0(y,\Theta)=\int_0^\Theta Z(y,\sigma)d\sigma$ its primitive is
$$
 \phi=tJ-W_0+\phi_0(y),\qquad \phi_0'=t c'.
$$
The angular mean identity cancels its period. All data here are from the direction field and the metric. No spatial frame ODE in both variables is needed.

At the right rim $U$ and the genuine tangent identification differ by just a constant rotation in their oriented planes: both are parallel along that circle. Replace $c$ by $c+\lambda h$ with a smooth compactly supported $h$ and $\int t_y h\ne0$. This preserves the whole registered normal and its derivatives on both hard collars; the latitude labels in the interior change. The receiving phase changes by $-\lambda\int t_y h$. Choosing $\lambda$ once therefore registers both full tangent frames. Such an $h$ exists on the smaller-core annulus since $K_g$ is nonzero on an open region. A large required phase adjustment can impose a geometric cost inside the annulus, which the construction below measures.

## One actual spatial position and the full endpoint adjustment

In the original $(y,u)$ labels set $a=P T_1,\ b_1=P e$, two Cartesian columns. Let
$$
 F=\partial_y b_1-\partial_u a,\qquad S=\partial_y a+\partial_u b_1.
$$
Parallelism cancels both tangential parts. In particular $F$ is the world-vector torsion residual and $P^{-2}S=-\operatorname{tr}(U^{-1}dN)N$ is a signed normal force. Its matrix $A=U^{-1}dN$ has $\det A=K_g$. For singular values $s_1\ge s_2$, with $\tau=A_{12}-A_{21}$ in any positive orthonormal frame,
$$
  (\operatorname{tr}A)^2+\tau^2=\|A\|_{\rm F}^2+2K_g
       =(s_1+\operatorname{sgn}(K_g)s_2)^2 .
$$
If $s_1\le B$, this is at most $(B+K_g/B)^2$; for $K_g>0$ it is at least $4K_g$. No symmetry of $A$ is assumed before solving for the position. The sign choice of $\tau$ does not enter the following world-vector estimates.

Solve the single periodic Dirichlet problem $\Delta X=S$, $\Delta=\partial_y^2+\partial_u^2$, with the two true end positions $X_L,X_R$. This position minimizes $\int(|X_y-a|^2+|X_u-b_1|^2)$ among all positions with those end values. The already registered frames give $b_1(i,\cdot)=\partial_u X_i$ at each end $i=0,T$, hence $\int F\,dy\,du=0$. Let $W$ solve $\Delta W=F$ with $W_y=0$ at both rims and mean zero, and put
$$
 c_*=\frac{\langle X_R-X_L\rangle_u-\int_0^T\langle a\rangle_u\,dy}{T}.
$$
The exact error fields are
$$
 X_y-a=c_*+W_u,\qquad X_u-b_1=-W_y.                                      \tag{1}
$$
Indeed, their flat divergence is zero and their scalar curl is $-F$ componentwise. The proposed right sides have the same divergence, curl and zero angular component on both ends. The remaining periodic harmonic one-form is constant in its radial component and zero in its angular component; this follows by a Fourier expansion or by integrating its scalar potential with constant Dirichlet boundary values. Taking the angular mean and integrating in $y$ gives $c_*$. In particular when the receiving position is translated, $c_*$ changes by exactly that translation divided by $T$; neither $U$ nor $F$ changes. For a free pole, setting $c_*=0$ gives its preferred translation directly, and projection onto an allowed convex pole-position set minimizes $|c_*|$ there.

At either end the second radial derivative of $X$ is already the true one: $X_{uu}=\partial_u b_1$ there, so $X_{yy}=\partial_y a$ there. The latter equals the true radial second trace by the common metric connection, the matched tangent frames and the registered first derivatives of $N$. Its first radial error is $E_i=c_*+W_u(i,\cdot)$. Correct just this error. For each integer angular frequency $k$ use $w_k=\min(T/3,1/\max(1,|k|))$ and
$$
 h_{i,k}(y)=(y-i)\chi(|y-i|/w_k),
$$
where $0\le\chi\le1$ is a fixed smooth cutoff equal to one near zero and zero on $[1,\infty)$. Subtract $\sum_{i,k}h_{i,k}(y)(E_i)_k e^{iku}$ from $X$. The supports at the two ends are disjoint. At its own end the new term has radial jets $(0,(E_i)_k,0)$; at the other it is identically zero. Thus the corrected $\widehat X$ has all three primary radial traces, their actual angular derivatives, and the entire original boundary two-jets on both sides. It is a single Cartesian annulus. Equations (1) also allow evaluation by a radial integral from $X_L$ with the same unique choice of $c_*$.

## A bound calculated directly from the world curl

Use normalized Fourier coefficients in $u$, write $M_k=\sup_y|F_k(y)|$ and $C_\chi=1+\|\chi'\|_\infty$. Set $A_1=2\sum_{k\ge1}M_k/k$ and $p_-=\min P$. Then
$$
 \|\widehat X_y-a\|_\infty\le(1+C_\chi)(|c_*|+A_1),\qquad
 \|\widehat X_u-b_1\|_\infty\le TM_0/2+2A_1 .                            \tag{2}
$$
For $k>0$ the zero-Neumann kernel of $\partial_y^2-k^2$ is
$$
 -\frac{\cosh(k\min(y,z))\cosh(k(T-\max(y,z)))}{k\sinh(kT)} .
$$
Its absolute integral in $z$ is $1/k^2$. The corresponding first $y$ derivative has integral of its absolute value $2\sinh(ky)\sinh(k(T-y))/(k\sinh(kT))\le\tanh(kT/2)/k$. At $k=0$ the two Neumann conditions give $|W'_0(y)|\le\min(y,T-y)M_0$. These facts in (1) bound its radial error by $|c_*|+A_1$ and its angular error by $TM_0/2+A_1$. Each nonzero endpoint mode obeys $|(E_i)_k|\le M_k/k$ and the zero mode is exactly $c_*$. Since $|h'_{i,k}|\le C_\chi$ and $|k h_{i,k}|\le1$, the displayed clamp introduces no loss of an angular derivative in (2).

Let $\delta$ be the square root of the sum of squares of the two right sides of (2), divided by $p_-$. At every point the complete normalized Gram error of $\widehat X$ is at most $2\delta+\delta^2$, since $(a/P,b_1/P)$ is an orthonormal pair and the operator error of the two columns is at most $\delta$. With $\sum_{k\ge1}M_k<\infty$ the second-derivative terms of the corrections converge absolutely: $|h_{i,k}''|\le(2\|\chi'\|_\infty+\|\chi''\|_\infty)/w_k$, and the mixed and angular second terms have the same $O(M_k)$ scaling. The Neumann equation bounds $W''_k$ by $2M_k$. Smooth angular fields with uniformly bounded angular derivatives of the required orders satisfy these hypotheses. Radial piecewise smooth fields that match with the stated derivatives give the same formulas by integration across the joins.

For the actual repaired material, the true metric, both end frames and both end curves enter before computing $F$ and $c_*$. This provides a complete physical trial even when its metric error is large. If $F=0$ and the preferred translation is allowed, the construction gives the exact induced metric. In that case $A$ is symmetric and $s_1$ is the maximum absolute principal curvature. Spatial embedding, diameter, and the full ordered normal-ball inequalities still require the actual position. Uniform bounds for the true curl, two jets, geometry and fixed mark are needed for a completed family; no such global numerical bounds are claimed for either of the previously returned Poisson bodies.

## Changing the reconstructed position on the same material

The inverse longitude supplies a direct control for the next Cartesian reconstruction. At fixed $(y,\Theta)$ choose a smooth $2\pi$-periodic displacement $w$. Require $w=0$ on the two end collars and put
$$
 M(y,\Theta)=\int_0^y t'(\xi)w(\xi,\Theta)\,d\xi,\qquad
 M(T,\Theta)=0 .
$$
The following identities hold at any finite amplitude for which $j+w_\Theta>0$ and $|Z+M_\Theta|<1$:
$$
 \bar u=u+w,\qquad \bar j=j+w_\Theta,\qquad
 \bar Z=Z+M_\Theta,\qquad \bar\phi=\phi+t w-M .                              \tag{3}
$$
Indeed $\bar Z_y=t_y\bar j$ and $d(tw-M)=t\,dw-M_\Theta\,d\Theta$. Thus $d\bar\phi=t\,d\bar u-\bar Z\,d\Theta$. All four quantities agree with their original values on both collars. This preserves the full registered Gauss data, tangent frames and metric used in (1). The physical Cartesian field obtained by (1) changes throughout the free ring. In a finite linear combination of controls the two displayed strict inequalities are convex in their coefficients. Product controls $f(y)g(\Theta)$ are available for any periodic angular function $g$ by choosing compact radial $f$ with $\int_0^T t' f=0$. This formulation remains regular at each zero of $t'$.

Conversely consider a candidate with the same longitude chart, material and end registrations, in the same real lifts of $u$ and the parallel-frame angle on both collars. Its actual difference in inverse labels is $w$. The two area identities and the actual left collar give its unique height difference $M_\Theta$. The frame equation and initial frame give its unique angle difference $tw-M$. Right collar agreement in the chosen lifts then gives $M(T,\Theta)=0$. Thus searching these controls includes every direction field and frame in this registered component for which the common longitude chart stays valid. Other lifts may be treated separately.

For a computation one can differentiate material Fourier moments on the old longitude grid as well. For any scalar or vector field $A$ define $A_k=\langle j A\exp(-iku)\rangle_\Theta$. Differentiation of (3) at zero amplitude yields
$$
 \delta A_k=\left\langle
  [j\,\delta A+(w_\Theta-ikjw)A]\exp(-iku)
 \right\rangle_\Theta,                                                       \tag{4}
$$
where $\delta A$ on the right is evaluated at fixed longitude. This formula applies to both frame columns, the world curl and the world divergence. Their variations can be passed through the same linear Poisson solve and end correction. Finite trials still use (3), the changed material labels and the actual reconstructed Cartesian surface.

For the angularly constant subfamily $u=c+J$ with $J$ and $Z$ fixed, a smaller radial calculation is available. Write $b=(1-Z^2)^{1/2}$, $A=b\cos\phi+(Z_\Theta/b)\sin\phi$ and $B=-b\sin\phi+(Z_\Theta/b)\cos\phi$. Then
$$
 \frac{F\cdot N}{P}=\frac{B+(c'+J_y)A}{j}
             -\frac{t_yj}{b}\sin\phi .
$$
At each radial station with $\phi=tJ-W_0+\phi_0$, the true angular mean of its square is a nonnegative quadratic in $c'$, with angular weight $j\,d\Theta/(2\pi)$. The coupling between radial stations is just $\phi_0'=tc'$ and the two integrated end registrations of $c$ and $\phi_0$. This provides a low-dimensional spatial proposal before changing $j$ itself. Neither this quadratic nor the convex admissibility conditions in (3) bound the curvature or reach of the reconstructed surface.

## The actual second derivatives and principal curvatures

Write $C=X-\widehat X$ for the explicit Fourier end correction and $E_y=\widehat X_y-a$, $E_u=\widehat X_u-b_1$. Here the subscripts on $E_y,E_u$ select columns. Their four actual coordinate derivatives are
$$
 \partial_y E_y=W_{yu}-C_{yy},\quad
 \partial_u E_y=W_{uu}-C_{yu},\quad
 \partial_y E_u=-W_{yy}-C_{yu},\quad
 \partial_u E_u=-W_{yu}-C_{uu}.                                          \tag{5}
$$
For each frequency $W_{yy,k}=F_k+k^2W_k$, $W_{yu,k}=ik\,\partial_y W_k$ and $W_{uu,k}=-k^2 W_k$. Adding the corresponding derivatives of $a,b_1$ gives all true second derivatives of the Cartesian position. The two computations of $\widehat X_{yu}$ agree because $F=\partial_y b_1-\partial_u a$. Formula (5) allows this agreement and the harder end traces to be read directly in a numerical realization.

Let $\delta$ bound $\|E/P\|_{\rm op}$ as in (2) and assume $\delta<1$. Then the orientation of $d\widehat X$ agrees with that of $U$ under the linear tangent homotopy and its unit normal $\widehat N$ satisfies
$$
 \widehat N\cdot N\ge\sqrt{1-\delta^2}.
$$
Indeed the tangential projection of $\widehat N$ onto the plane identified by $U$ has norm at most $\|E/P\|_{\rm op}$ by $\widehat N\cdot(U+E)=0$. The same bound applies along the homotopy, giving the positive sign. Define $B_U=P^{-2} N\cdot\operatorname{sym}\nabla U$, where $\nabla$ subtracts the material Levi-Civita connection from the ordinary derivative of a vector-valued one-form. The parallel identification used above gives $\operatorname{sym}\nabla U=P^2B_U N$ exactly. Thus the physical second fundamental form in the coordinate basis obeys
$$
 P^{-2} {\rm II}_{\widehat X}
   =(\widehat N\cdot N)B_U+
       P^{-2}\widehat N\cdot\operatorname{sym}\nabla E .                    \tag{6}
$$
In particular the angle error of the nominal normal only multiplies its own shape by a factor between $\sqrt{1-\delta^2}$ and one. If $\zeta$ bounds $\sup_{|v|=1}|\operatorname{sym}\nabla E(v,v)|/P^2$, both actual absolute principal curvatures satisfy
$$
 |\kappa_{\widehat X}|\le \frac{\|B_U\|_{\rm op}+\zeta}{(1-\delta)^2}.
$$
This uses the actual first fundamental form in the denominator. For a desired signed shape branch, (6) also gives a two-sided Rayleigh bound before whitening by that first form.

One uniform value of $\zeta$ follows from the same curl alone. Set $M=2\sum_{k\ge1}M_k$, $D_T=\max(1,3/T)$ and $C_2=2\|\chi'\|_\infty+\|\chi''\|_\infty$. Then put
$$
 L=
 \begin{pmatrix}
 M+C_2 D_T(|c_*|+M) & M_0/2+(3/2+C_\chi)M\\
 M_0/2+(3/2+C_\chi)M & 2M
 \end{pmatrix},\qquad
 \zeta=\frac{\lambda_{\max}(L)}{p_-^2}
           +\frac{\|t\|_\infty\delta}{p_-}.                                \tag{7}
$$
In (5), the independent component bounds are $\|W_{yu}\|,\|W_{uu}\|\le M$, $\|W_{yy}\|\le M_0+2M$. For the symmetric mixed component take the average of the middle two derivatives. Since the end supports are disjoint at each frequency, the estimates for $C_{yy},C_{yu},C_{uu}$ are $C_2D_T(|c_*|+M),C_\chi M,M$ respectively. Indeed $1/w_k\le D_T k$ for $k\ge1$ and $|(E_i)_k|\le M_k/k$ before the correction. The conformal Christoffel vector at a Euclidean-unit coordinate vector $v$ is $-t(2v_yv-e_y)$ and has norm $|t|$. This proves (7). The bound is conservative. Formula (5) retains signs, angular phases and radial cancellation if they can be enclosed directly. A bound on the local principal curvatures still leaves the two-point normal-ball inequalities and the quantitative diameter and material conditions to check on the actual complete closed surface.

## Matching the preferred polar height in the aligned placement

Suppose the two hard pieces and the direction field have the common vertical-axis half-turn, the radial frames transform by that same turn, and both end position means lie on its axis. This holds for appropriately aligned data; in a stored approximation the horizontal means can also be read directly. Write $H$ for the translated polar height and set
$$
 H_{\rm off}=\langle (X_L)_z\rangle-\langle(X_R)_z-H\rangle.
$$
This quantity depends only on the hard pieces. The preferred height that cancels the zero mode $c_*$ in (1) is $H_{\rm pref}(0)=H_{\rm off}+\int_0^T P\langle T_{1,z}\rangle\,dy$. A fixed target height can be reached by a change of registered directions as follows.

Choose one transition interval near each end, inside the free annulus, and a smooth weight $d\ge0$ compactly supported in each interval. Use a support where $t$ varies. On each interval put
$$
 \bar t=\frac{\int d\,t}{\int d},\qquad V=\int d(t-\bar t)^2>0,\qquad
 f=\pm d(t-\bar t)/V .
$$
Take the plus sign at the left and the minus sign at the right. Extend $f$ by zero and define $w(y)=\int_0^y f$, $\psi(y)=\int_0^y t f$. Each transition has $\int f=0$ and $\int t f=\pm1$. Thus $w=0$ and $\psi=1$ between them, and both vanish on the two outer collars. Formula (3) applied to $\alpha w$ adds $\alpha w$ to the inverse material angle, preserves $Z,j$ at fixed longitude, and rotates the tangent frame by $\alpha\psi$. The half-turn still acts on the full frame at every material circle. The angular vector means remain vertical. The new preferred height is exactly
$$
 H_{\rm pref}(\alpha)=H_{\rm off}+\int_0^T P\big[
 \langle T_{1,z}\rangle\cos(\alpha\psi)
       -\langle e_z\rangle\sin(\alpha\psi)\big]\,dy .                        \tag{8}
$$
Here $e_z$ denotes the vertical component of the unit tangent $e$. In a mirror-aligned original chart its angular mean vanishes as well. The change of inverse label has no effect on a full-circle mean because it is a common angular translation on each latitude.

Let $L_{\rm out}$ be the total true meridian length of the complement of the interval between the two transitions, including the transitions themselves. The new radial unit direction is exactly $-T_1$ on the middle interval when $\alpha=\pi$, so
$$
 H_{\rm pref}(\pi)\le 2H_{\rm off}-H_{\rm pref}(0)+2L_{\rm out}.
$$
Every height strictly between this upper bound and $H_{\rm pref}(0)$ is attained by (8). Translation of the true receiving cap to this height gives $c_*=0$, with both full end frames and the fixed metric retained. The additional torsion and curvature can still be large. For a broad transition one can choose $d=\chi/[P^2\langle|N_u|^2\rangle]$ with a smooth end-flat $0\le\chi\le1$. Among functions with the two required integrals, $f$ minimizes $\int f^2/d$ with value $1/V$ by weighted Cauchy–Schwarz. This controls the worst squared cost of the added $P\alpha f(N_u\cdot e)$ term in the scalar curl. The rotation also changes the other terms, which require a new complete field evaluation.

For the unchanged, untilted small core centered at $H=1.14$ the [registered small-core height estimate](R938-a-continuous-set-of-tilted-and-shifted-true-polar-donors-retains-all-hard-piece-normal-balls.md) gives $H-(X_R)_z<.226$, and the initial shoulder has $|(X_L)_z|\le.24$ by its actual meridian length. Hence $H_{\rm off}<.466$. The [first saved finite normal/frame](https://github.com/Rogerhu12/math-research-public/actions/runs/47301215597) returned preferred height $1.7687309681$. With this value, the vertical bracket reaches $1.14$ whenever $L_{\rm out}<.98836$, within the total meridian length $1.44542$. The literal finite chart has small horizontal quadrature defects, which must be read against the allowed horizontal pole disk. Applying the numerical bracket to a different or exact field requires its own preferred-height value or enclosure. This construction addresses the mean displacement; the angular curl, induced metric and normal balls remain properties of the new physical position.

## A convex update of the complete angular density with a normal-derivative budget

Fix a physical bound $B>0$, the prescribed $P,t$, and the longitude chart in (3). Write in ordered coordinates $(\Theta,y)$
$$
 D=\begin{pmatrix}j&u_y|_\Theta\\0&1\end{pmatrix},\qquad
 h=\begin{pmatrix}Z_\Theta\\ t_y j\end{pmatrix},\qquad e_1=(1,0)^t.
$$
Here $D$ pulls back the flat material differentials and $h=dZ$ in the same two coordinates. For $j>0$, $|Z|<1$ the exact inequality $\|dN\|_{g\to{\rm round}}\le B$ is
$$
 (BP)^2 D^t D\succeq(1-Z^2)e_1e_1^t+\frac{h h^t}{1-Z^2}.                \tag{9}
$$
This uses the elementary round-sphere metric $(1-Z^2)d\Theta^2+dZ^2/(1-Z^2)$. All quantities $D,Z,h$ are affine in the actual controls (3). Choose a fixed reference $D_0,Z_0$, evaluated at the same longitude and radial label, and put
$$
 L=(BP)^2(D_0^tD+D^t D_0-D_0^tD_0)
          -(1+Z_0^2-2Z_0Z)e_1e_1^t .
$$
A sufficient condition for (9) is the single affine matrix constraint
$$
 \begin{pmatrix}
 L & h & 0\\
 h^t & 1 & Z\\
 0 & Z & 1
 \end{pmatrix}\succeq0 .                                                   \tag{10}
$$
The block sizes are $2,1,1$. The last two rows have a positive definite diagonal block since $|Z|<1$. After its Schur complement, the left side minus the right side of (9) equals the remaining left side of (10) plus
$$
 (BP)^2(D-D_0)^t(D-D_0)+(Z-Z_0)^2e_1e_1^t .
$$
Thus (10) has exactly the same margin and first variation at the reference. It controls every material direction at each positive, negative or zero curvature point without dividing by $t_y$. On any finite grid an eigenvector of a failed (10) supplies an affine violated row in the original controls. Recomputing the actual whole field after each accepted step also permits refreshing the reference. A finite sampling or a failed inner constraint does not exclude other fields. A verified all-point (10) does give $\|B_U\|_{\rm op}\le B$ in (6). Reaching the same bound for the actual position still uses the curl error and its two derived columns in (5)–(7).

There is a scalar version for choosing the local inverse angular velocity after selecting $Z,j$. Let $\nu=N_u$, $g_1=|\nu|>0$, and $\eta=(t_yj/\sqrt{1-Z^2})e_Z$, so $N_y=\eta-v\nu$ with $v=u_y|_\Theta$. Then (9) is equivalent to
$$
 g_1\le BP,\quad |t_y|\le BP\,g_1,\quad
 g_1^2\left(v-\frac{\eta\cdot\nu}{g_1^2}\right)^2
 \le\big[(BP)^2-g_1^2\big]
      \left[1-\frac{t_y^2}{(BP)^2g_1^2}\right] .                          \tag{11}
$$
Indeed $|\nu\times\eta|=|t_y|$; expand the determinant and the diagonal requirements in the basis along $\nu$ and perpendicular to it. At the same station $F\cdot N/P=\nu\cdot T_1-\eta\cdot e+v\,\nu\cdot e$. The common scalar $v$ therefore has an explicit interval from (11) and an affine cost for the curl. The global control (3) enforces integrability of the selected radial and angular derivatives and the complete hard ends. Independent choices of $v$ at stations do not supply such a control by themselves.
