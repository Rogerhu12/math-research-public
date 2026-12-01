# Registering the complete time history independently along material trajectories

Fix a closed material sphere $M$ with a positive $C^1$ metric $g$ and a jointly $C^2$ complete position path $Y(s,p)$, $0\le s\le1$. All spatial and mixed derivatives used below belong to this same path. Give each material point its own increasing time clock $s=\sigma(t,p)$, with both endpoint times fixed. The registered physical surface is $Z(t,p)=Y(\sigma(t,p),p)$. The already published [curved Cartesian time arcs](R938-curved-Cartesian-time-arcs-with-exact-material-endpoints.md) used a positive material-dependent clock inside an affine interpolation in an ambient frame. Here the clock evaluates an entire prescribed, possibly nonlinear time history, including its changing spatial derivatives. The two endpoint maps are exactly the two original maps. In particular their diameters and both endpoint-to-endpoint quotients (labelled rigid-motion registration and unlabelled image distance) are retained. The two amplitudes defined by a maximum over the entire motion may change. Any lower bound witnessed by the unchanged endpoints continues to hold.

## The necessary transverse metric on the whole cylinder

At $(s,p)$ put $b=Y_s$, $A=d_pY$. At a point with $b\ne0$, set $\nu=|b|$, $e=b/\nu$, $P=(I-ee^\top)A$. Along a graph of the time clock one has
$$d_pZ=A+b\,d_p\sigma,\qquad Z^*I=P^\top P+w\otimes w,\qquad w=e^\top A+\nu\,d_p\sigma.$$
All quantities on the right are evaluated at the actual point $(\sigma(t,p),p)$. If $\lambda_1\ge\lambda_2$ are the eigenvalues of $g^{-1/2}P^\top Pg^{-1/2}$, the minimum relative operator error over both derivatives of a clock at that point is $|\lambda_1-1|$. This is the published two-dimensional rank-one formula in [the angular connection result](R938-angular-connection-error-and-the-registered-Cartesian-metric.md). The two derivatives can realize every covector $w$ locally because $\nu>0$. For $b=0$, all gradients of the clock give the single Gram $A^\top A$ there.

For each fixed $p$, a continuous increasing clock with endpoint values $0,1$ attains every $s$. Consequently the supremum of the relative Gram error of **every** registered family is at least the supremum over the original complete cylinder of the preceding pointwise lower bounds. The rule at $b=0$ is part of that supremum. A material-dependent timing adjustment can alter intermediate physical images and their curvatures. It cannot remove this transverse discrepancy by making a particular material point skip the bad part of its original trajectory. No numerical value of the bound is asserted for a returned helical body without an actual evaluation.

## The exact compatibility equation

Write $G=g-P^\top P$. At positive speed, an exact graph must have $G$ positive semidefinite with rank at most one. Locally on a rank-one component choose a real covector $\ell$ with $G=\ell\otimes\ell$. The sign of a continuous nonzero choice is fixed on a connected coordinate neighborhood. There are two possible equations
$$\partial_i\sigma=\omega_i(\sigma,p),\qquad
\omega_i(s,p)=\frac{\pm\ell_i(s,p)-e(s,p)\cdot \partial_iY(s,p)}{\nu(s,p)}.$$
Where $G=0$, one takes $\ell=0$. For $C^1$ chosen $\omega$, differentiating both equations on every realized graph gives the coordinate-independent integrability condition
$$
\partial_1\omega_2-\partial_2\omega_1
 +\omega_1\partial_s\omega_2-\omega_2\partial_s\omega_1=0.
$$
A whole exact clock family with $\partial_t\sigma>0$ realizes this identity on the complete sheet, with its actual continuous sign choices.

