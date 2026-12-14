# A curvature equation and the simultaneous two-sided curvature budget in each even chart

Use the [four regular charts](./R940-four-fixed-rotations-give-uniform-even-coordinates-for-the-whole-metric-motion.md) for an exact pair with common metric $g$. This note gives pointwise tests on the even position and its square roots, including the curvature restrictions on a path through an actual symmetric middle. It also gives a half-chord test using paths through the interior of a cap.

## Two scalar determinants

On any of the charts absorb the constant proper rotation in the second position. Write
$$
 F_\pm=U\pm V,\qquad dV=\omega\times dU,\qquad W=dU^\top dU,\qquad
 N=N_U,\quad a=N\cdot\omega,\quad \mu=a^2,\quad \nu=|\omega|^2 .
$$
As proved in the [reconstruction](./R940-the-even-cartesian-position-and-two-square-roots-determine-an-exchange-motion.md), $d\omega$ is tangent to $U$. Take the scalar symmetric forms
$$
 P(v,w)=N\cdot \partial_v dU(w),\qquad
 B(v,w)=N\cdot(d\omega(v)\times dU(w)).
$$
Both are tensors since $N\perp dU$. Symmetry of $B$ follows from $d(\omega\times dU)=0$. The sign convention for the second form is the normal component of the position Hessian. Write $\det_W B=\det B/\det W$ in any common frame.

**Identities.** For every real $s$, $F_s=U+sV$ is immersed on the chart. With compatible oriented normals its second form is
$$
   \mathrm{II}_s=
   \frac{(1+s^2\nu)P+s(1+s^2\mu)B}
        {\sqrt{(1+s^2\mu)(1+s^2\nu)}} .                              \tag{1}
$$
The mixed determinant vanishes,
$$
               (\operatorname{cof}P):B=0,
$$
in any coordinate frame. In particular
$$
  K(F_s)=\frac{K(U)}{(1+s^2\mu)^2}
          +\frac{s^2\det_W B}{(1+s^2\nu)^2}.                          \tag{2}
$$
For a prescribed $g$ admitting a known $C^2$ realization, the right side at $s=1$ must equal the Gaussian curvature of that realization. Equation (2) only uses the two spatial derivatives of $U$ and one of $\omega$.

Indeed $dF_s=(I+s[\omega]_\times)dU$ where $[\omega]_\times z=\omega\times z$. This matrix is invertible with positive determinant $1+s^2\nu$. The eigenvalues of $dF_s^\top dF_s$ relative to $W$ are $1+s^2\mu,1+s^2\nu$. Its unit normal is
$$
 N_s=\frac{N+s\omega\times N+s^2a\omega}{\sqrt{(1+s^2\mu)(1+s^2\nu)}} .
$$
To check this multiply its numerator by $I-s[\omega]_\times$ to get $(1+s^2\nu)N$. In differentiating the immersion the extra vector $s\,d\omega(v)\times dU(w)$ is normal to $U$. Its scalar product with the numerator gives $s(1+s^2\mu)B(v,w)$. This proves (1).

The two metrics for $s$ and $-s$ coincide. Their Gaussian curvatures therefore agree, including for $C^2$ immersions. For clarity, this last assertion follows by local smooth approximation in $C^2$. The induced metrics converge in $C^1$, so their curvature tensors converge distributionally by the coordinate expression with linear second derivatives of the metric and quadratic Christoffel terms. The extrinsic Gauss expressions converge uniformly. Equality of the limiting metrics gives equality of the continuous Gauss curvatures. Taking determinants in (1) at $s=\pm1$ now gives the mixed identity. Dividing the remaining even determinant by $\det W(1+s^2\mu)(1+s^2\nu)$ proves (2).

## One test for both endpoint curvatures

Fix $R>0$. At $s=\pm1$ the condition $|\kappa|\le1/R$ for every principal curvature of both positions holds exactly when for all tangent vectors $v$
$$
 (1+\nu)|P(v,v)|+(1+\mu)|B(v,v)|
 \ \le\ \frac{\sqrt{(1+\mu)(1+\nu)}}{R}\,g(v,v).                     \tag{3}
$$
This follows by taking the maximum of the two absolute values in (1). In particular
$$
              |K(U)|\le (1+\mu)^2/R^2 .
$$
Indeed $|P(v,v)|\le\sqrt{(1+\mu)/(1+\nu)}\,g(v,v)/R$ and $\det g/\det W=(1+\mu)(1+\nu)$.

Suppose the two positions occur in a spatially $C^2$ continuous isometric path, with the same material orientation, and $K_g>0$ at the label. Both endpoint forms are then definite of the same sign by continuity. This applies also after the constant proper rotation used for the chart. Consequently $P$ is definite of that sign. The mixed identity in a frame making $P=\pm I$ gives $\operatorname{tr}B=0$ there, so $\det_W B\le0$. Equation (2) gives the sharper necessary range
$$
             (1+\mu)^2 K_g\le K(U)\le (1+\mu)^2/R^2 .                  \tag{4}
