# A uniform depth cost on the actual inverted waist, independent of the radial profile

Take the waist of the [61-step interior-orbit disk](../notes/2026-12-10-the-released-intercepts-support-an-interior-eight-point-orbit-with-sampled-focal-room-but-fail-the-cubic-tests.md), or any two-mirror waist with the following open data. Work in waist arclength, $J(0)=1,J'(0)=0$, on the half period $[0,W]$ between long ends. The net turn is $\pi$, $W=\pi C$ with $1.08987<C<1.08989$. The weak circular arc has curvature below $-.16073$ and angular width $\pi-2(.758)$ about the short end. Its containing negative lobe has initial mass
$$
 M_0\ge .16073\, C(\pi-1.516)>.2847 .
$$
Suppose the two bordering reversals are continued as in the [signed growth theorem](R940-the-opposite-characteristic-turns-away-from-each-new-simple-fold-and-forces-a-signed-growth-budget-on-the-whole-moving-lobe.md) through a first open saddle interval, with both axial mirrors, no change of sign within that lobe, and absolute principal curvatures bounded by $\Lambda=1/.295$. Then **this inverted mass cannot disappear at any depth $s\le .13629$** in that interval or at its limiting end. In particular a first saddle shorter than this cannot turn directly into a positive definite cap with these continuations. A flat separating strip is not an escape by itself: measure depth from the place where the saddle starts with these same data.

## Width paid by the rest of the half-circle

Set $A=\Lambda W<11.607$ and $Q=\int_0^W Jc\,du$. At the two mirrors $b=0$, so weak Codazzi gives $Q\ge\pi-A(J-1)$. The part outside the negative lobe of width $w$ must carry $Q+M\le J\Lambda(W-w)$. Thus
$$
 \Lambda w\le 2A-(A+\pi+M)/J .
$$
Since $M'\ge2d-\Lambda wJ'$ with $d=\sqrt{-K}$ and $J'\ge0$, dropping $M/J$ and integrating gives
$$
 M(s)\ge M_0+2I-2A(J-1)+(A+\pi)\log J,\qquad I=\int_0^s d.
$$
The estimate remains true if additional negative pieces occur in the complementary part.

## Optimizing the expansion from a fixed saddle cost

Use $x=\Lambda s\le .462$, $v=d/\Lambda\in[0,1]$ with $\int_0^x v=I$. Now $J_{xx}=v^2 J$ gives $J(t)\le\cosh t$ on $[0,x]$ by comparison. Consequently
$$
 J(x)-1\le\int_0^x (x-t)\cosh(t)\,v(t)\,dt
 \le \int_0^I (x-t)\cosh(t)\,dt
 =\cosh I -1+(x-I)\sinh I .
$$
Indeed the weight is decreasing since $(x-t)\tanh t\le x^2/4$, and moving all available mass to the left only increases its integral. The extremal bound corresponds to saturating the curvature bound first, then leaving the radius affine. It requires no particular smooth transition.

For explicit outward rounding put $z(t)=\cosh t-1+(.462-t)\sinh t$, $0\le t\le.462$. As $\log(1+u)\ge u-u^2/2$ and $0\le J-1\le z(I)<.109$, the entire possible loss from $M_0$ is bounded by
$$
 F(I)=(11.607-3.14159)z(I)+\tfrac12(11.607+3.14159)z(I)^2-2I.
$$
Here $z'\le .462,\ z''=-\cosh t+(.462-t)\sinh t\le-(1-.462^2/4)$, so $F''<0$. At $.262$ the value is below $.2735$ and the slope is between $.018$ and $.019$. These inequalities follow by summing the hyperbolic Taylor series through degree 10 with absolute remainder $2(.462)^{11}/11!$ for either function. The tangent to $F$ there therefore bounds $F<.2774$ on the whole interval. The remaining mass is greater than $.0073$. All lengths use meridian units, with $.462/\Lambda=.13629$.

This is an exact-metric filter conditional on the fold hypotheses. The two endpoint controls still leave the real radial target free to insert a longer negative shoulder, or to use a different initial curvature distribution. No uniform lower bound on Gram error is obtained here.
