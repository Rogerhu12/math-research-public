# On the negative belt a single metric control has a bounded linear right inverse for continuous time traces

**Proved.** For the [actual negative belt](./R940-a-moving-noncharacteristic-belt-forces-both-displacements-under-any-isometric-return.md) there are open intervals of material angles and times with the following property. Choose a finite set of distinct angles in the angle interval and a compact time interval in the time interval. In a sufficiently short strip of width $\epsilon>0$ starting at the central circle, keep the entire incoming data and the metric near both ends fixed. A single time-independent infinitesimal conformal change of metric in the interior controls **arbitrary smooth paths of all six exit position and rotation components** at the chosen angles at the linearized level, with a bounded right inverse at any fixed finite regularity as specified below. The intervals can be taken around any given time, choosing the angle interval accordingly.

Moreover for any tolerance these prescribed first variations in a fixed $C^k$ norm of time can be approximated by derivatives of **actual exact belt movies**, using the same metric in all poses of each movie. This is a change from the [flat control](./R940-one-conformal-control-steers-arbitrary-finite-spacetime-frames-through-a-moving-flat-collar.md), where even at a single material angle the time derivative of the developed tangent response must be perpendicular to the ruling.

The result concerns finite angular marks and whole time intervals. It does not yet give an inverse for the nonlinear problem with an entire exit seam prescribed. The constants are allowed to depend on the chosen intervals, spacing, regularity and strip width.

## The two directions in the actual data

Let the given belt have first form $dv^2+f^2 ds^2$ and use the unit angular and transverse vectors $E,W$, with entries $a,b,c$ of the normal differential. On a region with $K<0$ and $a$ separated from zero put
$$
  q_\pm=\frac{-b\pm\sqrt{-K}}a,\qquad
  l_\pm=\sqrt{1+q_\pm^2},\qquad
  D_\pm=\frac{W+q_\pm E}{l_\pm},\qquad m_\pm=q_\pm/f .
$$
Then $H(D_\pm,D_\pm)=0$ for the shape form $H$. The directions are independent. We need that for a fixed $s_*$ at the entrance, the two maps
$$
               t\longmapsto m_i(s_*,0,t),\qquad i=+,-                \tag{1}
$$
are diffeomorphisms onto disjoint compact intervals, with nonzero derivative also at the endpoints. This is an open condition and we work with a little slack on both sides.

At a time $t_*$ take $s_*=-t_*\pi/2$. On the unshifted first mirror the tilt has a nondegenerate maximum by the heat smoothing in the construction. There $h=-\psi_s=0$, $h_s>0$, $k_s=0$, and $a=k,b=-h$. For zero physical profile increment the time derivative of either slope at this event is $(\pi/2)h_s/k>0$. Choose the fixed positive physical increment sufficiently small **after** smoothing. This keeps both derivatives positive at the aligned event for all $t_*$, by compactness, and the two values are separated by $2\sqrt{.94}/k$. This gives the required short time intervals and open angular neighborhoods. At an end time one may intersect with the given time domain.

## Linearized equations, including the incoming data

For an infinitesimal log conformal factor $p$ and displacement $dX(w)+C n$, with tangent vector $w$, solve
$$
                  \operatorname{sym}\nabla w+C H=p\,g .              \tag{2}
$$
This is the linearization of the metric, with $H$ in the differential-of-normal convention. Put $u_i=\langle w,D_i\rangle$. Evaluating (2) twice on each null direction gives
$$
 (\partial_v+m_i\partial_s)u_i=l_i p+\sum_j M_{ij}u_j,\qquad
           \sum_j M_{ij}u_j=l_i\langle w,\nabla_{D_i}D_i\rangle .      \tag{3}
$$
This is a linear transport system with smooth coefficients and incoming value zero. Conversely the two scalar equations leave only a multiple of $H$ in (2), since a quadratic form vanishing on two distinct lines is a multiple of their product. Solve for $C$ by the $E,E$ component since $a\ne0$. Thus (3) controls the actual linearized isometries, including the normal displacement. Before the support of $p$ the displacement and all its determined frame components vanish.

## A bounded inverse on a short strip

Fix an integer $k\ge2$, put $d=k+2$, and use
$$
      x=(\epsilon-v)/\epsilon,\qquad y=(s-s_*)/\epsilon,\qquad
      u_i=\epsilon U_i,\qquad p=P(x,y).
$$
Use controls supported where $1/3<x<2/3$ and $|y|$ is bounded by a fixed constant. Equation (3) becomes
$$
     (-\partial_x+m_i\partial_y)U_i=l_i P+\epsilon\sum_j M_{ij}U_j,
                      \qquad U_i(1,\cdot)=0 .                         \tag{4}
$$
The coefficients are evaluated at $(s_*+\epsilon y,\epsilon(1-x),t)$. Our output space for each direction consists of the three functions
$$
         \partial_y^j U_i(0,0,t)\in C^{d-j}(t),\qquad 0\le j\le2 .     \tag{5}
$$
Use the product of these six Banach spaces with the maximum norm.

Here are the operator norm estimates used to solve (5). Write $\mu_i(t)=m_i(s_*,0,t)$, $L_i(t)=l_i(s_*,0,t)$. The characteristic from $(0,y_0)$ solves
$$
       \partial_x Y_i(x,y_0,t)=-m_i,\qquad Y_i(0,y_0,t)=y_0