$$
Equality at the lower end is equivalent to $B=0$, hence to $d\omega=0$ at the label. The latter equivalence uses tangency of $d\omega$. All these tests apply without extending the even chart to a whole hemisphere. They concern local curvature. Global separation of the normal tube requires additional information.

## A weighted path bound through the entire surface

For an exchanged pair in the same isometric motion, with the same three coordinate reflections, take the unrotated average $U_0=(F_++F_-)/2$. At each label let $\theta$ be **half** the angle of the proper rotation taking the oriented differential frame of $F_-$ to that of $F_+$. Thus $0\le\theta\le\pi/2$. At every one of the six axis labels, the two unit coordinate tangents have the same directions and lengths in both positions. This follows from equivariance, the common metric and continuity through immersions. Hence $\theta=0$ there. Denote these six labels by $E$.

For an arc-length element of $g$ define the weight
$$
 b(p)=\begin{cases}
 (1-R^2 K_g(p))/(2R),&K_g(p)>0,\\
 1/R,&K_g(p)\le0 .
 \end{cases}
$$
Set $d_b(p,E)$ to be the infimum of the integrals of $b\,ds_g$ over piecewise smooth paths from $E$ to $p$. Zero costs are allowed. Under the curvature bounds for both positions,
$$
 \theta(p)\le d_b(p,E),\qquad
 \lambda_{\min}(dU_0^\top dU_0,g)=\cos^2\theta(p).                    \tag{5}
$$
Thus a uniform upper bound on $d_b(\cdot,E)$ smaller than $\pi/2$ is a sufficient test for immersion of the original even chart on the whole sphere.

To see this, the second equality follows from the half-sum calculation in the covering argument. Wherever $\theta<\pi/2$ use the unrotated chart. The rotation there is $(I+[\omega]_\times)(I-[\omega]_\times)^{-1}$ by the differential equations, so $\theta=\arctan|\omega|$. On this chart set $D=(\mathrm{II}_+-\mathrm{II}_-)/2$. From (1),
$$
    B=\sqrt{(1+\nu)/(1+\mu)}\,D.
$$
Tangency gives $|d\omega(v)|=\sup_{W(w,w)=1}|B(v,w)|$. Since $g\le(1+\nu)W$, the derivative bound along any arc is
$$
      |\partial_v\theta|
          \le |d\omega(v)|/(1+\nu)
          \le \|D\|_g\,|v|_g/\sqrt{1+\mu}
$$
almost everywhere, also across zeros by the Lipschitz bound for the absolute value. The operator norm of $D$ is at most $1/R$. Where $K_g>0$, both signed forms have eigenvalues in the same one of $[RK_g,1/R]$ or its negative, hence $\|D\|_g\le b(p)$. Integrate from an axis up to the first time $\theta=\pi/2$ if there is one. At that first time the cost already reaches $\pi/2$ by continuity. This proves (5) without imposing immersivity of the unrotated chart away from the starting point.

One may include mirror arcs at a lower cost when both *longitudinal* signed curvatures there are known to have the same sign. On such an arc they lie in the same one of $[R|K_g|,1/R]$ and its negative, by the principal direction property of the mirror. In a continuous angle lift the rotation sending one tangent to the other has derivative their signed curvature difference, since the transverse directions agree and are constant along the section. The principal angle is a 1-Lipschitz function of this lifted angle. Thus the half-angle weight along those portions can be decreased to $(1-R^2|K_g|)/(2R)$. One can take the infimum including paths with finitely many such distinguished subarcs.

Finally $V_0=(F_+-F_-)/2$ satisfies $\|dV_0\|_g=\sin\theta$, because the two Gram tensors average to $g$ and $dV_0^\top dV_0=g-dU_0^\top dU_0$. Let $p_x,p_y$ be the positive horizontal axes and assume the positive labels map to positive rays. If the axial half-chord change is $\Delta$, then $|V_0(p_x)-V_0(p_y)|=\Delta/\sqrt2$ by exchange. Consequently every path $\gamma$ between these labels, including one leaving the equator, must satisfy
$$
    \Delta\le\sqrt2\int_\gamma
        \sin\big(\min\{\pi/2,d_b(p,E)\}\big)\,ds_g .                   \tag{6}
$$
The weight at each point may use a different approach from any of the axes. This allows short routes through a cap to control the change along another path.

For example, on a mirror quadrant of length $1.534398$ with both turns positive and $R=.29866$, using the two ends alone gives $\theta\le1.534398/(4R)<1.285$. Hence the unrotated average has squared minimum stretch above $.079$ on the whole arc in any exact solution with these data. Interior coverage and the size of the axial change demand separate tests. None of (1)–(6) assumes that the interpolants $U+sV$ have a fixed common metric as $s$ changes. Only the two opposite signs at each magnitude have the same metric.
