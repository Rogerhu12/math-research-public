# A single material slope coordinate and a convex common-clock problem on both mirror axes

## Physical data and class of middle sections

Use the orientation, registered two mirror axes and true positive spindle-end convention of [the clamped mirror-arc and radial-moment theorem](R938-clamped-mirror-arcs-and-an-exact-two-moment-test-for-their-common-radial-metric.md). On the unknown middle write \(g=dt^2+p(t)^2du^2\), \(p>0\), \(v=p_t\). In the high and low mirror half-planes the two points have coordinates \(X_i=(r_i,z_i)\), \(i=H,L\), unit meridian tangent \(T_i=(\sin\theta_i,\cos\theta_i)\), and chosen normal \(N_i=(-\cos\theta_i,\sin\theta_i)\). Reflection forces \(m_i=0\). Thus \(n_i=-\theta_{i,t}\), and \(\ell_i n_i=-p_{tt}/p\). All terminal data belong to the same positioned upper component. A common vertical translation \(H-H_*\) adds the same number to both terminal heights.

Prescribe \(p_0,p_1>0\), \(-1<v_1<v_0<1\), both initial and terminal positions and angles \(\alpha_i>\beta_i\), and positive circumferential curvatures at the two ends. The middle under consideration satisfies \(v_t<0\), \(n_i,\ell_i>0\) on its open interval. Write
\[
 w(y)=(v_0-v_1)140y^3(1-y)^3,\qquad
 v(y)=v_0-\int_0^y w(s)\,ds,\qquad 0\le y\le1.
\]
The integral of \(140y^3(1-y)^3\) equals one. A positive clock \(\lambda=dt/dy\), bounded away from zero, chooses the physical duration \(\int_0^1\lambda\). This endpoint convention gives cubic vanishing for \(-p_{tt}\) and the first two derivatives of \(p_{tt}\) vanish at the joins. For attachment to fixed smooth flat end sections this matches their corresponding zero derivatives. The open-interval coordinate applies generally wherever \(v_t<0\). Finite positive endpoint clocks in this particular \(y\) chart specify the cubic endpoint subclass.

## Two positive functions and one physical clock

Fix positive \(C^2\) functions \(q_i\) on \([0,1]\), with the two angle moments
\[
 \int_0^1 wq_i=\alpha_i-\beta_i,\qquad
 \theta_i(y)=\alpha_i-\int_0^y wq_i.
 \tag{1}
\]
Given \(\lambda>0\), let
\[
 p(y)=p_0+\int_0^y v\lambda,\qquad
 X_i(y)=X_i(0)+\int_0^y(\sin\theta_i,\cos\theta_i)\lambda .
 \tag{2}
\]
Then the exact values of both shape entries along each physical axis are
\[
 n_i=\frac{wq_i}{\lambda},\qquad
 \ell_i=\frac1{p q_i}.
 \tag{3}
\]
Indeed \(p_t=v\), \(p_{tt}=-w/\lambda\), and \(\theta_{i,t}=-wq_i/\lambda\). Also \(\partial_t T_i=-\theta_{i,t}N_i\). Equation (3) therefore satisfies the physical Gauss relation, with both actual acceleration and the prescribed axis tangent. Conversely, given two such physical axes of a realizing mirror-symmetric middle and a strictly decreasing slope, set \(q_i=d\theta_i/dv\). On the open interval this equals \(1/(p\ell_i)>0\); it inherits a positive endpoint limit when \(p\ell_i\) does. Equations (1)–(3) then reconstruct the original angles, positions, metric radius and both diagonal shape entries. This converse does not supply an extension away from the two axes.

For fixed \(q_H,q_L\) solving (1), the following is a **convex feasibility problem in the same function \(\lambda\), the height \(H\), and a radius \(\rho>0\)**.

1. Impose \(\int v\lambda=p_1-p_0\). The four integrated sine and cosine endpoint relations in (2) match both actual rim positions. The height \(H\) occurs linearly in two of these rows. A specified physical duration supplies the additional row \(\int\lambda=L\); if free, this integral reports its value.
2. Impose \(p>0\), \(\lambda>0\) and, for both axes at every parameter,
   \[
    p(y)q_i(y)\ge\rho,\qquad \lambda(y)\ge\rho w(y)q_i(y).
    \tag{4}
   \]
   These affine inequalities are exactly the two physical axis principal-curvature budgets \(\ell_i,n_i\le1/\rho\). They continue to the ends by their true traces. Conditions for other latitudes and the two-dimensional immersion require additional work.
3. If both vertical mirror planes and the horizontal reflection are used to copy the physical upper half, each known point \(P\) has its antipode \(-P\). The exact necessary diameter conditions from these axis points are \(\|X_i(y)\|\le5\rho\) when \(\rho\ge D/10\). Require the same bound for each already realized point of both attached pieces. A translated upper point depends affinely on \(H\). These are second-order cone constraints. The lower bound \(\rho\ge \sup_{\text{known}}|P|/5\) and the upper curvature bound \(\rho\le1/\sup_{\text{known}}|\kappa|\) must concern the same actual surface. Point samples produce only their finite tests.
4. At each shared physical station, the two endpoints of the quarter-latitude differ by \(d=(-r_H,r_L,z_L-z_H)\) in Cartesian coordinates. Its length is \(\pi p/2\). Impose \(\|d\|\le\pi p/2\); this is another second-order cone constraint since (2) is affine in \(\lambda\). Positive radius, half-space, and fixed-direction bounds on the physical meridian positions are affine. The stronger two-endpoint tangent tests from the cited mirror-arc theorem can additionally be evaluated on the same axes and \(p,v,\rho\); convexity here is claimed only for (1)–(4) with the expressly listed position and quarter-chord constraints.

