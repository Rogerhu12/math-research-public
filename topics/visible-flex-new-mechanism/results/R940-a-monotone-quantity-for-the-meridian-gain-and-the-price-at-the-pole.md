# A monotone quantity for the meridian gain and the price at the pole

**Proved.** In the rotational variables of the [elliptic-equator sphere](./R940-exact-image-change-on-a-thick-sphere-with-an-elliptic-equator.md) there is a sharp bound for the vertical component of each first-order material gain, in terms of its horizontal component and the coefficient at the cap pole. The bound applies where the gains have the same sign on the last nodal interval. We also locate the only possible maximizing sections for the full linear movement. This allows a search to separate an increased marked coefficient due to pole concentration from a genuine improvement at fixed pole amplitude.

Write $p=f'$, $f''=Bf$, $G=1+p^2$, $f(0)=1$, $p(0)=0$, and $B=q^2>0$ ultimately, with $f$ growing. For a meridian mirror mode of frequency $j\ge2$ let $Y''=j^2 B Y$ decay at the pole, with the physical variation of $u$ equal to $Y\cos(j\theta)$ in (2) of the [embedding jet](./R940-the-quadratic-fourth-harmonic-of-the-planar-waist-and-the-complete-second-order-embedding-jet.md). Define
$$
 U=\frac{Y}{(j^2-1)f},\qquad V=pU-\frac{Y'}{j^2(j^2-1)},\qquad
                   d=\lim_{x\to\infty} f^jY .
$$
Take the sign for which $d>0$. On the last interval on which $Y>0$, in the planar reflection case $Y'(0)=0$, whenever $V>0$ we have
$$
   \boxed{\quad
        \frac{(fV)^{j+1}}{U^{j-1}}
       \ \le\ \left(\frac{j+1}{j}q\right)^{j+1}
                                  \frac{d^2}{(j^2-1)^2}.\quad}           \tag{1}
$$
For $j=2$ set $A=\lim G Y=q^2d$, the fractional angular-curvature amplitude at the pole. Then
$$
             \frac{f^3V^3}{U}\le\frac{3 A^2}{8q}.
$$
Equality at an interior point in (1) holds exactly for a purely exponential remaining profile. In particular one cannot freely raise the vertical part of the off-equator label test with the other data fixed.

## Displacement and differential identity

Place the reference with radius $1/f$ and height derivative $1/f^2$. In the radial, azimuthal and vertical frame the displacement after rigid normalization is
$$
     (U\cos(j\theta),-U\sin(j\theta)/j,V\cos(j\theta)).
$$
Indeed these coefficients satisfy
$$
        fU'=(j^2-1)pU-j^2V,\qquad V'=pU'.                               \tag{2}
$$
The second equation follows by cancellation of $f'' U$ with $Y''/(j^2(j^2-1))$. The angular strain is zero by the tangential coefficient, the meridian strain by the second equation and the mixed strain by the first. With outward unit normal $(1,0,p)/\sqrt G$, the variation of the positive angular second entry has cosine amplitude
$((j^2-1)U+j^2p V+pf U')/\sqrt G=\sqrt G(j^2-1)U$.
This is exactly the stated normalization, and the other entries follow from the nonzero-frequency Codazzi and Gauss equations. In particular for the even planar modes the reflected fields are compatible across the waist.

Equation (2) implies
$$
              (f^{j^2}V)'=(j^2-1)f^{j^2-1}p^2 U .
$$
At a last zero of $Y$ the derivative is positive, so $V$ there is negative. In the nodeless case $V(0)=0$. In either case $V$ is eventually positive by decay of $Y$, and once positive remains so. On a nodeless profile it is strictly positive as soon as $p$ has been nonzero on any preceding interval. On the positive part put $W=V/U$. Then
$$
 \frac{d}{dx}\log\frac{(fV)^{j+1}}{U^{j-1}}
        = (j-1)\frac{((j+1)p-jW)^2}{fW}.                               \tag{3}
$$
This follows by expanding the logarithmic derivative and using (2). At the pole $p/f\to q$, $Y'/Y=-jq$ and $W/f\to (j+1)q/j$. Taking the limit proves (1) wherever $V>0$. Equality requires $W=(j+1)p/j$ thereafter. Since $W'=(p-W)U'/U$, (2) gives $p'=p^2/f$, or $(p/f)'=0$. Conversely a purely growing exponential with the decaying mode gives this identity.

## Locating the gain

At a planar base with all three coordinate mirrors and a single even frequency to first order, the largest possible marked coefficient over the angular translations is
$$
                    2\max_x\sqrt{U^2+V^2}.
$$
For the upper bound undo the ambient rotation and compare the two displacements at the same material point. The Euclidean norm of their difference is bounded by $2|\sin(j\tau/2)|\sqrt{U^2+V^2}$ at shift $\tau$, since $|U|/j$ is no larger than the meridian amplitude. At shift $\pi/j$ take a maximizing station on an axis, with the four-label orbit of (3) in the elliptic-equator proof. Radius and height have opposite first changes in the two poses. At the waist only the radial difference is needed. This gives equality to first order, including any family with additional errors uniform of smaller order.

At every interior extremum with nonzero gain, by (2) either
$$
   (j^2-1)pU=j^2 V\qquad\text{or}\qquad U+pV=0 .                        \tag{4}
$$
On a nodeless profile with $p\ge0$ only the first case is possible. If the curvature runs through one positive interval, one negative interval and one last positive interval, there is then precisely one interior maximum. Indeed $fY'-pY=(j^2-1) f^2 U'$ starts and ends at zero and has derivative $(j^2-1)B fY$. It vanishes just once inside the negative interval. Its sign is the sign of the gain derivative there and in the two positive intervals. In all cases the first branch of (4) gives
$$
   \frac{2\sqrt{U^2+V^2}}{D_0}
     \ \le\ \frac{G |Y|}{j^2-1}
         \frac{\sqrt{1+(1-j^{-2})^2p^2}}{1+p^2}
$$
for the reference diameter $D_0$, since $D_0\ge2/f$. For a linear prediction of $.3D_0$ from frequency two alone on that branch the fractional angular curvature prediction must therefore be at least $.9$ somewhere. This last statement concerns the linear prediction, with no extrapolation to the finite nonlinear movement.
