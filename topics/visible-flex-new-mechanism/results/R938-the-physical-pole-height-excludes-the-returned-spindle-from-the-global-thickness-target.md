# The physical pole-height test excludes the returned spindle from the global thickness target

The actual first mixed-bridge run 47002297778, job 143897931885, selected the symmetric spindle parameter $\sigma=.6399999999999999$ and a bridge of arclength $.9$. For the prescribed real shoulder and reflected pair of such disks, **no embedded $C^2$ solution in the imposed two-mirror sector can have reach at least $D/10$**. This conclusion is independent of the size of its numerical Gauss or seam residuals. It uses the labeled positions, the frame at one real material meridian, and the cap on the opposite reflected half. The same test supplies a disk-shape design variable which preserves the whole rotational metric.

## The one possible placement of the whole disk

Take the actual upper physical near-stadium, with $u=0$ its positive long-axis tip and $u=\pi/2$ its positive short-axis tip, upper waist at height $.01$, and meridian tangent initially vertical. Use the collar $p(t)=1+.07t^4$ to $A=.5$, a bridge of length $W=B-A=.9$, and the intrinsic round unit disk of radius $R=\pi/2-181/400$. The other half is the physical reflection in $z=0$. Assume one embedded realization with the prescribed true collar and disk, and with $l,n$ even and $m$ odd under each material mirror, as in the full clamped Codazzi chart.

The waist and collar identify the material involutions $u\mapsto-u$ and $u\mapsto\pi-u$ with the physical reflections in $y=0$ and $x=0$. This holds on the entire candidate. In fact reflect the immersion in the physical plane and pull it back by the corresponding material involution. The metric and second form agree, including the latter's mixed-component sign: both the ambient reflection and the material orientation reverse, so the pulled-back oriented unit normal is the reflected original normal. The frames and positions already agree on the true collar. Their moving-frame equations and initial data give the same immersion on the connected continuation. Injectivity now shows that the material open half $-\pi/2<u<\pi/2$ remains in $x>0$, and $0<u<\pi$ in $y>0$. An interior point in such a half on the reflecting plane would coincide physically with its distinct reflected label.

In the actual spindle coordinates write $h=(1+\sigma)^{-1/2}$. With $r$ the intrinsic distance from its pole, the position is
$$
 X_*=(h\sin\theta\cos\alpha,\ h\sin\theta\sin\alpha,\ Z(\theta)),\quad
 \cos\theta=\sin r\cos u,\quad
 \alpha=h^{-1}\operatorname{atan2}(\sin r\sin u,\cos r),
 \quad Z'=\sqrt{1-h^2\cos^2\theta},\quad Z(\pi/2)=0 .
$$
For $0<R/h<\pi/2$ its same two material involutions are the reflections in $y_*=0$ and $z_*=0$, respectively. A single physical placement therefore conjugates these two planar reflections. The spindle disk contains a nonplanar open patch, so any two affine rigid motions agreeing on it agree in the ambient space. Its translation is vertical; the axis $y_*$ maps to $\pm y$, $z_*$ to $\pm x$, and $x_*$ to $\pm z$. At the rim $u=0$ has $z_*<0$ and must have $x>0$. At $u=\pi/2$ it has $y_*>0$ and must have $y>0$. Its rigid-frame match is proper: both material frames have columns $(e,T,T\times e)$ and the given positive second form fixes the same sign of that normal. Hence the only allowed placement is
$$
 X=(-z_*,y_*,x_*+H).                                             \tag{1}
$$
The top pole is higher than the short-axis rim point by exactly $h(1-\cos(R/h))$. At that rim point the actual inward meridian tangent satisfies $T_z=\sin(R/h)$, since there $x_*=h\cos(r/h)$ and the unit inward meridian parameter has $dr/dt=-1$. Neither value involves the free vertical shift $H$.

## Bound on the entire meridian from the true lower and upper data

Let $b=.30$, $k_H=25/8$, smoothing half-width $.04$ and $\delta=51\pi/452$. The true waist diameter exceeds $8/3$. To verify it, before the fixed even arclength convolution the long half-width is
$$
 b^{-1}\sin\delta+k_H^{-1}(1-\sin\delta)
 = .32+(10/3-.32)\sin\delta .
$$
This follows by integrating the horizontal component of the unit tangent on the first quarter, where the turn is $0$ to $\pi/2-\delta$ at curvature $k_H$ followed by $\pi/2-\delta$ to $\pi/2$ at curvature $b$. On this quarter the convolution changes curvature only on one interval of length $.08$. Its integral there is unchanged by evenness and preservation of the two constant plateaus, so the accumulated turning angle is unchanged off that interval. On it the difference in the two turning angles is at most $.08(k_H-b)$ and sine is $1$-Lipschitz. The total half-width loss is at most $.08^2(k_H-b)<.019$. Since $\sin\delta>.346$ and $10/3-.32>3$, the smoothed half-width exceeds $.32+3(.346)-.019>4/3$.