Every clock in this set gives precisely the two clamped meridians and one common radial metric through (2). Both Gauss identities hold at every physical station. Latitudinal Gauss–Codazzi data between the axes, the closed embedding, reach and all-time motion are separate requirements. A discretization must retain the actual \(y\) constraint set used; satisfaction at finitely many stations by itself certifies no continuous bound.

## Joining the true end jets

Let \(Z_i=p\ell_i\). At each end use the physical one-sided derivatives \(Z_{i,t},Z_{i,tt}\) of the attached real ring, in the *increasing \(t\)* convention. These can be recovered from the actual registered ring curvature and its two derivatives. For example, \(Z_t=v\ell+p\ell_t\) and \(Z_{tt}=p_{tt}\ell+2v\ell_t+p\ell_{tt}\). Set
\[
 Q_i=Z_i^{-1},\qquad Q_{i,t}=-Z_{i,t}/Z_i^2,\qquad
 Q_{i,tt}=2Z_{i,t}^2/Z_i^3-Z_{i,tt}/Z_i^2 .
\]
Choose an endpoint clock value \(\lambda_e>0\) and endpoint slope \(\lambda_{y,e}\); the same pair is used for both axes at that end. Then impose on each \(q_i\)
\[
 q_{i,e}=Q_{i,e},\quad
 q_{i,y,e}=\lambda_e Q_{i,t,e},\quad
 q_{i,yy,e}=\lambda_e^2 Q_{i,tt,e}+\lambda_{y,e}Q_{i,t,e}.
 \tag{5}
\]
These are ordinary derivatives in *increasing \(y\)* at both ends. For a right-hand Taylor polynomial in \(1-y\) the linear coefficient is the negative of the displayed first derivative, and the quadratic coefficient is half of the displayed second derivative. Hold \(\lambda,\lambda_y\) at those traces in the clock solve. Chain differentiation in (3) now matches \(\ell,\ell_t,\ell_{tt}\) on both physical ends, including a nonzero true derivative of \(p\ell\). Also \(n_i,n_{i,t},n_{i,tt}\) vanish at the endpoints because \(w\) vanishes cubically. Thus \(\theta_i,\theta_{i,t},\theta_{i,tt}\), the position, its first two physical derivatives, and \(p,p_t,p_{tt},p_{ttt}\) match an attached flat mirror meridian with these data. The positional/angular terminal matching still uses (1) and (2). This assertion concerns these two mirror traces; checking the whole attached circle is necessary for a two-dimensional closed map.

Positive smooth \(q_i\) satisfying any prescribed finite endpoint jets (5) and any positive angle moment in (1) always exist. Take disjoint sufficiently small end intervals where the given Taylor polynomials are positive, smoothly blend each into a small positive constant on the interior, and choose the intervals and the constant so that the weighted integral is below its required positive value. Add the uniquely scaled nonnegative interior smooth bump whose weighted integral makes up the difference. This construction does not ensure the physical positional constraints or shape budgets; those are imposed on the actual chosen \(q_i,\lambda\). For fixed endpoint jets the set of possible \(q_i\) in (1) itself is convex. The joint dependence on \(q\) and \(\lambda\) of the positional moments is nonlinear.

For a differentiable material family the exact directional terms needed to change these two functions while retaining their angle moments are
\[
 \delta\theta_i=-\int_0^y w\,\delta q_i,\quad
 \delta p=\int_0^y v\,\delta\lambda,\quad
 \delta X_i=\int_0^y\big[T_i\delta\lambda
              +\lambda(\cos\theta_i,-\sin\theta_i)\delta\theta_i\big],
 \tag{6}
\]
and
\[
 \delta(pq_i-\rho)=q_i\delta p+p\delta q_i-\delta\rho,\qquad
 \delta(\lambda-\rho wq_i)=\delta\lambda-wq_i\delta\rho-\rho w\delta q_i .
\]
Taking \(\int w\delta q_i=0\) and zero two-jets of the changes at the endpoints preserves (1) and (5) exactly when the two clock traces are held. A finite change of \(q_i\) still requires the **actual** positional moments for those new angles in the convex clock problem. A linearized residual from (6) cannot substitute for that re-evaluation.

## Relation to the two physical inputs

The right rim can be supplied by the actual translated spindle endpoint in [the full positive-end construction](R938-the-actual-small-spindle-closes-the-entire-positive-ramp-and-outer-flat-annulus.md) or an independently realized endpoint in the same orientation. A completed left interface with the required \(p,v,Z\) and positional jets is required to apply (5). A partial negative-curvature development which stops at \(p_{tt}>0\), or whose complete terminal circle is absent, does not supply such an interface. If it is followed by a transition to a genuine flat end, the traces must be taken from that transition's actual terminal ring.
