# Characteristic turning crosses the minimum curvature threshold on a large marked stadium and both sign changes

**Proved.** There is a common rotational metric
$$
                     dy^2+J(y)^2 dx^2,\qquad x\pmod L,
$$
on a whole annulus including $|y|\le1.60$, with smooth embedded realizations continuous in spatial $C^2$. The waist is a planar convex oval near a stadium. The following hold simultaneously.

* The absolute principal curvatures are strictly below one and the entire closed annulus as a set, including its boundary, has reach greater than one.
* The first diameter is less than $9.7$ and the marked discrepancy exceeds $3.06$. The images change. The same marked bound is witnessed solely on the waist. A static version has a half turn, two meridian mirrors and waist reflection.
* The metric has negative curvature on $|y|\le1.60$. Its two transitions to positive curvature are simple. Both **complete** positive collars are included, of fixed nonzero width.
* Although the smallest waist curvature is below $.00301$, one has $J'(1.60)>.00317$. Thus an extremal circle of that minimum curvature, used as comparison for the whole development, cannot even give a real circular solution to this depth.

The key estimate uses the **turning** between the two initial characteristic feet. Increasing the magnitude of the negative curvature after the feet have separated transfers an improvement from one characteristic to both. This gives a way through the barrier in the [constant-curvature comparison for a stadium](R940-weighted-angular-derivatives-continue-the-whole-stadium-cauchy-belt-until-an-explicit-amplitude-bound.md). The short final transition uses spatial analyticity, without a lower bound on the length scale of the metric change there.

For the [static sphere transfer](R940-automatic-transfer-to-changing-images-for-one-negative-belt-and-a-planar-waist.md), the missing geometric problem still includes closing **one** of these positive collars at a regular pole with rotational metric and keeping the required tube and diameter. The two collars are mirror copies. We do not claim a closed surface here.

## 1. Comparison with varying negative curvature

On $y\ge0$ prescribe $J(0)=1$, $J'(0)=0$, $J''=k(y)^2 J$ with $k>0$ smooth, initially nondecreasing. Use a plane unit speed positively curved oval $\gamma(x)$ at $y=0$, with $X_y$ vertical there, and choose the normal pointing out of the oval. Write $a,m,n$ for the entries of the normal differential in the orthonormal frame $e=X_x/J$, $V=X_y$. The initial values are
$$
              a=a_0(x)>0,\qquad m=0,\qquad n=-k(0)^2/a_0 .
$$
The equations are
$$
      (Ja)_y=m_x+J'n,\qquad (J^2m)_y=J n_x,\qquad an=m^2-k^2.              \tag{1}
$$
Set
$$
     R=\frac{k+m}{ka},\qquad S=\frac{k-m}{ka},\qquad
     h=J'/J,\quad \lambda=k'/(2k).
$$
As long as the two variables stay positive, one recovers
$$
     a=\frac2{R+S},\quad m=k\,\frac{R-S}{R+S},\quad n=-k^2 a R S .
$$
Direct substitution gives
$$
 \begin{aligned}
 D_+R&=\lambda(S-R)+hS(1+k^2 R^2),\quad D_+=\partial_y+(kS/J)\partial_x,\\
 D_-S&=\lambda(R-S)+hR(1+k^2 S^2),\quad D_-=\partial_y-(kR/J)\partial_x.
 \end{aligned}                                                            \tag{2}
