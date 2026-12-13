# A linear lift of every finite thick component to whole smooth movies

**Proved.** Use the [finite chord and ball tests](./R940-exact-thick-components-from-finite-chord-and-ball-tests-with-no-distances-to-integrate.md) on a material unit sphere with a fixed smooth middle embedding $H$ and $g=H^*e$. Let $0<l<1$. Use any sample set with Euclidean covering radius at most $l^3$ on the material sphere. Allow additive losses at most $l^3$ in the two chord comparisons (1) there and $l^4$ in the ball comparison (2). For all sufficiently small $l$, a **single linear operator on the positions** takes every passing configuration to a smooth embedded sphere $Y$ with
$$
          E_g(Y)\le C l^2,\qquad
          \operatorname{reach}(Y)\ge R-C l^{2/3},\qquad
          \max_p |Y(p)-X_p|\le C l^2 .                                \tag{1}
$$
The maximum is over the samples. Constants depend on $H,R$ and a fixed smoothing kernel only. There is no assumption on spatial differences of the normal witnesses, no lower bound on sample spacing and no time derivative estimate. In particular a continuous curve of finite configurations gives the bounds over the entire material surface and through the *whole* time interval.

## Formula and metric estimate

On the ambient annulus around the unit material sphere write $P(x)=x/|x|$, $H^e=H\circ P$, and let $Z(x)$ be the position of the closest material sample to $P(x)$ (break ties by index). Convolve $Z$ in three dimensions with an even nonnegative radial smooth probability kernel $k_l$ supported on the radius $l$ ball, scaled from a fixed kernel. Restrict $Y^e=k_l*Z$ to the sphere. Only values in $3/4<|x|<5/4$ are needed for small $l$.

For $|x-y|\le r$ small and $l^3\le r$, the chord tests on the two selected labels give
$$
 \left||Z(x)-Z(y)|^2-|H^e(x)-H^e(y)|^2\right|
                               \le C(r^4+r l^3).                       \tag{2}
$$
Indeed the reference chord differs by $O(l^3)$ from that on the samples, and both antecedents hold by the forward estimate for small $r$. Thus the two lengths differ by $O(r^3+l^3)$. For any two kernel derivatives $K_1,K_2$ of positive orders $i,j$ respectively, at a common center,
$$
 (K_1*Z)\cdot(K_2*Z)
  =-\tfrac12\iint K_1(u)K_2(v)|Z(x-u)-Z(x-v)|^2\,du\,dv .
$$
By (2) the difference from the analogous expression on $H^e$ is at most $C_{ij} l^{4-i-j}$. For $i=j=1$ this proves the metric estimate by evenness and smoothness of $H^e$. For orders two and four it yields
$$
                   |D^2 Y^e|\le C,\qquad |D^4Y^e|\le C l^{-2}.         \tag{3}
$$
Also $|Y^e(x)-Z(x)|\le C l^2$. To see it use the same squared-distance identity with the signed probability difference $k_l\,du-\delta_0$ for both kernels. Its total mass is zero, the error in the square is $O(l^4)$, and the reference difference is $O(l^2)$ before squaring.

## A sharp curvature estimate

The constants in (3) alone do not give the desired tube. Write $N$ for a unit normal of $Y$ at a center $x$ on the material sphere. For every $y$ with $|y-x|\le l$, let $n_y$ be the unit witness of the sample selected by $Z(y)$. Then
$$
                          \min_\pm |n_y\pm N|\le C l.                  \tag{4}
$$
Indeed, every displacement $Z(x-u)-Z(y)$ with $|u|\le l$ has size $O(l)$; its scalar product with $n_y$ is $O(l^2)$ by the ball tests. Integrating against the first derivative of the kernel gives $|n_y\cdot DY^e(x)|\le C l$. The metric lower bound on the two tangent directions proves (4).

Fix a tangent vector $v$ at $x$ of unit $g$ length. Use $t=l^{3/2}$. Uniformly at the above $y$, with $Z_\pm=Z(y\pm tv)$ and $Z_0=Z(y)$,
$$
              |Z_\pm-Z_0|^2\le t^2(1+C l),\qquad
              |Z_++Z_--2Z_0|\le C t^2.                               \tag{5}