$$
with coefficients along the ray. It is $y_0-x\mu_i(t)+O(\epsilon)$ with any fixed number of derivatives on bounded sets by ordinary smooth ODE dependence. In the support range use **the actual change of variables**
$$
          y=Y_i(x,0,\mu_i^{-1}(z)),\qquad P(x,y)=P_i(x,z) .           \tag{6}
$$
It is a diffeomorphism in $z$ with derivative $-x+O(\epsilon)$. Take slightly enlarged disjoint slope intervals. Their images in the control region remain disjoint and the two definitions can be used together with cutoffs inside the enlarged domains. Importantly (6) defines a single spatial control. The time argument in the formula is the fixed inverse of a known function of $z$, not the time of the controlled movie.

In these coordinates the map from $P_i$ to (5) differs by $O(\epsilon)$ in operator norm from
$$
          L_i(t)(-1)^j\left.
             \partial_z^j\int x^{-j}P_i(x,z)\,dx\right|_{z=\mu_i(t)}.   \tag{7}
$$
Use the $C^d$ norm for the controls. For detail, omit the coupling term first. The solution at exit $y_0$ is the integral of $l_i P$ along $Y_i(x,y_0,t)$. In its first two $y_0$ derivatives at zero, the inverse $z$ coordinate has first derivative $-1/x+O(\epsilon)$ and second derivative $O(\epsilon)$. Its value there is **exactly** $\mu_i(t)$. The weight differs from $L_i$ by $O(\epsilon)$ and its positive order $y_0$ derivatives are $O(\epsilon)$. These coefficient statements hold after up to $d$ time derivatives. The product rule gives the bound in $C^{d-j}$ without taking a derivative beyond $d$ on $P_i$. Freezing the ray before evaluating the control would not give that operator estimate. For the coupling, integration along any of the two characteristic families is uniformly bounded in the joint $(y,t)$ derivatives through order $d$, uniformly in $x$. This follows by differentiating their ODE flows on the length-one interval on the bounded domains of dependence. The term with $M$ therefore has operator norm $O(\epsilon)$, and summing its Neumann series gives an additional error of that order in (5).

For an explicit bounded right inverse to (7), choose three interior smooth bumps in the $x$ interval, dual to $1,x^{-1},x^{-2}$ under integration. Such functions are obtained from the positive definite Gram matrix of the three powers against a positive bump. For each output component divide by $L_i$, compose with $\mu_i^{-1}$, multiply by $(-1)^j$, and take $j$ primitives in $z$. The resulting functions are in $C^d$. Extend boundedly with compact support in the enlarged interval (for example use the two endpoint Taylor polynomials up to order $d$ outside and a cutoff). Multiply by the dual bumps and sum. This gives a bounded map into $C^d$ controls, also after (6). Distinct families use disjoint regions. Composing with the exact map (5) gives identity plus an operator of norm $O(\epsilon)$. Inverting this last operator by a convergent geometric series gives the asserted right inverse to (5) for all sufficiently small fixed positive $\epsilon$.

For a finite list of distinct $s_*$, take $\epsilon$ small enough that their bounded domains of dependence in these coordinates are disjoint on the original material cylinder. This includes all piecewise characteristics arising from the coupling, by the uniform bound for the two speeds. The controls therefore add independently.

## Position and frame, and the actual movies

Undo the nonzero scalings in (5). The two projections of $w$ on $D_\pm$ are independent, so one recovers both tangent components $U,V$ in $E,W$ and their angular derivatives through order two, with the same time regularity grading. At exit $p=0$ on a neighborhood. For a position variation $U E+V W+C n$ and rotation coordinates $p_1=\langle\delta E,W\rangle$, $p_2=\langle\delta E,n\rangle$, $p_3=\langle\delta W,n\rangle$ we have
$$
 C=-(U_s+f_v V)/(fa),\quad
 p_1=V_s/f-f_v U/f+bC,\quad p_2=C_s/f-aU-bV,\quad
 p_3=((p_1)_s+f b p_2)/(fa).
$$
These are kinematic identities as in the flat case, independent of curvature sign. Solve in order for $U_s,V_s,U_{ss},V_{ss}$ once $U,V$ are given. No derivative in time is needed in this algebraic change. Thus, for example, prescribe all six components in $C^{k+2}$ of time. This yields a bounded right inverse into $C^{k+2}$ conformal controls, with the recovered output understood in at least $C^k$. More precisely the trace space allows $U,V$ in $C^{k+2}$, $C,p_1$ in $C^{k+1}$ and $p_2,p_3$ in $C^k$.

Approximate these controls in $C^{k+2}$ by smooth functions with transverse support still interior and with finite angular Fourier series, using smooth approximation followed by Fourier approximation. Formula (4) and the frame identities show convergence in the stated trace norms. For each such control the conformal metric $e^{2\delta p}g$ for small real $\delta$ has exact belt realizations by the noncharacteristic analytic-in-angle construction of the finite spacetime result. The initial and final station neighborhoods have unchanged metric. The existence interval is uniform when the perturbation is small on the chosen complex strip, so for each fixed approximant the coefficient may be taken sufficiently small. The entrance data are unchanged and the derivative of the actual solution obeys (2), hence is precisely the one computed by (3) by uniqueness for the transport system. Smooth time dependence through finite derivatives follows by differentiating the uniformly convergent series on smaller discs, or using analytic dependence on the original time parameter in a small complex neighborhood of each real time. As with the earlier controls, one may use these changes within the original thick closed carrier by keeping the perturbation small through the rest of the continuation. The exterior return is still missing its common metric.
