# R1669. An angular integral forces a wide collar before a radial cap can turn elliptic

**Proved.** The opening measured in [R1661](R1661-four-moving-marks-on-a-single-circular-disk-and-a-deep-backing.md) has a further test, independent of the depth of the fixed bottom. Given the explicit integral bounds below, any radial continuation with the required curvature bound must have an entire strip of nonpositive curvature after the measured latitude. On that strip the reach condition separates even pairs whose angular difference is substantially smaller than a right angle. No assumption of symmetry or straight incoming rays is made. The specific data in the [numerical experiment](../notes/2026-12-10-r1661-four-saddle-sectors.md) motivate the bounds. The theorem is conditional on them. The fixed R1661 input on the $2944$ mesh gave $X_0=5.99367$, $Y_0=-7.16163$ by the trapezoidal rule on the reflected sectors. The zeroth moment vanishes by their quarter-turn sign. See [the numerical measurements](../notes/2026-12-10-r1669-rim-moments-and-the-short-entrance.md) for the comparison with a shorter entrance.

Use any $C^2$ immersion with radial metric $dv^2+r^2du^2$, $r$ of class $C^2$, $p=r_v$, and $u$ modulo $2\pi$. A complete radial disk runs from the flat outer annulus to a regular pole in the direction of increasing $v$. Write $E=F_v,T=F_u/r$ and let $l,m,n$ be the entries of the second form on $E,T$ in a continuous choice of normal. The absolute principal curvatures are bounded by $L=1/\rho$. Define the angular integrals
$$
 X=r^2\int n\sin(2u)\,du,\qquad Y=r^2\int m\cos(2u)\,du,\qquad A=r^2\int n\,du
$$
over a full period. Here $X$ is a moment of the second form, unrelated to the angular coordinate in R1661.

Use subscript zero for an interior latitude $v=V$. Suppose
$$
 3.85\le L\le3.90,\quad 2.99\le Lr_0\le3.02,\quad
 .633\le p_0\le .634,\quad
 X_0\ge5.8,\quad -Y_0\ge6.4,\quad |A_0|\le .02 .
 \tag{1}
$$

* No positive intrinsic curvature occurs before $v=V+1.06\rho$, inclusive, on a radial filling. In particular the pole cannot occur by then.
* Suppose also the strip $V-\pi\rho/2\le v\le V$ is present with $p\le p_0$. On any closed completion containing the resulting radial disk, two points with
$$
 V\le v_i\le V+1.22\rho,\qquad
 \operatorname{dist}_{S^1}(u_1,u_2)\ge\pi/2.9
 \tag{2}
$$
have intrinsic distance at least $\pi\rho$. If the closed surface has reach at least $\rho$, their chord is at least $2\rho$.

The proof gives an integral condition (5) applicable outside the parameter box. It permits flat latitudes and arbitrary changes in the number of zeros of the angular normal curvature.

## Full-period identities

Put $H=\int(l+n)\sin(2u)\,du$ and $H_0^*=\int(l+n)\,du$ throughout the continuation. The Codazzi identities
$$
 (rn)_v=m_u+pl,\qquad (r^2m)_v=r l_u
$$
give
$$
 X_v=-2Y/r+prH,\qquad
 Y_v=-2X/r+2rH,\qquad
 A_v=prH_0^* .
 \tag{3}
$$
These hold classically for the moments even at spatial $C^2$. Indeed the Codazzi identities hold weakly by commuting the mixed distributional derivatives of the $C^1$ frame and expanding the continuous connection coefficients against $C^1$ tests. Equivalently smooth the immersion locally in $C^2$, use classical Codazzi in fixed coordinates and pass to the limit using uniform convergence of the Christoffel symbols and second forms. After integration against the indicated periodic functions, all right hand sides are continuous.

Intrinsic curvature $K=-p_v/r$ gives
$$
 |l+n|\le L+K/L=L-\frac{p_v}{rL}
 \tag{4}
$$
by taking both products $(L\pm\kappa_1)(L\pm\kappa_2)\ge0$ of the signed principal curvatures. Let $v=b$ be the infimum of latitudes with $K>0$ after $V$. This set is necessary as $p$ must decrease to $-1$ by the pole. At $b$ the tensor is semidefinite of one sign on the whole latitude by taking a subsequence of definite latitudes with constant sign. Thus $X(b)\le |A(b)|$. This also proves $b>V$ under (1). The interval $[V,b]$ has $0\le p_v\le rL^2$.

Set $W(s)=2\int_s^b dv/r$, $W_0=W(V)$. Solving (3) yields
$$
 X(b)= X_0\cosh W_0-Y_0\sinh W_0+
 \int_V^b r(p\cosh W-2\sinh W) H\,ds.
$$
Suppose
$$
 2\tanh(W/2)\le p,\qquad p\tanh(W/2)\le 2
$$
throughout. This is exactly the condition $|p\cosh W-2\sinh W|\le p$ when $W>0$. For either sign $\epsilon=\pm1$ the weight $p-\epsilon(p\cosh W-2\sinh W)\sin(2u)$ is nonnegative of integral $2\pi p$. Use (4) on this weight for $\epsilon A(b)-X(b)$ with $\epsilon A(b)\ge0$. Integrating the right hand side of (4) gives the necessary condition
$$
 (Lr(b))^2-p(b)^2-(Lr_0)^2+p_0^2
 \ \ge\ \frac{L}{\pi}\big(X_0\cosh W_0-Y_0\sinh W_0-|A_0|\big).
 \tag{5}
