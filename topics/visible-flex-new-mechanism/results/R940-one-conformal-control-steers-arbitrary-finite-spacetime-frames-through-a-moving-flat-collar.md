# Steering a repeated material mark at different times by the developed straight lines

**Proved.** In a sufficiently short flat collar of the [moving thick belt](./R940-the-tilted-moving-belt-passes-through-positive-curvature-to-two-prescribed-flat-ends.md), a single time-independent conformal change of metric supported between the ends gives independent changes of **all six position and frame coordinates** at any finite list of exit events with different developed rulings. This works about **zero** metric change. A material point may be specified at multiple times, and the mixed curvature may vanish. For any prescribed finite list of distinct angle-time pairs, an arbitrarily small common choice of phase and sufficiently close flat collars of the constructed belt can meet the different-line condition.

There is also a constraint in continuous time. For each fixed exit point the two material tangent components of the infinitesimal displacement are the value and the angular derivative of **one** function of an oriented line. In particular, the derivative in time of the two-component vector in a common developed coordinate frame is perpendicular to the current ruling. This concerns the linear response of a flat collar, and is not a rigidity statement about a curved replacement.

This strengthens the [third-order finite control](./R940-an-exact-belt-control-of-finitely-many-exit-positions-and-frames-with-unchanged-end-metrics.md), which worked with a change only in the angular metric entry, with two different end invariants and distinct angular stations. Here both diagonal entries vary by the same factor, with the full first form fixed on neighborhoods of both ends. Each design still uses the same metric through all times.

## Perturbation and actual nonlinear solutions

We use a short subcollar of the increasing flat end, with $f=F+\alpha v$ there, $F>0$, $\alpha=.95$, and $a$ bounded away from zero. The two directions $E,W$ are the unit angular and transverse directions. All developments and comparisons of tangent components take place in the plane of the intrinsic metric, locally on its cover. Choose the unit ruling $D$ pointing toward the exit. The original isometries send the straight lines in that direction field to straight lines in space. The normal is constant along them, and the field is transverse to the two ends, since $D$ is proportional to $W-(b/a) E$. We shorten the collar so the lines go directly from one end to the other, in a uniform angular neighborhood of each followed direction. Two such segments count as different when they are distinct in the material collar. A repeated intersection at the exit does not identify segments with different slopes.

Choose the change of first form
$$
                         g_\delta=e^{2\delta p(s,v)}g_0
$$
where $p$ is smooth, real analytic in angle on a common complex strip and supported in an interior transverse interval. We may use any fixed finite span of such functions with small coefficients. No time dependence is introduced in $p$. Starting from the unchanged incoming data one has an actual family of isometric immersions on the full short collar, analytic in the coefficients, smooth across its ends. Here is the extension of the analytic-in-angle argument to both diagonal entries.

For the differential-of-normal convention use the covariant second form $H_{ij}=\langle n_i,X_j\rangle$, coordinates $1=s,2=v$. Set
$$
 H_{22}=(K\det g+H_{12}^2)/H_{11},\qquad
 \partial_2 H_{1j}=\partial_1 H_{2j}
        +\Gamma^k_{2j}H_{1k}-\Gamma^k_{1j}H_{2k}.
$$
The two Christoffel terms with lower pair $12$ cancel in the covariant equation. This again has the first-order form with analytic angular coefficients and nonzero denominator used in the uniform continuation proof of the flat ends. The original strip width and bounds can be used with slack, by requiring the perturbation and its metric derivatives through order two small on the complex strip. This fixes the allowed transverse width **before** choosing any high angular frequencies. Frequencies may then reduce the size of the available coefficient neighborhood. Integrate
$$
  \partial_i X_j=\Gamma^k_{ij}X_k-H_{ij}n,\qquad
  \partial_i n=H_{ij}g^{jk} X_k
$$
and the position in the transverse direction. Their compatibility equations are Gauss and Codazzi just imposed. This recovers both the first form and the angular equations from the prescribed entrance values. Periodicity follows from uniqueness of the constructed series and the transverse ODE.

The control can vanish on a neighborhood of the entrance, giving the same solution there. In fact the analytic-in-angle solutions in the uniform construction are unique within that class. On an angular disc one may compare the difference by iteration of its homogeneous linear first-order integral equation with zero initial value. In $n$ iterations shrink a complex disc of radius $r$ to radius $r/2$ in $n$ equal steps. Each bounded coefficient and one derivative cost at most $C(1+2n/r)$ per step, whereas ordered integration gives $|v|^n/n!$. This tends to zero for short enough time and one repeats on overlapping intervals. The same argument permits starting a little before the insertion, with a flat neighborhood also retained beyond the exit. Small perturbations preserve the original closed extension with its strict geometric bounds, using the changed belt in the exterior cutoff. This does not make the remaining tube return isometric.

## The exact derivative on a moving developable strip

Use a developed plane with ordinary gradient $\nabla$, $D=(\cos\theta,\sin\theta)$, $J=\partial_\theta D$. For the variation of the spatial immersion write
$$
             \partial_\delta X|_0=dX(w)+C n .
$$
The tangent field $w$ is written as a plane vector by the fixed development. The linearized first form reads
$$
                   \operatorname{sym}\nabla w+C H=p\,\mathrm{Id},      \tag{1}
$$
with $H$ the original shape form in developed coordinates. Put $A=w\cdot D$, $B=w\cdot J$. Since $H(D,\cdot)=0$ and $\nabla_D\theta=0$,
$$
           \nabla_D A=p,\qquad \nabla_D B=-\nabla_J A+B\nabla_J\theta .
$$
For a point $q$ and a trial angle $\phi$ define
$$
           I(q,\phi)=\int_{u_{\rm in}}^0 p(q+u D(\phi))\,du,
