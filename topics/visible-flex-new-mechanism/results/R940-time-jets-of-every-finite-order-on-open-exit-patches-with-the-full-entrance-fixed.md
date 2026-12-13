# Exact time derivatives of every prescribed finite order on moving open exit patches, with a fixed entrance

**Proved.** In the [open patch problem](./R940-matching-whole-open-exit-patches-at-any-finite-set-of-times-on-one-negative-belt.md) choose any finite list of distinct times, any finite number of distinct angular marks and an integer $d\ge0$. Keep the **full incoming movie fixed**. After an arbitrarily small common phase choice there is a fixed positive strip width and a short open arc at each mark such that at all the selected times one can independently prescribe through order $d$ in time

- the position and frame in local coordinates at one station of each arc,
- the two functions of angle giving the angular and mixed entries of the differential of the normal on each arc.

It suffices that the changes in the $j$th time derivatives of the two functions be small in $C^{d+440-j}$, with the changes in the finite coordinates small. All the prescriptions are exact for a **single** interior log conformal factor of class $C^{d+30}$ in the two material coordinates. The intrinsic metric near the exit is unchanged and the entire movie has one common metric. If the data come from near isometric target movies on neighborhoods for that unchanged exit metric, the actual spatial maps match their time derivatives through order $d$ on smaller **two-dimensional open patches**. In particular one control can match position, velocity and acceleration everywhere on the patches. For smooth targets the local error of the maps in spatial $C^2$ is $O(|t-t_i|^{d+1})$ there.

This complements [matching over all times with two responsive sides](./R940-exact-full-time-attachment-on-arbitrarily-many-open-arcs-of-one-negative-annulus.md). No limit in $d$, uniform smallness radius or uniform lower bound on the widths is asserted.

## Regular directions at every specified time

Use the notation of the [linear calculation](./R940-a-bounded-linear-right-inverse-for-continuous-position-and-frame-traces-in-a-moving-negative-belt.md). As in the finite-time patch argument, with sufficiently small physical increment the signed slopes $m_\pm(s,0,t_i)$ are distinct as analytic functions of $s$. Also for each sign and time $\partial_t m_\pm(s,0,t_i)$ is not identically zero as a function of $s$. For example the first complex coefficient at frequency two of the slope is nonzero before shifting since the sine component from $h/k$ is nonzero. After shifting its phase has derivative $\pm\pi+O(\eta)$, with the sign set by Fourier convention. The contribution from the physical variation is uniformly $O(\eta)$ for this fixed smooth family. Hence the finite coincidence and critical sets together still exclude just finitely many angles. Avoid them by one common phase choice.

At one mark $s_*$ write $i$ for a signed event, consisting of a time and one direction. In a neighborhood of its time let
$$
 \mu_i(t)=m_i(s_*,0,t),\qquad u=\mu_i(t)-\mu_i(t_i),\qquad
 L_i(t)=\sqrt{1+\mu_i(t)^2}
$$
use the **original** incoming values. This gives a smooth local time coordinate for each event, also at movie endpoints by local extension. Set $x=(\epsilon-v)/\epsilon$, $y=(s-s_*)/\epsilon$ as before. Use the disjoint tubes through a fixed arc $|y|\le 2c$ in $1/3<x<2/3$, with $c>0$ small and then $\epsilon$ small. We require disjointness between events there at their own reference times. It persists on short time neighborhoods. The same separation holds on the small low-norm ball of log conformal factors $z$ to be used. Different marks have disjoint relevant spatial strips by the finite propagation bound.

## The direct integral in coordinates at the actual background

A variation $P$ of $z$ is independent of movie time. At background $z$, denote the backwards characteristic from $(0,y)$ at event coordinate $u$ by $Y_i(x,y,u)$, with the usual angular scaling. Denote the source coefficient on this ray by $l_i$ as in the earlier calculation, including the conformal factor. For the uncoupled term in the scaled tangent displacement projection, divided by $L_i(t)$, the output is
$$
 \int w_i(x,y,u) Q_i(x,Z_i(x,y,u))\,dx,\qquad
 w_i=l_i/L_i,\quad Q_i(x,y)=P(x,Y_i(x,y,0)),
