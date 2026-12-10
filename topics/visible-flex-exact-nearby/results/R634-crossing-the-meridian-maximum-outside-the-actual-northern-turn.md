# Crossing the meridian maximum outside the actual northern turn

Take the original spatially closed R607 two-turn immersion with its angularly analytic root traces. There is a change of the metric **only outside** its actual northern turning rim which continues the original spatial surface isometrically through a positive collar to a geodesically convex new cap boundary. At this new boundary there is a complete genuine spherical-metric receiver matching the entire incoming mixed curvature coefficient. This replaces the overhanging boundary of the northern positive-disk problem on this alternative metric. The angular curvature on the two sides of the new cut still has to agree for a spatial join.

## A prescribed rapid change of the slope with bounded angular propagation

Use the outward conformal time $\tau$ at the northern rim, $w_\tau=uw$, $k=w^2K=-u_\tau$; let $u_0,w_0,Q_0,P_0$ be the original values, with $Q=w\,II(V,V)>0,\ P=w\,II(U,V)$. The exterior time has the same sign as the original northern material time. We use $u_0\in(.230,.391)$ and the [original rim bounds](R634-three-turns-of-the-true-relative-tensor-at-both-ends.md) $Q_0>.466,\ Q_0<1.133,\ |P_0|<.22564$. Set $\delta=.05,\ k_e=1-\delta^2$ and $s=(\tau-\tau_0)/\epsilon$ on $0\le s\le1$. For small $\epsilon>0$ prescribe
$$
 \kappa_\epsilon(s)=6s(1-s)(u_0+\delta-\epsilon k_e/2)
                         +\epsilon k_e s,\qquad k=\kappa_\epsilon/\epsilon .
$$
This agrees with the old zero curvature at the starting cut, is strictly positive for $s>0$, gives $k(1)=k_e$ and $u(1)=-\delta$. The warped metric is obtained by integrating $u_s=-\kappa_\epsilon,\ w_s=\epsilon uw$. It is $C^2$ across the old cut, with fixed first fundamental form inside it.

For $\widehat P=\sqrt\epsilon P$ the exact Gauss–Codazzi equations are
$$
 Q_s=\sqrt\epsilon\,\widehat P_\theta+
                    u(\kappa_\epsilon+\widehat P^2)/Q,\qquad
 \widehat P_s=\sqrt\epsilon\,[(\kappa_\epsilon+\widehat P^2)/Q]_\theta
                            -\epsilon u\widehat P .
$$
Here the scaled radial coefficient is $S=(k+P^2)/Q$. The original equations are $Q_\tau=P_\theta+uS,\ P_\tau=S_\theta-uP$. The initial values are $Q_0,\sqrt\epsilon P_0$. At $\epsilon=0$ the solution has $\widehat P=0$ and
$$
                Q^2=Q_0^2+u_0^2-u(s)^2.
$$
It stays uniformly positive on the real circle throughout $0\le s\le1$. The analytic initial traces give a common positive-width complex angular strip on which this square root is regular and uniformly bounded away from zero along the compact real time interval.