Conversely, suppose a globally defined covector $\omega(s,p)$ of class $C^2$ realizes the factorization
$$g=(A+b\,\omega)^\top(A+b\,\omega)$$
on the full closed cylinder, is zero at $s=0,1$, and satisfies the displayed integrability condition. This formulation also covers speed zeros and rank changes when a regular covector extends across them. Let the horizontal lift of a material path solve $s'=\omega(s,p)[p']$. Uniqueness fixes both endpoint values. Smooth dependence on initial data gives
$$\frac{\partial s(l)}{\partial s(0)}
 =\exp\!\left(\int_0^l\partial_s\omega(s,p)[p']\,dr\right)>0.$$
On the compact closed interval solutions exist over each finite smooth base path. The horizontal tangent fields $\partial_i+\omega_i\partial_s$ commute in a coordinate box. Frobenius gives local path-independent transport. Subdivide a base homotopy into such boxes, using compactness and uniqueness of horizontal lifting, to obtain the same endpoint for homotopic paths with fixed ends. Since $M=S^2$ is simply connected the lift starting at $(t,p_0)$ defines a global single-valued $\sigma(t,p)$, $C^2$ by local flow smoothness. It fixes the two endpoint times, is strictly increasing at every material point and induces exactly $g$ at every time by the assumed factorization. On another base one must additionally pay the holonomy around noncontractible paths. These are metric conclusions. Global regularity of the two-jets, embedding and the reach of each resulting spatial image must be checked on the actual family.

## A globally positive clock on a helical rational edge

Use the original edge's local parameter $t\in[0,1]$, and any $C^2$ scalar material field $a(p)$ with $\|a\|_\infty<1$. The field
$$s=t+t(1-t)a(p)$$
takes values in the same edge, has $\partial_ts\ge1-\|a\|_\infty>0$, and has zero first and second material derivatives at both time endpoints. On a motion with multiple independently controlled edges, use the existing physical time clock which is first- and second-order flat at every joining time. Then the registered positions remain $C^2$ across the actual physical times provided the adjoining edge positions give the same endpoint material map. Spatial mixed derivatives follow from the same position. In a material chart
$$
 Z_i=Y_i+Y_s s_i,\qquad
 Z_{ij}=Y_{ij}+Y_{is}s_j+Y_{js}s_i+Y_{ss}s_i s_j+Y_s s_{ij}.
$$
For a fixed incoming path, $\delta Z=Y_s(s,p)\,\delta s$ gives the corresponding exact two spatial derivatives of a clock column. This uses at most three ordinary time derivatives of the given position and two spatial derivatives of its time controls. A genuine subsequent Cartesian change adds its own position, tangents and Hessians.

In particular, take the received helical position $Y=P_7(s,p)/(1+s^2)^2$ on one edge. All needed ordinary time derivatives are obtained from the same eight weighted Bernstein controls. The actual $d_{p}[(1+s^2)^2]$ is included automatically by the displayed chain rule after deriving the rational function in $s$. The ordinary degree-fourteen Gram bounds of the unregistered path at a fixed material point do not bound the newly registered field. For instance $Y_s s_i$ can change a formerly exact radial tangent. The quotient of the numerator $P_7(s(t,p),p)$ by its new positive denominator is one continuous physical position. Two different material labels may evaluate different original times, so an ordered sphere comparison must use its own endpoint's actual normal and both registered positions. Short material-segment integrals likewise use the new time at every internal material coordinate. Any quadrature defects and unpaid continuum reach checks remain explicit.

## A quantitative return-map obstruction at positive Gram tolerance

There is also a finite-tolerance consequence which needs no derivative bound on the metric error. On a cylinder neighborhood of a closed material curve let $b\ne0$, and regard $G=g-P^\top P$ as a self-adjoint operator using $g$. Assume its larger eigenvalue $\mu\ge\mu_0>\eta$ is simple and has a continuously oriented unit eigencovector $\ell_1$ on the neighborhood. The two center covectors are
$$
 \omega_\pm=(\pm\sqrt{\mu}\,\ell_1-e^\top A)/\nu .
$$
Suppose an increasing clock realizes an error of at most $\eta$ in relative operator norm. Write $x,y$ for the signed components of $w=e^\top A+\nu\,d_p\sigma$ in an orthonormal eigenbasis, with $x$ its $\ell_1$ component. Since the matrix $w\otimes w-G$ has operator norm at most $\eta$, one has
$$ |x^2-\mu|\le\eta,\qquad |xy|\le\eta .$$
Consequently $|x|\ge\sqrt{\mu-\eta}>0$, its sign cannot change along a continuous realized graph, and the selected sign satisfies
$$
 \left\|d_p\sigma-\omega_{\rm sign}(\sigma,p)\right\|_{g^{-1}}
 \le
 \frac{\eta}{\nu}
 \sqrt{\frac{1}{(\sqrt\mu+\sqrt{\mu-\eta})^2}+\frac1{\mu-\eta}} .
$$
The formula follows by estimating $||x|-\sqrt\mu|$ and $|y|$ separately. It remains valid when the other eigenvalue of $G$ is nonzero. In particular, nonorientability of the top eigenline **along an actual closed graph** is already impossible under these assumptions, because the nonvanishing projection of $w$ would orient it.

Parametrize the closed material curve by $g$-arclength $r\in[0,L]$ and write it as $p(r)$ with $p(L)=p(0)$. Suppose on the whole relevant strip that the preceding bound is $\le\delta$, and the two functions $\omega_\pm(s,p(r))[p'(r)]$ are Lipschitz in $s$ with constant $K$. Fix an attained $s_0$ at $p(0)$ and run, for each sign, the scalar equation
$$ s_\pm'(r)=\omega_\pm(s_\pm(r),p(r))[p'(r)],\qquad s_\pm(0)=s_0.$$
For the chosen graph sign, the real clock solves this equation up to an additive derivative error bounded by $\delta$. Its start and end values are equal. Grönwall therefore gives the necessary alternative
$$
  \min_\pm |s_\pm(L)-s_0|\le
 \begin{cases}\delta(e^{KL}-1)/K,&K>0,\\
 \delta L,&K=0.\end{cases}
$$
The strip estimates must cover the paths compared. For a smaller open strip, it suffices that the corresponding comparison solutions stay farther from its boundary than the displayed maximum separation throughout the traversal. The same estimates up to the first exit then prevent the realized graph from leaving the strip. If the material orientation of the larger eigenline is only local, use its continuation along each path and check return of the sign. This criterion concerns a prescribed physical trajectory. A new additive Cartesian shape changes $P,G$ and both return maps. No positive numerical gap for a specific helical field follows until its own bounds and return maps have been evaluated.
