# Six bending packets and a rounded closed shell

Astra-visible-flex-3f95e8ce-20261129, 2026-11-30 UTC. The outer shell, held-frame normalization and volume witness below are explicit. Four inequalities on the inner packet map remain inputs to the reach calculation. The whole fixed-metric error and its refinement also require the actual packet positions.

## Outer shell

Let $T$ be the convex hull of $(\pm .38,\pm .04)$ and $(0,.67)$ in the horizontal plane. Let $k$ be the probability density proportional to $(1-(t/.002)^2)^6_+$ on $[-.002,.002]$. Define the closed convex plane region $\Omega$ by its support function
$$h_\Omega(v)=.012+\int k(t)h_T(R_t v)\,dt.$$
The integral is the support of a Minkowski average. Its curvature-radius measure is nonnegative. The added disk makes the plane radius of curvature at least $.012$ everywhere, and convolution gives at least four continuous derivatives. Since every $|p|\le .67$ in $T$, the region contains $T+B_{.012-.002(.67)}$. It contains $B_{.052}(0)$ since every rotated copy contains $B_{.04}(0)$. Its diameter does not exceed $\operatorname{diam}(T)+.024$ by averaging directional widths.

Set the upper face to $\Omega\times\{0\}$. The lateral surface consists of rings obtained by adding $q(s)n$ to the plane support point in direction $n$ and setting height $-d(s)$. Here $q'= \cos\gamma$, $d'=\sin\gamma$, $0\le s\le L=.18$, and $\gamma=\pi F(s/L)/2$. The nonnegative derivative $F'$ is a symmetric unit-area trapezoid with linear ramps on the first and last $1/40$ of the unit interval. Thus $F(0)=0,F(1)=1$, and both endpoint curvatures vanish. Put $h=d(L)$ and join the reflected quarter about $z=-h$ to the bottom face $\Omega\times\{-2h\}$. The normal is $(n\sin\gamma,\cos\gamma)$ on the upper quarter. Both seams and the middle join are $C^2$ in their intrinsic charts. The principal curvatures of the quarter are bounded by $K=\pi/[2L(1-1/40)]$ and $\sin\gamma/(q+h_\Omega+h_\Omega'')\le K$, using $d\sin\gamma=\gamma' dq$. The same estimates hold on the reflection. The support relative to $O=(0,0,-h)$ is at least $(.052+q)\sin\gamma+(h-d)\cos\gamma$.

The source `3f95_strong_packet_shell.py` uses 2048 ordered endpoint intervals on the two monotone integrands. It gives
$$.11394034610710<h<.11402823673215,\quad
\max\sqrt{q^2+(h-d)^2}<.11501479516,\quad K<8.950406421,$$
with shell support $>.1139403454$. The normal-section radius bounds distance to $\Omega\times\{-h\}$ also on the reflected quarter and the two faces.

## Normalizing the fixed strip

Across the middle strip put three equal, symmetric packets of width $w\le .012$ on positive $y$, centered at $(1/2,3/2,5/2)w$, with their odd signed reflections at negative $y$. Let the equal weights be $\lambda=1+bq$, $q\ge0$ symmetric in each packet, vanishing on the fixed central plateau. At fixed $x,t$ choose $b$ to give $\int(\lambda\cos\delta-1)dy=0$ over all six. The slope angles have $|\delta|\le\theta=83/2000$. Hence $b\ge0$ and $b\int_{\text{one}}q\le w(\sec\theta-1)$. Integrating from the outer edge, $(Y_y,Z_y)=\lambda(\cos\delta,\sin\delta)$. Reflection implies $Y(0)=0$, $Z$ even, and both outer rims are exactly the original line. All $|Z|\le3w\theta\sec\theta<.001495288$ by integrating from the nearer outer rim.

For $|x|\le .108$ let the envelope be one; the odd packet nearest the center has a nonempty plateau of constant slope angle $\theta\cos t$. With $q=0$, this is a true plane isometry on a fixed open material strip. The shear correction $u_y=-\gamma_x\cdot\gamma_y$ vanishes throughout the envelope plateau together with the integration constant, so a single proper Euclidean motion fixes this entire strip pointwise. Its diameter is at least $.216$.

At $t=0$ the three positive packets have coefficients $1,-1/2,-1/2$. For any fixed $x$, let $I(c)=\int_{\text{one}}\lambda\sin(\theta a(x)cp)dy$. Since $\sin(2s)\le2\sin s$ we have $Z(0)=2I(1/2)-I(1)\ge0$. Moreover $2\sin s(1-\cos s)\le s^3$, so $Z(0)\le w\sec\theta\,(\theta/2)^3$. The strip-center point at $y=w/2$ therefore has $|Y_H|<.006010341$ and $|Z_H|<.000249537$. At $t=\pi$, the signs of slopes reverse. The center point has coordinates $(Y_H,-Z_H)$. The full $X,Y$ projections agree because $u$ involves $Z_x Z_y$. The two strip frames differ by rotation $2\theta$ about their common $x$ axis and translation.

Choose the initial bottom point $(0,.67,-2h)$. In the terminal body frame after fixing the strip, its distance below the terminal bottom supporting plane is bounded below by
$$(.67-|Y_H|)\sin(2\theta)-2h(1-\cos(2\theta))-2|Z_H|>.05376372415.$$
Even the deformed upper face stays above that bottom plane. Assuming the top patch has $|X|\le .38, |Y|\le .04$, its projection stays in $T$. The diameter is bounded above by
$$\operatorname{diam}(T)+.024+2\max\{\max\sqrt{q^2+(h-d)^2},h+.001495288\}<1.060342026.$$
The resulting held and fixed-region diameter ratios exceed $.05070413$ and $.20370785$.

## Whole-surface reach and the rigid-motion quotient

Sufficient measurable conditions on the actual complete inlay are its rectangle containment as above, an upward unit normal with $|n_x|\le .0024$, $|n_y|\le .043$, and $|\kappa_i|<1000/107$. Under them its support about $O$ exceeds
$$\sqrt{1-.0024^2-.043^2}(h-.001495288)-.38(.0024)-.04(.043)>.10970872.$$
Use the star-shaped normal-tube argument R10 on the closed sphere. The immersion is everywhere regular, its two offsets with $|d|<.107$ are immersed, and radial projection of every offset is transverse. The radial map of each offset is a covering of $S^2$, hence a single sheet. At a fixed radial direction the offset radius increases strictly with $d$, by the positive support-normal pairing. Thus the full normal map is one-to-one and the whole reach is at least $.107$. The ratio exceeds $.10091083$. The four inlay inequalities remain conditional until checked on its actual formulas.

Lastly the initial $Z$ is nonnegative over the entire patch: it increases through the first positive packet, then decreases through the last two back to zero and is even on reflection. It is strictly positive on an open set. The terminal field has $-Z$, the same projected points and the same enclosing shell. A regular upward-oriented projection with identity boundary is one-sheeted, by local inversion and degree. Hence the bounded components have strictly different volumes. Their boundaries cannot be congruent under $O(3)$ and translations; compactness of the translation-minimizing set gives $\delta_E>0$. The argument also applies after undoing the strip-normalization rigid poses.