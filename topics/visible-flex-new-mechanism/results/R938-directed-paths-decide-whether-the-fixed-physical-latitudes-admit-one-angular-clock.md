# Directed path integrals decide whether fixed physical latitudes admit one angular clock

Let $A=[t_0,t_1]\times{\mathbb R}/2\pi{\mathbb Z}$ carry a regular $C^2$ position $X$, with $h=|X_u|>0$, $q=X_t\cdot X_u/h$, $S=|X_t-qX_u/h|>0$. Fix continuous positive profiles $\lambda,p$. Use $a=(1+\varepsilon)^{-1/2}$, $b=(1-\varepsilon)^{-1/2}$, $0\le\varepsilon<1$, and $L=\lambda/S$. The target metric is $\lambda^2dt^2+p^2d\Theta^2$. The lift $\Theta=u+f$ has degree one and the correction $f$ is single-valued on $A$. Prescribe a continuous real correction $f_D$ on the union $D$ of the two rims or two closed collars, including their relative twist. The following test uses the actual physical latitudes of $X$. Changing those curves or allowing a radial relabeling changes the test.

## The cost of a directed tangent vector

First require $a\le L\le b$ throughout. For a tangent vector $v=(v_t,v_u)$ write $k=h v_u+q v_t$ and $d=S v_t$. Define
$$
 K_x=\left\{(c,\sigma):\
 \left\|(\sigma/\sqrt{b^2-L^2},\,c/b)\right\|\le1,\quad
 \left\|(1,\sigma/\sqrt{L^2-a^2})\right\|\le c/a\right\}.
$$
At an endpoint $L=a$ or $L=b$, use $\sigma=0$ and $a\le c\le b$. Write $H_x(v)=\max_{K_x}(kc+d\sigma)$. Here $c=p\Theta_u/h$ and $\sigma=p(\Theta_t-q\Theta_u/h)/S$, so $H_x(v)/p$ is exactly the largest possible $d\Theta(v)$ from the two relative metric inequalities at $x$.

There is only a one-variable maximization. For $a<L<b$ put $A_0=L^2-a^2$, $B_0=b^2-L^2$ and $s_0=\sqrt{A_0B_0}/L$. At $\sigma=s$ the allowable interval is
$$
 |s|\le s_0,\qquad a\sqrt{1+s^2/A_0}\le c\le b\sqrt{1-s^2/B_0}.
$$
Squaring the comparison of the two endpoints gives precisely the displayed bound on $|s|$. Choose the upper value of $c$ when $k>0$, the lower when $k<0$. The resulting objective is concave. For $k>0$ its maximizer is $B_0d/\sqrt{k^2b^2+B_0d^2}$ clipped to $[-s_0,s_0]$. For $k<0$ and $A_0d^2<k^2a^2$ the maximizer is $A_0d/\sqrt{k^2a^2-A_0d^2}$ clipped to the same interval. Otherwise for $k<0$ use $\operatorname{sgn}(d)s_0$. For $k=0$ the value is $|d|s_0$. At $L=a,b$, $H_x(v)=\max(ak,bk)$. The bounds on $s$ shrink to zero at either endpoint, and every $(c,0)$ with $a\le c\le b$ stays admissible. Thus the compact convex sets, and their support values on bounded tangent vectors, vary continuously even at the degenerate endpoints.

## A boundary criterion with winding included

For each piecewise $C^1$ directed path $\gamma$ define
$$
 C(\gamma)=\int_\gamma H_x(\dot\gamma)/p(t)\,ds-\int_\gamma du .
$$
The second integral uses the globally defined standard angular one-form. There exists a periodic Lipschitz $f$, fixed to $f_D$ on $D$, satisfying the metric band almost everywhere if and only if
$$
 f_D(y)-f_D(x)\le C(\gamma)
 \quad\text{for every path }\gamma:x\longrightarrow y,\quad x,y\in D.       \tag{1}