$$
These are cooperative source terms for $\lambda,h\ge0$. The common value of a spatially homogeneous pair starting at $1/c$ is
$$
                       B_c(y)=\frac{J(y)}{\sqrt{c^2-J'(y)^2}} .            \tag{3}
$$
For $p\le a_0\le A$ we therefore have $B_A\le R,S\le B_p$ until $J'=p$. Indeed at a first extremal contact apply the corresponding transport derivative, using the sign of the other component in the source. Equivalently integrate the Lipschitz bound on the two positive parts of a violation along characteristics. The comparison works from any intermediate time at which both bounds hold. Whenever $B_A\le R,S\le B_c$, all principal curvatures are in
$$
                    [-k^2 B_c,\ 1/B_A].
$$
The determinant is $-k^2$ and the trace $2(1-k^2 R S)/(R+S)$ decreases separately in the two positive variables, proving this last assertion.

For completeness the estimates continue smooth solutions, including through a steep upward change of $k$. Put $U=(R+S)R_x$, $W=(R+S)S_x$. Then
$$
 D_+U=\lambda(W-U)+h[(1+3k^2RS)U+(1+k^2R^2)W]                              \tag{4}
$$
and there is the switched equation for $D_-W$. The speed derivative term cancels against the derivative of the weight $R+S$. Thus with bounded positive $R,S$ away from zero, the suprema of the first spatial derivatives are bounded independently of the ramp slope. The $\lambda$ terms have nonpositive contribution at the larger absolute extremum. Differentiating (2) further gives the same damping for the highest derivatives with the other terms bounded by a linear function of their suprema once lower orders have been bounded.

One can use ordinary local characteristic iteration for (2). Freeze the two velocities and sources at the preceding iterate and integrate the scalar equations from the initial circle. On a sufficiently short interval the differentiated transport equations preserve a common $C^2$ spatial bound, by choosing that bound larger than twice the initial one and using the integral inequalities for the first and second derivatives. Differences in $C^0$ then contract by the short interval length times a fixed Lipschitz bound, including the product of the velocity difference with the bounded first derivative. Interpolation gives the classical solution, and differentiation or repeating with higher bounds yields smoothness. The estimates above permit continuation over every compact interval with the stated amplitude bounds. All spatial developments are periodic because the initial frame and position are periodic and solve the initial frame equations. Integrating the frame in $y$ keeps these data periodic, and (1) is exactly compatibility for the $x$ equations. This constructs actual immersions.

## 2. Turning between the two feet

First take $k=k_0>0$ constant until $y=u$. For any point at that level, use the lifts of the two backward characteristics, with $x_+(v)\le x_-(v)$ for $0\le v\le u$. The positive characteristic has the left starting point. Put
$$
                   I(v)=\int_{x_+(v)}^{x_-(v)}Ja\,dx .
$$
By (1) the two boundary speeds give
$$
              I'=-2k_0+J'\int_{x_+}^{x_-}n\,dx,\qquad I(u)=0 .             \tag{5}
$$
Indeed $Ja x_+'=k_0-m$ and $Ja x_-'=-k_0-m$. Thus, so long as $J'(u)<p$,
$$
  2k_0u\ \le\ I(0)\ \le\
         2k_0u\exp\!\int_0^u h k_0^2 B_p^2\,dv
     =\frac{2k_0u}{\sqrt{1-(J'(u)/p)^2}} .                                 \tag{6}
$$
For the upper bound use $-n\le k_0^2 a B_p^2$. Evaluate the integral by $J''=k_0^2 J$. The initial separation is measured in turning angle regardless of how long the nearly straight arc is in arclength.

Suppose the possible intervals of initial turning in (6) cannot have both endpoints where $a_0<g$, for some $p<g<A$. This holds, for example, if the bad intervals have smaller turning than the lower bound and their intervening gaps have greater turning than the upper bound. At least one of $R,S$ at each point of $y=u$ is at most
$$
                    B_p(u)-(1/p-1/g).
$$
In fact on the corresponding characteristic the gap below $B_p$ is nondecreasing by (2) with $\lambda=0$.

Now increase $k$ to $k_1>k_0$ in a short smooth monotone transition of length $\eta$, constant to all orders where it meets the plateaux. Uniformly at its end both variables are at most
$$
           B_p(u)-\tfrac12(1-k_0/k_1)(1/p-1/g)+O(\eta).                    \tag{7}
$$
The old comparison remains valid over this short change since $J'(u)<p$. By (4) the two transport terms at fixed $x$ are uniformly bounded. So the sum changes by $O(\eta)$ and the difference becomes $k_0/k_1$ times its starting value up to $O(\eta)$, by integration of the damping term. Equivalently the new pair is the old pair averaged with its interchange using weight $(1-k_0/k_1)/2$. Formula (7) follows. All constants may depend on the fixed smooth initial profile. By compactness one choice works for a compact smooth family of profiles with the same strict inequalities.

If the right side of (7) without the remainder is $B$, one can restart comparison with **any**
$$
                  p<c<\sqrt{J'(u)^2+(J(u)/B)^2}                           \tag{8}
$$
for sufficiently small fixed $\eta$. The strict inequality applies to (3) at the new starting time by convergence of $J,J'$ to their old values at $u$. This is an effective improvement of the comparison rate, including in cases where $J'$ later exceeds the actual minimum waist curvature.

## 3. A waist and a complete belt

On a quarter of a symmetric stadium prescribe planar curvature
$$
           p=.003\quad\text{for length }3.10,\qquad
           A=.90\quad\text{for length }(\pi/2-.0093)/.90 .
$$
Start at the upper middle point, moving right, with tangent turning toward the right-hand tip. Reflect this arc in both axes. The perimeter $L$ is less than $19.35$. Use the same periodic arclength and convolve the curvature on the circle with a narrow Poisson kernel. This keeps the total turn, periodic half turn and both mirror symmetries. The integral of the tangent gives a simple closed strictly convex analytic curve. Closure follows from the opposite tangents after half the period, and simplicity follows from positive curvature and one full turn, since each tangent line is a support with just one contact.

Use a compact interval of sufficiently narrow positive smoothing scales. The initial curvatures lie in $[p,A]$ with minimum below $.00301$. Each of the two low-curvature intervals, including all points where $a_0<g=.85$, has total turning below $.019$, and the intervening intervals have turning above $3$. Indeed the limiting low interval has turn $.0186$, and on closed subintervals strictly inside the high-curvature arcs the Poisson convolutions tend uniformly to $.90$. The limits of the horizontal and vertical radii are
$$
      D_x=\frac{\sin(.0093)}p+\frac{1-\sin(.0093)}A,\qquad
      D_y=\frac{1-\cos(.0093)}p+\frac{\cos(.0093)}A .
$$
They satisfy $D_x-D_y>3.074$ and $D_x<4.202$. The maximum norm of the limiting curve is $D_x$, by the two circular arc formulas (the norm increases from the middle to the tip). Thus in the chosen smoothed family the difference of radii exceeds $3.07$ and the maximum radius is below $4.21$.

Use the parameters
$$
             k_0=.020,\quad u=.50,\quad k_1=.052,\qquad Y=1.60 .
$$
At $u$, $J=\cosh(.01)$ and $J'=.020\sinh(.01)$. Formula (6) puts the turning between $.020$ and $.0201$, covering neither a pair of feet in one bad interval nor a pair in different ones. The bound $B$ in (7) is below $231.90$ and the upper endpoint in (8) exceeds $.00431$. Use $c=.00431$. In the limit of a zero transition length,
$$
  J(Y)=J(u)\cosh(k_1(Y-u))+J'(u)\sinh(k_1(Y-u))/k_1
$$
and likewise for its derivative. With a sufficiently small positive transition length,
$$
         J(Y)<1.002,\qquad .00317<J'(Y)<.00318,\qquad B_c(Y)<345 .
$$
The scalar comparisons follow, for example, by Taylor expansion of $\cosh,\sinh$ through degree eight with absolute errors below $10^{-14}$ at these arguments. For the first plateau and the short transition the upper bound for $R,S$ is below $335$. Therefore the absolute principal curvatures on the whole belt are at most $.934$, by Section 1. Reflect across $y=0$ for the full interval $[-Y,Y]$. This is smooth at the waist by uniqueness for the smooth equations with $J$ even, $m$ odd, $a,n$ even, and the initial planar and vertical data.

## 4. Position, injectivity and the tube

Write a subscript $h$ for horizontal projection in the fixed waist plane and use $z$ for the vertical coordinate. Half-period translation in $x$ acts by spatial half turn, by uniqueness of the development. On $0\le y\le Y$ the frame satisfies
$$
       V_x=J'e-JmN,\qquad e_y=-mN,\qquad V_y=-nN .
$$
In particular
$$
       |V_h|\le (L/4)\sup_x |V_x|\le(L/4)\sqrt{J'^2+J^2 k^2}<.254,
$$
since $|m|\le k$ and the difference of the two opposite horizontal projections is twice either norm. On the first plateau the bound is $.098$. Also
$$
                |e-e(x,0)|\le\int_0^Y k\,dy\le .0672 .
$$
It follows that $V_z>.967$, $|N_z|\le |V_h|$ and $N\cdot N(x,0)>.96$ by orthogonality and continuity. In the horizontal plane the ratio of the absolute component of $N_h$ along $e(x,0)$ to its component along $N(x,0)$ is below $.071$. Since $-n\ge0$, integrating $V_y$ and then $V$ gives
$$
 \begin{gathered}
   |X_h-\gamma|\le .50\cdot .098+1.10\cdot .254<.329,\qquad
   |X_z-y|<.054,\\
   X_h=\gamma+\mu N(x,0)+E,\qquad \mu\ge0,\qquad |E|<.024 .
 \end{gathered}                                                            \tag{9}
$$
These hold after reflection too. In particular the diameter is below $2\sqrt{(4.21+.329)^2+1.60^2}<9.64$. For any two points the separation of their horizontal projections is at least the corresponding waist chord minus $.048$. Indeed displacing the two planar endpoints individually along their outward normals cannot decrease the chord, by the support inequalities for the oval.

Let $l$ be the shorter circular arclength separation of the two waist labels. The waist chord is at least
$$
           \frac{2}{.90}\sin\!\left(\frac{\min(.90 l,\pi)}2\right).
$$
For $l\le\pi/.90$ project the arc on its middle tangent, bounding the turn by $.90$ times the distance from the middle. For larger separations minimize the chord on the compact set of pairs with $l\ge\pi/.90$. Away from its lower boundary a minimizing chord is normal at both ends. It is then a width of the oval, at least $2/.90$ by integrating the projection of the tangent through a half turn with radius of curvature at least $1/.90$.

If the intrinsic distance on the annulus is at least $\pi$, then $(1.002l)^2+|\Delta y|^2\ge\pi^2$ by the straight path in the parameter plane. The preceding chord bound is at least $.69\min(1.002 l,\pi)$ by concavity of sine, since $2\sin(.90\pi/(2\cdot1.002))/(.90\pi)>.69$. So by (9) the spatial separation is at least
$$
              .69\pi-\sqrt{.048^2+.108^2}>2.04.                           \tag{10}
$$

For smaller intrinsic distance $d>0$ use an intrinsic minimizing geodesic. One can extend $J$ smoothly and evenly to all real $y$ increasing for positive $y$, so that there is a minimizing geodesic on the complete cylinder. It stays in the annulus since $y''=JJ'(x')^2$ along it, precluding an exterior strict positive maximum or negative minimum (the case $x'=0$ throughout is immediate). It therefore minimizes also on the annulus. Put $r=1.01$. Its image has curvature bounded by $1/r$, so its projection on its middle unit tangent has displacement at least $2r\sin(d/(2r))$. This proves injectivity for the remaining pairs. If a world point had both endpoints as nearest feet at distance $\rho<r$, its vectors from the first and last foot would have projections on the middle tangent at most $\rho\sin(d/(2r))$ and at least $-\rho\sin(d/(2r))$, respectively. This uses the one-sided derivative inequalities along the geodesic at its endpoints and the fact that each endpoint tangent turns by at most $d/(2r)<\pi/2$ relative to the middle one. Subtraction contradicts the displacement bound. Together with (10) this proves reach at least $1.01$, including at the edges.

## 5. Two actual changes to positive curvature

First the data at $Y$ are analytic in the circular coordinate with a positive common radius. Here are details to keep this assertion independent of time analyticity. For (2) use
$$
       M_j=\frac1{j!}\max(\|\partial_x^j R\|_\infty,\|\partial_x^j S\|_\infty).
$$
Choose $C$ to dominate $M_1$ strictly on the interval, by (4). For $j\ge1$ the bounds
$$
                   M_j\le C\,U(y)^{j-1}/j^2,\qquad U(y)=U_0 e^{C_1 y}
$$
hold for sufficiently large constants $U_0\ge1,C_1$. Indeed the initial bounds hold strictly by the common analytic radius. On differentiating the transport equation at order $j$ the commutator contributes at most
$$
         (k/J)\sum_{i=1}^j(j-i+1)M_i M_{j-i+1}.
$$
The other contributions are sums for products of at most three factors with indices adding to $j$, with bounded coefficients for the fixed smooth ramp. Under the proposed bounds the total is at most $C_2 j U^{j-1}/j^2$ with $C_2$ independent of $j$. Use $\sum_{i=1}^{b-1} i^{-2}(b-i)^{-2}\le C_3/b^2$, by splitting at $b/2$, and the separate bound on $M_0$. Choosing $CC_1>2C_2$ prevents a first contact along either characteristic for $j\ge2$, first for any finite set of orders $1,\ldots,j_{\max}$ and hence for all orders. This proves the claim, also for $a,m$ by the positive lower bound for $R+S$.

Continue the metric by prescribing $K=-J''/J$ to increase smoothly from $-.052^2$ to $10^{-5}$ on $[Y,Y+\delta]$, constant to all orders at the ends, with derivative strictly positive in the interior. Keep it constant up to $Y+2\delta$. Use the first two equations in (1) with
$$
                         n=(m^2+K)/a .
$$
These give a spatially analytic solution for all sufficiently small fixed $\delta>0$. To verify uniform existence as the transition is shortened, write the system as
$$
                u_y=A(y,u)u_x+B(y,u),\qquad u=(a,m).
$$
All coefficients are uniformly bounded and analytic in $u$ on a common complex neighborhood of the initial range, since $a\ge1/345$ at $Y$ and only $J,J',K$ occur, without derivatives of $K$. The spatial Taylor series at each real center $x_0$ admit the following common majorant. Introduce a parameter $\lambda$ multiplying the right side and recursively expand in $\lambda$ by integration from $Y$. Subtract the constant $u(Y,x_0)$ and majorize the absolute Taylor coefficients in $x-x_0$ componentwise by the power series in $z$ and $t=\lambda(y-Y)$ solving
$$
                W_t=\frac{C(1+W_z)}{1-CW},\qquad
                W(z,0)=\frac{Cz}{R_*-z}.
$$
Here $R_*>0$ is below the initial analytic radius and $C$ is sufficiently large, uniformly in the center. The geometric series majorizes both analytic coefficient functions about $u(Y,x_0)$ including the finite sums over components. Products and spatial differentiation preserve coefficient domination, and integrating each $(y-Y)^i$ gives the factor $1/(i+1)$ in the power recursion. The scalar solution has nonnegative Taylor coefficients by that recursion and converges near zero. In fact $W+z$ is constant on each characteristic and starting at $z_0$ one has
$$
      W-CW^2/2=W(z_0,0)-CW(z_0,0)^2/2+Ct,\quad z=z_0+W(z_0,0)-W .
$$
These equations give an analytic solution by local inversion at the origin. The original series thus converges for $\lambda=1$ for a positive time independent of the width of the transition. Its coefficients in $\lambda$ are the same recursively defined periodic functions on overlapping disks. The integral equation yields smooth real solutions, continuous in the chosen compact family of waists. At the join with the preceding development all derivatives agree by the common initial functions and the equations.

Uniformly on the added collar, $a,m$ change by $O(\delta)$, even though $n$ can change substantially. We have
$$
       |a|\le .90+O(\delta),\qquad |m|\le .052+O(\delta),\qquad
       |n|\le 345(.052^2+10^{-5})+O(\delta).
$$
Consequently both principal curvatures have absolute value below $.99$, since $(.99-.90)(.99-.94)>.052^2$. As before the periodic frames and positions develop and extend the whole belt. Reflecting at the waist gives the second positive collar. All inequalities in (9) persist for short enough extensions by strict uniform slack and bounded first derivatives, taking the same decomposition into initial normal and tangent and allowing a further $O(\delta)$ horizontal error. Also $J<1.002$ and $J'>0$ on the added upper collar. The argument in Section 4 applies unchanged with diameter below $9.7$ and reach at least $1.01$.

## 6. The common material clock

Vary the Poisson scale between two distinct nearby positive values in the chosen interval and translate the circular argument by $tL/4$ at time $t\in[0,1]$. These are smooth embedded realizations with the same first form. A pair of opposite waist tips moves to the opposite short-axis ends at the final time. By decreasing the interval of smoothing scales toward zero, the difference of these two half-chords exceeds $3.06$. The triangle inequality gives at least this much marked discrepancy after any rigid motion, including orientation reversal.

The waist is intrinsically the unique shortest essential loop as an image. Its length is $L$, and equality in the lower bound from integrating $|dx|$ forces $y=0$ because $J>1$ elsewhere and nonconstant $y$ adds length. Hence congruent images would have congruent waists, with curvature functions related by an arclength shift or reversal. Every nonzero Fourier coefficient of nonconstant order of the original piecewise curvature changes its modulus strictly with the Poisson scale. At least one exists. Thus the endpoint images are incongruent and the unmarked distance modulo rigid motions is positive by compactness after bounding translations. One may instead keep the scale fixed for the static version with all of the indicated symmetries.