The real low-curvature constant fan of the negative shoulder contains $u=\pi/2$ throughout $0\le t\le.5$. For completeness its retained quarter includes $u\ge.430+3.357(.11457)<.815$ by the proved characteristic bound for this exact material, proved in the result *Finite positive signed area on the actual negative-curvature near-stadium shoulder* (Git blob `a8a4efd6c2e104bc445902ab1b8f0292df6cd211`). Geometrically that sector is a surface of revolution about the associated low-arc center with radial coordinate $p/b$. Equivalently its second form satisfies $m=0$, $(pl)^2=b^2-(p')^2$; these data and the waist frame give the same meridian by uniqueness. Thus its vertical tangent component is $\sqrt{1-(p'/b)^2}$, on the branch which starts upwards. At $A$ one has $p'=.035$ and therefore
$$
 z_A\ge.01+.5\sqrt{1-(7/60)^2}>.505,\qquad
 \theta_A:=\arccos T_z(A)=\arcsin(7/60)<.12.                   \tag{2}
$$

If the reach were at least $D/10$, either principal curvature would have absolute value at most $10/D<15/4$. This is the usual focal bound for a $C^2$ embedded surface, also obtained by the second derivative of the normal supporting-ball inequality. The actual meridian is a unit-speed material geodesic. Consequently $|T'|\le10/D$ along the entire bridge. The spherical distance $\theta=\arccos(T\cdot e_z)$ is 1-Lipschitz in spherical arclength. If $s$ is bridge arclength from its lower end and $k\ge10/D$, then
$$
 \theta(s)\le \min\{\theta_A+ks,\theta_B+k(W-s),\pi\},
 \qquad \theta_B=\pi/2-R/h .                                   \tag{3}
$$
This inequality permits inflections and arbitrary turns of the intervening surface. Its cosine lower-bounds the true vertical component, which can be integrated even when negative on part of the interval.

For the actually returned $\sigma$ one has $.7808<h<.781$, $0<\theta_B<.14$, and $h(1-\cos(R/h))>.7808(1-.14)>.671$. Use $k=15/4$, $W=.9$ and the common upper bound $.14$ for the two end angles in (3). Its largest right side is $.14+(15/4)(.45)=1.8275<\pi$. The true gain along the bridge satisfies
$$
 z_B-z_A\ \ge\frac{8}{15}\big[\sin(1.8275)-\sin(.14)\big]>.44 .
$$
Indeed $|1.8275-\pi/2|<.26$, $\cos(.26)\ge1-.26^2/2>.966$, and $\sin(.14)<.14$. The elementary decimal bounds above also follow from $3.14159<\pi<3.14160$, $\sin x\ge x-x^3/6$ at the positive arguments used, and the explicitly returned algebraic $h$. Joining the three estimates gives $z_{\rm pole}>.505+.44+.671=1.616$. The physical separation of the two reflected poles gives $D>3.232$. At the actual round high-curvature arcs of the cylindrical waist, a principal curvature equals $25/8$. Hence reach is at most $8/25=.32$, while $D/10>.3232$. This is the contradiction.

## Choosing a different disk on the same material

For a true lower outlet of height $z_A$ and upper tangent angle $\theta_A$ at the low-axis label, the right side of
$$
 2\left[z_A+\int_0^W\cos\big(\min(\theta_A+ks,\pi/2-R/h+k(W-s),\pi)\big)\,ds
             +h(1-\cos(R/h))\right]\le D                       \tag{4}
$$
must be compatible with every other diameter upper bound. Here any bound $k\ge10/D$ derived from a lower bound on the true body diameter can be used under the target reach hypothesis. A smaller $\sigma$ increases $h$. In the range $0<R/h<\pi/2$ it strictly decreases the pole rise since $1-\cos q-q\sin q<0$ for $q=R/h$. It increases the allowable final angle in (3). Both changes weaken this particular obstruction. Changing the spindle parameter preserves the entire **same** round-disk metric $dr^2+\sin^2r\,du^2$. A new terminal shape field and its rim-matching Codazzi correction are required. The fixed-$\sigma$ solve on the actual return still measures Gauss and physical rim consistency; its solution cannot deliver the global thickness target just disproved.

The old design diameter $2.84$ is itself impossible under the target reach throughout $0\le\sigma\le.64$ on the same metric. Use (2) with the slightly stronger $z_A>.506$, and $h(1-\cos(R/h))\ge1-\sin(181/400)>.562$. For the two end angles use $a_0=.12$, $b_0=.4525$. With $k$ as in (4) their two linear upper bounds intersect in the interval and have common peak $\eta_k=(a_0+b_0+.9k)/2<\pi$. Thus the integrated vertical rise is at least $[2\sin\eta_k-\sin a_0-\sin b_0]/k$, with $\sin a_0+\sin b_0<.558$ (the alternating Taylor bounds at $.4525$ give $\sin b_0<.438$). Starting from $D>8/3$, successively take $k=3.75,3.55,3.46$. The corresponding values $\sin\eta_k$ exceed $.918,.950,.962$, respectively, by $\cos(\eta_k-\pi/2)\ge1-(\eta_k-\pi/2)^2/2$. With each $k$, (4) gives respectively $D>2.8176,\ D>2.892,\ D>2.92$, legitimizing each next upper bound on curvature. This diameter budget calls for a material witness exceeding $.876$ even at the smallest permitted diameter. The earlier measured lower reading $.85812$ is not an upper bound on the material displacement.

The test applies within the imposed mirror sector and the physically reflected complete construction. Its proof does not constrain arbitrary nonsymmetric realizations of the fixed metric, and satisfaction of (4) alone supplies no solution of the mixed Gauss equation or a global normal tube.
