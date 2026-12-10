# Subtract the two angular balances before integrating in the outward direction

Here is a more restrictive necessary inequality than the [separate sector bounds](./R940-paying-once-for-the-mixed-flux-and-negative-curvature-excludes-the-shifted-bend-of-the-rolled-disk.md). It also covers a portion on which the derivative of the common circle radius is negative. In particular it tests the [revised short disk](../computations/20261210-two-signed-witnesses-and-a-complete-rolling-kernel-for-the-short-flat-disk.json), the entry labelled revised_tip_fan_input. The conclusion below concerns exact radial collars only.

Scale so that reach is at least one. Use the same notation and hypotheses on the disk and its continuation as in the separate bounds. Write $h,b$ for long and short angular half-widths and $C_0$ for the common initial mean parallel curvature on either long sector. Let $S$ be any nonnegative upper bound for the initial mean parallel curvature on **one** short sector. Set
$$
 U=\frac1{2h}+\frac1{2b},\quad W(t)=l\cosh t+\sinh t,\qquad
 Y=\cos(h+T),\qquad Z=\sin h+T^2/2 .
$$
Let $0<T\le2\arctan(1/l)$, $h+T<\pi/2$ and assume $Y(l-UT)/W(T)\ge Z/2$. For any $0\le t_0\le T$ with $W'(t_0)\le2$,
$$
 \boxed{\quad
 D/2-1-l\,\frac{\sin h}{h}
 \ge \frac{Y}{W(T)}
 \left[T\left(l(C_0-S)-UT/2\right)- W(T)(T-t_0)^3/3\right]
 -T\left(h/4+T^2/12\right) .\quad}
$$
In particular take $t_0=T$ if $W'(T)\le2$.

## Cancellation of both radius derivatives

Use the [scaled frame](./R940-the-near-saturated-off-axis-spindle-cannot-even-continue-three-tenths-of-a-reach-as-an-exact-radial-collar.md) and write $d(t)=\overline{1-a}$ on the long sector, $E=(-K)_+$ and $B(t)=\int_0^t E$. The sine and hyperbolic sine comparison formulas give
$$
 l\le l\cos t+\sin t\le j(t)\le W(t),\qquad
 2-W'(t)\le q(t)=j'(t)\le W'(t).
$$
The first inequality uses the restriction on $T$. Since the short average bounds $\gamma$ on positive definite circles and $S\ge0$, the short equation and $2|m|\le1+E$ yield
$$
 j\gamma\le lS+\int_0^t |q(s)|\,ds+(t+B(t))/(2b).
$$
The right side is nonnegative even on other circles. On the long sector use the **exact** term $\int_0^t q(s)(1-d(s))\,ds$ in the flux equation for $j\bar c$. Subtract the last bound, use $d\ge\bar c-\gamma+E$ and retain the signed term containing $d$. Thus
$$
 j(t)d(t)+\int_0^t q(s)d(s)\,ds
 \ge l(C_0-S)-U(t+B(t))+j(t)E(t)-2\int_0^t (-q(s))_+\,ds .
$$
Integrating now gives weight $j(s)+(T-s)q(s)$ on $d(s)$. It is at most $W(s)+(T-s)W'(s)\le W(T)$ by convexity, and $d\ge0$. The last double integral costs at most $W(T)(T-t_0)^3/3$, since $(-q(s))_+\le W(T)(s-t_0)_+$ by $W''=W$. Consequently
$$
 W(T)\int_0^T d(t)\,dt
 \ge T(l(C_0-S)-UT/2)+(l-UT)B(T)-W(T)(T-t_0)^3/3.
$$
As in the separate bounds, the gain in mean signed axial height of the inner centers is at least
$$
 Y\int_0^T d(t)\,dt - T(h/4+T^2/12)-Z B(T)/2.
$$
By the coefficient assumption, substitution leaves a nonnegative coefficient of $B(T)$. Apply this at both ends of the straight axis using the **same** short sector. Two inner centers are at most $D-2$ apart and the initial mean heights equal $l\sin h/h$. This proves the inequality.

## Application to the revised input

In the original units take radius $3.88$, reach at least $.9748$ and diameter at most $9.748$. Thus $3.9803<l=3.88/.9748<3.9804$ in reach units and $D\le10$. Take
$$
 h=.235,\qquad b=.65,\qquad T=.33,\qquad t_0=.23.
$$
The initial curvature $k$ in original units is nonnegative. For $.1115\le|u|\le h$ the original $|x|=3.88|\sin u|$ is between $.43172$ and $.904$. Each side is beyond the two central flat cells on that side and within the next three high cells. Their curvature is at least $.9984$, including the smoothed transitions encountered there. For the short sector centered at $\pi$, $x\le-3.88\cos(.65)<-3.088$, inside the first four cells, where $k\le.00042$. Thus one can take
$$
 C_0\ge .9748\cdot.9984\cos^2(.235)\frac{.235-.1115}{.235}>.4837,\qquad S=.00042 .
$$
Here $W'(.23)<1.951$, $W(.33)<4.536$, $Y>.844$, $U<2.898$, $Z<.288$. The coefficient test holds with left side above $.56$. The required lower bound exceeds $.065$, whereas the left side is below $.057$. These decimals follow for instance from the Taylor polynomials through degree twelve with error at most $2(.65)^{13}/13!$ for each circular and hyperbolic function.

The above uses the normal increasing along the turning directrix. For the opposite outer sign take labels $x=\pm.90$ with opposite extremal $y$ in the flat disk. The tangent angle from the center has absolute value at least $.9984(.90-.43172)>.467$ and at most $|x|$ by $0\le k\le1$, with the sign of $x$. The inner centers in original units would have half horizontal separation at least $\sin(.90)+.9748\sin(.467)$ and half axial separation $\sqrt{3.88^2-.90^2}$. In quadrature this exceeds $3.8992=(9.748-2\cdot.9748)/2$. Hence reversing the outer normal cannot evade the conclusion.