$$
The first follows from (2) and $|DH^e(y)v|=1+O(l)$. We justify the second with extra nearby labels, since (2) at scale $t$ alone would give a weaker power by a second-difference square. Choose two bounded vectors $w_1,w_2$ with $DH^e(y)w_i$ orthonormal. Write $b_i=Z(y+t w_i)-Z_0$. By polarization using (2), the Gram matrix of $b_i/t$ is $I+O(t)$, since $l^3=t^2$. The same computation gives
$$
       |b_i\cdot(Z_++Z_--2Z_0)|\le C t^3,
$$
using the smooth reference second difference and $t^4+t l^3=O(t^3)$. By the ball tests $|n_y\cdot b_i|\le Ct^2$ and the normal component of the second difference is $O(t^2)$. The three vectors $b_1/t,b_2/t,n_y$ are uniformly independent. This proves (5).

Use (4), (5), and the two ball tests at the same central label. The latter have total additive cost $O(l^4)=O(l t^2)$. Consequently
$$
   |N\cdot(Z_++Z_--2Z_0)|/t^2
       \le (|Z_+-Z_0|^2+|Z_--Z_0|^2)/(2R t^2)+Cl
       \le R^{-1}+Cl .
$$
Integrate in $y=x-u$ against $k_l(u)$ and use (3). The replacement of the central second difference quotient by $D^2Y^e(x)[v,v]$ costs $O(t^2 l^{-2})=O(l)$. On restricting to the material sphere the additional acceleration for a round great circle is a multiple of $DY^e(x)x$. Its norm is $O(l)$ by the derivative-product estimate, since $DH^e(x)x=0$. Thus, using the metric estimate, the absolute principal curvatures are at most $R^{-1}+Cl$.

## Global injectivity and reach

For material pairs at small Euclidean distance $r$ use the short round arc. Its image speed in the round arclength parameter is bounded above and away from zero and its acceleration is uniformly bounded by (3). Thus its chord length is at least $(1-Cr^2)$ times the image arc length: project all unit velocities onto the first one using their $O(r)$ variation. This also gives local injectivity uniformly. For $r$ bounded away from zero the reference chord is bounded below by compactness and injectivity. The reverse test, or an image sample chord at least $R$, gives global separation for small $l$. In fact $|Y(x)-Y(y)|\ge c r$ for all material pairs.

When $r\le l^{1/3}$, integrate normal variation from the initial point along that image arc and use the curvature bound. This bounds the absolute normal component of the chord by half its square times
$$
                     (R^{-1}+Cl)(1-Cr^2)^{-2}
                                  \le R^{-1}+C'l^{2/3}.
$$
For larger $r$, replace the two points of $Y$ by $Z$ at cost $O(l^2)$ and the first normal by its signed witness at cost $O(l)$ using (4). For chord length $a$ the resulting bound on twice the absolute normal component divided by $a^2$ is at most
$$
                     R^{-1}+C(l/a+l^2/a^2+l^4/a^2).
$$
This also suffices since $a\ge c l^{1/3}$. The normal ball criterion proves (1).

The lift is a finite linear combination of fixed smooth functions (the kernel masses of the material selection regions) with the input positions as coefficients. Therefore continuity of those positions gives continuity in every fixed spatial smooth norm. Orthogonal symmetry of the sample set is respected because ties have measure zero. At the sampled $H$ the lift differs from $H$ by $O(l^2)$ in $C^1$ and $O(l)$ in $C^2$: the nearest-sample function differs from $H^e$ by $O(l^3)$ before convolution. Thus the time-independent addition of $H$ minus its lift fixes the prescribed middle exactly, with the same estimates up to constants. Indeed one can repeat the curvature and normal ball comparisons with this $C^2$ and $C^1$ change, using the same local arc estimate. This proves the asserted whole-domain recovery without assuming compatibility between consecutive sample levels.
