# R935. Radial transport of normalized physical latitude profiles in the same frozen material

Fix the broad-shoulder tensor $m(y)^2dy^2+D(y)^2dp^2$ with descriptor $\texttt{5c34bc481cb0e49d647619d1a2c44b82974a53a7c1f94f913509ceef1daa0f04}$. Take the full previously specified surface $X(y,p)$ and a constant Cartesian point $O$. Its normalized latitude profile is
$$
 U(t,\theta)=\frac{X(t,\theta)-O}{D(t)} .
$$
Choose a degree-one circle shift $p\mapsto p+\psi(y)$, a vector $d(y)\in\mathbb R^3$, and an orientation-preserving radial diffeomorphism $h$ of $[0,1]$. At every clamped end prescribe the two-jet of $h$ to equal that of the identity, and the two-jets of $d,\psi$ to vanish. The modified upper moving sheet is
$$
 Y(y,p)=O+d(y)+D(y)U(h(y),p+\psi(y)).
$$
Use the original phase $Q_{-\beta}Y(y,p+\beta)$, the original reflection on the lower component, and the original stationary pieces. This defines a $C^2$ family continuous in $\beta$ with the same complete two-jets at the seams. Where an entire open end piece has previously been fixed, the corresponding clamped spline coefficients have support outside that piece. In particular the two held disks, their fixed material points, and the marks retain their original registration.

The radius and speed in the prescribed metric stay fixed. The physical radius factor $D(y)/D(h(y))$ can change the image even when $d,\psi$ vanish. At every point one has
$$
 \frac{|Y_p(y,p)|^2}{D(y)^2}
  =|U_\theta(h(y),p+\psi(y))|^2
  =\frac{|X_\theta(h(y),p+\psi(y))|^2}{D(h(y))^2}.
$$
Because the map is onto, the full angular relative Gram error has exactly its old supremum on the whole annulus. Its finite grid extrema can move. If the original circumferential equation is exact, then the new circumferential equation is exact for every $y,p,\beta$. If the angular equation already has a large error, these operations must be combined with changes genuinely decreasing that error, such as the existing circumference projector or general Cartesian fields. In a constant-radius zone with $d=0$ the change there is purely material. A pure phase shift can likewise change a registered state without changing the world image.

Put $t=h(y)$ and $\theta=p+\psi(y)$. At zero phase the complete first and second material traces are
$$
\begin{split}
 Y_y&= d'+D'U+D V, &Y_p&=D U_\theta,\\
 Y_{yy}&=d''+D''U+2D'V+D W, &
 Y_{yp}&=D'U_\theta+D(h'U_{t\theta}+\psi'U_{\theta\theta}),\qquad
 Y_{pp}=D U_{\theta\theta},\\
 V&=h'U_t+\psi'U_\theta,\qquad
 W=(h')^2U_{tt}+2h'\psi'U_{t\theta}+(\psi')^2 U_{\theta\theta}
       +h''U_t+\psi''U_\theta.
\end{split}
$$
All profile quantities are evaluated at the transported original point $(t,\theta)$. This only requires two material derivatives of the original closed shell and of the prescribed radius. For a spline variation with $\delta h=b$, $\delta\psi=f$, and $\delta d=e$,
$$
 \delta Y=e+D(U_t b+U_\theta f),\qquad
 \delta Y_p=D(U_{t\theta} b+U_{\theta\theta} f),
$$
$$
 \delta Y_y=e'+D'(U_t b+U_\theta f)+D\left[
 (h'U_{tt}+\psi'U_{t\theta})b+
 (h'U_{t\theta}+\psi'U_{\theta\theta}) f+U_t b'+U_\theta f'\right].
$$
These are fixed-final-material derivatives. Their three symmetric dot products against the actual tangents give the three Gram derivatives. At each fixed $(y,t,\theta)$ the radial tangent is affine in the five real rates $h',d',\psi'$. Thus its two-sided full-Gram cones use the original R935 finite commuting-motion formulas; the true state values and strictly positive clock are still recomputed when the rates vary. A sampled improvement of an affine model has no bearing on qualification until the complete finite state is measured.

For curvature one may instead use coordinates $(t,\theta)$ on the moving sheet. Writing $y=h^{-1}(t)$, $R(t)=D(y)$, and $P(t)=d(y)$ gives $\widehat Y=O+P(t)+R(t)U(t,\theta)$. Its two-jets are
$$
 \widehat Y_t=P_t+R_t U+R U_t,\qquad
 \widehat Y_\theta=R U_\theta,\qquad
 \widehat Y_{tt}=P_{tt}+R_{tt}U+2R_t U_t+R U_{tt},\qquad
 \widehat Y_{t\theta}=R_t U_\theta+R U_{t\theta},\quad
 \widehat Y_{\theta\theta}=R U_{\theta\theta}.
$$
Here $y_t=1/h'(y)$, $y_{tt}=-h''(y)/h'(y)^3$, with the ordinary two-term chain rule for $P_{tt},R_{tt}$. At a fixed original label $t,\theta$ one can vary the coefficients while reusing exactly the same original six profile traces. Curvature itself is independent of $\psi$ in these coordinates. Distinct signed secants or one-sided slopes at a third-derivative break of the known material or clock are to be recorded as finite observations. The fixed-label normal-ball tests, curvature, phase-zero diameter and complete separated images are recomputed on the modified closed embedding independently. The effect on other parts of the world is not inferred from the transported angular Gram.