$$
where $Z_i(x,y,u)$ is the inverse of $Y_i(x,\cdot,0)$ applied to $Y_i(x,y,u)$. Thus $Z_i(x,y,0)=y$ **exactly**, also at a perturbed background. At the original background in fixed finite norms one has
$$
   w_i=1+O(\epsilon),\qquad Z_i=y-xu+O(\epsilon).
$$
The estimates at the low order required below persist by taking the low ball small after fixing the width. The normalization is a fixed smooth invertible operation on output jets.

For each $j\le d$, differentiate this direct integral $j$ times in $u$ at zero. Its leading model is
$$
                 \partial_y^j \int (-x)^j Q_i(x,y)\,dx .             \tag{1}
$$
All the other terms, including the coefficient discrepancy for the derivative of order $j$, are integrals of $\partial_y^k Q_i(x,y)$, $0\le k\le j$, times functions small at low orders. In particular there is no translation error acting on the top derivative. This is the reason for using the actual reference ray in the definition of $Q_i$.

## Right inverse with the time derivative counted in the order

Given desired $j$th derivatives $r_{ij}(y)$, use the norm
$$
            |r|_p=\max_{i,\,0\le j\le d}\|r_{ij}\|_{C^{p-j}},
            \qquad p=a=d+12\quad\hbox{or}\quad b=d+440.
$$
Integrate $r_{ij}$ in $y$ exactly $j$ times from zero, with zero integration constants. Extend the resulting function to support in $|y|<2c$ with bounds at orders $a,b$ and call it $g_{ij}$. An extension using a finite linear combination of reflected dilations at each end with coefficients matching orders $0,\ldots,b$ and a cutoff suffices. For $j=0$ just extend. Choose smooth functions $\chi_j$ compactly supported in $1/3<x<2/3$ satisfying
$$
                  \int(-x)^k\chi_j(x)\,dx=\delta_{kj},\qquad 0\le k\le d .
$$
They are obtained by inverting the Gram matrix of these powers against one fixed bump positive in an interval. Take
$$
                      Q_i=\sum_{j=0}^d\chi_j(x)g_{ij}(y).
$$
Define $P$ by these functions through the reference rays, zero off the disjoint tubes. This solves (1) exactly. In the reference coordinates the two bounds are $\|Q_i\|_p\le C_p|r|_p$. For the full linearized transport system, denote the error of this prescription by $D_z r$.

Here are details that ensure the inverse works at perturbed, not just frozen, coefficients. We use the [nonlinear trace estimates](./R940-actual-nonlinear-control-of-continuous-pose-paths-on-the-moving-negative-belt.md), with their orders increased by $d$. Their proof by differentiating the Codazzi system and the characteristic equations uses a fixed derivative loss independent of the two orders. Work with $|z|_{a+18}$ small. Write $H=1+|z|_{b+18}$. Take norms in the scaled variables for the integral calculation. The ray maps and inverse maps, the source and zero-order coefficients have $C^b$ bound $C_{\epsilon}H$, with bounded low norms. The $O(\epsilon)$ differences above can be taken in $C^a$. Indeed the original coefficients differ from their entrance values by this much on fixed scaled strips including joint time derivatives, and the low ball after fixing $\epsilon$ can be decreased accordingly. At high order the chain rule and interpolation give
$$
   |P|_a\le C |r|_a,\qquad
   |P|_b\le C |r|_b+C_\epsilon H |r|_a
$$
in scaled spatial coordinates. The constants on the highest input norms are uniform for small $\epsilon$. All estimates can first be made on bounded intervals with fixed slack, including in the event time coordinates.

For the direct error, the coefficient multiplying $\partial_y^k Q_i$ in the $j$th derivative discrepancy is a smooth combination of $w_i,Z_i$ and their $u$ derivatives through order $j$ at zero. Its low norm through $a-j$ is $O(\epsilon)$, and its norm through $b-j$ is bounded by $C_\epsilon H$. The product bound in $C^{b-j}$ follows by the two-endpoint product estimate, since $k\le j$. This costs at most $C_b\epsilon |r|_b+C_\epsilon H|r|_a$. At the low order the full bound is $C_a\epsilon |r|_a$.

