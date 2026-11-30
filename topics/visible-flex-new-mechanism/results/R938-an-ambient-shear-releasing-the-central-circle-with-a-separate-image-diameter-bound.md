# A global shear of the strongly turned strip which preserves its image-diameter margin

In the [strong turning family](R938-a-smooth-closed-turned-strip-with-uniform-reach-and-large-material-and-image-displacements.md), let $L_t,E_t$ be the two extreme axial tips, $m_t$ their midpoint, $e_t=(E_t-L_t)/|E_t-L_t|$ and $n_t=(-(e_t)_z,0,(e_t)_x)$. All lie in or parallel to the $xz$ plane. Let $w_t$ be the actual center-ring point $u=0,y=0,h=-R$. Define $S(s)=10s^3-15s^4+6s^5$ on $[0,1]$, extended by the endpoint constants. For $0\le k\le1$, put
$$
 B_t(X)=S\!\left(1-[(X-m_t)\cdot e_t/.100]^2\right),\qquad
 c_t=(w_t-m_t)\cdot n_t+.005,
$$
$$
 H_t(X)=X-kS(t)c_tB_t(X)n_t.
$$
The scalar $(X-m_t)\cdot e_t$ is unchanged, so reversing the sign of the added displacement is the inverse of $H_t$. This is an ambient $C^2$ diffeomorphism depending continuously on time. It preserves the closed material embedding and the initial metric exactly at $t=0$. For $k=1$ the terminal material circle crosses the line of the two axial tips in its convex hull. This supplies a spatial comparison outside the [bounded-correction obstruction](R938-a-curvature-area-obstruction-to-bounded-corrections-of-the-strongly-turned-sphere.md).

All four material witnesses of the original construction are fixed by the shear. To check the two less extreme points as well, write $\delta=s\pi/2$ with $.03\le s\le1$. Reflection symmetry of the original turn aligns their separation with $e_t$. Its signed length is at least $2r-\sqrt2R>.275$: the projected generator velocity is $\cos(s(\alpha-\pi/2))\ge\cos(\alpha-\pi/2)$ throughout, and integration of $r\,d\alpha$ gives $2r$. The straight extensions add $2d_\sigma\cos\delta\ge0$, and the normal offsets subtract at most $\sqrt2R$. Their signed distances from the midplane at $m_t$ are opposite. **Their own midpoint can have a transverse offset from $m_t$**, but symmetry gives the same midplane in the $e_t$ coordinate. Thus each has $|(X-m_t)\cdot e_t|>.1375$. For the extreme axial pair their nonnegative extensions and absence of a negative normal offset give the stronger bound $r$. The support $|(X-m_t)\cdot e_t|<.100$ misses all four. Consequently the two-tip material-amplitude lower bound remains greater than $.313$ throughout any further final correction vanishing at those four points.

At the terminal time $e_t=-e_z$ and $n_t=e_x$. The active band is $|z+J/2|<.100$. The straight tails, including the full rounded caps, miss the band since $J/2-R\ge .107$. The center ring is wholly on the midplane. Its lower and upper midface points at $y=0$ differ by $2R e_x$. At $k=1$ their new $x$ coordinates are the axial-tip coordinate minus $.005$ and that same coordinate plus $2R-.005$. The axial-tip segment passes through the segment between these two ring points. Hence no linear height has both of these tips strictly higher than the whole center circle. This statement concerns this particular separator and does not assert the target negative-curvature area globally.

There is still an independent terminal diameter estimate. The terminal value of $c_t$ is positive and below $.275$, since $a<.0491$, $r=.212$, half the excess measure is at most $.008$, $R=.105$ and the axial-tip extension is below $.105000002$. On the active band use the center $(a,0,-r)$ of the ideal comparison semicircle. The position formula on the turning interval gives
$$
x-a=(r+h)\sin\alpha+\int_0^{\alpha}\cos v\,d\mu(v),
\qquad d\mu=du-r\,d\alpha,\quad \mu([0,\pi])=.016.
$$
Here $|h|\le R$ and $r+h>0$. After any fraction $0\le k\le1$ of the horizontal shear, $|x-a|<.334$. Also $|y|<.126$ and $|z+r|<.1081$ from $0\le J/2-r\le .008$. The active points remain within radius $.387$ of that center by the sum of the three squares. Outside the band the previous whole-shell radius bound $ .281+R+\sqrt2\sigma<.387$ holds. Thus $D_1<.774$ after the shear. If a further spatial correction vanishes initially and has terminal uniform norm at most $.100$, then $D_1<.974$ and the unchanged $D_0>.988$ proves $\delta_E>.007$. If the correction also vanishes at all four witnesses, both required amplitudes still have the stated strict lower bounds.

The initial sphere and its fixed target metric have not changed. The global shear changes the first and second forms at later times, and its curvature can be large in the transition strips. Uniform reach and full equality of the intrinsic metric require new control of the whole corrected shell. The numerical entry evaluates both first-form eigenvalues, the ordered ball partners, the curvature on both sides of the shear, the intrinsic Gaussian curvature density and its quadrature, and the tip heights on several full sampled rings. No finite quadrature is identified with Gauss-map area of an entire corrected surface.
