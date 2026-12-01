# Positive curvature of one material face bounds the separation of its witness from the opposite face

Let $M$ be a compact oriented material surface, $U\subset M$ a compact disk with boundary, $P\in\operatorname{int}U$ and $Q\in M$. Suppose $F:M\to\mathbb R^3$ is a $C^2$ isometric immersion of its fixed metric $g$ and $|F(A)-F(Q)|\le R$ for every $A\in\partial U$. It suffices to have paths from $Q$ to each $A$ of intrinsic length $\le R$. Put $\mu=\int_U (K_g)_+\,dA_g$. If $\mu<2\pi$ then
$$
 |F(P)-F(Q)|\le \frac{R}{1-\mu/(2\pi)}.
$$

Indeed put $L=|F(P)-F(Q)|$. For $L>R$, every unit direction $v$ satisfying $v\cdot(F(P)-F(Q))>R$ has an interior maximum of $v\cdot(F-F(Q))$ on $U$. These $v$ form an open spherical cap $A$ of area $2\pi(1-R/L)$ and $A\cap(-A)=\varnothing$. At any maximizing point the oriented unit normal $N$ equals $v$ or $-v$ and the height Hessian is semidefinite. Discard the critical values of $N$ and their negatives, which have area zero by the area formula in regular surface charts since $N$ is $C^1$. Every remaining $v$ has a maximizing point of strictly positive intrinsic curvature by Gauss' equation. Thus the area of $A$ is at most the sum of the areas of $N(\{K_g>0\})$ inside $A$ and $-A$. The caps are disjoint. The area formula bounds their sum by the **single** positive-curvature integral on $U$, counting all preimages. Rearranging gives the assertion. If $L\le R$ it follows directly. The related height-direction count for two maxima on a closed sphere pays for an intervening saddle. Here the upper bound for the boundary heights localizes the positive curvature spend to the specified disk.

## Application to the two fixed stadium metrics

Take $U$ to be the complete upper material face of either [stadium material](R935-physical-height-shears-and-four-broad-negative-curvature-annuli-on-a-fixed-stadium.md), with the true outer oval as boundary. In initial Cartesian coordinates the designated upper and lower material points are $P=(0,0,H)$ and $Q=(0,0,-H)$ with $H=.514$. In particular $P$ lies in the interior of the complete face, even though it belongs to the boundary of the smaller hard disk. The outer oval is $C(p)=R_c n+E(p)$ with $R_c=1.004$ and $E(p)$ on the ellipse of semiaxes $1,.9$, so $|C(p)|\le2.004$.

For each upper boundary point, join the identically labelled lower boundary point to $Q$ along the horizontal radius of the lower **graph**, then traverse the initial side at that bearing. These are actual paths in the material. The projected straight segment lies inside the convex oval. On the four-hill material a positive-$x$ ray meets at most one of the two broad lower supports, centered at $(.53,\pm.46)$ with radius $.44$: their supporting disks lie strictly in opposite open half-planes $y>0$ and $y<0$. The intersection has length at most $.88$ and the slope magnitude is at most $11/32$. The other lower profiles have negative $x$ throughout. A negative-$x$ ray can meet the radius-$.18$ relief of maximum slope $(.18/.44)(11/32)<.141$ and the four disjoint tiny marked supports. Their extra total slope is at most $23(2\cdot10^{-9})/.09<10^{-6}$ at each point. The function $t\mapsto\sqrt{1+t^2}$ is 1-Lipschitz, so the extra arclength from all tiny marks together is less than $2.004\cdot10^{-6}$. The $x=0$ ray is flat. Consequently on either material every lower radial graph path has length at most
$$
 2.004+
 \max\big\{.88(\sqrt{1+(11/32)^2}-1),
 .36(\sqrt{1+.141^2}-1)+2.004\cdot10^{-6}\big\}<2.056.
$$
The original lower material has only the tiny marks, so the same estimate applies.

Write $\delta=1/250$, $h=1/500$ and $\rho=64/125$. At fixed bearing the initial unoffset side lies in a vertical plane. Its radial displacement $a(v)=\delta(v-2v^3+v^4)$ increases from zero to $5\delta/16$ and decreases to zero. Its height decreases from $h$ to $-h$. Its length is bounded above by the sum of coordinate variations $5\delta/8+2h=.0065$. Its tangent turns monotonically through $\pi$, as follows from $PQ'-QP'>0$ in the original rim formula, $P=a'$, $Q=-z'$. The outward parallel at distance $\rho$ therefore has length equal to the unoffset length plus $\rho\pi$. The latter side length is $<1.616$ using $\pi<22/7$. Thus all upper boundary points are accessible from $Q$ by paths of length strictly less than $R=3.672$ in the fixed metric.

For a radial graph bump with slope magnitude increasing from zero to $s$ and decreasing to zero, its complete positive Gaussian mass is on the inner half of the slope traversal and equals $2\pi(1-1/\sqrt{1+s^2})$. This follows by integrating $f'f''/(1+f'^2)^{3/2}$ between zero slope and its extreme. The original upper bump has this property from $f(r)=.003(1-r^2/.24^2)^4$, with $s\le.10$. The four-hill material has two upper bumps with $s=11/32$. Their supports are disjoint and the remainder of the upper face is flat. The two respective bounds for $\mu/(2\pi)$ are therefore
$$
 1-\frac1{\sqrt{1+.10^2}}<.11,\qquad
 2\left(1-\frac{32}{\sqrt{1145}}\right)<.11.
$$
The second strict inequality follows by squaring $32/\sqrt{1145}>.945$.

The prescribed half-turn requests $|F(P)-F(Q)|=\sqrt{16+4H^2}>4.129$. Since $3.672<.89(4.129)$, the required cap would have area strictly greater than $.11(2\pi)$. Both upper curvature budgets contradict this. The contradiction concerns every exact $C^2$ isometric immersion with those two terminal labelled positions, including arbitrary three-dimensional motion of the rest of both faces. It needs neither a fixed mother image nor a reach hypothesis. This does not bound metric tolerance by $10^{-6}$; uniform first-form error alone supplies no bound on the new positive Gaussian mass. A different pair of material witnesses, a weaker separation for these points, or a different initial metric requires a separate test.
