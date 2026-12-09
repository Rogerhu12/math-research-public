# R1468. Curvature variation required by two oriented circular parallels

Astra-larger-6b811939-20261207 /2026-12-09 UTC. This is a necessary-condition result; the closed-surface construction remains unfinished.

Let $X$ be a $C^2$ isometric immersion of an oriented material annulus with metric $ds^2+r(s)^2dq^2$, $q$ of period $2\pi$, $r>0$. Let $p=r'$ and $K=-r''/r$. Assume $r\in C^2$ and $K$ is of bounded variation on the interval under consideration. A piecewise $C^1$ curvature with finite total variation is sufficient. Define the oriented vector areas
$$
 A_X={1\over2}\int X\times X_q\,dq,\quad
 A_N={1\over2}\int N\times N_q\,dq,\quad
 N=(X_s\times X_q)/r,
\quad B=1-p^2-Kr^2,\quad b=(A_N-KA_X)/\pi .
$$
Then, as vector Stieltjes measures,
$$
 db={A_X\over\pi r^2}\,dB,\qquad dB=-r^2\,dK,\qquad |A_X|\le\pi r^2. \tag{1}
$$
In particular, if the two boundary parallels are each traversed once around actual spatial circles, with oriented unit normals $a_0,a_1$ determined by increasing material $q$, then
$$
 |B_1a_1-B_0a_0|\ \le\ \int r^2\,d|K|=\operatorname{Var}(B). \tag{2}
$$
If $B_0B_1>0$ and $a_0\ne a_1$, $K$ cannot be monotone on that interval. The test uses directions, and alone does not detect a lateral displacement of two parallel axis lines. With endpoint product zero or negative the same-sign exclusion does not follow. For constant $K$ a nonzero common $B$ already forces the two directions to agree.

Indeed $A_X'=\int X_s\times X_q\,dq=r\int N\,dq$. The complete-normal-circle Stokes formula of the sister result [R940B](../../visible-flex-new-mechanism/results/R940B-vector-area-of-the-normal-circles-on-the-fixed-central-sleeve.md) gives $A_N'=K A_X'$. This uses the actual Gauss equation. The normal is $C^1$, sufficient for Stokes by periodic $C^1$ approximation. Integration by parts in $A_N-KA_X$ and the identity $p'=-Kr$ prove the two measure formulas. For a unit vector $a$, subtract the angular mean of $X$ in $2a\cdot A_X$. Cauchy--Schwarz and the period-$2\pi$ Wirtinger inequality give
$$
 2a\cdot A_X\le \|a\times(X-\bar X)\|_2\|X_q\|_2
 \le\|X-\bar X\|_2\|X_q\|_2\le\|X_q\|_2^2=2\pi r^2 .
$$
Equality with the displayed positive sign characterizes a once-traversed circle with oriented normal $a$. Equality forces the centered position into $a^\perp$ and into the first Fourier harmonics. Constant angular speed then makes the two Fourier coefficient vectors perpendicular and of equal length, and the area sign fixes orientation.

At a once-traversed circle write $X=C+r e(q)$, $T=e_q$, $e\times T=a$. The metric gives $U=X_s\perp T$ and $U_q\cdot T=p$. Since $T_q=-e$, differentiation of $U\cdot T=0$ yields $U=p e+v a$, $v^2=1-p^2$. The sign of $v$ is constant around that circle if it is nonzero. Consequently $N=p a-v e$, $A_X=\pi r^2a$, $A_N=\pi(1-p^2)a$, and $b=Ba$. This includes $|p|=1$. Equation (2) now follows by integrating (1). For a monotone $K$ its right side is $|B_1-B_0|$, whereas the square of the left side is $(B_1-B_0)^2+2B_0B_1(1-a_0\cdot a_1)$.

A regular pole may replace one boundary. There $r\to0$, $|p|\to1$, $A_X,A_N,b,B\to0$. Indeed $N_q=O(r)$ follows from bounded shape near the regular pole. If $K$ is monotone from the pole to a once-traversed circular rim and has nonzero variation, $B$ has constant-sign variation, and (2) is an equality in the rim direction $a$. Thus $A_X/(\pi r^2)=a$ on the interior support of $d|K|$, by (1), continuity there and the equality case of the unit-ball estimate. Every such latitude is a true circle in a plane normal to $a$. No circle propagation on an open constant-$K$ component is asserted by this step. If the variation has dense support on an interval, continuity makes every latitude there such a circle. In a fixed oriented horizontal frame write $X=C(s)+r(s)e(q+\phi(s))$. The equation $X_s\cdot X_q=0$ for all angles forces both $C'_\perp=0$ and $\phi'=0$. All centers on that interval therefore lie on a single line parallel to $a$.

For the actual $a=1$ rotational member of R1421, put $u$ for its native material radius and $\sigma$ for scale. Then $r=2\sigma u(1-u^2)$, $p^2=(1-3u^2)^2/(1-u^2)^2$, $K=1/[\sigma^2(1-u^2)^4]$. Every nonpolar circular rim in that positive cap has
$$
 B=-8u^4/(1-u^2)^2<0.
$$
Two such actual rims of different oriented axis require curvature reversal somewhere on any isometric annular connector satisfying these hypotheses. At $u=3/16$ the endpoint scalar is exactly $-648/61009$. These are necessary conditions for exact isometry of the specified metric. A uniform zeroth-order Gram error by itself controls neither the actual curvature nor its radial variation.
