# R1666. A shallow floor forces positive curvature inside each sliding low sector

The high and low sectors in a four-mark disk can move across the material. There is then a restriction on the **intrinsic** curvature in a very short strip inside the cut. We give a local test including nonradial extensions, using one real lower face. Only the entrance data are prescribed. The cap need not preserve the spatial symmetries of the entrance. All numerical hypotheses below are inequalities on the true continuous traces.

## Geometry for the test

Assume a completed connected closed embedded surface of reach at least $\rho=.2576$, with a planar lower disk of radius at least one at $z=-1.02$ and downward exterior normal. The actual requirement $.1D_0$ implies this reach if the initial surface also has an upper horizontal unit circle at $z=0$ with upward exterior normal. Indeed internal tangent balls of radius $b=.1D_0$ at opposite azimuths of the two unit circles give $4b\ge\sqrt{1+(.51-b)^2}$ by the diameter of the solid. This fails at every $b\le.2576$.

Continue the boundary meridians by **actual geodesics of the completion** into the cap. Denote length from the cut by $s$, material angle by $u$. Write the metric $ds^2+r^2du^2$, $p=r_s$, and suppose throughout the initial circle
$$
              .774\le r(0,u)\le.776,\qquad .632\le p(0,u)\le.635 .
$$
Write $F$ for the position, $E=F_s$, $T=F_u/r$, $N$ for the outer unit normal, and $l,m,n$ for the second form in the frame $E,T$ in this order. Take a low arc $J=[u_0-a,u_0+a]$ with $.159\le a\le.161$. Let $W$ be a fixed unit vector with $W_z=.16$. Write $F_*=F(0,u_0)$. On this entrance arc assume
$$
 \begin{gathered}
 -.27<z<-.247,\quad |F_{\rm hor}|<.73,\quad E_z<-.95,\quad
                   W\cdot N>.80,\quad n>3,\\
 W\cdot(F-F_*)\ge0,\qquad W\cdot E(0,u_0)<0,\\
 W\cdot(F-F_*)>.012,\qquad W\cdot E\ge0\qquad
                        \text{at both ends of }J .
 \end{gathered}                                                     \tag{1}
$$
The nonnegative height condition follows already from $W\cdot T(0,u_0)=0$ and the first line, since $\partial_u(W\cdot T)\ge.774(3)(.80)-.635>0$. The high arc used below only needs $n<-3$ at the cut, and the same length and metric bounds. It may belong to a second configuration of the same metric.

**Conclusions.** Inside $0<s<.06$, $u\in\operatorname{int}J$, there must be a point of strictly positive Gaussian curvature where the outward second form is positive definite. But on each fixed level $0\le s\le.06$ the angular curvature is positive somewhere in the low arc and negative somewhere in the high arc. In particular a single surface with both arcs cannot have a radial metric on this short continuation. Neither condition assumes that the geodesics remain disjoint globally.

For a strong spatial-$C^2$ movie with one fixed metric, if the **same material interval** is low at one time and high at another then on every such level there is a point of $K\le0$ in that interval. Thus a full slide forcing the two entrance tests on each interval of the given length requires a positive-curvature point inside every corresponding rectangle, and a nonpositive-curvature point at **every depth** in each of those intervals. The conclusion still allows suitable nonradial distributions.

## The depth strip and the angular sign

The coordinates used here exist as local immersions throughout the indicated strip. Indeed the angular Jacobi coefficient solves $r_{ss}=-Kr$. Since $|K|\le1/\rho^2$, until a possible first zero we have
$$
 r\le .776\cosh(s/\rho)+.635\rho\sinh(s/\rho)<.85.
$$
For example subtract the comparison solution and use the positive $\sinh$ kernel of the inhomogeneous equation. This gives $|p|\le.635+.06(.85)/\rho^2<1.41$ and then $r\ge.774-.06(1.41)>0$. This excludes a zero. Only local coordinates on the parameter rectangle are needed even if the exponential map has an overlap.