For precision about continuation, this limiting solution is analytic jointly on a complex neighborhood of the real time interval and a slightly reduced angular strip. The analytic PDE is solved with the additional passive complex parameter $h=\sqrt\epsilon$, with analytic coefficients in $(s,h,Q,\widehat P)$ off $Q=0$; the angular principal terms have the factor $h$. One can obtain a uniform strip through the whole interval by the following direct majorant estimate. For analytic periodic data use $\|v\|_\sigma=\sum|\widehat v_j|e^{\sigma|j|}$ and $D_\sigma v=\sum |j||\widehat v_j|e^{\sigma|j|}$. Subtract the explicit $h=0$ solution, whose analytic norm and one angular derivative are uniformly bounded on an initial smaller strip. In a fixed small algebra ball about it, the nonlinearities without derivatives and the coefficient matrices of the angular first-order terms, including $1/Q$, have uniform algebra norms and Lipschitz constants. Along a line of strips $\sigma(s)=\sigma(0)-C|h|s$ the upper norm derivative for the difference $E$ is bounded by
$$
  C_1(\|E\|_{\sigma(s)}+|h|)+
      (C_2|h|+\sigma')D_{\sigma(s)}E .
$$
Products use the Wiener algebra inequality. Choose $C>C_2$, with $h$ small enough that a positive final strip remains. The initial difference is $O(|h|)$, so Gronwall gives $O(|h|)$ throughout, strictly inside the chosen algebra ball for small $h$. One justification of the differentiated norm is to truncate the Fourier ODE in the *difference*, projecting the analytic right sides to the retained modes; projections have norm one, and smooth norm regularization followed by integration gives the same estimate. On a smaller strip these solutions have uniformly bounded derivatives and give a solution by compactness; local analytic uniqueness follows by the same strip inequality for differences. Thus this estimate does not require an angular analyticity radius paid independently on each time slice.

On another smaller strip the original $P$ itself has a smooth uniform limit. Integrating
$P_s=[(\kappa_\epsilon+\widehat P^2)/Q]_\theta-\epsilon uP$
and using the preceding convergence of the analytic coefficients gives
$$
 P(1,\theta)\longrightarrow P_0(\theta)+\partial_\theta\psi(\theta),
 \quad
 \psi=\arctan(u_0/Q_0)+
        \arcsin\big[\delta/\sqrt{Q_0^2+u_0^2}\big].
$$
Indeed the limiting integral of $\kappa/Q$ is the integral from $-\delta$ to $u_0$ of $(Q_0^2+u_0^2-v^2)^{-1/2}dv$. The same formula with the moving upper endpoint describes the rotation accrued up to each $s$. Symmetry and full angular periods persist by uniqueness.

## Embedded collar and the full receiver for its mixed row

The flat Gauss–Weingarten connection of the collar integrates with the old initial frame and position. Its period is the original period, because the connection is flat and the initial *Euclidean* monodromy is the identity. At the initial cut all second-form entries match by the prescribed $Q,P$ and Gauss with $k=0$. This gives $C^2$ matching of the immersion. In $s$-time the frame $U,V,N$ obeys $U_s=((\kappa_\epsilon+\widehat P^2)/Q)N,\ V_s=\sqrt\epsilon\,\widehat P N$, and the corresponding skew normal equation. In the limit $V$ stays fixed and $U$ rotates about it from its old value by an angle between zero and $\psi$. Here $\psi<.81$ by the physical lower bound on $Q_0$. Thus $U(s,\theta)\cdot U_0(\theta)$ has a uniform positive lower bound, while $X_\theta=w V$ stays close to $w_0V_0$ and positions stay $O(\epsilon)$ from the original embedded rim. These estimates also prove embeddedness with the old band. In a tubular coordinate system of that rim use its angular footpoint and the displacement along the old outward conormal $U_0$ at the footpoint. On a sufficiently thin two-sided rim neighborhood the derivative columns in the angle and outward radial arclength have a determinant bounded away from zero: the angular column is close to the rim tangent, while the outward column has positive $U_0$ component. This also holds on a thin inner strip of the original band. The angular projection at fixed arclength is degree one with positive derivative; inverting it, the outward coordinate is strictly increasing in arclength at fixed footpoint angle. This proves injectivity across the old cut, and compact separation excludes intersection with the rest of the old body for small widths. The large radial shape permitted in this collar has no uniform numerical reach estimate here.

At the exterior end view the material disk from its pole, so its radial slope at the boundary is $+\delta$. Choose the round metric cap of radius $w_1/\sqrt{1-\delta^2}$ ending at that latitude, where $w_1=w(1)$. Its first and second radial metric jets match those of the new collar because $k_e=1-\delta^2$. The desired mixed Dirichlet primitive satisfies $f'=\pm w_1 P(1,\theta)$; its sign depends only on the simultaneous polar orientation choices. Reflection gives zero integral over the full circle. In each mirror sector the oscillation of a primitive of $P_0$ is less than $\pi(.22564)/3<.237$. The first term in $\psi$ has oscillation at most
$$
   \arctan(.391/.466)-\arctan(.391/1.133)<.368 .
$$
In fact the difference of the two arctangents increases with $u_0$ up to $\sqrt{.466(1.133)}>.391$. The second term adds less than $\arcsin(.05/.466)<.108$. By smooth convergence it follows for small $\epsilon$ that $\operatorname{osc} f/w_1<.714$. In contrast the round cap's radial reference integral satisfies
$$
          T_{*,b}/w_1=\sqrt{(1-\delta)/(1+\delta)}>.951 .
$$
Thus the full-load condition $T_{*,b}>\operatorname{osc} f$ and $w'>0$ hold on this disk. Apply the [scalar mixed-Dirichlet barriers](R634-a-scalar-dirichlet-potential-and-rim-barriers-for-the-actual-mixed-data.md): they give a complete positive receiving immersion for the actual whole mixed function, via the homotopy from the rotation disk. This proves the claimed exterior positive collar and the round-metric receiver at the same new cut. Matching their entire angular second-form entry, providing a closed moving family, and numerical geometry for such a family remain separate questions.