For the remaining coupled part, take ungraded joint $(y,t)$ norms through $a,b$ before evaluating jets. The direct solution on the strip has the bounds just given for $P$ without any small factor on the high input. Integration along the two rays with the zero order coefficients is multiplied by $\epsilon$, and acts with the same two-level bounds, by the chain rule along the actual flow. Thus we can absorb the coupled term at order $a$, then at order $b$ using the order $a$ estimate for terms involving the high coefficient norm. This gives the needed extra $\epsilon$ for the coupled correction on the top input norms. Restriction and taking the $j$th event derivative cost exactly $j$ units in the joint norms. Combining gives
$$
 |D_z r|_a\le C_a\epsilon|r|_a,\qquad
 |D_z r|_b\le C_b\epsilon|r|_b+C_\epsilon H|r|_a .
$$
Choose the width so both leading factors are below $1/4$. In the series for $(1+D_z)^{-1}$ the low norms then decrease geometrically. The high ones are bounded by a geometric series plus the convolution of two geometric series times $C_\epsilon H|r|_a$. This yields an actual right inverse, with no loss relative to the two graded output norms.

## From projected jets to nonlinear open patches

Use as nonlinear output the finite lists of time jets of the physical data in the statement, subtracting the original values. Use the same grading on the functions and the usual norms for the finite coordinates. To convert any physical data variation to normalized projected output jets, solve the angular linearized frame equation (1) of the finite-time patch argument, differentiated in time through order $d$. This takes no spatial derivative of the varied shape functions. A product of derivatives of orders $h$ and $j-h$ in time is used only through $p-j$ spatial derivatives, so the two ordinary product estimates apply also with this grading. Differentiation of the fixed time coordinate changes and the frame charts is bounded in the same norms. The resulting jets of the two projections divided by $\epsilon L_i$ have the required two-level bounds. Conversely equality of both prescribed projection jets gives equality of the variation of all the physical data jets. Indeed the two projection directions are independent, so the tangential vector jets agree, and the reconstruction formulas on the arc give the normal and rotation jets and then the shape jets by differentiation on the arc. These differentiations only prove uniqueness and are not charged to the construction of the inverse.

Consequently the differential of the physical map has a right inverse $R_z$ with
$$
     |R_z r|_a\le C|r|_a,\qquad
     |R_z r|_b\le C(|r|_b+H|r|_a).
$$
Here constants allow the fixed rescalings. The forward, first derivative and quadratic remainder bounds (1) of the nonlinear trace proof apply since restricting a joint norm of order $p$ to the list costs precisely the allowed reduction by $j$. Use its compactly supported convolution iteration with orders $a,b$ as above, loss 18 and $N_{k+1}=N_k^{3/2}$. For clarity the low residual is bounded by $N_k^{-90}$ and the high control norm through $b+18$ by $N_k^{250}$. The high increment costs $C N_k^{b+18-a-90}=C N_k^{356}$, while the next residual costs $C(N_k^{a+18-b+250}+N_k^{-144})=C(N_k^{-160}+N_k^{-144})$. The control increments in order $a+18$ are $O(N_k^{-72})$. These inequalities close both inductions for a sufficiently large start and sufficiently small high data. This gives one $C^{d+30}$ spatial control with the claimed exact jets. The geometric bounds of the thick carrier persist by the same continuation and small perturbation argument as there.

For actual target patches, equality at order zero on a two-sided neighborhood follows from the angular reconstruction and finite propagation in the common unchanged metric. Differentiate the transverse system at the prescribed time. Once the lower derivatives have been identified, the next derivative difference satisfies the homogeneous linearized system there with zero Cauchy data. The same shrinking-domain uniqueness, followed by that for the frame and position, gives equality through order $d$. On compactly smaller patches one more time derivative in spatial $C^2$ is bounded by the local estimates. Taylor's formula gives the stated rate. The result does not control the Taylor constants as the number of interventions increases, or supply the missing exterior of the closed surface.