For spatial $C^2$ regularity one may justify this Jacobi statement by smooth approximation of the immersion in $C^2$. Curvatures converge uniformly by Gauss, and geodesics converge by the inverse-flow estimate in [R1649](R1649-finiteness-in-every-affine-plane-of-second-forms-on-any-closed-surface.md). Smooth initial curves with converging two jets give convergent initial frames and frame derivatives. The Jacobi equations in parallel frames then have uniformly convergent coefficients and data, so the angular derivatives of positions and velocities converge uniformly as well. This proves the claimed local coordinates, including Gauss orthogonality. In particular $T$ is the transported angular direction. It can also be written by the cross product of $N$ and $E$ up to a fixed sign. The identities below thus use continuous first derivatives of the frame, without assuming a derivative of $K$.

The angular derivative of $T$ is $-pE+rnN$, and $T_s=mN$. Commuting derivatives and taking the normal component gives
$$
             (rn)_s=m_u+pl .
$$
This holds weakly by the frame identities or smooth approximation and integration. It requires no $r_u$ term. Integrating on a rectangle bounds the loss of $\int_J rn\,du$ from the initial level by
$$
        \frac{.06}{\rho}(2+2a\cdot1.41)<.573 .
$$
At the cut this integral exceeds $.774(2a)3>.738$ on the low arc. On the high arc it is below $-.738$. This gives the two sign assertions throughout, even after the earlier boundary symmetry has been lost.

## A tilted height achieves an interior minimum

Minimize the scalar function $W\cdot(F-F_*)$ on the low rectangle. Its minimum is negative by the inward derivative at the middle of the entrance. It cannot occur at $s=0$. On either side the geodesic acceleration is bounded by $1/\rho$, so the function is at least $.012-s^2/(2\rho)>0$ by the end inequalities. Also $W\cdot N>.80-.06/\rho>0$ throughout the rectangle.

On the far edge $s=.06$,
$$
       z<-.247-.95(.06)+.06^2/(2\rho)<-.297,\qquad E_z<-.71 .
$$
If a minimum were attained there, we would have $W\cdot T=0$ and $W\cdot E\le0$. Write $W=\alpha N-\beta E$ with $\alpha>0,\beta\ge0,\alpha^2+\beta^2=1$. Since $.16=\alpha N_z-\beta E_z$, necessarily $N_z\le.16$. Otherwise the right side exceeds $.16(\alpha+\beta)\ge.16$.

Consider the exterior unit-normal offset $Y=F+\rho N$ there. Its height satisfies
$$
                -.27-.06-\rho<Y_z<-.297+.16\rho<-.255 .
$$
Its horizontal radius is below $.73+.06+\rho=1.0476$. On the lower disk choose the point nearest its horizontal projection in the unit disk. The corresponding **interior** ball center is at height $-1.02+\rho=-.7624$ and horizontal distance at most $.0476$ from $Y$. The two centers have distance at most
$$
                   \sqrt{.0476^2+(.7624-.255)^2}<.5152=2\rho .
$$
This is impossible since the tangent balls are on opposite sides of the whole closed surface.

The minimum is therefore interior with a strict gap from the boundary. Perturb $W$ to a nearby regular value of $N$ on the open rectangle. Such values exist by Sard's theorem for the $C^1$ normal map between two-dimensional manifolds. A minimum of the new linear functional stays interior and has that outward normal by the strict positive normal pairing. Its second form is positive semidefinite by the minimum property in any regular surface chart. Regularity of the Gauss value makes it definite. This proves the positive-curvature assertion without assuming a nondegenerate minimum of the original height.

## Passing to the material statement

For a radial continuation a single positive $K$ gives a whole positive level. Everywhere on that level the second form is definite of one sign by connectedness. The two arc tests contradict this. If instead low and high occur on the same material interval at different phases and $K>0$ on that interval at one fixed depth, the outward second forms are definite of one sign throughout the product of that interval with the time path. Indeed the intrinsic curvature is fixed by the common metric and the outward normal is continuous. This again contradicts the two arc tests. It suffices to compare the same continuation coordinates since their geodesics are intrinsic.

For the motivating [fourfold geometry](../notes/2026-12-10-r1661-four-saddle-sectors.md), specifically the sector sampled around the low mark with half width $.16$, the low central direction is $e=(1,1,0)/\sqrt2$ and $W=-\sqrt{1-.16^2}\,e+.16e_z$. These tests distinguish two separate design changes. Keeping the floor while abandoning angular symmetry requires the positive and nonpositive points just proved. A deeper lower face changes the ball comparison itself. The statement is conditional on (1) over an entire arc and makes no inference of those continuous inequalities from a finite sample.