$$
Every closed path then has nonnegative cost. Indeed connect its base point to $D$ in both directions and repeat the loop arbitrarily many times. A loop of winding $m$ pays $\int du=2\pi m$.

For necessity, $df$ lies almost everywhere in the compact convex covector set with support $H_x(v)/p-du(v)$. On an interior coordinate patch, smoothing $f$ averages its weak gradients. Continuity of these sets bounds the error in each smoothed covector by their modulus of continuity on the smoothing ball. Integrate along the path, then pass to the limit and join the patch segments. Paths meeting the boundary follow by moving them slightly into the interior in the product coordinates and taking limits. This argument also covers a path that lies entirely in an exceptional set for the pointwise weak differential.

For sufficiency set
$$
 f(y)=\inf_{x\in D,\;\gamma:x\to y}\bigl(f_D(x)+C(\gamma)\bigr).
$$
This is finite. A fixed return path from $y$ to a chosen point of $D$ bounds all competitors from below by (1), and any one connecting path bounds the infimum from above. Constant paths and (1) give $f=f_D$ on $D$. Concatenation bounds its increment along any directed path by the cost of that path. Short segments in both directions give local Lipschitz bounds. At each differentiability point the short-segment inequalities for every tangent vector give exactly the covector inclusion by separation of compact convex sets. In particular $\Theta_u\ge ah/p>0$ almost everywhere. Every latitude map is bi-Lipschitz: the uniform two-sided bounds on its angular difference hold first for almost every $t$ by integration, then for every $t$ by continuity.

A strict version provides $C^2$ clocks. Suppose the same data pass (1) at $\varepsilon_0<\varepsilon<1$, and $D$ includes neighborhoods of the collars to be retained on which the prescribed lift is $C^2$. At each point the smaller metric band lies strictly inside the larger one in covector space. Compactness and positivity of the metric give uniform room, including limits where the smaller admissible set has empty interior. In interior product charts local convolution and a smooth partition of unity give a smooth approximation whose gradient lies within arbitrarily small distance of the smaller covector set. The additional terms from differentiating the partition are bounded by the uniform error in the function values times the fixed partition derivatives. In the prescribed neighborhoods use the actual $C^2$ function and make the transitions there, keeping the original values on the retained collars. The resulting lift meets the larger band everywhere and has the exact hard end jets. Pointwise averaging over the two mirrors, with the angular sign dictated by each reflection, preserves the band when the data and the prescribed lift have those symmetries. A non-strict path test alone guarantees the Lipschitz conclusion.

## Excluding every circumferential profile for a fixed meridional scale

Fix $\lambda$ and allow $p$ to vary. The integrand $H_x$ is independent of $p$. Associate to each path the signed measure $\mu_\gamma$ on $[t_0,t_1]$ obtained by pushing forward $H_x(\dot\gamma)\,ds$ under $t$. Each instance of (1) is a linear inequality in the single radial function $w=1/p$:
$$
 \int w\,d\mu_\gamma\ \ge\
 f_D(y)-f_D(x)+\int_\gamma du.
$$
The sign of the measure matters even for an oriented longitude arc. The entire circle implies $1/(bP)\le w\le1/(aP)$, where $P(t)=(2\pi)^{-1}\int h(t,u)\,du$. For finitely many hard-ended paths with nonnegative weights, sum their required right sides to $R$ and their signed measures to $\mu$. If
$$
 \int \frac{1}{aP}\,d\mu^+ -\int \frac{1}{bP}\,d\mu^- < R ,
$$
no positive continuous circumferential profile can satisfy these paths for the chosen $\lambda$. The same calculation allows closed interior loops with their prescribed winding. Integrating the signed sum before separating its positive and negative parts retains cancellation between paths at common physical radii. A finite discretization requires rigorous upper bounds for the entire selected path to prove exclusion. Feasibility of a finite set of paths alone does not give (1).

[The two spectral cones and a globally integrable material angle](R938-two-second-order-cones-select-one-integrable-angular-clock-on-fixed-physical-latitudes.md)