## Matching the observed circumferences while retaining the physical ring centers

There is also a moving-center version. Put $O=C(t)$ in the definition of $U$, and put $C(h(y))$ in place of $O$ in the output. The first radial derivative gains $C'(h)h'$, and the second radial derivative gains $C''(h)(h')^2+C'(h)h''$. The angular and mixed derivatives gain no external center terms. In the fixed-material variation, the position gains $C'b$ and its radial derivative gains $C''h'b+C'b'$. In the fixed-source version the three radial traces include $C(t),C'(t),C''(t)$ before adding the translated normalized profile. The implementation obtains all three from one shared two-jet table.

To understand this choice, take an ordinary finite circumferential projector at old radius $D(t)$. Before angular registration its world curve is $C(t)+e^{S(t)}[X_0(t,\theta)-C(t)]$, where $S$ is its stored log dilation, including the chosen scale fraction. The new moving-center transport gives
$$
 C(t)+d(y)+\Lambda(y)[X_0(t,\theta)-C(t)],\qquad
 \log\Lambda(y)=\log D(y)-\log D(h(y))+S(h(y)).
$$
This identity holds for any shared centroid and any strictly increasing angular registration on the ring. If $\Lambda=1$ and $d=0$, the whole material annulus is a reparametrization of the original world annulus. The same conclusion holds for the reflected lower surface and every phase because these reparametrizations preserve the two fixed boundaries. In the exact arclength projector at full angle and full scale, $\Lambda=1$ is equivalent to matching $\ell(h(y))=D(y)$ with $\ell(t)$ equal to the original circumference divided by $2\pi$. On this branch, a positive exact matching clock therefore gives the original physical images with the exact prescribed angular Gram component. Both remaining metric components still need to be solved. For the actual finite projector, the matched quantity is exactly $D(t)e^{-S(t)}$, and the circumferential Gram residual is measured separately.

The broad prescribed radius rises to its maximum at $A=0.58$ and then decreases through the turn and return. One can exploit that order without assuming corresponding monotonicity of the source radius. For a finite ascending block with sampled log radii $f_i$ and fixed target endpoints $u\le v$, the least error of a nondecreasing list $z_i$ with $z_0=u,\ z_n=v$ is
$$
 e_*=\max\left\{|f_0-u|,|f_n-v|,\max_i(u-f_i),\max_i(f_i-v),
                      \tfrac12\max_{i\le j}(f_i-f_j)\right\}.
$$
Each term is necessary. For $e=e_*$ the running lower envelope $\max(u,\max_{j\le i}(f_j-e))$ and the backward upper envelope $\min(v,\min_{j\ge i}(f_j+e))$ are nondecreasing, and the first does not exceed the second. Their midpoint lies within $e$ of $f_i$. Replacing the first and last values by $u,v$ retains all conditions. Negating both lists gives the descending case. For every sampled candidate source peak, the two blocks share the prescribed peak log radius, so the larger of their optimal errors is the optimum for that sampled peak. Minimizing over the sampled peak sites yields a finite ordered initializer.

The solver inverts those two monotone target branches, mixes the resulting inverse clock with a strictly increasing piecewise affine clock through the same peak, and fits the result in the clamped radial spline space. It also tests the identity and signed initial clocks. They all undergo a common fit of the finite $\log\Lambda$ and its first derivative, with a penalty on clock acceleration. Its reported second derivative of $\log\Lambda$ is independently evaluated from the full chain rule. Each trial checks all radial derivative control values before evaluating the nonlinear shell. The ordered fit and the later spline fit need not match exactly. No conclusion about the minimum continuous mismatch, principal curvature, or reach is inferred from their finite objective values.

## Locating a short normal-ball failure on its material arc

For two sampled points $P,Q$ on the same moving sheet the solver can inspect the intervening coordinate arc defined by linear radial interpolation and the shortest periodic angular lift. Write $L$ for its true arclength, and $N$ for its continuous unit normal. If both principal curvatures on this arc satisfy $|\kappa|\le1/\tau$, the normal moves on the unit sphere with speed at most $1/\tau$ in arclength. For $L\le\pi\tau/2$ its angular distance from $N(P)$ at arclength $u$ is at most $u/\tau$. Since the physical tangent there is orthogonal to the current normal,
$$
 |N(P)\cdot(Q-P)|\le\int_0^L\sin(u/\tau)\,du
 =2\tau\sin^2(L/(2\tau)).
$$
An independent upper bound for the arc length in this range can be used on the right. A strict violation then locates an excessive principal curvature on the specified arc, even for a nongeodesic material interpolation. The executable consumer records two positive-weight arclength quadratures, the actual endpoint normal projection, and measurements of both principal curvatures between the points. It promotes the observed local peak to the training and physical validation grids and preserves a separate holdout. These quadratures are numerical observations, not directed upper enclosures, and the original ordered normal-ball inequality remains in the full closed-surface tests.