$$
where the lower endpoint is on the entrance. All differentiations of the integral may ignore that endpoint since the control vanishes on a neighborhood of the entrance. Superscript $q$ below means a partial derivative at fixed angle. Thus $\nabla^q_{D(\phi)} I=p$ and
$$
           \nabla^q_{D(\phi)} I_\phi=-\nabla^q_{J(\phi)} I .
$$
Using the incoming zero values and uniqueness on each segment gives
$$
        \boxed{\, A(q,t)=I(q,\theta(q,t)),\qquad
                   B(q,t)=I_\phi(q,\theta(q,t)) .\,}                 \tag{2}
$$
Indeed $\nabla_J A=\nabla^q_J I+I_\phi\nabla_J\theta$, so the second component solves exactly the required equation. In material plane coordinates (2) implies
$$
                           D\cdot\partial_t w=0                        \tag{3}
$$
at the exit wherever the base movie is differentiable in time. This follows by differentiating $A D+B J$ at fixed $q$. If $\theta$ repeats then the two developed components repeat as well. Formula (2) is local on the angular cover and transforms by the fixed development rotation on changing lifts.

## Independent finite controls

We first take smooth test functions to prove surjectivity of the explicit derivative formulas, and will realize the rank using analytic angular controls. For a finite list of different rulings select on each an open interior subsegment, with a neighborhood missing all the other listed segments. Such subsegments exist: two different straight segments in the collar intersect transversely whenever they meet in the interior, since equality of the line and direction there would extend to the same first hits on both boundaries. The segments are compact, with transverse end crossings, and one can work in a common interior range.

Write $q(s)$ for the developed exit circle. Near one chosen segment use plane coordinates $x$ along $D$ measured from the exit point and $y$ along $J$. Test functions supported in its selected neighborhood can prescribe arbitrarily the full jet of order three at the given $(s,\phi)$ of
$$
                         (s,\phi)\longmapsto I(q(s),\phi).
$$
For total derivative order $l=0,1,2,3$, use $p(x,y)=g(x)y^l/l!$ times a smooth cutoff in $y$ equal to one near the segment. This gives zero lower derivatives. The derivatives $\partial_s^{l-k}\partial_\phi^k$ at order $l$ are exactly
$$
                 (q'(s)\cdot J)^{l-k}\int g(x)x^k\,dx,\qquad 0\le k\le l.
$$
The projection is nonzero by transversality. The first $l+1$ moments on any open interval are independent, for example by using powers through $l$ times a positive interior bump and their positive definite moment matrix. Increasing $l$ successively proves the jet assertion. Controls for other listed segments have no effect on these jets.

At the specified time use local variables $s,\phi-\theta(q(s),t_i)$. An arbitrary third jet in these variables gives arbitrary angular two-jets of both $I$ and $I_\phi$ along the angle graph. By (2) the same is true of the two tangent components of $w$ in $E,W$, since the change of bases along the exit is a rotation or reflection. The final step is purely kinematic. Denote these components by $U,V$ and the normal component by $C$. At the exit let $f$ be the metric radius and $\alpha=f_v$ at that station. If the variation of $E$ has components $p_1,p_2$ in $W,n$, and the variation of $W$ has component $p_3$ in $n$, then
$$
 \begin{aligned}
  C&=-(U_s+\alpha V)/(fa),\\
  p_1&=V_s/f-\alpha U/f+b C,\qquad
  p_2=C_s/f-aU-bV,\\
  p_3&=((p_1)_s+f b p_2)/(fa).
 \end{aligned}
$$
These follow by varying $X_s=fE$ and $W_s\cdot E=\alpha$ where the metric is unchanged. As in the third-order construction this is a nonsingular linear map of the six tangent jet entries onto three position components and three frame rotations. In particular this step permits $b=0$.

Choose six controls per event with nonsingular combined matrix. Approximate each smooth test function by a finite Fourier sum in the periodic material angle with smooth transverse coefficients. The sums retain the common transverse support restriction and converge in every fixed finite differentiability norm, by integration by parts. All entries of the displayed linear response converge since only finitely many derivatives and finite integrals on the segments occur. A finite choice therefore retains full rank. The actual metric with the linear combination of these controls in the exponent has a smooth finite-dimensional exit map. The inverse function theorem gives an open neighborhood of the original positions and frames without changing the entrance or either end metric. The size of the neighborhood may deteriorate with the list.

## Different times at the same material angle on the actual belt

Write $P=\pi/2$. At the central circle the slope $-b/a$ as a function of material angle is $h/k$ evaluated at $s+tP$. For the profiles of the tilted construction $h=-\psi'$ is strictly positive in the first quadrant, strictly negative in the second, and zero precisely at the axes. For two times differing in phase by less than $P$ but more than zero, put the first argument on an axis. The other slope is nonzero. For phase difference exactly $P$ use an interior argument in the first quadrant, giving opposite signs. Thus for every pair of distinct times in the list the two slope functions are distinct. The uniform short continuation into the flat zone preserves this distinction for a finite list, by the strict test at one angle for each pair and the uniform $O(|v|)$ estimate in that construction.

At the exit these are real analytic angular functions. The original radial control commutes with a common angular shift. For each repeated angle in the list we may therefore avoid equality for all its distinct times by one arbitrarily small common phase choice, avoiding finitely many discrete sets. This fixes a single starting movie before changing the metric. Single events at different angles already have distinct outgoing endpoints in the material. The phase choice leaves the displacement tests valid by shifting their material labels together. The control construction gives simultaneous finite interpolation on that movie. The derivative condition (3) explains why letting the lists grow does not by itself give a solution for a continuous seam.