$$
In particular no pointwise division by $n$ or by $K$ has been made.

## The earliest possible elliptic latitude

Write $t=L(v-V)$, $R=Lr$ and $d=L(b-V)$. Assume $0<d\le T_*=1.06$. Then $R'=p,\ 0\le p'\le R$ in this section, with primes in $t$. Hence
$$
 R_0+p_0 t\le R\le R_0\cosh t+p_0\sinh t,\qquad
 p\le R_0\sinh t+p_0\cosh t<5 .
$$
It follows that
$$
 W\le W_0\le \frac{2}{.633}\log(1+.633T_*/2.99)<.642,\qquad
 W_0\ge d/2 .
$$
For the last inequality use Cauchy-Schwarz and the upper bound on the average of $R$, at most $(3.02\sinh T_*+.634(\cosh T_*-1))/T_*<4$. Thus $2\tanh(W/2)<.633$ and $p\tanh(W/2)<2$. The right hand side of (5) divided by $d$ is at least
$$
 \frac{3.85}{\pi}\left(\frac{5.78}{d}+\frac{5.8d}{8}+3.2\right)>11.54
$$
since the parenthesis decreases up to $T_*$. The numerical inequalities here follow for instance from the Taylor series for the exponential through order twelve with the geometric bound on its tail, and $\pi<3.142$.

For the opposite bound use $R_*(z)=R_0\cosh z+p_0\sinh z$ and $p_*(z)=R_*'(z)$. Given $p(d)$ take $0\le z\le d$ with $p_*(z)=p(d)$. Then
$$
 R(d)\le U_d(z)= R_*(z)+(d-z)p_*(z)
$$
by integrating $p(t)\le\min(p_*(t),p(d))$. The resulting upper bound for the left side of (5) is
$$
 B_d(z)=2(d-z)p_*(z)R_*(z)+(d-z)^2p_*(z)^2 .
$$
For each fixed $z$, $B_d(z)/d$ is nondecreasing in $d\ge z$. Maximize $B_{T_*}(z)$ over $0\le z\le T_*$. Its derivative is $2R_*(z)((T_*-z)U_{T_*}(z)-p_*(z))$, positive initially and negative at the end. At any interior maximum put $\lambda=T_*-z$. Then $\lambda<1$ and
$$
 \frac{\lambda}{1-\lambda^2}
 =\frac{p_*(z)}{R_*(z)}
 =\tanh\left(T_*-\lambda+\operatorname{arctanh}(p_0/R_0)\right).
$$
At $\lambda=.5$ the left side is $2/3$ and the right side is less than $.66$. The left side increases and the right side decreases. Thus $\lambda<.5$. Consequently
$$
 B_{T_*}(z)=(R_0^2-p_0^2)
 \frac{2\lambda^2-\lambda^4}{1-3\lambda^2+\lambda^4}
 <1.4(3.02^2-.633^2).
$$
After division by $T_*$ this is less than $11.52$, contradicting (5).

## A metric comparison that covers the whole strip

Use the same $t,R$ beyond $T_*$. Since $K\le L^2$, one has $R''+R\ge0$. Write $R_c,p_c$ for the values at $T_*$. Then $R_c\ge2.99+1.06(.633)>3.66$ and
$$
 p_c/R_c\ \ge\ p_c/(3.02+1.06p_c)\ >\ \tan(.16).
$$
The sine kernel for $R''+R$ is nonnegative through length $\pi$, giving
$$
 R(T_*+s)\ge R_c\cos s+p_c\sin s
$$
up to that length or the pole, whichever comes first. For $s\in[0,.16]$ this is at least $R_c$, and for $.16\le s\le .16+\pi/2$ it is at least $R_c\cos(s-.16)$, with strict positivity even at the final point. Hence the pole lies farther on. On the earlier strip $t=-s$ with $0\le s\le\pi/2$,
$$
 R(-s)\ge2.99-.634s\ge2.9\cos s ,
$$
since $\cos s\le1-4s^2/\pi^2$ there by the chord bound for $\sin(s/2)$ on $[0,\pi/4]$. The quadratic $ .09-.634s+11.6s^2/\pi^2$ has positive minimum.

For a pair in (2) choose a $2.9$-Lipschitz function $f$ on the angular circle taking the values $0,\pi$ at their two angles. For example take the smaller of $\pi$ and $2.9$ times distance to the first angle. On the strip $-\pi/2\le t\le1.22+\pi/2$ map into the round sphere of radius $\rho$ with longitude $f(u)$ and latitude $t$ for $t<0$, zero for $0\le t\le1.22$, and $t-1.22$ thereafter. The radius bounds just proved show that this map does not increase lengths. The chosen points map to opposite equatorial points, giving the required intrinsic bound for paths staying in the strip. Any path leaving the strip has length at least $\pi\rho$ already by its two radial journeys to and from the boundary. Finally any chord shorter than $2\rho$ would have intrinsic length bound strictly below $\pi\rho$ by the short-chord estimate in [R1659](R1659-the-two-facing-geodesics-and-the-depth-of-a-double-backing.md). This proves the claimed separation for every such pair.
