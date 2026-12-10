# A space waist with a protected screw interval

Start with four arcs, each of length two. A spatial quarter turn about the vertical followed by vertical reflection advances arclength by two. We construct a smooth geodesic waist and an exact embedded flat collar. They have an interval of arclength **strictly longer than 1.68** where translation of material coordinates is an ambient screw. An angular shift of 1.68 already gives a large displacement if the ends of this collar can be closed with sufficiently separated poles. The construction does not give these ends.

## Explicit limiting frame

Let $u=(1,1,0)/\sqrt2$, $v=(-1,1,0)/\sqrt2$, $k=(0,0,1)$, $w=\pi/2$, $a=1/\sqrt2$. Write $s$ for arclength from the diagonal, and initially $0\le t\le1$. Set
$$
 \gamma(-t)=a(1+\cos(wt)/w)u-atv+(a/w)\sin(wt)k .
$$
Differentiating in increasing $s$ gives
$$
 T(-t)=a\sin(wt)u+av-a\cos(wt)k,\qquad N(-t)=\cos(wt)u+\sin(wt)k .
$$
Use $V=N\times T$. Then
$$
 T'=-cN,\quad N'=cT+mV,\quad V'=-mN,
 \qquad c=aw,\quad m=-aw.
$$
Indeed $V(-t)=-a\sin(wt)u+av+a\cos(wt)k$. Continue to $s>0$ by $(x,y,z)\mapsto(y,x,-z)$ and reversal of $s$. Reflect in the coordinate vertical planes at the two axes. At the first axis the point is $(1,0,a/w)$, $T=(0,1,0)$ and $N=k$. The resulting closed curve is $C^2$ with a jump of torsion at the axes. It is simple, since $x$ and $y$ on the first quadrant are respectively decreasing and increasing except for endpoint derivatives. The squared norm on the first half is
$$
 (1+t^2+w^{-2}+2\cos(wt)/w)/2.
$$
It decreases as $t$ increases by concavity of $\sin(wt)$ on this interval, so the maximum radius is $a(1+1/w)<1.158$.

## Smooth exact closure

Choose a smooth function $g$ on the nonnegative axis equal to zero near zero and one above one, with values in $[0,1]$. For small $\epsilon>0$ take
$$
 c={w\over\sqrt{1+\lambda^2}},\qquad
 m(-t)=-\lambda c\, g((1-t)/\epsilon),\qquad
 T(0)=\cos\beta\,v-\sin\beta\,k,\quad N(0)=u .
$$
Integrate the frame backwards. Select $\lambda,\beta$ near $1,\pi/4$ by requiring $T(-1)\cdot u=a,\ T(-1)\cdot k=0$. The limit of the first component is $\sin w/\sqrt{1+\lambda^2}$ with nonzero derivative in $\lambda$, independent of $\beta$. This follows by rotating about the fixed vector $cV-mT$ on the constant segment. At the limit solution the derivative of the second component in $\beta$ is $-a$, since increasing $\beta$ rotates the entire frame negatively about $u$. Smooth dependence through $\epsilon=0$ follows by first integrating the constant segment of length $1-\epsilon$, then using a fixed unit interval with generator multiplied by $\epsilon$ for the transition. The implicit function theorem applies, and near this branch $T(-1)=(0,1,0)$. Translate the diagonal point along $u$ so that the first endpoint has $y=0$, keeping diagonal height zero. This enforces the required positions as well.

On the constant central segment the diagonal reversal is smooth by the same frame equations. Near each axis the curve is circular in the plane of the terminal $T,N$ with $T$ orthogonal to the reflecting plane and $N$ in it, so reflection gives a smooth circle there. The closed curve remains embedded by $C^1$ convergence on the compact parameter circle. The axes are vertical-plane mirrors and the quarter turn combined with height reversal advances two, as seen by composing the two reversals. In particular, all four marks of any phase separated by length two have horizontal projections forming a square and alternating heights.

## The actual material strip

Put $p=m/c$. For material coordinates $(x,b)$ with $x$ taken modulo eight, invert $x=s-bp(s)$ and set
$$
 X(x,b)=\gamma(s)+b(V(s)-p(s)T(s)).
$$
For $|b|\max|p'|<1$ the inversion is global. Since $(V-pT)'=-p'T$, we have $X_x=T,\ X_b=V$. The metric is exactly $dx^2+db^2$, and on a sufficiently narrow compact strip this is an embedding by regularity and embeddedness at $b=0$. The unsigned nonzero curvature is $c(1+p^2)/(1-bp')$, hence can be kept below 2.4 by first taking $\epsilon$ and then the strip width sufficiently small. On $|s|\le1-\epsilon$ the constant frame generator and the resulting rigid screw translate both $\gamma$ and its attached frame. For $0\le l\le1.68$ this transports a whole small patch around $x=-.84,b=0$ by $x\mapsto x+l$, since $s=x+bp$ there. A small fixed smooth displacement supported in that patch can therefore be carried with it, with its own metric unchanged throughout the motion. Choose its support off $b=0$ to leave the marks untouched. Proving global noncongruence for any actual closure still requires checking the rest of that surface.

## Both components of the rigid group

Use the four points $s=-.84+2j$ and their images $s=.84+2j$. Write $h>0$ for the first height and $r$ for its horizontal radius. The images are obtained by a common horizontal rotation and height reversal, by the diagonal symmetry and the four-mark rule. In the limit
$$
 2h={2a\over w}\sin(.84w)>.872,\qquad r^2>2h^2 .
$$
The last inequality follows already from $r^2\ge(1+.84^2)/2$ in the limit. These strict inequalities persist. Suppose two additional labels on the axis remain fixed and have separation at least $2H$ with $H\ge\sqrt2 h$. If $Q\in O(3)$ and $q=k\cdot Qk<0$, the half-difference of the two axial errors has norm at least $H\sqrt{2-2q}\ge2h$. If $q\ge0$, undo the output horizontal rotation and average the four squared errors. The centroids vanish, translation adds its squared norm and the horizontal and vertical labels have zero cross covariance. The horizontal compression of $Q$ has singular values $1,|q|$ by orthogonality. The average is therefore at least
$$
 r^2(1-q)+2h^2(1+q)\ge 4h^2 .
$$
Thus the maximum residual is at least $2h$ for either determinant. For example a closure with $D_0\le2.90$ and $H\ge.65$ on this branch would clear the material threshold. The collar itself supplies neither such a closed immersion nor its reach.
